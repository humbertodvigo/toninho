import sys, os
sys.path.insert(0, '/workspace/brand')
from texto_caixa import Caixas
from PIL import Image, ImageDraw, ImageFont

def _bb(self, xy, text, font=None, *a, **k):
    b = _orig_bb(self, xy, text, font, *a, **k)
    return (xy[0] + max(0, b[0] - xy[0]), b[1], b[2], b[3])
_orig_bb = ImageDraw.ImageDraw.textbbox
ImageDraw.ImageDraw.textbbox = _bb  # ignora só a rolagem esquerda negativa (1 px), sem mudar o desenho

# Arte: post de agradecimento 2026 (LinkedIn do Antônio). Padrão PADRAO_ARTE.md.
# Para incluir o Grupo Trigo quando chegar a foto: python3 arte_agradecimento.py caminho/foto_trigo.jpg
BASE = '/workspace/plano_v2/agradecimento_2026'
W, H = 1600, 836
AZ = (0x34, 0x43, 0xB5)
AM = (255, 214, 0)
M = '/usr/share/fonts/truetype/sand-box/google/Montserrat/Montserrat-VariableFont_wght.ttf'
BLUE_TOP, BLUE_BOT, STRIPE = 560, 512, 18
X0, GAP_DIAG, TOP_M, BOT_M, LOGO_W = 52, 26, 40, 42, 220
DX = 0
GUT = 10  # vão branco entre fotos

TRIGO = sys.argv[1] if len(sys.argv) > 1 else None
SUFIXO = '_com_trigo' if TRIGO else ''

def F(w):
    def f(s):
        ft = ImageFont.truetype(M, s)
        try: ft.set_variation_by_name(w)
        except Exception: pass
        return ft
    return f

def blue_right(y):
    return BLUE_TOP + (BLUE_BOT - BLUE_TOP) * (y / H)

def cover(path, w, h, fx=0.5, fy=0.5, crop=None):
    im = Image.open(path).convert('RGB')
    if crop: im = im.crop(crop)
    s = max(w / im.width, h / im.height)
    nw, nh = round(im.width * s), round(im.height * s)
    im = im.resize((nw, nh), Image.LANCZOS)
    x = int(round((nw - w) * fx)); y = int(round((nh - h) * fy))
    return im.crop((x, y, x + w, y + h))

im = Image.new('RGB', (W, H), 'white')
# área das fotos começa sob a listra branca (a faixa cobre a parte esquerda)
PX0 = BLUE_BOT  # 512, fica atrás da faixa/listra; o visível começa depois da listra

TS = f'{BASE}/fotos/tecnoshow_loja_frame42s.jpg'
DIE = f'{BASE}/fotos/doutorie_loja_painel_superior.jpg'
WIZ = f'{BASE}/fotos/wizard_kit_mochila.jpg'

labels = []
if not TRIGO:
    # Tecnoshow em cima, largura toda; Doutor-IE e Wizard embaixo
    top_h = 470
    bot_y = top_h + GUT
    bot_h = H - bot_y
    full_w = W - PX0
    im.paste(cover(TS, full_w, top_h, fx=0.5, fy=0.45), (PX0, 0))
    half = (full_w - GUT) // 2
    im.paste(cover(DIE, half, bot_h, fx=0.5, fy=0.5), (PX0, bot_y))
    im.paste(cover(WIZ, W - (PX0 + half + GUT), bot_h, fx=0.5, fy=0.5), (PX0 + half + GUT, bot_y))
    labels = [('Tecnoshow Comigo 2026', W, top_h),
              ('Doutor-IE', PX0 + half, H),
              ('Wizard by Pearson', W, H)]
else:
    top_h = 470
    bot_y = top_h + GUT
    bot_h = H - bot_y
    full_w = W - PX0
    half = (full_w - GUT) // 2
    xr = PX0 + half + GUT
    wr = W - xr
    im.paste(cover(TS, half, top_h, fx=0.5, fy=0.45), (PX0, 0))
    im.paste(cover(TRIGO, wr, top_h, fx=0.5, fy=0.5), (xr, 0))
    im.paste(cover(DIE, half, bot_h, fx=0.5, fy=0.5), (PX0, bot_y))
    im.paste(cover(WIZ, wr, bot_h, fx=0.5, fy=0.5), (xr, bot_y))
    labels = [('Tecnoshow Comigo 2026', PX0 + half, top_h),
              ('Grupo Trigo', W, top_h),
              ('Doutor-IE', PX0 + half, H),
              ('Wizard by Pearson', W, H)]

