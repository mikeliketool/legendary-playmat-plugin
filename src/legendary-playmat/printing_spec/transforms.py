"""Printing spec rules for a Marvel Legendary playmat: pixels from inches, scaled sizes, artwork fit.

Pure Python with no GIMP code, so it can be tested on its own. Positions are in inches from the top-left corner of
the trim (the finished mat's edge), and only become pixels at drawing time.
"""

import math

from printing_spec.consts import (
    CORNER_RADIUS_INCHES,
    LABEL_FONT_INCHES,
    LINE_WIDTH_INCHES,
    MIN_DPI,
    OUTLINE_THICKNESS_INCHES,
    PIXEL_PRECISION,
    SAFE_MARGIN,
    TITLE_FONT_INCHES,
    Mat,
)
from printing_spec.structs import CanvasBox, MatBox, PrintSettings, Style


def canvas_size(mat: Mat, settings: PrintSettings) -> tuple[int, int]:
    """Canvas size in pixels, bleed included: round((trim + 2 x bleed) x DPI), halves rounded up.

    Args:
        mat: The mat size.
        settings: The DPI and bleed.

    Returns:
        The canvas (width, height) in pixels.
    """
    width = _round_half_up((mat.width + 2 * settings.bleed) * settings.dpi)
    height = _round_half_up((mat.height + 2 * settings.bleed) * settings.dpi)
    return width, height


def trim_offset(settings: PrintSettings) -> int:
    """Pixels from the canvas's left or top edge to the trim: floor(bleed x DPI).

    The right and bottom bleed get what's left of the canvas, so they can be a pixel or two wider.

    Args:
        settings: The DPI and bleed.

    Returns:
        The trim's offset in pixels from the canvas's left edge, which is also its offset from the top edge.
    """
    return math.floor(round(settings.bleed * settings.dpi, PIXEL_PRECISION))


def position_to_pixels(inches: float, settings: PrintSettings) -> int:
    """Canvas pixel for a position in inches from the trim: trim_offset + round(inches x DPI), halves rounded up.

    Args:
        inches: A distance from the trim's left edge (for x) or top edge (for y).
        settings: The DPI and bleed.

    Returns:
        The pixel's x or y on the canvas.
    """
    return trim_offset(settings) + _round_half_up(inches * settings.dpi)


def to_canvas(box: MatBox, settings: PrintSettings) -> CanvasBox:
    """Convert to canvas pixels: each edge goes through position_to_pixels, and the size comes from those edges.

    Args:
        box: The box in inches from the trim.
        settings: The DPI and bleed of the canvas.

    Returns:
        The box in canvas pixels, bleed included.
    """
    x = position_to_pixels(box.left, settings)
    y = position_to_pixels(box.top, settings)
    right = position_to_pixels(box.right, settings)
    bottom = position_to_pixels(box.bottom, settings)
    return CanvasBox(x, y, right - x, bottom - y)


def style_for(settings: PrintSettings) -> Style:
    """Font sizes, outline thickness, line width, and corner radius for these settings.

    Args:
        settings: The DPI and bleed. Only the DPI changes the sizes.

    Returns:
        The sizes in pixels. At 150 DPI they're the existing mats' sizes.
    """
    dpi = settings.dpi
    return Style(
        label_font_size=_round_half_up(LABEL_FONT_INCHES * dpi),
        title_font_size=_round_half_up(TITLE_FONT_INCHES * dpi),
        outline_thickness=_round_half_up(OUTLINE_THICKNESS_INCHES * dpi),
        line_width=_round_half_up(LINE_WIDTH_INCHES * dpi),
        corner_radius=_round_half_up(CORNER_RADIUS_INCHES * dpi),
    )


def cover_fit(artwork_size: tuple[int, int], canvas: tuple[int, int]) -> CanvasBox:
    """Where the artwork goes: scaled evenly until it fills the canvas, and centered, so it can overflow two sides.

    Args:
        artwork_size: The artwork's (width, height) in pixels.
        canvas: The canvas (width, height) in pixels, bleed included.

    Returns:
        The scaled artwork's box. Its x and y are 0 or negative.
    """
    artwork_width, artwork_height = artwork_size
    canvas_width, canvas_height = canvas
    scale = max(canvas_width / artwork_width, canvas_height / artwork_height)
    width = _round_half_up(artwork_width * scale)
    height = _round_half_up(artwork_height * scale)
    return CanvasBox((canvas_width - width) // 2, (canvas_height - height) // 2, width, height)


def effective_dpi(artwork_size: tuple[int, int], mat: Mat, settings: PrintSettings) -> float:
    """Artwork pixels per printed inch once it's cover fitted, on the side with the fewest.

    Args:
        artwork_size: The artwork's (width, height) in pixels, before scaling.
        mat: The mat size.
        settings: The DPI and bleed. Only the bleed changes the result.

    Returns:
        The effective DPI.
    """
    artwork_width, artwork_height = artwork_size
    dpi_across = artwork_width / (mat.width + 2 * settings.bleed)
    dpi_down = artwork_height / (mat.height + 2 * settings.bleed)
    return min(dpi_across, dpi_down)


def effective_dpi_message(artwork_size: tuple[int, int], mat: Mat, settings: PrintSettings) -> str:
    """What Create tells the user about the artwork's effective DPI, with a warning when it's under MIN_DPI.

    Args:
        artwork_size: The artwork's (width, height) in pixels, before scaling.
        mat: The mat size.
        settings: The DPI and bleed. Only the bleed changes the result.

    Returns:
        The message, with the DPI rounded down. Artwork that covers the canvas at MIN_DPI never reads as less.
    """
    artwork_dpi = math.floor(effective_dpi(artwork_size, mat, settings))
    min_width, min_height = canvas_size(mat, PrintSettings(dpi=MIN_DPI, bleed=settings.bleed))
    if artwork_size[0] >= min_width and artwork_size[1] >= min_height:
        return f"The artwork's effective DPI is {max(artwork_dpi, MIN_DPI)}."
    return (
        f"The artwork's effective DPI is {artwork_dpi}. That's under Inked Gaming's minimum of {MIN_DPI}, so it may"
        " print blurry. Use a larger picture."
    )


def trim_box(mat: Mat) -> MatBox:
    """The whole mat, out to the trim on every side.

    Args:
        mat: The mat size.

    Returns:
        The trim in inches.
    """
    return MatBox(left=0, top=0, width=mat.width, height=mat.height)


def safe_area(mat: Mat) -> MatBox:
    """The part of the mat where text and important art stay: SAFE_MARGIN inside the trim on every side.

    Args:
        mat: The mat size.

    Returns:
        The safe area in inches from the trim.
    """
    return MatBox(
        left=SAFE_MARGIN,
        top=SAFE_MARGIN,
        width=mat.width - 2 * SAFE_MARGIN,
        height=mat.height - 2 * SAFE_MARGIN,
    )


def _round_half_up(pixels: float) -> int:
    # Python's round() sends halves to the nearest even number, so 752.5 would become 752.
    return math.floor(round(pixels, PIXEL_PRECISION) + 0.5)
