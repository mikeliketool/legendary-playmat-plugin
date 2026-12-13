#!/usr/bin/env bash
# Copies the committed GIMP stubs in typings/gi-stubs/repository/ into the pygobject-stubs package installed in the venv
# `uv run --no-project` uses, which is the one mypy runs from, so mypy can check calls into Gimp, GimpUi, Gegl and Babl.
# mypy reads gi.repository stubs only from the installed gi-stubs package, not from mypy_path, hence the copy.
#
# Install pygobject-stubs first, as the "Install tools" step in .github/workflows/checks.yml does, then run this.
# Rerun it after reinstalling pygobject-stubs or regenerating the stubs.
set -euo pipefail

repo_root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo_root"

committed_stubs_dir="typings/gi-stubs/repository"
site_packages="$(uv run --no-project python -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')"
installed_stubs_dir="$site_packages/gi-stubs/repository"
if [[ ! -d "$installed_stubs_dir" ]]; then
    echo "pygobject-stubs isn't installed in the venv ($installed_stubs_dir is missing). Install it first." >&2
    exit 1
fi

# The generated stubs refer to GLib, GObject and Gtk names from the pygobject-stubs version that generated them. mypy
# doesn't report errors inside installed stubs, so a name missing from another version would silently become Any.
generator_version="$(sed -n 's/^pygobject_stubs=//p' "$committed_stubs_dir/VERSIONS")"
installed_version="$(uv run --no-project python -c \
    'from importlib import metadata; print(metadata.version("pygobject-stubs"))')"
if [[ "$installed_version" != "$generator_version" ]]; then
    echo "pygobject-stubs $installed_version is installed, but the GIMP stubs were generated with $generator_version" \
        "($committed_stubs_dir/VERSIONS). Install pygobject-stubs==$generator_version, or regenerate the stubs" \
        "with tools/generate_gimp_stubs.sh at the new version." >&2
    exit 1
fi

cp "$committed_stubs_dir"/*.pyi "$installed_stubs_dir/"
echo "Copied the GIMP stubs into $installed_stubs_dir"
