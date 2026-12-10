import sys
sys.path.insert(0, '/workspace/brand')
from texto_caixa import Caixas
from PIL import Image, ImageDraw, ImageFont, ImageStat

W, H = 1600, 836
AZ = (0x34, 0x43, 0xB5)
AM = (255, 214, 0)
M = '/usr/share/fonts/truetype/sand-box/google/Montserrat/Montserrat-VariableFont_wght.ttf'

# Padrão v2: faixa azul entre 30% e 35% da largura.
BLUE_TOP = 560   # 35.0%
BLUE_BOT = 512   # 32.0%
STRIPE = 18
X0 = 52
GAP_DIAG = 26
TOP_M = 40
BOT_M = 42
LOGO_W = 220

def F(w):
    def f(s):
        ft = ImageFont.truetype(M, s)
        try:
            ft.set_variation_by_name(w)
        except Exception:
            pass
        return ft
    return f


def blue_right(y):
    return BLUE_TOP + (BLUE_BOT - BLUE_TOP) * (y / H)


def estender_bordas(canvas, ph, ox, oy):
    """Preenche a folga do contain repetindo a borda da foto, sem cortar a imagem."""
    nw, nh = ph.size
    cw, ch = canvas.size
    if oy > 0:
        top = ph.crop((0, 0, nw, 1)).resize((nw, oy), Image.Resampling.NEAREST)
        canvas.paste(top, (ox, 0))
    if oy + nh < ch:
        bot = ph.crop((0, nh - 1, nw, nh)).resize((nw, ch - (oy + nh)), Image.Resampling.NEAREST)
        canvas.paste(bot, (ox, oy + nh))
    if ox > 0:
        left = canvas.crop((ox, 0, ox + 1, ch)).resize((ox, ch), Image.Resampling.NEAREST)
        canvas.paste(left, (0, 0))
    if ox + nw < cw:
        right = canvas.crop((ox + nw - 1, 0, ox + nw, ch)).resize((cw - (ox + nw), ch), Image.Resampling.NEAREST)
        canvas.paste(right, (ox + nw, 0))
    return canvas


im = Image.new('RGB', (W, H), 'white')

# Foto real das 5 camisetas. Recorte só o cabeçalho "CHEGOU / MENGO ESTÚDIO"
# e o urubu do clube, para o escudo não virar elemento da arte da T&M.
# As cinco peças entram inteiras.
ph_src = Image.open('/workspace/plano_v2/mengo_estudio/foto_origem.jpg').convert('RGB')
crop = ph_src.crop((50, 90, 1140, 559))
# Amostra o cinza do fundo e acrescenta uma margem, para o contain
# não repetir a barra da camiseta na folga de cima e de baixo.
bg = tuple(int(c) for c in ImageStat.Stat(crop.crop((0, 0, 40, 40))).mean)
pad = 32
ph0 = Image.new('RGB', (crop.width + 2 * pad, crop.height + 2 * pad), bg)
ph0.paste(crop, (pad, pad))

x_vis = BLUE_TOP + STRIPE
box_w, box_h = W - x_vis, H
fundo = Image.new('RGB', (box_w, box_h), bg)
s = min(box_w / ph0.width, box_h / ph0.height)
nw, nh = int(ph0.width * s), int(ph0.height * s)
ph = ph0.resize((nw, nh), Image.LANCZOS)
ox, oy = (box_w - nw) // 2, (box_h - nh) // 2
fundo.paste(ph, (ox, oy))
fundo = estender_bordas(fundo, ph, ox, oy)
im.paste(fundo, (x_vis, 0))

d = ImageDraw.Draw(im)
d.polygon([(0, 0), (BLUE_TOP, 0), (BLUE_BOT, H), (0, H)], fill=AZ)
d.polygon(
    [(BLUE_TOP, 0), (BLUE_TOP + STRIPE, 0), (BLUE_BOT + STRIPE, H), (BLUE_BOT, H)],
    fill='white',
)

logo = Image.open('/workspace/brand/logo_tm_branca.png').convert('RGBA')
logo = logo.resize((LOGO_W, int(logo.height * LOGO_W / logo.width)), Image.LANCZOS)
im.paste(logo, (X0, TOP_M), logo)
d = ImageDraw.Draw(im)

