#!/usr/bin/env bash
# Links this checkout's plugin folder into GIMP 3's plug-ins folder, so GIMP runs the plugin from here.
set -euo pipefail

plugin_folder="$(cd "$(dirname "$0")" && pwd -P)/src/legendary-playmat"
# GIMP itself reads GIMP3_DIRECTORY, so honour it too.
gimp_folder="${GIMP3_DIRECTORY:-${XDG_CONFIG_HOME:-$HOME/.config}/GIMP/3.2}"
link="$gimp_folder/plug-ins/legendary-playmat"

if [[ ! -d "$gimp_folder" ]]; then
    echo "GIMP 3's folder $gimp_folder doesn't exist yet: start GIMP 3 once first, close it, then run this again." >&2
    exit 1
fi
if [[ -e "$link" && ! -L "$link" ]]; then
    echo "$link is already there and isn't a link, so it was left alone. Move it away, then run this again." >&2
    exit 1
fi

mkdir -p "$gimp_folder/plug-ins"
ln -sfn "$plugin_folder" "$link"
echo "Linked $link to $plugin_folder. Restart GIMP to load the plugin."
