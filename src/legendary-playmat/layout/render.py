"""Draws a layout on the canvas in GIMP: the cells with their labels, the City and the HQ."""

from dataclasses import dataclass

import gi

gi.require_version("Gimp", "3.0")
gi.require_version("Gegl", "0.4")
from gi.repository import Gegl, Gimp
from printing_spec.render import require
from printing_spec.structs import CanvasBox, MatBox, PrintSettings, Style
from printing_spec.transforms import style_for, to_canvas

from layout.structs import Cell, City, Headquarters, Layout
from layout.transforms import border_layer_box, center_in, city_lines


@dataclass(frozen=True)
class LayoutPainter:
    """Draws layouts on one canvas, with the look the user chose.

    Attributes:
        image: The canvas.
        settings: The DPI and bleed of the canvas.
        cell_opacity: How opaque the fills, borders and lines are, 0-100.
        font: The font of the labels and titles.
        outline_color: The color of the outline around text. It's drawn opaque, whatever its alpha.
    """

    image: Gimp.Image
    settings: PrintSettings
    cell_opacity: int
    font: Gimp.Font
    outline_color: Gegl.Color

    def draw(self, layout: Layout) -> None:
        """Draw every cell, the City and the HQ, each in its own layer group above the canvas's other layers.

        It changes GIMP's drawing settings, so the caller saves and restores them.

        Args:
            layout: What to draw.

        Raises:
            RuntimeError: If GIMP can't draw part of it.
        """
        self._choose_gimp_settings()
        for cell in layout.cells:
            self._draw_cell(cell)
        self._draw_city(layout.city)
        self._draw_headquarters(layout.hq)

    @property
    def _style(self) -> Style:
        return style_for(self.settings)

    def _choose_gimp_settings(self) -> None:
        # The user's own settings could be anything, such as dashed lines or feathered selections.
        require(Gimp.context_set_defaults(), "reset the drawing settings")
        require(Gimp.context_set_foreground(Gegl.Color.new("white")), "choose the drawing color")
        require(Gimp.context_set_opacity(self.cell_opacity), f"choose {self.cell_opacity}% opacity")
        require(Gimp.context_set_stroke_method(Gimp.StrokeMethod.LINE), "choose how to draw borders")
        require(Gimp.context_set_line_width(self._style.line_width), "choose the line width")

    def _draw_cell(self, cell: Cell) -> None:
        name = cell.label or cell.key.title()
        group = self._add_group(name)
        self._draw_filled_border(group, name, cell.card, self._style.corner_radius)
        if cell.label:
            self._draw_text(group, cell.label, cell.label_box, self._style.label_font_size)

    def _draw_city(self, city: City) -> None:
        group = self._add_group("City")
        layer = self._draw_filled_border(group, "City", city.border, corner_radius=0)
        self._fill_lines(layer, city_lines(city, self.settings))
        self._draw_text(group, "City", city.title_box, self._style.title_font_size)
        for district in city.districts:
            self._draw_text(group, district.name, district.label_box, self._style.label_font_size)

    def _draw_headquarters(self, hq: Headquarters) -> None:
        group = self._add_group("HQ")
        self._draw_filled_border(group, "HQ", hq.border, corner_radius=0)
        self._draw_text(group, "HQ", hq.title_box, self._style.title_font_size)

    def _add_group(self, name: str) -> Gimp.GroupLayer:
        group = Gimp.GroupLayer.new(self.image, f"{name}_group")
        require(self.image.insert_layer(group, None, 0), f"add the {name} group")
        # GIMP 3 blends in linear light by default, which makes a 20% white fill look nearly 50% white on black.
        require(group.set_composite_space(Gimp.LayerColorSpace.RGB_PERCEPTUAL), f"choose how the {name} group blends")
        return group

    def _draw_filled_border(self, group: Gimp.GroupLayer, name: str, mat_box: MatBox, corner_radius: int) -> Gimp.Layer:
        box = to_canvas(mat_box, self.settings)
        layer_box = border_layer_box(box, self._style.line_width)
        size = (layer_box.width, layer_box.height)
        layer = Gimp.Layer.new(
            self.image, f"{name}_border", *size, Gimp.ImageType.RGBA_IMAGE, 100, Gimp.LayerMode.NORMAL
        )
        require(self.image.insert_layer(layer, group, 0), f"add the {name} border's layer")
        require(layer.set_offsets(layer_box.x, layer_box.y), f"place the {name} border")
        selected = self.image.select_round_rectangle(
            Gimp.ChannelOps.REPLACE, box.x, box.y, box.width, box.height, corner_radius, corner_radius
        )
        require(selected, f"select the {name} box")
        require(layer.edit_stroke_selection(), f"draw the {name} border")
        require(layer.edit_fill(Gimp.FillType.FOREGROUND), f"fill the {name} box")
        require(Gimp.Selection.none(self.image), "clear the selection")
        return layer

    def _fill_lines(self, layer: Gimp.Layer, lines: tuple[CanvasBox, ...]) -> None:
        # One fill for all the lines, because separate fills would be more opaque where lines cross.
        for line in lines:
            selected = self.image.select_rectangle(Gimp.ChannelOps.ADD, line.x, line.y, line.width, line.height)
            require(selected, "select the City's lines")
        require(layer.edit_fill(Gimp.FillType.FOREGROUND), "draw the City's lines")
        require(Gimp.Selection.none(self.image), "clear the selection")

    def _draw_text(self, group: Gimp.GroupLayer, text: str, mat_box: MatBox, font_size: int) -> None:
        layer = Gimp.TextLayer.new(self.image, text, self.font, font_size, Gimp.Unit.pixel())
        require(self.image.insert_layer(layer, group, 0), f"add the text {text!r}")
        require(layer.set_color(Gegl.Color.new("white")), f"color the text {text!r}")
        self._outline_text(layer)
        # The outline makes the layer bigger, so its size is only right once the outline is on.
        place = center_in(to_canvas(mat_box, self.settings), (layer.get_width(), layer.get_height()))
        require(layer.set_offsets(place.x, place.y), f"place the text {text!r}")

    def _outline_text(self, layer: Gimp.TextLayer) -> None:
        opaque_color = self.outline_color.duplicate()
        Gimp.color_set_alpha(opaque_color, 1.0)
        outlined = (
            layer.set_outline(Gimp.TextOutline.STROKE_FILL)
            and layer.set_outline_color(opaque_color)
            and layer.set_outline_width(self._style.outline_thickness, Gimp.Unit.pixel())
            and layer.set_outline_join_style(Gimp.JoinStyle.ROUND)
        )
        require(outlined, f"outline the text {layer.get_text()!r}")