x1 = int(blue_right(H - BOT_M) - GAP_DIAG)

KICKER = 'MENGO ESTÚDIO'
HEAD = 'Do título\nà camiseta\nem cinco dias.'
SUB = 'Plataforma no ar\nno dia do título.\n16 estampas,\nsob encomenda,\npor tempo limitado.'
FOOT = 'T&M Studio: a partir de 1 peça.'

cx = Caixas(W, H)
cx.reservar((X0, TOP_M, X0 + LOGO_W, TOP_M + logo.height), 'logo')


def medida(txt, fonte, size, lh, min_size):
    tmp = Caixas(W, H)
    return tmp.texto(d, txt, fonte, size, (X0, 0, x1, H), 'white', lh=lh, min_size=min_size, draw=False)

logo_bottom = TOP_M + logo.height
kh = medida(KICKER, F('Bold'), 28, 1.15, 18)
hh = medida(HEAD, F('ExtraBold'), 56, 1.12, 36)
sh = medida(SUB, F('Medium'), 34, 1.28, 20)
fh = medida(FOOT, F('SemiBold'), 22, 1.28, 14)

BAR_H = 5
RULE_H = 3
BAR_GAP = 8
used = (logo_bottom - TOP_M) + kh + BAR_H + BAR_GAP + hh + sh + RULE_H + fh
flex = (H - TOP_M - BOT_M) - used
pesos = [1.00, 0.95, 0.85, 1.10, 1.10]
soma = sum(pesos)
gaps = [int(round(flex * p / soma)) for p in pesos]
gaps[-1] += (H - TOP_M - BOT_M) - used - sum(gaps)
print('layout', {'x1': x1, 'x_vis': x_vis, 'col': x1 - X0, 'used': used, 'flex': flex,
                 'gaps': gaps, 'kh': kh, 'hh': hh, 'sh': sh, 'fh': fh, 'logo_h': logo.height})

y = logo_bottom + gaps[0]
y = cx.texto(d, KICKER, F('Bold'), 28, (X0, y, x1, y + kh + 4), AM, lh=1.15, min_size=18)
kf = F('Bold')(28)
kw = d.textbbox((0, 0), KICKER, font=kf)[2]
d.rectangle((X0, y + BAR_GAP, X0 + kw, y + BAR_GAP + BAR_H), fill=AM)
y = y + BAR_GAP + BAR_H + gaps[1]

y = cx.texto(d, HEAD, F('ExtraBold'), 56, (X0, y, x1, y + hh + 8), 'white', lh=1.12, min_size=36)
y = y + gaps[2]
y = cx.texto(d, SUB, F('Medium'), 34, (X0, y, x1, y + sh + 8), 'white', lh=1.28, min_size=20)
y = y + gaps[3]

rule_y = y
rule_w = int((x1 - X0) * 0.70)
d.rectangle((X0, rule_y, X0 + rule_w, rule_y + RULE_H), fill=AM)
y = rule_y + RULE_H + gaps[4]
cx.texto(d, FOOT, F('SemiBold'), 22, (X0, y, x1, H - BOT_M + 4), 'white', lh=1.28, min_size=14)

cr = 'Foto: Flamengo/Live MKT News'
f = F('Medium')(20)
tw = d.textbbox((0, 0), cr, font=f)[2]
d.rectangle((W - tw - 36, H - 46, W, H), fill=(0, 0, 0))
cx.texto(d, cr, F('Medium'), 20, (W - tw - 20, H - 38, W - 8, H - 8), 'white', min_size=14)

print(cx.checar('mengo_estudio'))
im.save('/workspace/plano_v2/mengo_estudio/arte_post.png', dpi=(300, 300))
im.save('/workspace/plano_v2/mengo_estudio/arte_post.pdf', resolution=300)
print('ok', im.size, im.info.get('dpi'),
      f'faixa topo {BLUE_TOP/W*100:.1f}% base {BLUE_BOT/W*100:.1f}% mid {(BLUE_TOP+BLUE_BOT)/2/W*100:.1f}%')
