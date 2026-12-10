#!/usr/bin/env bash
# Prepara o ambiente do post único: fonte Inter e Playwright com Chromium.
# Uso: bash preparar.sh [pasta-de-trabalho]   (padrão: twunico)
set -e
DIR="${1:-twunico}"
mkdir -p "$DIR/fonts/inter"

if [ ! -f "$DIR/fonts/inter/package/files/inter-latin-300-normal.woff2" ]; then
  (cd "$DIR/fonts/inter" && npm pack @fontsource/inter --silent >/dev/null && tar xzf fontsource-inter-*.tgz)
fi

python3 -c "import PIL" 2>/dev/null || pip install pillow --break-system-packages -q
python3 -c "import playwright" 2>/dev/null || pip install playwright --break-system-packages -q
python3 - <<'PY' || playwright install chromium
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); b.close()
PY
echo "ok: fonte em $DIR/fonts e Chromium pronto"
