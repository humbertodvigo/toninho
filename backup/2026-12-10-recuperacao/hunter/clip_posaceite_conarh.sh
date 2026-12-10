#!/bin/bash
# Put CONARH post-accept message in X clipboard. Usage: clip_posaceite_conarh.sh <PrimeiroNome>
set -euo pipefail
NOME="${1:?primeiro nome}"
XCLIP="${XCLIP:-/home/box/.local/xclip-extract/usr/bin/xclip}"
export DISPLAY=:4
MSG="Oi, ${NOME}, tudo bem? Obrigado por aceitar! Foi um prazer ter você no nosso stand do CONARH. A gente fabrica uniformes, brindes e kits e também monta lojas online para redes comprarem tudo padronizado. Se quiser conhecer melhor, o site é www.temgrupo.com.br. Fico à disposição por aqui!"
printf '%s' "$MSG" | "$XCLIP" -selection clipboard
printf '%s' "$MSG" | "$XCLIP" -selection primary
GOT=$("$XCLIP" -selection clipboard -o)
echo "CLIP_LEN=${#GOT} EXPECT=${#MSG}"
[ "$GOT" == "$MSG" ] || { echo CLIP_MISMATCH >&2; exit 1; }
echo CLIP_OK
