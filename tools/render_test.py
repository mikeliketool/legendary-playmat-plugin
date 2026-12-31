"""Checks the plugin inside a headless GIMP 3. tools/render_test.sh runs it; don't run it on its own.

It prints one line per check and writes a "passed" file into RENDER_TEST_DIR only if every check passed, because
gimp-console's exit status doesn't show whether a batch script failed.
"""

import os
from pathlib import Path
from typing import NamedTuple

import gi

gi.require_version("Gimp", "3.0")
gi.require_version("Gegl", "0.4")
gi.require_version("Babl", "0.1")
from gi.repository import Babl, Gegl, Gimp, Gio
from layout.consts import DEFAULT_LABEL_FONT
from layout.structs import Layout
from layout.transforms import border_layer_box, center_in, city_lines, layout_for
from printing_spec.consts import Mat
from printing_spec.structs import MatBox, PrintSettings
from printing_spec.transforms import style_for, to_canvas

CREATE_PROCEDURE = "legendary-playmat-create"


class CanvasCheck(NamedTuple):
    """One run of Create with an artwork file called name, and the canvas and artwork layer it should give."""

    name: str
    mat: str
    dpi: int
    include_extra_cell: bool
    artwork_size: tuple[int, int]
    expected_size: tuple[int, int]
    expected_artwork: tuple[int, int, int, int]
    cell_opacity: int = 20
    outline_color: str | None = None
    font: str | None = None


CANVAS_CHECKS = [
    CanvasCheck("24x14_4x3.png", "standard", 150, False, (400, 300), (3675, 2175), (0, -291, 3675, 2756)),
    CanvasCheck("28x14_16x9_layered.xcf", "oversize", 150, True, (384, 216), (4275, 2175), (0, -115, 4275, 2405)),
    CanvasCheck("28x14_300_dpi.png", "oversize", 300, False, (64, 32), (8550, 4350), (-75, 0, 8700, 4350), 35, "red"),
    CanvasCheck(
        "24x14_extra_cell_on.png", "standard", 150, True, (108, 192), (3675, 2175), (0, -2179, 3675, 6533), font="Serif"
    ),
]
# The x of the vertical guides, then the y of the horizontal ones: trim, safe area, safe area, trim.
EXPECTED_GUIDES = {
    ("standard", 150): ([37, 112, 3562, 3637], [37, 112, 2062, 2137]),
    ("oversize", 150): ([37, 112, 4162, 4237], [37, 112, 2062, 2137]),
    ("oversize", 300): ([75, 225, 8325, 8475], [75, 225, 4125, 4275]),
}


def main() -> None:
    """Run every check, and write the "passed" file if they all pass."""
    work_dir = Path(os.environ["RENDER_TEST_DIR"])
    registered = report(f"{CREATE_PROCEDURE} is registered", gimp_pdb().procedure_exists(CREATE_PROCEDURE), "it isn't")
    if not registered:
        return
    use_unusual_gimp_settings()
    results = [check_canvas(work_dir, check) for check in CANVAS_CHECKS]
    text_path = work_dir / "text.png"
    text_path.write_text("not a picture")
    text_file = Gio.File.new_for_path(str(text_path))
    hidden = make_artwork(work_dir / "hidden.xcf", (400, 200), visible=False)
    # Cover fitted, this is past GIMP's size limit, so Create fails after it changed the settings.
    too_thin = make_artwork(work_dir / "thin.png", (1000, 1))
    failures = [
        (None, "No artwork was chosen. Choose a picture file."),
        (text_file, f"GIMP couldn't open the artwork: Error while reading '{text_path}'. File corrupted?"),
        (hidden, "The artwork has nothing visible in it. Show its layers, or choose another picture."),
        (
            too_thin,
            (
                "GIMP couldn't scale the artwork to 2175000×2175 pixels: Procedure 'gimp-layer-scale' has been called"
                " with value '2175000' for argument 'new-width' (#2, type gint). This value is out of range."
            ),
        ),
    ]
    results += [check_failure(artwork, reason) for artwork, reason in failures]
    if all(results):
        (work_dir / "passed").touch()


