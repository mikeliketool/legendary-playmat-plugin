#!/usr/bin/env python3
"""GIMP 3 entry point: registers File > Create > Legendary Playmat… and runs it.

This is the one place that turns a failure into a GIMP error message. The rules are in printing_spec/ and layout/.
"""

import logging
import sys
from collections.abc import Iterator
from contextlib import contextmanager
from typing import Final

import gi

gi.require_version("Gimp", "3.0")
gi.require_version("GimpUi", "3.0")
gi.require_version("Gegl", "0.4")
from gi.repository import Gegl, Gimp, GimpUi, GLib, GObject
from layout.consts import DEFAULT_CELL_OPACITY, DEFAULT_LABEL_FONT, MAX_CELL_OPACITY, MIN_CELL_OPACITY
from layout.render import LayoutPainter
from layout.transforms import has_extra_cell, layout_for
from printing_spec.consts import MAX_BLEED, MAX_DPI, MIN_BLEED, MIN_DPI, Mat
from printing_spec.render import add_guides, place_artwork, set_canvas_dpi
from printing_spec.structs import PrintSettings
from printing_spec.transforms import canvas_size, effective_dpi_message

CREATE_PROCEDURE: Final = "legendary-playmat-create"
DEFAULT_MAT: Final = Mat.OVERSIZE
READ_WRITE: Final = GObject.ParamFlags.READWRITE

logger = logging.getLogger(__name__)


class LegendaryPlaymat(Gimp.PlugIn):
    """The plugin GIMP queries for its procedures."""

    def do_query_procedures(self) -> list[str]:
        return [CREATE_PROCEDURE]

    def do_set_i18n(self, procedure_name: str, /) -> tuple[bool, str | None, str | None]:
        # The plugin isn't translated. Returning True makes GIMP look for translations and log warnings.
        return False, None, None

    def do_create_procedure(self, procedure_name: str, /) -> Gimp.Procedure:
        # Gegl.Color, used for the outline color's default, needs GEGL started first.
        Gegl.init(None)
        procedure = Gimp.Procedure.new(self, procedure_name, Gimp.PDBProcType.PLUGIN, run_create)
        procedure.set_menu_label("Legendary Playmat…")
        procedure.add_menu_path("<Image>/File/Create")
        procedure.set_documentation(
            "Create a Marvel Legendary playmat",
            "Fits your artwork to a 24×14 Standard or 28×14 Oversize mat, bleed included,"
            " and draws the cells, City and HQ.",
            procedure_name,
        )
        _add_create_arguments(procedure)
        return procedure


def _add_create_arguments(procedure: Gimp.Procedure) -> None:
    # GIMP needs run-mode first on a procedure with a menu path, or it won't register the menu item.
    procedure.add_enum_argument("run-mode", "Run mode", None, Gimp.RunMode, Gimp.RunMode.INTERACTIVE, READ_WRITE)
    procedure.add_choice_argument(
        "mat", "_Mat size", "The mat size", _mat_choice(), _choice_nick(DEFAULT_MAT), READ_WRITE
    )
    procedure.add_file_argument(
        "artwork",
        "_Artwork",
        "The picture file the mat is printed with",
        Gimp.FileChooserAction.OPEN,
        False,
        None,
        READ_WRITE,
    )
    default_settings = PrintSettings()
    procedure.add_int_argument(
        "dpi", "_DPI", "Pixels per inch of the print file", MIN_DPI, MAX_DPI, default_settings.dpi, READ_WRITE
    )
    procedure.add_double_argument(
        "bleed",
        "_Bleed (inches)",
        "Extra artwork past the trim on each side, cut off in printing",
        MIN_BLEED,
        MAX_BLEED,
        default_settings.bleed,
        READ_WRITE,
    )
    procedure.add_int_argument(
        "cell-opacity",
        "Cell o_pacity",
        "How opaque the cell, City and HQ fills, borders and lines are",
        MIN_CELL_OPACITY,
        MAX_CELL_OPACITY,
        DEFAULT_CELL_OPACITY,
        READ_WRITE,
    )
    label_font = Gimp.Font.get_by_name(DEFAULT_LABEL_FONT)
    procedure.add_font_argument(
        "font", "Label _font", "The font of the labels and titles", False, label_font, label_font is None, READ_WRITE
    )
    procedure.add_color_argument(
        "outline-color",
        "Ou_tline color",
        "The color of the outline around text",
        False,
        Gegl.Color.new("black"),
        READ_WRITE,
    )
    procedure.add_boolean_argument(
        "include-extra-cell",
        "Include _extra cell",
        "The blank cell in the Oversize mat's top-left corner",
        True,
        READ_WRITE,
    )
    procedure.add_image_return_value("image", "Image", "The new mat", False, READ_WRITE)


