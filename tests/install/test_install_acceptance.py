"""Acceptance tests: install.sh links the plugin into GIMP 3's plug-ins folder, and only once GIMP 3 has been started."""

import os
import subprocess
from collections.abc import Callable
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
INSTALL_SCRIPT = REPO_ROOT / "install.sh"
PLUGIN_FOLDER = REPO_ROOT / "src" / "legendary-playmat"
PLUGIN_FILE = PLUGIN_FOLDER / "legendary-playmat.py"

RunInstall = Callable[..., subprocess.CompletedProcess[str]]


@pytest.fixture
def home(tmp_path: Path) -> Path:
    home = tmp_path / "home"
    home.mkdir()
    return home


@pytest.fixture
def run_install(tmp_path: Path, home: Path) -> RunInstall:
    def run(**env_overrides: str) -> subprocess.CompletedProcess[str]:
        env = {key: value for key, value in os.environ.items() if key not in ("GIMP3_DIRECTORY", "XDG_CONFIG_HOME")}
        env["HOME"] = str(home)
        env.update(env_overrides)
        return subprocess.run([str(INSTALL_SCRIPT)], cwd=tmp_path, env=env, capture_output=True, text=True, check=False)

    return run


def test_install_stops_when_gimp_3_has_not_been_started(run_install: RunInstall, home: Path) -> None:
    result = run_install()

    assert result.returncode != 0
    assert "start GIMP 3" in result.stderr
    assert list(home.iterdir()) == []


@pytest.mark.parametrize(
    ("env_overrides", "gimp_folder"),
    [
        ({}, "home/.config/GIMP/3.2"),
        ({"XDG_CONFIG_HOME": "{tmp}/xdg-config"}, "xdg-config/GIMP/3.2"),
        ({"GIMP3_DIRECTORY": "{tmp}/gimp-folder"}, "gimp-folder"),
    ],
)
def test_install_links_the_plugin_into_gimps_plug_ins_folder(
    run_install: RunInstall, tmp_path: Path, env_overrides: dict[str, str], gimp_folder: str
) -> None:
    (tmp_path / gimp_folder).mkdir(parents=True)

    result = run_install(**{key: value.format(tmp=tmp_path) for key, value in env_overrides.items()})

    assert result.returncode == 0, result.stderr
    link = tmp_path / gimp_folder / "plug-ins" / "legendary-playmat"
    assert link.is_symlink()
    assert Path(os.readlink(link)) == PLUGIN_FOLDER


def test_install_stops_when_gimp3_directory_is_missing(run_install: RunInstall, tmp_path: Path, home: Path) -> None:
    (home / ".config" / "GIMP" / "3.2").mkdir(parents=True)

    result = run_install(GIMP3_DIRECTORY=str(tmp_path / "missing"))

    assert result.returncode != 0
    assert "start GIMP 3" in result.stderr
    assert not (tmp_path / "missing").exists()
    assert not (home / ".config" / "GIMP" / "3.2" / "plug-ins").exists()


def test_install_keeps_an_existing_plug_ins_folder_and_can_run_again(run_install: RunInstall, home: Path) -> None:
    plug_ins = home / ".config" / "GIMP" / "3.2" / "plug-ins"
    other_plugin = plug_ins / "other-plugin"
    other_plugin.mkdir(parents=True)

    first = run_install()
    second = run_install()

    assert (first.returncode, second.returncode) == (0, 0), first.stderr + second.stderr
    assert other_plugin.is_dir()
    assert Path(os.readlink(plug_ins / "legendary-playmat")) == PLUGIN_FOLDER


def test_install_repoints_a_link_to_another_checkout(run_install: RunInstall, tmp_path: Path, home: Path) -> None:
    other_checkout = tmp_path / "other-checkout" / "src" / "legendary-playmat"
    other_checkout.mkdir(parents=True)
    plug_ins = home / ".config" / "GIMP" / "3.2" / "plug-ins"
    plug_ins.mkdir(parents=True)
    (plug_ins / "legendary-playmat").symlink_to(other_checkout)

    result = run_install()

    assert result.returncode == 0, result.stderr
    assert Path(os.readlink(plug_ins / "legendary-playmat")) == PLUGIN_FOLDER
    assert other_checkout.is_dir()


def test_install_leaves_a_plugin_folder_that_is_not_a_link_alone(run_install: RunInstall, home: Path) -> None:
    copied_plugin = home / ".config" / "GIMP" / "3.2" / "plug-ins" / "legendary-playmat"
    copied_plugin.mkdir(parents=True)
    (copied_plugin / "legendary-playmat.py").write_text("# an older copy\n")

    result = run_install()

    assert result.returncode != 0
    assert result.stderr != ""
    assert not copied_plugin.is_symlink()
    assert (copied_plugin / "legendary-playmat.py").read_text() == "# an older copy\n"


def test_the_installed_plugin_is_an_executable_python_script() -> None:
    assert PLUGIN_FILE.is_file()
    assert os.access(PLUGIN_FILE, os.X_OK)
    assert PLUGIN_FILE.read_text().splitlines()[0] == "#!/usr/bin/env python3"
