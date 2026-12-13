"""Acceptance tests: with the GIMP stubs installed, mypy --strict checks calls into GIMP's Python API and GTK 3."""

from collections.abc import Callable
from pathlib import Path

import pytest
from mypy import api


@pytest.fixture(scope="session")
def mypy_cache(tmp_path_factory: pytest.TempPathFactory) -> Path:
    # The GIMP and GTK stubs are large, so one cache shared by every snippet keeps the tests quick.
    return tmp_path_factory.mktemp("mypy-cache")


@pytest.fixture
def type_check(tmp_path: Path, mypy_cache: Path) -> Callable[[str], tuple[int, str]]:
    def run(source: str) -> tuple[int, str]:
        snippet = tmp_path / "snippet.py"
        snippet.write_text(source)
        report, errors, exit_status = api.run(
            ["--strict", "--no-color-output", "--cache-dir", str(mypy_cache), str(snippet)]
        )
        return exit_status, report + errors

    return run


GIMP_IMPORTS = """\
from gi.repository import Babl, Gegl, Gimp, GimpUi, Gtk
"""


def test_mypy_accepts_correct_gimp_calls(type_check: Callable[[str], tuple[int, str]]) -> None:
    source = (
        GIMP_IMPORTS
        + """
def make_mat(width: int, height: int, dpi: float) -> Gimp.Image:
    GimpUi.init("legendary-playmat")
    image = Gimp.Image.new(width, height, Gimp.ImageBaseType.RGB)
    image.set_resolution(dpi, dpi)
    layer = Gimp.Layer.new(image, "Cells", width, height, Gimp.ImageType.RGBA_IMAGE, 100.0, Gimp.LayerMode.NORMAL)
    image.insert_layer(layer, None, 0)
    outline = Gegl.Color.new("black")
    outline.set_rgba(0.0, 0.0, 0.0, 1.0)
    font: Gimp.Font | None = Gimp.Font.get_by_name("Percolator Regular")
    pixel_format: Babl.Object = Babl.format("R'G'B'A u8")
    return image


def ask_settings(procedure: Gimp.Procedure, config: Gimp.ProcedureConfig, mat_sizes: Gimp.ValueArray) -> bool:
    dialog = GimpUi.ProcedureDialog(procedure=procedure, config=config)
    dialog.fill(None)
    dialog.set_sensitive_if_in("extra-cell", None, "mat", mat_sizes, True)
    dialog.get_content_area().pack_start(Gtk.Label(label="Artwork is scaled to cover the mat."), False, False, 0)
    dialog.show_all()
    confirmed: bool = dialog.run()
    dialog.destroy()
    return confirmed
"""
    )

    exit_status, report = type_check(source)

    assert exit_status == 0, report


@pytest.mark.parametrize(
    ("wrong_call", "expected_error"),
    [
        ('Gimp.Image.new("3675", 2175, Gimp.ImageBaseType.RGB)', "[arg-type]"),
        ("Gimp.Image.new(3675, 2175, Gimp.ImageBaseType.RGB).no_such_method()", '"Image" has no attribute'),
        ("Gimp.NoSuchClass()", 'has no attribute "NoSuchClass"'),
        ('GimpUi.init("legendary-playmat", "extra")', "[call-arg]"),
        ('Gtk.Box().append(Gtk.Label(label="GTK 4 only"))', '"Box" has no attribute "append"'),
    ],
)
def test_mypy_reports_wrong_gimp_calls(
    type_check: Callable[[str], tuple[int, str]], wrong_call: str, expected_error: str
) -> None:
    exit_status, report = type_check(GIMP_IMPORTS + wrong_call + "\n")

    assert exit_status == 1, report
    assert expected_error in report
