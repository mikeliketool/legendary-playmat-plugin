#!/usr/bin/env bash
# Rerun after a GIMP upgrade, then commit the changes. Needs GIMP 3, network access and Ubuntu's python3-gi.
set -euo pipefail

# The generator is only in the GitHub repo, not in the PyPI package.
GENERATOR_REPO="https://github.com/pygobject/pygobject-stubs.git"
# Bump together with the pygobject-stubs pin in .github/workflows/checks.yml.
GENERATOR_TAG="v2.20.0"
GENERATOR_COMMIT="8ec04fadf2ff3416f508e3e00fddc85d8e4dd73d"
# GimpUi.pyi is hand-written, not generated.
MODULES=(Gimp:3.0 Gegl:0.4 Babl:0.1)

stubs_dir="$(cd "$(dirname "$0")/.." && pwd)/typings/gi-stubs/repository"
work_dir="$(mktemp -d)"
trap 'rm -rf "$work_dir"' EXIT

generator_dir="$work_dir/pygobject-stubs"
git -c advice.detachedHead=false clone --quiet --depth 1 --branch "$GENERATOR_TAG" "$GENERATOR_REPO" "$generator_dir"
cloned_commit="$(git -C "$generator_dir" rev-parse HEAD)"
if [[ "$cloned_commit" != "$GENERATOR_COMMIT" ]]; then
    echo "Tag $GENERATOR_TAG of $GENERATOR_REPO is commit $cloned_commit, expected $GENERATOR_COMMIT. Not generating." >&2
    exit 1
fi

# python -m imports from the current folder, so run it from the temp folder.
for module in "${MODULES[@]}"; do
    name="${module%%:*}"
    version="${module##*:}"
    (cd "$work_dir" && PYTHONPATH="$generator_dir/src" PYTHONDONTWRITEBYTECODE=1 \
        /usr/bin/python3 -m pygobject_stub_generator "$name" "$version" >"$work_dir/$name.pyi")
done

installed_versions="$(cd "$work_dir" && PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -I -c '
import gi
gi.require_version("Gimp", "3.0")
from gi.repository import Gimp
print(f"gimp={Gimp.MAJOR_VERSION}.{Gimp.MINOR_VERSION}.{Gimp.MICRO_VERSION}")
print(f"pygobject={gi.__version__}")
')"
{
    echo "# Written by tools/generate_gimp_stubs.sh. GimpUi.pyi is hand-written, not generated."
    echo "$installed_versions"
    echo "pygobject_stubs=${GENERATOR_TAG#v}"
    echo "pygobject_stubs_commit=$GENERATOR_COMMIT"
} >"$work_dir/VERSIONS"

mkdir -p "$stubs_dir"
for module in "${MODULES[@]}"; do
    name="${module%%:*}"
    mv "$work_dir/$name.pyi" "$stubs_dir/$name.pyi"
done
mv "$work_dir/VERSIONS" "$stubs_dir/VERSIONS"
echo "Wrote ${#MODULES[@]} stubs and VERSIONS to $stubs_dir"
