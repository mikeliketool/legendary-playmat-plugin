#!/usr/bin/env bash
# Copies the committed GIMP stubs in typings/gi-stubs/repository/ into the pygobject-stubs package installed in ./.venv,
# so mypy can check calls into Gimp, GimpUi, Gegl and Babl.
# mypy reads gi.repository stubs only from the installed gi-stubs package, not from mypy_path, hence the copy.
#
# Install pygobject-stubs first, as the "Install tools" step in .github/workflows/checks.yml does, then run this.
# Rerun it after reinstalling pygobject-stubs or regenerating the stubs.
set -euo pipefail

repo_root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo_root"

site_packages="$(uv run --no-project python -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')"
installed_stubs_dir="$site_packages/gi-stubs/repository"
if [[ ! -d "$installed_stubs_dir" ]]; then
    echo "pygobject-stubs isn't installed in the venv ($installed_stubs_dir is missing). Install it first." >&2
    exit 1
fi

cp typings/gi-stubs/repository/*.pyi "$installed_stubs_dir/"
echo "Copied the GIMP stubs into $installed_stubs_dir"
