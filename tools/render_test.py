"""Checks the plugin inside a headless GIMP 3. tools/render_test.sh runs it; don't run it on its own.

It prints one line per check and writes a "passed" file into RENDER_TEST_DIR only if every check passed, because
gimp-console's exit status doesn't show whether a batch script failed.
"""

import os
from pathlib import Path
from typing import NamedTuple

import gi

gi.require_version("Gimp", "3.0")
from gi.repository import Gimp, Gio

CREATE_PROCEDURE = "legendary-playmat-create"


class CanvasCheck(NamedTuple):
    """One run of Create, and the canvas size it should give."""

    name: str
    mat: str
    dpi: int
    include_extra_cell: bool
    expected_size: tuple[int, int]


CANVAS_CHECKS = [
    CanvasCheck("24x14 at 150 DPI", "standard", 150, False, (3675, 2175)),
    CanvasCheck("28x14 at 150 DPI", "oversize", 150, True, (4275, 2175)),
    CanvasCheck("28x14 at 300 DPI", "oversize", 300, True, (8550, 4350)),
    CanvasCheck("24x14 with include extra cell on", "standard", 150, True, (3675, 2175)),
]


def main() -> None:
    """Run every check, and write the "passed" file if they all pass."""
    work_dir = Path(os.environ["RENDER_TEST_DIR"])
    registered = report(f"{CREATE_PROCEDURE} is registered", gimp_pdb().procedure_exists(CREATE_PROCEDURE), "it isn't")
    if not registered:
        return
    artwork = make_artwork(work_dir)
    results = [check_canvas(artwork, check) for check in CANVAS_CHECKS]
    open_images = len(Gimp.get_images())
    results.append(report("no images left open", open_images == 0, f"{open_images} still open"))
    if all(results):
        (work_dir / "passed").touch()


def make_artwork(work_dir: Path) -> Gio.File:
    """Save a small blank PNG to stand in for the artwork."""
    image = Gimp.Image.new(64, 32, Gimp.ImageBaseType.RGB)
    layer = Gimp.Layer.new(image, "Artwork", 64, 32, Gimp.ImageType.RGB_IMAGE, 100.0, Gimp.LayerMode.NORMAL)
    image.insert_layer(layer, None, 0)
    artwork = Gio.File.new_for_path(str(work_dir / "artwork.png"))
    saved = Gimp.file_save(Gimp.RunMode.NONINTERACTIVE, image, artwork, None)
    image.delete()
    if not saved:
        raise RuntimeError(f"Couldn't save the test artwork: {gimp_pdb().get_last_error()}")
    return artwork


def check_canvas(artwork: Gio.File, check: CanvasCheck) -> bool:
    """Run Create non-interactively, check the new canvas's size and resolution, then delete it."""
    procedure = gimp_pdb().lookup_procedure(CREATE_PROCEDURE)
    if procedure is None:
        return report(check.name, False, f"{CREATE_PROCEDURE} isn't registered")
    config = procedure.create_config()
    config.set_property("run-mode", Gimp.RunMode.NONINTERACTIVE)
    config.set_property("mat", check.mat)
    config.set_property("artwork", artwork)
    config.set_property("dpi", check.dpi)
    config.set_property("include-extra-cell", check.include_extra_cell)
    result = procedure.run(config)
    if result.index(0) != Gimp.PDBStatusType.SUCCESS:
        return report(check.name, False, f"Create returned {result.index(0).value_nick}: {gimp_pdb().get_last_error()}")
    image = result.index(1)
    size = (image.get_width(), image.get_height())
    _, x_resolution, y_resolution = image.get_resolution()
    image.delete()
    passed = size == check.expected_size and x_resolution == y_resolution == check.dpi
    return report(check.name, passed, f"got {size[0]}x{size[1]} at {x_resolution:g}x{y_resolution:g} DPI")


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
