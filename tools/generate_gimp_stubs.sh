#!/usr/bin/env bash
# Regenerates the GIMP type stubs in typings/gi-stubs/repository/ from the GIMP installed on this machine.
# Rerun it after a GIMP upgrade, then commit the changed stubs. CI has no GIMP, so it only installs the committed ones
# (tools/install_gimp_stubs.sh).
#
# Needs GIMP 3, git, network access, and the system Python with PyGObject (Ubuntu's python3-gi).
# The generator isn't in the pygobject-stubs package on PyPI, so this clones it from GitHub at a pinned commit.
set -euo pipefail

GENERATOR_REPO="https://github.com/pygobject/pygobject-stubs.git"
GENERATOR_TAG="v2.20.0"
GENERATOR_COMMIT="8ec04fadf2ff3416f508e3e00fddc85d8e4dd73d"
# Each entry is <GObject introspection namespace>:<version>, as installed by GIMP 3.
MODULES=(Gimp:3.0 GimpUi:3.0 Gegl:0.4 Babl:0.1)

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

# Generate every stub before replacing any, so a failure leaves the committed stubs untouched.
# Running from the temp folder keeps python -m from importing anything in the current directory.
for module in "${MODULES[@]}"; do
    name="${module%%:*}"
    version="${module##*:}"
    (cd "$work_dir" && PYTHONPATH="$generator_dir/src" PYTHONDONTWRITEBYTECODE=1 \
        /usr/bin/python3 -m pygobject_stub_generator "$name" "$version" >"$work_dir/$name.pyi")
done

mkdir -p "$stubs_dir"
for module in "${MODULES[@]}"; do
    name="${module%%:*}"
    mv "$work_dir/$name.pyi" "$stubs_dir/$name.pyi"
done
echo "Wrote ${#MODULES[@]} stubs to $stubs_dir"