def use_unusual_gimp_settings() -> None:
    """Move GIMP's settings off their defaults, so a check notices if Create resets or changes them."""
    Gegl.init(None)
    Gimp.context_set_foreground(Gegl.Color.new("red"))
    Gimp.context_set_background(Gegl.Color.new("blue"))
    Gimp.context_set_opacity(30)
    Gimp.context_set_interpolation(Gimp.InterpolationType.NONE)
    Gimp.context_set_paint_mode(Gimp.LayerMode.MULTIPLY)
    Gimp.context_set_antialias(False)
    Gimp.context_set_feather(True)
    Gimp.context_set_line_width(20)
    Gimp.context_set_line_dash_pattern([5.0, 5.0])


def gimp_settings() -> tuple[object, ...]:
    """The GIMP settings Create must leave alone."""
    return (
        Gimp.context_get_foreground().get_rgba(),
        Gimp.context_get_background().get_rgba(),
        Gimp.context_get_opacity(),
        Gimp.context_get_interpolation(),
        Gimp.context_get_paint_mode(),
        Gimp.context_get_antialias(),
        Gimp.context_get_feather(),
        Gimp.context_get_stroke_method(),
        Gimp.context_get_line_width(),
        list(Gimp.context_get_line_dash_pattern()[1]),
    )


def make_artwork(path: Path, size: tuple[int, int], visible: bool = True) -> Gio.File:
    """Save a picture filled with the foreground color. An .xcf keeps its oversized layer and the hidden one on top."""
    image = Gimp.Image.new(*size, Gimp.ImageBaseType.RGB)
    for layer_size, layer_visible in (((size[0] * 2, size[1] * 2), visible), ((10, 10), False)):
        layer = Gimp.Layer.new(image, "Layer", *layer_size, Gimp.ImageType.RGB_IMAGE, 100.0, Gimp.LayerMode.NORMAL)
        image.insert_layer(layer, None, 0)
        layer.fill(Gimp.FillType.FOREGROUND)
        layer.set_visible(layer_visible)
    artwork = Gio.File.new_for_path(str(path))
    saved = Gimp.file_save(Gimp.RunMode.NONINTERACTIVE, image, artwork, None)
    image.delete()
    if not saved:
        raise RuntimeError(f"Couldn't save the test artwork: {gimp_pdb().get_last_error()}")
    return artwork


def run_create(artwork: Gio.File | None, check: CanvasCheck) -> Gimp.ValueArray:
    """Run Create non-interactively. Without an outline color or font, it uses the argument's own default."""
    procedure = gimp_pdb().lookup_procedure(CREATE_PROCEDURE)
    if procedure is None:
        raise RuntimeError(f"{CREATE_PROCEDURE} isn't registered")
    config = procedure.create_config()
    config.set_property("run-mode", Gimp.RunMode.NONINTERACTIVE)
    config.set_property("mat", check.mat)
    config.set_property("artwork", artwork)
    config.set_property("dpi", check.dpi)
    config.set_property("include-extra-cell", check.include_extra_cell)
    config.set_property("cell-opacity", check.cell_opacity)
    if check.outline_color is not None:
        config.set_property("outline-color", Gegl.Color.new(check.outline_color))
    if check.font is not None:
        config.set_property("font", Gimp.Font.get_by_name(check.font))
    return procedure.run(config)


def check_canvas(work_dir: Path, check: CanvasCheck) -> bool:
    """Run Create, compare the new canvas with what's expected, then delete it."""
    artwork = make_artwork(work_dir / check.name, check.artwork_size)
    settings_before = gimp_settings()
    result = run_create(artwork, check)
    if result.index(0) != Gimp.PDBStatusType.SUCCESS:
        return report(check.name, False, f"Create returned {result.index(0).value_nick}: {gimp_pdb().get_last_error()}")
    image = result.index(1)
    found = {
        "size": (image.get_width(), image.get_height()),
        "resolution": tuple(image.get_resolution())[1:],
        "bottom layer": (image.get_layers()[-1].get_name(), layer_box(image.get_layers()[-1])),
        "selection is empty": Gimp.Selection.is_empty(image),
        "color": image.pick_color(image.get_layers(), 0, 0, True, False, 0)[1].get_rgba(),
        "guides": guides(image),
        "undo is on": image.undo_is_enabled(),
        "GIMP settings": gimp_settings(),
    }
    wrong = check_layout(image, check)
    image.delete()
    expected = {
        "size": check.expected_size,
        "resolution": (check.dpi, check.dpi),
        "bottom layer": ("Artwork", check.expected_artwork),
        "selection is empty": True,
        "color": Gimp.context_get_foreground().get_rgba(),
        "guides": EXPECTED_GUIDES[check.mat, check.dpi],
        "undo is on": True,
        "GIMP settings": settings_before,
    }
    wrong += [f"{key} is {found[key]}, not {expected[key]}" for key in expected if found[key] != expected[key]]
    return report(check.name, not wrong, "; ".join(wrong))