d = ImageDraw.Draw(im)
d.polygon([(0, 0), (BLUE_TOP, 0), (BLUE_BOT, H), (0, H)], fill=AZ)
d.polygon([(BLUE_TOP, 0), (BLUE_TOP + STRIPE, 0), (BLUE_BOT + STRIPE, H), (BLUE_BOT, H)], fill='white')

logo = Image.open('/workspace/brand/logo_tm_branca.png').convert('RGBA')
logo = logo.resize((LOGO_W, int(logo.height * LOGO_W / logo.width)), Image.LANCZOS)
im.paste(logo, (X0, TOP_M), logo)
d = ImageDraw.Draw(im)
x1 = int(blue_right(H - BOT_M) - GAP_DIAG)

KICKER = 'RETROSPECTIVA 2026'
HEAD = 'Obrigado,\n2026.'
SUB = 'Voltamos com tudo\nem 04/01, com muitas\nnovidades para 2027.'
FOOT = 'Lojas em eventos,\nlojas corporativas,\nuniformes e kits'

cx = Caixas(W, H)
cx.reservar((X0, TOP_M, X0 + LOGO_W, TOP_M + logo.height), 'logo')

def medida(txt, fonte, size, lh, mn):
    tmp = Caixas(W, H)
    return tmp.texto(d, txt, fonte, size, (X0 + DX, 0, x1, H), 'white', lh=lh, min_size=mn, draw=False)

logo_bottom = TOP_M + logo.height
kh = medida(KICKER, F('Bold'), 26, 1.15, 18)
hh = medida(HEAD, F('ExtraBold'), 64, 1.08, 40)
sh = medida(SUB, F('Medium'), 32, 1.28, 20)
fh = medida(FOOT, F('SemiBold'), 22, 1.3, 14)
BAR_H, RULE_H, BAR_GAP = 5, 3, 8
used = (logo_bottom - TOP_M) + kh + BAR_H + BAR_GAP + hh + sh + RULE_H + fh
flex = (H - TOP_M - BOT_M) - used
pesos = [1.0, 0.95, 0.9, 1.1, 1.0]
gaps = [int(round(flex * p / sum(pesos))) for p in pesos]
gaps[-1] += flex - sum(gaps)
print('gaps', gaps, 'x1', x1)

y = logo_bottom + gaps[0]
y = cx.texto(d, KICKER, F('Bold'), 26, (X0 + DX, y, x1, y + kh + 4), AM, lh=1.15, min_size=18)
kw = d.textbbox((0, 0), KICKER, font=F('Bold')(26))[2]
d.rectangle((X0, y + BAR_GAP, X0 + kw, y + BAR_GAP + BAR_H), fill=AM)
y = y + BAR_GAP + BAR_H + gaps[1]
y = cx.texto(d, HEAD, F('ExtraBold'), 64, (X0 + DX, y, x1, y + hh + 8), 'white', lh=1.08, min_size=40)
y = y + gaps[2]
y = cx.texto(d, SUB, F('Medium'), 32, (X0 + DX, y, x1, y + sh + 8), 'white', lh=1.28, min_size=20)
y = y + gaps[3]
d.rectangle((X0, y, X0 + int((x1 - X0) * 0.70), y + RULE_H), fill=AM)
y = y + RULE_H + gaps[4]
cx.texto(d, FOOT, F('SemiBold'), 22, (X0 + DX, y, x1, H - BOT_M + 4), 'white', lh=1.3, min_size=14)

# etiquetas das fotos: pílula azul no canto inferior direito de cada foto
fl = F('SemiBold')(22)
LH = 42
for txt, rx, by in labels:
    tw = d.textbbox((0, 0), txt, font=fl)[2]
    if txt == 'Wizard by Pearson':
        x_l = (PX0 + half + GUT + 16) if not TRIGO else (xr + 16); x_r = x_l + tw + 32
    else:
        x_r = rx - 18; x_l = x_r - tw - 32
    if txt == 'Wizard by Pearson':
        y_t = bot_y + 16; y_b = y_t + LH
    else:
        y_b = by - 16; y_t = y_b - LH
    d.rounded_rectangle((x_l, y_t, x_r, y_b), radius=8, fill=AZ)
    bb = d.textbbox((0, 0), txt, font=fl)
    d.text((x_l + 16 - bb[0], y_t + (LH - (bb[3] - bb[1])) / 2 - bb[1]), txt, font=fl, fill='white')

print(cx.checar('agradecimento'))
png = f'{BASE}/arte_post{SUFIXO}.png'; pdf = f'{BASE}/arte_post{SUFIXO}.pdf'
im.save(png, dpi=(300, 300))
im.save(pdf, resolution=300)
print('ok', png, im.size)
