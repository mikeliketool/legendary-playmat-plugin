#!/usr/bin/env bash
# Regenerates the GIMP type stubs in typings/gi-stubs/repository/ from the GIMP installed on this machine, and records
# the versions they came from in its VERSIONS file. Rerun it after a GIMP upgrade, then commit the changed files.
# CI has no GIMP, so it only installs the committed stubs (tools/install_gimp_stubs.sh).
#
# GimpUi.pyi isn't generated: it's hand-written, so this leaves it alone. Generating all of GimpUi gives about 18,000
# lines, and the plugin uses only a few dialog calls.
#
# Needs GIMP 3, git, network access, and the system Python with PyGObject (Ubuntu's python3-gi).
# The generator isn't in the pygobject-stubs package on PyPI, so this clones it from GitHub at a pinned commit.
# CI installs the same pygobject-stubs version, and tools/install_gimp_stubs.sh fails if the two differ, so bump the
# pin in .github/workflows/checks.yml together with GENERATOR_TAG.
set -euo pipefail

GENERATOR_REPO="https://github.com/pygobject/pygobject-stubs.git"
GENERATOR_TAG="v2.20.0"
GENERATOR_COMMIT="8ec04fadf2ff3416f508e3e00fddc85d8e4dd73d"
# Each entry is <GObject introspection namespace>:<version>, as installed by GIMP 3.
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

# Generate everything before replacing anything, so a failure leaves the committed files untouched.
# Running from the temp folder keeps python -m from importing anything in the current directory.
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
    echo "# Written by tools/generate_gimp_stubs.sh: the versions the generated stubs came from."
    echo "# GimpUi.pyi is hand-written, not generated; its header says where its signatures came from."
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
