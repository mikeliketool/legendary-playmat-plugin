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
from gi.repository import Gegl, Gimp, Gio

CREATE_PROCEDURE = "legendary-playmat-create"


class CanvasCheck(NamedTuple):
    """One run of Create, and the canvas size and the artwork layer's (x, y, width, height) it should give."""

    name: str
    mat: str
    dpi: int
    include_extra_cell: bool
    artwork_size: tuple[int, int]
    expected_size: tuple[int, int]
    expected_artwork: tuple[int, int, int, int]


CANVAS_CHECKS = [
    CanvasCheck("24x14, 4:3 artwork", "standard", 150, False, (400, 300), (3675, 2175), (0, -291, 3675, 2756)),
    CanvasCheck("28x14, 16:9 artwork", "oversize", 150, True, (384, 216), (4275, 2175), (0, -115, 4275, 2405)),
    CanvasCheck("28x14 at 300 DPI", "oversize", 300, True, (64, 32), (8550, 4350), (-75, 0, 8700, 4350)),
    CanvasCheck(
        "24x14 with include extra cell on, portrait artwork",
        "standard",
        150,
        True,
        (108, 192),
        (3675, 2175),
        (0, -2179, 3675, 6533),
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
    unreadable = work_dir / "unreadable.png"
    unreadable.write_text("not a picture")
    use_unusual_gimp_settings()
    results = [check_canvas(work_dir, check) for check in CANVAS_CHECKS]
    results.append(check_failure("unreadable artwork", Gio.File.new_for_path(str(unreadable)), "open the artwork"))
    results.append(check_failure("no artwork", None, "No artwork was chosen"))
    # Cover fitted, this is 2,175,000 pixels wide, past GIMP's limit, so Create fails after it changed the settings.
    too_thin = make_artwork(work_dir, (1000, 1))
    results.append(check_failure("artwork too thin to scale", too_thin, "scale the artwork"))
    if all(results):
        (work_dir / "passed").touch()


def use_unusual_gimp_settings() -> None:
    """Move GIMP's settings off their defaults, so a check notices if Create resets or changes them."""
    Gegl.init(None)
    Gimp.context_set_foreground(Gegl.Color.new("red"))
    Gimp.context_set_background(Gegl.Color.new("blue"))
    Gimp.context_set_opacity(30)
    Gimp.context_set_interpolation(Gimp.InterpolationType.NONE)


def gimp_settings() -> tuple[object, ...]:
    """The GIMP settings Create must leave alone."""
    return (
        Gimp.context_get_foreground().get_rgba(),
        Gimp.context_get_background().get_rgba(),
        Gimp.context_get_opacity(),
        Gimp.context_get_interpolation(),
    )


def make_artwork(work_dir: Path, size: tuple[int, int]) -> Gio.File:
    """Save a blank PNG to stand in for the artwork."""
    image = Gimp.Image.new(*size, Gimp.ImageBaseType.RGB)
    layer = Gimp.Layer.new(image, "Blank", *size, Gimp.ImageType.RGB_IMAGE, 100.0, Gimp.LayerMode.NORMAL)
    image.insert_layer(layer, None, 0)
    artwork = Gio.File.new_for_path(str(work_dir / f"artwork_{size[0]}x{size[1]}.png"))
    saved = Gimp.file_save(Gimp.RunMode.NONINTERACTIVE, image, artwork, None)
    image.delete()
    if not saved:
        raise RuntimeError(f"Couldn't save the test artwork: {gimp_pdb().get_last_error()}")
    return artwork


def run_create(artwork: Gio.File | None, mat: str, dpi: int, include_extra_cell: bool) -> Gimp.ValueArray:
    """Run Create non-interactively."""
    procedure = gimp_pdb().lookup_procedure(CREATE_PROCEDURE)
    if procedure is None:
        raise RuntimeError(f"{CREATE_PROCEDURE} isn't registered")
    config = procedure.create_config()
    config.set_property("run-mode", Gimp.RunMode.NONINTERACTIVE)
    config.set_property("mat", mat)
    config.set_property("artwork", artwork)
    config.set_property("dpi", dpi)
    config.set_property("include-extra-cell", include_extra_cell)
    return procedure.run(config)


def check_canvas(work_dir: Path, check: CanvasCheck) -> bool:
    """Run Create, compare the new canvas with what's expected, then delete it."""
    artwork = make_artwork(work_dir, check.artwork_size)
    settings_before = gimp_settings()
    result = run_create(artwork, check.mat, check.dpi, check.include_extra_cell)
    if result.index(0) != Gimp.PDBStatusType.SUCCESS:
        return report(check.name, False, f"Create returned {result.index(0).value_nick}: {gimp_pdb().get_last_error()}")
    image = result.index(1)
    found = {
        "size": (image.get_width(), image.get_height()),
        "resolution": tuple(image.get_resolution())[1:],
        "layers": [(layer.get_name(), layer_box(layer)) for layer in image.get_layers()],
        "guides": guides(image),
        "undo is on": image.undo_is_enabled(),
        "GIMP settings": gimp_settings(),
    }
    image.delete()
    expected = {
        "size": check.expected_size,
        "resolution": (check.dpi, check.dpi),
        "layers": [("Artwork", check.expected_artwork)],
        "guides": EXPECTED_GUIDES[check.mat, check.dpi],
        "undo is on": True,
        "GIMP settings": settings_before,
    }
    wrong = [f"{key} is {found[key]}, not {expected[key]}" for key in expected if found[key] != expected[key]]
    return report(check.name, not wrong, "; ".join(wrong))


def check_failure(name: str, artwork: Gio.File | None, expected_reason: str) -> bool:
    """Run Create with artwork it can't use, and check the error and that it leaves nothing behind."""
    settings_before = gimp_settings()
    status = run_create(artwork, "oversize", 150, True).index(0)
    reason = gimp_pdb().get_last_error()
    open_images = len(Gimp.get_images())
    passed = (
        status == Gimp.PDBStatusType.EXECUTION_ERROR
        and expected_reason in reason
        and open_images == 0
        and gimp_settings() == settings_before
    )
    detail = f"{status.value_nick}: {reason}; {open_images} images open; GIMP settings {gimp_settings()}"
    return report(name, passed, detail)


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
