"""Acceptance tests for where a mat's text, borders and City lines go on the canvas."""

import pytest
from layout.transforms import border_layer_box, center_in, city_lines, layout_for
from printing_spec.consts import Mat
from printing_spec.structs import CanvasBox, PrintSettings


@pytest.mark.parametrize(
    ("text_size", "expected"),
    [
        ((369, 63), CanvasBox(118, 116, 369, 63)),
        ((375, 65), CanvasBox(115, 115, 375, 65)),
        ((395, 85), CanvasBox(105, 105, 395, 85)),
    ],
    ids=["smaller than the box", "exactly the box", "bigger than the box"],
)
def test_text_is_centered_in_its_box(text_size: tuple[int, int], expected: CanvasBox) -> None:
    assert center_in(CanvasBox(115, 115, 375, 65), text_size) == expected


@pytest.mark.parametrize("text_size", [(368, 62), (376, 66)], ids=["smaller than the box", "bigger than the box"])
def test_text_that_cannot_be_centered_exactly_is_half_a_pixel_off_at_most(text_size: tuple[int, int]) -> None:
    placed = center_in(CanvasBox(115, 115, 375, 65), text_size)
    assert (placed.width, placed.height) == text_size
    assert abs((2 * placed.x + placed.width) - (2 * 115 + 375)) == 1
    assert abs((2 * placed.y + placed.height) - (2 * 115 + 65)) == 1


@pytest.mark.parametrize(
    ("line_width", "expected"),
    [
        (3, CanvasBox(98, 198, 379, 529)),
        (5, CanvasBox(97, 197, 381, 531)),
        (6, CanvasBox(97, 197, 381, 531)),
        (12, CanvasBox(94, 194, 387, 537)),
    ],
)
def test_border_layer_has_room_for_the_outer_half_of_the_line_and_no_more(line_width: int, expected: CanvasBox) -> None:
    assert border_layer_box(CanvasBox(100, 200, 375, 525), line_width) == expected


# In the old plugin's pixels at 150 DPI, less the inner half of the border's line: 2 px a side, or 3 px at 300 DPI.
@pytest.mark.parametrize(
    ("mat", "dpi", "line_width", "inside_border", "divider_xs", "strip_top"),
    [
        (Mat.STANDARD, 150, 3, CanvasBox(1022, 777, 2066, 596), (1434, 1848, 2262, 2676), 1225),
        (Mat.OVERSIZE, 150, 3, CanvasBox(1100, 777, 2066, 596), (1512, 1926, 2340, 2754), 1225),
        (Mat.OVERSIZE, 300, 6, CanvasBox(2199, 1554, 4134, 1194), (3024, 3852, 4680, 5508), 2451),
    ],
    ids=["standard", "oversize", "oversize at 300 DPI"],
)
def test_city_lines_are_the_dividers_then_the_top_of_the_label_strip_without_overlapping_the_border(
    mat: Mat, dpi: int, line_width: int, inside_border: CanvasBox, divider_xs: tuple[int, ...], strip_top: int
) -> None:
    *dividers, strip_line = city_lines(layout_for(mat).city, PrintSettings(dpi=dpi))

    assert [(line.y, line.width, line.height) for line in dividers] == [
        (inside_border.y, line_width, inside_border.height)
    ] * 4
    for line, divider_x in zip(dividers, divider_xs, strict=True):
        assert abs((2 * line.x + line_width) - 2 * divider_x) <= 1

    assert (strip_line.x, strip_line.width, strip_line.height) == (inside_border.x, inside_border.width, line_width)
    assert abs((2 * strip_line.y + line_width) - 2 * strip_top) <= 1
