#!/usr/bin/env bash
# mypy reads gi.repository stubs only from the installed gi-stubs package, not from mypy_path, so copy them in.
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

# mypy silently turns names missing from a different pygobject-stubs version into Any.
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
