"""Tests for printing_spec.transforms beyond the acceptance tests: floating-point edge cases and rounding."""

import pytest
from printing_spec.consts import Mat
from printing_spec.structs import PrintSettings, Style
from printing_spec.transforms import (
    canvas_size,
    effective_dpi,
    effective_dpi_message,
    position_to_pixels,
    style_for,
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


@pytest.mark.parametrize("mat", list(Mat))
def test_effective_dpi_of_canvas_sized_artwork_is_exactly_the_minimum_at_every_bleed(mat: Mat) -> None:
    # A result a hair under 150 from floating-point error would wrongly trigger the warning.
    every_settings = [PrintSettings(dpi=150, bleed=hundredths / 100) for hundredths in range(51)]
    assert {effective_dpi(canvas_size(mat, settings), mat, settings) for settings in every_settings} == {150}


@pytest.mark.parametrize(("artwork_dpi", "shown"), [(150.0, 150), (150.7, 150), (299.9, 299)])
def test_effective_dpi_message_has_no_warning_from_the_minimum_up(artwork_dpi: float, shown: int) -> None:
    assert effective_dpi_message(artwork_dpi) == f"The artwork's effective DPI is {shown}."


@pytest.mark.parametrize(("artwork_dpi", "shown"), [(149.7, 149), (149.999, 149), (0.4, 0)])
def test_effective_dpi_message_warns_under_the_minimum(artwork_dpi: float, shown: int) -> None:
    assert effective_dpi_message(artwork_dpi) == (
        f"The artwork's effective DPI is {shown}. That's under Inked Gaming's minimum of 150, so it may print blurry."
        " Use a larger picture."
    )
