"""Recorta a foto do autor num círculo de 600px para o cabeçalho dos slides.

Uso:
  python3 avatar.py FOTO saida/avatar.png [--cx 0.5] [--cy 0.42] [--zoom 1.0]

--cx / --cy: centro do recorte, de 0 a 1 (0.5 0.5 é o meio da foto).
--zoom: maior que 1 aproxima o rosto.
Depois de gerar, abra o avatar.png e confira o enquadramento.
"""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps

ap = argparse.ArgumentParser()
ap.add_argument("foto")
ap.add_argument("saida")
ap.add_argument("--cx", type=float, default=0.5)
ap.add_argument("--cy", type=float, default=0.42)
ap.add_argument("--zoom", type=float, default=1.0)
a = ap.parse_args()

im = ImageOps.exif_transpose(Image.open(a.foto)).convert("RGB")
W, H = im.size
lado = int(min(W, H) / max(a.zoom, 1.0))
x = int(min(max(a.cx * W - lado / 2, 0), W - lado))
y = int(min(max(a.cy * H - lado / 2, 0), H - lado))
c = im.crop((x, y, x + lado, y + lado)).resize((600, 600), Image.LANCZOS)
m = Image.new("L", (2400, 2400), 0)
ImageDraw.Draw(m).ellipse((0, 0, 2399, 2399), fill=255)
out = Image.new("RGBA", (600, 600))
out.paste(c, (0, 0), m.resize((600, 600), Image.LANCZOS))
Path(a.saida).parent.mkdir(parents=True, exist_ok=True)
out.save(a.saida)
print("ok", a.saida, f"recorte {lado}px em ({x},{y}) de {W}x{H}")
