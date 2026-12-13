#!/usr/bin/env bash
# Checks the plugin in a headless GIMP 3: it registers, and Create makes canvases of the right size and DPI.
# Every folder GIMP writes to is in a temp folder, deleted afterwards, so your own GIMP settings are never touched.
set -euo pipefail

repo_root="$(cd "$(dirname "$0")/.." && pwd -P)"
work_dir="$(mktemp -d)"
trap 'rm -rf "$work_dir"' EXIT

export GIMP3_DIRECTORY="$work_dir/gimp" GIMP3_CACHEDIR="$work_dir/cache" GIMP3_TEMPDIR="$work_dir/tmp"
# GIO_USE_VFS=local stops GIO recording the temp files in ~/.local/share/gvfs-metadata.
export XDG_CACHE_HOME="$work_dir/xdg-cache" XDG_CONFIG_HOME="$work_dir/xdg-config" GIO_USE_VFS=local
export RENDER_TEST_DIR="$work_dir"

mkdir -p "$GIMP3_DIRECTORY"
"$repo_root/install.sh"

gimp-console -c --batch-interpreter=python-fu-eval \
    -b "import runpy; runpy.run_path('$repo_root/tools/render_test.py', run_name='__main__')" --quit

if [[ ! -e "$work_dir/passed" ]]; then
    echo "Render test failed: see the FAIL lines or the error above." >&2
    exit 1
fi
echo "Render test passed."
