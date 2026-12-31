#!/usr/bin/env bash
# Checks the plugin in a headless GIMP 3 that keeps its folders in a temp folder, away from your own GIMP settings.
set -euo pipefail

repo_root="$(cd "$(dirname "$0")/.." && pwd -P)"
work_dir="$(mktemp -d)"
trap 'rm -rf "$work_dir"' EXIT

export GIMP3_DIRECTORY="$work_dir/gimp" GIMP3_CACHEDIR="$work_dir/cache" GIMP3_TEMPDIR="$work_dir/tmp"
# GIO_USE_VFS=local stops GIO recording the temp files in ~/.local/share/gvfs-metadata.
export XDG_CACHE_HOME="$work_dir/xdg-cache" XDG_CONFIG_HOME="$work_dir/xdg-config" GIO_USE_VFS=local
export RENDER_TEST_DIR="$work_dir" RENDER_TEST_SCRIPT="$repo_root/tools/render_test.py"
export PYTHONPATH="$repo_root/src/legendary-playmat"

mkdir -p "$GIMP3_DIRECTORY"
"$repo_root/install.sh"

gimp-console -c --batch-interpreter=python-fu-eval \
    -b "import os, runpy; runpy.run_path(os.environ['RENDER_TEST_SCRIPT'], run_name='__main__')" --quit 2>&1 \
    | tee "$work_dir/output"

if [[ ! -e "$work_dir/passed" ]]; then
    echo "Render test failed: see the FAIL lines or the error above." >&2
    exit 1
fi
if ! grep -q "effective DPI is 16\. That's under" "$work_dir/output"; then
    echo "Render test failed: Create didn't report the first canvas's effective DPI." >&2
    exit 1
fi
echo "Render test passed."
