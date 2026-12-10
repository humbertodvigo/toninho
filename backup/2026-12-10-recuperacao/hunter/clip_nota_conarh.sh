#!/bin/bash
# Put CONARH invite note in X clipboard. Usage: clip_nota_conarh.sh <PrimeiroNome>
set -euo pipefail
NOME="${1:?primeiro nome}"
XCLIP="${XCLIP:-/home/box/.local/xclip-extract/usr/bin/xclip}"
export DISPLAY=:4
NOTA="Oi, ${NOME}, tudo bem? Aqui é o Antônio, do Grupo T&M. Você passou pelo nosso stand no CONARH e fiquei com vontade de manter contato. Posto por aqui sobre RH, uniformes e kits, e vai ser bom ter você por perto. Um abraço!"
printf '%s' "$NOTA" | "$XCLIP" -selection clipboard
printf '%s' "$NOTA" | "$XCLIP" -selection primary
# verify
GOT=$("$XCLIP" -selection clipboard -o)
echo "CLIP_LEN=${#GOT} EXPECT=${#NOTA}"
if [ "$GOT" != "$NOTA" ]; then
  echo "CLIP_MISMATCH" >&2
  exit 1
fi
echo "CLIP_OK"
echo "CLIP_BEGIN=${GOT:0:50}"
