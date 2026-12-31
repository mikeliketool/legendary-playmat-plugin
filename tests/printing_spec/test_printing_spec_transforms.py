"""Tests for printing_spec.transforms beyond the acceptance tests: floating-point edge cases and rounding."""

import pytest
from printing_spec.consts import Mat
from printing_spec.structs import MatBox, PrintSettings, Style
from printing_spec.transforms import (
    canvas_size,
    effective_dpi_message,
    position_to_pixels,
    style_for,
    trim_box,
    trim_offset,
)


@pytest.mark.parametrize(("dpi", "bleed", "expected"), [(200, 0.29, 58), (180, 0.35, 63)])
def test_trim_offset_is_not_shifted_by_floating_point_error(dpi: int, bleed: float, expected: int) -> None:
    # 0.29 x 200 is 57.99999999999999 in floating point.
    assert trim_offset(PrintSettings(dpi=dpi, bleed=bleed)) == expected


def test_half_pixel_positions_round_up_despite_floating_point_error() -> None:
    # 0.41 x 150 is 61.49999999999999 in floating point, but 61.5 on paper, which rounds up to 62.
    assert position_to_pixels(0.41, PrintSettings()) == 37 + 62


def test_zero_bleed_makes_the_canvas_the_trim_size() -> None:
    settings = PrintSettings(dpi=150, bleed=0.0)
    assert canvas_size(Mat.STANDARD, settings) == (3600, 2100)
    assert trim_offset(settings) == 0


def test_scaled_sizes_round_halves_up() -> None:
    # At 225 DPI the 3 px outline at 150 DPI is 4.5 px, which rounds up to 5. Python's round() would give 4.
    assert style_for(PrintSettings(dpi=225)) == Style(
        label_font_size=81, title_font_size=225, outline_thickness=5, line_width=5, corner_radius=45
    )


def test_trim_box_is_the_whole_mat() -> None:
    assert trim_box(Mat.OVERSIZE) == MatBox(left=0, top=0, width=28, height=14)


@pytest.mark.parametrize("mat", list(Mat))
def test_effective_dpi_message_warns_only_when_artwork_is_smaller_than_the_minimum_canvas(mat: Mat) -> None:
    warning = "That's under Inked Gaming's minimum of 150, so it may print blurry. Use a larger picture."
    # The canvas is rounded to whole pixels, so at 0.251" of bleed artwork of exactly its size measures 149.99 DPI.
    for settings in [PrintSettings(bleed=thousandths / 1000) for thousandths in range(501)]:
        width, height = canvas_size(mat, settings)
        assert effective_dpi_message((width, height), mat, settings) == "The artwork's effective DPI is 150."
        for too_small in ((width - 1, height), (width, height - 1)):
            message = effective_dpi_message(too_small, mat, settings)
            assert message == f"The artwork's effective DPI is 149. {warning}"


def test_effective_dpi_message_rounds_down_whatever_the_chosen_dpi() -> None:
    message = effective_dpi_message((8549, 4350), Mat.OVERSIZE, PrintSettings(dpi=600))
    assert message == "The artwork's effective DPI is 299."
