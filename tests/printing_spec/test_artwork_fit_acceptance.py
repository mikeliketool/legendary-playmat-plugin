"""Acceptance tests for fitting artwork to a mat: cover fit, effective DPI, and the safe area."""

import pytest
from printing_spec.consts import Mat
from printing_spec.structs import CanvasBox, MatBox, PrintSettings
from printing_spec.transforms import canvas_size, cover_fit, effective_dpi, safe_area

SHAPES = [(3840, 2160), (4000, 3000), (1080, 1920), (5000, 1000), (64, 32), (12001, 7003)]
SETTINGS = [PrintSettings(), PrintSettings(dpi=301, bleed=0.29), PrintSettings(dpi=600, bleed=0.0)]


@pytest.mark.parametrize(
    ("artwork", "canvas", "expected"),
    [
        pytest.param((4275, 2175), (4275, 2175), CanvasBox(0, 0, 4275, 2175), id="already the canvas size"),
        pytest.param((3840, 2160), (4275, 2175), CanvasBox(0, -115, 4275, 2405), id="16:9 overflows top and bottom"),
        pytest.param((4000, 3000), (3600, 2100), CanvasBox(0, -300, 3600, 2700), id="4:3 is scaled down"),
        pytest.param((1080, 1920), (3675, 2175), CanvasBox(0, -2179, 3675, 6533), id="portrait"),
        pytest.param((5000, 1000), (4275, 2175), CanvasBox(-3300, 0, 10875, 2175), id="panorama overflows the sides"),
    ],
)
def test_cover_fit_fills_the_canvas_and_centers_the_artwork(
    artwork: tuple[int, int], canvas: tuple[int, int], expected: CanvasBox
) -> None:
    assert cover_fit(artwork, canvas) == expected


@pytest.mark.parametrize("artwork", SHAPES)
@pytest.mark.parametrize("settings", SETTINGS)
@pytest.mark.parametrize("mat", list(Mat))
def test_cover_fit_never_leaves_a_gap_or_stretches(artwork: tuple[int, int], settings: PrintSettings, mat: Mat) -> None:
    width, height = canvas_size(mat, settings)
    box = cover_fit(artwork, (width, height))

    overflow_x, overflow_y = box.width - width, box.height - height
    assert min(overflow_x, overflow_y) == 0
    assert abs(-box.x - overflow_x / 2) <= 0.5
    assert abs(-box.y - overflow_y / 2) <= 0.5
    scale = max(width / artwork[0], height / artwork[1])
    assert (box.width, box.height) == pytest.approx((artwork[0] * scale, artwork[1] * scale), abs=0.5001)


@pytest.mark.parametrize(
    ("artwork", "mat", "bleed", "expected"),
    [
        pytest.param((4275, 2175), Mat.OVERSIZE, 0.25, 150, id="canvas-sized artwork"),
        pytest.param((3840, 2160), Mat.OVERSIZE, 0.25, 3840 / 28.5, id="limited by its width"),
        pytest.param((9000, 1450), Mat.STANDARD, 0.25, 100, id="limited by its height"),
        pytest.param((2800, 7000), Mat.OVERSIZE, 0.0, 100, id="no bleed"),
    ],
)
def test_effective_dpi_is_artwork_pixels_per_inch_on_the_limiting_side(
    artwork: tuple[int, int], mat: Mat, bleed: float, expected: float
) -> None:
    assert effective_dpi(artwork, mat, PrintSettings(bleed=bleed)) == pytest.approx(expected)


def test_effective_dpi_does_not_depend_on_the_chosen_dpi() -> None:
    assert effective_dpi((3840, 2160), Mat.OVERSIZE, PrintSettings(dpi=600)) == pytest.approx(3840 / 28.5)


@pytest.mark.parametrize(
    ("mat", "expected"),
    [
        (Mat.STANDARD, MatBox(left=0.5, top=0.5, width=23, height=13)),
        (Mat.OVERSIZE, MatBox(left=0.5, top=0.5, width=27, height=13)),
    ],
)
def test_safe_area_is_half_an_inch_inside_the_trim(mat: Mat, expected: MatBox) -> None:
    assert safe_area(mat) == expected
