"""Draws the printing spec's part of a mat in GIMP: the canvas's DPI, the artwork, and the guides."""

import gi

gi.require_version("Gimp", "3.0")
from gi.repository import Gimp, Gio

from printing_spec.consts import ARTWORK_LAYER_NAME, Mat
from printing_spec.structs import PrintSettings
from printing_spec.transforms import cover_fit, safe_area, to_canvas, trim_box


def set_canvas_dpi(image: Gimp.Image, dpi: int) -> None:
    """Record the print file's DPI on the canvas.

    Args:
        image: The canvas.
        dpi: Pixels per inch of the print file.

    Raises:
        RuntimeError: If GIMP refuses it.
    """
    require(image.set_resolution(dpi, dpi), f"set the canvas to {dpi} DPI")


def place_artwork(image: Gimp.Image, artwork: Gio.File | None) -> tuple[int, int]:
    """Load the artwork as it looks, all in one layer, and cover fit it to the canvas.

    It changes GIMP's interpolation setting, so the caller saves and restores the settings.

    Args:
        image: The canvas.
        artwork: The picture file, or None if the user didn't choose one.

    Returns:
        The artwork's (width, height) in pixels before scaling.

    Raises:
        ValueError: If no artwork was chosen, it doesn't exist, or nothing in it is visible.
        RuntimeError: If GIMP can't read or place the artwork.
    """
    if artwork is None:
        raise ValueError("No artwork was chosen. Choose a picture file.")
    layer = _load_as_layer(image, artwork)
    require(image.insert_layer(layer, None, 0), "add the artwork to the canvas")
    measured, mean_alpha, *_ = layer.histogram(Gimp.HistogramChannel.ALPHA, 0.0, 1.0)
    require(measured, "check that the artwork is visible")
    if mean_alpha == 0:
        raise ValueError("The artwork has nothing visible in it. Show its layers, or choose another picture.")

    artwork_size = (layer.get_width(), layer.get_height())
    box = cover_fit(artwork_size, (image.get_width(), image.get_height()))
    require(Gimp.context_set_interpolation(Gimp.InterpolationType.NOHALO), "choose how to scale the artwork")
    require(layer.scale(box.width, box.height, False), f"scale the artwork to {box.width}×{box.height} pixels")
    require(layer.set_offsets(box.x, box.y), "center the artwork")
    return artwork_size


def add_guides(image: Gimp.Image, mat: Mat, settings: PrintSettings) -> None:
    """Add guides on the four edges of the trim and of the safe area.

    Args:
        image: The canvas.
        mat: The mat size.
        settings: The DPI and bleed of the canvas.

    Raises:
        RuntimeError: If GIMP can't add a guide.
    """
    for mat_box in (trim_box(mat), safe_area(mat)):
        box = to_canvas(mat_box, settings)
        for x in (box.x, box.x + box.width):
            require(image.add_vguide(x) != 0, f"add a guide at x = {x}")
        for y in (box.y, box.y + box.height):
            require(image.add_hguide(y) != 0, f"add a guide at y = {y}")


def _load_as_layer(image: Gimp.Image, artwork: Gio.File) -> Gimp.Layer:
    # GIMP's own error for a missing file only says that a value is out of range.
    if not artwork.query_exists(None):
        raise ValueError(f"The artwork {artwork.get_parse_name()} doesn't exist. Choose another picture file.")
    # The stubs miss that GIMP returns None when it can't read the file.
    source: Gimp.Image | None = Gimp.file_load(Gimp.RunMode.NONINTERACTIVE, artwork)
    if source is None:
        raise RuntimeError(_failure("open the artwork"))
    try:
        require(source.policy_rotate(False), "turn the artwork upright")
        # Gimp.file_load_layer would return the top layer of a layered file, even a hidden one.
        layer: Gimp.Layer | None = Gimp.Layer.new_from_visible(source, image, ARTWORK_LAYER_NAME)
        if layer is None:
            raise RuntimeError(_failure("copy the artwork to the canvas"))
        return layer
    finally:
        source.delete()


def require(succeeded: bool, action: str) -> None:
    """Stop if a GIMP call failed: most of them return False instead of raising.

    Args:
        succeeded: What the GIMP call returned.
        action: What it was meant to do, to finish the sentence "GIMP couldn't ...".

    Raises:
        RuntimeError: If the call failed, with GIMP's reason.
    """
    if not succeeded:
        raise RuntimeError(_failure(action))


def _failure(action: str) -> str:
    pdb = Gimp.get_pdb()
    reason = pdb.get_last_error() if pdb is not None else "GIMP gave no reason"
    return f"GIMP couldn't {action}: {reason}"
