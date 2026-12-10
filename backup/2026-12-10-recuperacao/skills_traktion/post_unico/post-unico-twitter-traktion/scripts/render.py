"""Post único no 'modelo Twitter único': 1080x1350, fundo preto, texto branco.

Uso:
  python3 render.py texto.txt saida.png --arroba "@usuario" \
      --avatar twunico/avatar.png --fontes twunico/fonts [--selo] [--fonte 48]

texto.txt: parágrafos separados por linha em branco; <b>...</b> para destaque.
--selo  : desenha o selo azul. Use só se a conta for verificada de verdade.
--fonte : limita a fonte máxima, para igualar as duas telas.
"""
import argparse, base64, html as H
from pathlib import Path
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("texto")
ap.add_argument("saida")
ap.add_argument("--arroba", required=True)
ap.add_argument("--avatar", required=True)
ap.add_argument("--fontes", default="twunico/fonts")
ap.add_argument("--selo", action="store_true")
ap.add_argument("--fonte", type=int, default=52)
a = ap.parse_args()

F = Path(a.fontes) / "inter/package/files"


def b64(p):
    return base64.b64encode(Path(p).read_bytes()).decode()


ARROBA = a.arroba.strip()
ARROBA = H.escape(ARROBA if ARROBA.startswith("@") else "@" + ARROBA)
AV = b64(a.avatar)
SELO_SVG = ('<svg width="34" height="34" viewBox="0 0 24 24"><path fill="#1d9bf0" d="M22.25 12c0-1.43-.88-2.67-2.19-3.34.46-1.39.2-2.9-.81-3.91s-2.52-1.27-3.91-.81C14.67 2.63 13.43 1.75 12 1.75s-2.67.88-3.33 2.19c-1.4-.46-2.91-.2-3.92.81s-1.26 2.52-.8 3.91C2.63 9.33 1.75 10.57 1.75 12s.88 2.67 2.2 3.34c-.46 1.39-.21 2.9.8 3.91s2.52 1.26 3.91.81c.67 1.31 1.91 2.19 3.34 2.19s2.67-.88 3.34-2.19c1.39.45 2.9.2 3.91-.81s1.27-2.52.81-3.91c1.31-.67 2.19-1.91 2.19-3.34z"/>'
            '<path fill="#fff" d="M10.54 16.2l-3.67-3.67 1.41-1.41 2.26 2.26 4.8-5.23 1.47 1.36z"/></svg>') if a.selo else ""
F300, F500 = b64(F / "inter-latin-300-normal.woff2"), b64(F / "inter-latin-500-normal.woff2")


def css(fs):
    return f"""
@font-face{{font-family:Inter;font-weight:300;src:url(data:font/woff2;base64,{F300})}}
@font-face{{font-family:Inter;font-weight:500;src:url(data:font/woff2;base64,{F500})}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#000;color:#fff;overflow:hidden;display:flex;align-items:center}}
.wrap{{margin:0 120px 0 126px;width:834px}}
.head{{display:flex;align-items:center;gap:24px;margin-bottom:{int(fs*1.25)}px}}
.head img{{width:104px;height:104px;border-radius:50%;flex:0 0 auto}}
.at{{font-family:Inter;font-weight:300;font-size:33px;letter-spacing:-.4px;color:#e9e9e9;display:flex;align-items:center;gap:8px;white-space:nowrap}}
.txt{{font-family:Inter;font-weight:300;font-size:{fs}px;line-height:{round(fs*1.3)}px;letter-spacing:-.9px}}
.txt p+p{{margin-top:{round(fs*1.3)}px}}
.txt b{{font-weight:500}}
"""


def page(t, fs):
    t = t.replace("-", "‑")  # evita quebra em palavras com hífen
    ps = "".join(f"<p>{p.strip().replace(chr(10), '<br>')}</p>" for p in t.strip().split("\n\n"))
    return f"""<html><head><meta charset="utf-8"><style>{css(fs)}</style></head><body><div class="wrap">
<div class="head"><img src="data:image/png;base64,{AV}"><div class="at">{ARROBA}{SELO_SVG}</div></div>
<div class="txt">{ps}</div></div></body></html>"""


texto = Path(a.texto).read_text(encoding="utf-8")
tamanhos = [f for f in (52, 48, 44, 40, 36) if f <= a.fonte] or [36]
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for fs in tamanhos:
        pg.set_content(page(texto, fs))
        pg.wait_for_timeout(150)
        if pg.evaluate("document.querySelector('.wrap').offsetHeight") <= 1130:
            break
    pg.screenshot(path=a.saida)
    b.close()
print("ok fonte", fs)