def check_layout(image: Gimp.Image, check: CanvasCheck) -> list[str]:
    """Compare every layer group with the layout rules, which the unit tests check, and return what's wrong."""
    layout = layout_for(Mat[check.mat.upper()], check.include_extra_cell and check.mat == "oversize")
    expected = expected_groups(layout)
    groups = {group.get_name(): group.get_children() for group in image.get_layers()[:-1]}
    if groups.keys() != expected.keys():
        return [f"the groups are {sorted(groups)}, not {sorted(expected)}"]
    problems = []
    for name, (border_box, text_boxes) in expected.items():
        *texts, border = [layer for layer in groups[name] if isinstance(layer, Gimp.Layer)]
        problems += check_border(border, border_box, check, has_round_corners=name not in ("City_group", "HQ_group"))
        editable_texts = {text.get_text(): text for text in texts if isinstance(text, Gimp.TextLayer)}
        if editable_texts.keys() != text_boxes.keys():
            problems.append(f"{name} has the texts {list(editable_texts)}, not {list(text_boxes)}")
            continue
        for text, box in text_boxes.items():
            problems += check_text(editable_texts[text], box, check)
        if name == "City_group":
            lines = city_lines(layout.city, PrintSettings(dpi=check.dpi))
            crossing = (lines[0].x, lines[-1].y)
            for x, y in (crossing, *((line.x + line.width // 3, line.y + line.height // 3) for line in lines)):
                problems += check_alpha(border, x, y, two_coats(check.cell_opacity))
    return problems


def expected_groups(layout: Layout) -> dict[str, tuple[MatBox, dict[str, MatBox]]]:
    """Each group's border box, and the box each of its texts is centered in."""
    districts = {district.name: district.label_box for district in layout.city.districts}
    return {
        **{
            f"{cell.label or 'Extra'}_group": (cell.card, {cell.label: cell.label_box} if cell.label else {})
            for cell in layout.cells
        },
        "City_group": (layout.city.border, {"City": layout.city.title_box, **districts}),
        "HQ_group": (layout.hq.border, {"HQ": layout.hq.title_box}),
    }


def check_border(border: Gimp.Layer, mat_box: MatBox, check: CanvasCheck, has_round_corners: bool) -> list[str]:
    """Check the size of a border's layer, its fill, its line and its corners."""
    settings = PrintSettings(dpi=check.dpi)
    box = to_canvas(mat_box, settings)
    line_width = style_for(settings).line_width
    layer = border_layer_box(box, line_width)
    if layer_box(border) != (layer.x, layer.y, layer.width, layer.height):
        return [f"{border.get_name()} is at {layer_box(border)}, not {layer}"]
    inside, middle = box.x + line_width // 2 + 1, box.y + box.height // 3
    line = two_coats(check.cell_opacity)
    return [
        *check_alpha(border, inside, middle, check.cell_opacity / 100),
        *check_visible_color(border, inside, middle, check.cell_opacity / 100),
        *check_alpha(border, box.x, middle, line),
        *check_alpha(border, box.x, box.y, 0 if has_round_corners else line),
    ]


def two_coats(cell_opacity: int) -> float:
    """The alpha where two fills or strokes at the cell opacity overlap."""
    return 1 - (1 - cell_opacity / 100) ** 2


def check_alpha(layer: Gimp.Layer, x: int, y: int, expected: float) -> list[str]:
    """Check that the layer is white, and how opaque, at a canvas pixel."""
    left, top, *_ = layer_box(layer)
    red, green, blue, alpha = layer.get_pixel(x - left, y - top).get_rgba()
    if abs(alpha - expected) < 0.01 and (expected == 0 or min(red, green, blue) > 0.99):
        return []
    return [f"{layer.get_name()} is {(red, green, blue, alpha)} at {x}, {y}, not white with alpha {expected:.2f}"]


def check_visible_color(border: Gimp.Layer, x: int, y: int, opacity: float) -> list[str]:
    """Check that the canvas shows the artwork, which is the foreground color, mixed with white at the opacity."""
    image = border.get_image()
    found = srgb(image.pick_color(image.get_layers(), x, y, True, False, 0)[1])
    expected = [round(channel + (255 - channel) * opacity) for channel in srgb(Gimp.context_get_foreground())]
    if all(abs(a - b) <= 1 for a, b in zip(found, expected, strict=True)):
        return []
    return [f"{border.get_name()} shows {found} at {x}, {y}, not {expected}"]


def srgb(color: Gegl.Color) -> list[int]:
    """The color's red, green and blue as 0-255. get_rgba() gives linear values, which aren't what's on screen."""
    return list(color.get_bytes(Babl.format("R'G'B' u8")).get_data() or b"")


def check_text(text: Gimp.TextLayer, mat_box: MatBox, check: CanvasCheck) -> list[str]:
    """Check that a text is centered in its box, and white in the check's font with an opaque live outline."""
    settings = PrintSettings(dpi=check.dpi)
    style = style_for(settings)
    place = center_in(to_canvas(mat_box, settings), (text.get_width(), text.get_height()))
    found = (
        layer_box(text),
        text.get_font().get_name(),
        text.get_font_size()[0],
        tuple(text.get_color().get_rgba()),
        text.get_outline(),
        text.get_outline_direction(),
        text.get_outline_width()[0],
        tuple(text.get_outline_color().get_rgba()),
    )
    expected = (
        (place.x, place.y, place.width, place.height),
        check.font or DEFAULT_LABEL_FONT,
        style.title_font_size if text.get_text() in ("City", "HQ") else style.label_font_size,
        (1, 1, 1, 1),
        Gimp.TextOutline.STROKE_FILL,
        Gimp.TextOutlineDirection.OUTER,
        style.outline_thickness,
        (1 if check.outline_color == "red" else 0, 0, 0, 1),
    )
    return [] if found == expected else [f"{text.get_text()} is {found}, not {expected}"]


def check_failure(artwork: Gio.File | None, expected_reason: str) -> bool:
    """Run Create with artwork it can't use, and check the error and that it leaves nothing behind."""
    settings_before = gimp_settings()
    status = run_create(artwork, CANVAS_CHECKS[1]).index(0)
    reason = gimp_pdb().get_last_error()
    open_images = len(Gimp.get_images())
    passed = (
        status == Gimp.PDBStatusType.EXECUTION_ERROR
        and reason == f"Create failed: {expected_reason}"
        and open_images == 0
        and gimp_settings() == settings_before
    )
    detail = f"{status.value_nick}: {reason}; {open_images} images open; GIMP settings {gimp_settings()}"
    return report(f"Create fails: {expected_reason}", passed, detail)


def layer_box(layer: Gimp.Layer) -> tuple[int, int, int, int]:
    """The layer's x, y, width and height on the canvas."""
    _, x, y = layer.get_offsets()
    return x, y, layer.get_width(), layer.get_height()


def guides(image: Gimp.Image) -> tuple[list[int], list[int]]:
    """The sorted x of the vertical guides, and y of the horizontal ones."""
    vertical: list[int] = []
    horizontal: list[int] = []
    guide = image.find_next_guide(0)
    while guide != 0:
        is_vertical = image.get_guide_orientation(guide) == Gimp.OrientationType.VERTICAL
        (vertical if is_vertical else horizontal).append(image.get_guide_position(guide))
        guide = image.find_next_guide(guide)
    return sorted(vertical), sorted(horizontal)


def gimp_pdb() -> Gimp.PDB:
    """GIMP's procedure database, which is only there when this runs inside GIMP."""
    pdb = Gimp.get_pdb()
    if pdb is None:
        raise RuntimeError("GIMP's procedure database isn't available: run this through tools/render_test.sh.")
    return pdb


def report(check: str, passed: bool, failure_detail: str) -> bool:
    """Print the check's result and return whether it passed."""
    print(f"PASS: {check}" if passed else f"FAIL: {check}: {failure_detail}", flush=True)
    return passed


if __name__ == "__main__":
    main()
