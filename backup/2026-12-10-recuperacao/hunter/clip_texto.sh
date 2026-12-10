#!/bin/bash
# Put exact UTF-8 text from a file into X clipboard. Usage: clip_texto.sh <arquivo.txt>
set -euo pipefail
XCLIP="${XCLIP:-/home/box/.local/xclip-extract/usr/bin/xclip}"
export DISPLAY=:4
TXT="$(cat "${1:?arquivo}")"
printf '%s' "$TXT" | "$XCLIP" -selection clipboard
printf '%s' "$TXT" | "$XCLIP" -selection primary
GOT=$("$XCLIP" -selection clipboard -o)
[ "$GOT" == "$TXT" ] && echo "CLIP_OK len=${#GOT}" || { echo CLIP_MISMATCH >&2; exit 1; }