def _mat_choice() -> Gimp.Choice:
    choice = Gimp.Choice.new()
    for choice_id, mat in enumerate(Mat):
        choice.add(_choice_nick(mat), choice_id, f"{mat.width:g}×{mat.height:g} {mat.name.title()}", "")
    return choice


def _choice_nick(mat: Mat) -> str:
    return mat.name.lower()


def _mat_from_nick(nick: str) -> Mat:
    return Mat[nick.upper()]


def run_create(procedure: Gimp.Procedure, config: Gimp.ProcedureConfig) -> Gimp.ValueArray:
    """Run Create: ask for the settings when interactive, then make the canvas with its artwork, guides and layout.

    Args:
        procedure: The legendary-playmat-create procedure.
        config: Its arguments.

    Returns:
        SUCCESS with the new image, CANCEL if the dialog was cancelled, or EXECUTION_ERROR with the reason.
    """
    image: Gimp.Image | None = None
    try:
        interactive = config.get_property("run-mode") == Gimp.RunMode.INTERACTIVE
        if interactive and not _confirmed_in_dialog(procedure, config):
            return procedure.new_return_values(Gimp.PDBStatusType.CANCEL, GLib.Error())
        mat = _mat_from_nick(config.get_property("mat"))
        settings = PrintSettings(dpi=config.get_property("dpi"), bleed=config.get_property("bleed"))
        image = Gimp.Image.new(*canvas_size(mat, settings), Gimp.ImageBaseType.RGB)
        image.undo_disable()
        with _gimp_settings_restored():
            set_canvas_dpi(image, settings.dpi)
            artwork_size = place_artwork(image, config.get_property("artwork"))
            add_guides(image, mat, settings)
            _draw_layout(image, mat, settings, config)
        image.undo_enable()
        result = _image_result(procedure, image)
        if interactive:
            Gimp.Display.new(image)
        Gimp.message(effective_dpi_message(artwork_size, mat, settings))
        return result
    except Exception as error:
        logger.exception("Create failed")
        if image is not None:
            image.delete()
        return procedure.new_return_values(Gimp.PDBStatusType.EXECUTION_ERROR, GLib.Error(f"Create failed: {error}"))


def _draw_layout(image: Gimp.Image, mat: Mat, settings: PrintSettings, config: Gimp.ProcedureConfig) -> None:
    # The dialog's checkbox keeps its value when it's greyed out, for a mat without an extra cell.
    include_extra_cell = config.get_property("include-extra-cell") and has_extra_cell(mat)
    painter = LayoutPainter(
        image=image,
        settings=settings,
        cell_opacity=config.get_property("cell-opacity"),
        font=config.get_property("font"),
        outline_color=config.get_property("outline-color"),
    )
    painter.draw(layout_for(mat, include_extra_cell=include_extra_cell))


def _confirmed_in_dialog(procedure: Gimp.Procedure, config: Gimp.ProcedureConfig) -> bool:
    GimpUi.init(CREATE_PROCEDURE)
    dialog = GimpUi.ProcedureDialog(procedure=procedure, config=config)
    try:
        # fill(None) would show run-mode as a field too.
        dialog.fill([argument.name for argument in procedure.get_arguments() if argument.name != "run-mode"])
        mats_with_extra_cell = [
            GObject.Value(GObject.TYPE_STRING, _choice_nick(mat)) for mat in Mat if has_extra_cell(mat)
        ]
        dialog.set_sensitive_if_in(
            "include-extra-cell", None, "mat", Gimp.ValueArray.new_from_values(mats_with_extra_cell), True
        )
        return dialog.run()
    finally:
        dialog.destroy()


@contextmanager
def _gimp_settings_restored() -> Iterator[None]:
    Gimp.context_push()
    try:
        yield
    finally:
        Gimp.context_pop()


def _image_result(procedure: Gimp.Procedure, image: Gimp.Image) -> Gimp.ValueArray:
    # pygobject can't pass None as the error, and can't set the image in place, so replace the default value.
    result = procedure.new_return_values(Gimp.PDBStatusType.SUCCESS, GLib.Error())
    result.remove(1)
    result.insert(1, GObject.Value(Gimp.Image.__gtype__, image))
    return result


if __name__ == "__main__":
    Gimp.main(LegendaryPlaymat, sys.argv)
