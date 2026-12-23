
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE = '/workspace/plano_v2/agradecimento_2026'
W, H = 1080, 1350
G = 6
M = '/usr/share/fonts/truetype/sand-box/google/Montserrat/Montserrat-VariableFont_wght.ttf'

def F(w):
    def f(s):
        ft = ImageFont.truetype(M, s)
        try: ft.set_variation_by_name(w)
        except Exception: pass
        return ft
    return f
FB, FSB, FMED = F('Bold'), F('SemiBold'), F('Medium')

def cover(path, w, h, fx=0.5, fy=0.5, crop=None):
    im = Image.open(path).convert('RGB')
    if crop: im = im.crop(crop)
    s = max(w / im.width, h / im.height)
    nw, nh = round(im.width * s), round(im.height * s)
    im = im.resize((nw, nh), Image.LANCZOS)
    x = int(round((nw - w) * fx)); y = int(round((nh - h) * fy))
    return im.crop((x, y, x + w, y + h))

IG = BASE + '/fotos_ig/'
FO = BASE + '/fotos/'
P4 = '/workspace/posts_v4/fotos/'

# grade 3x3
cw = (W - 2 * G) // 3          # 356
ch = (H - 2 * G) // 3          # 446
xs = [0, cw + G, 2 * (cw + G)]
ys = [0, ch + G, 2 * (ch + G)]
# última coluna/linha absorve o resto
ws = [cw, cw, W - xs[2]]
hs = [ch, ch, H - ys[2]]

cells = [
  # linha 1
  (FO + 'tecnoshow_loja_frame42s.jpg', None, 0.42, 0.5),            # Tecnoshow Comigo 2026, loja oficial
  (IG + '05_tecnoshow_moletom.jpg', None, 0.5, 0.45),               # Tecnoshow, moletom Força do Campo
  (IG + '06_anitta_brindes.jpg', None, 0.5, 0.5),                   # Anitta, brindes Equilibrivm
  # linha 2
  (FO + 'doutorie_loja_painel_superior.jpg', None, 0.18, 0.5),      # Doutor-IE, loja em evento
  (FO + 'wizard_kit_mochila.jpg', None, 0.5, 0.5),                  # Wizard by Pearson, kit
  (IG + '10_grupo_trigo_conexao_2026_spoleto.jpg', (60, 440, 1000, 1330), 0.5, 0.5),  # Grupo Trigo / Spoleto
  # linha 3
  (IG + '04_doutorie_equipe2.jpg', (0, 800, 1080, 1440), 0.72, 0.35), # Doutor-IE, equipe na loja
  (IG + '07_uniformes_polos.jpg', None, 0.5, 0.3),                  # uniformes (polo)
  (IG + '08_uniforme_ciclismo_move.jpg', None, 0.5, 0.5),           # uniforme de ciclismo
]

canvas = Image.new('RGB', (W, H), 'white')
for i, (p, crop, fx, fy) in enumerate(cells):
    r, c = divmod(i, 3)
    canvas.paste(cover(p, ws[c], hs[r], fx, fy, crop), (xs[c], ys[r]))

# cartão central translúcido escuro, com sombra suave
card_box = (96, 470, 984, 880)
shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(shadow).rounded_rectangle((card_box[0]-6, card_box[1]+6, card_box[2]+6, card_box[3]+22), radius=36, fill=(0, 0, 0, 120))
shadow = shadow.filter(ImageFilter.GaussianBlur(22))
canvas = Image.alpha_composite(canvas.convert('RGBA'), shadow)
card = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(card).rounded_rectangle(card_box, radius=30, fill=(12, 14, 28, 222), outline=(255, 255, 255, 45), width=2)
canvas = Image.alpha_composite(canvas, card)
band_top, band_bot = card_box[1], card_box[3]

d = ImageDraw.Draw(canvas)
cx = W // 2

# logo pequena branca
logo = Image.open('/workspace/brand/simbolos/simbolo_completo_branco.png').convert('RGBA')
logo = logo.crop(logo.getbbox())
lh = 64
lw = round(logo.width * lh / logo.height)
logo = logo.resize((lw, lh), Image.LANCZOS)

title = 'Obrigado, 2026.'
l1 = 'O Grupo T&M retorna com tudo em 04/01,'
l2 = 'com muitas novidades para 2027.'
ft_title = FB(78)
ft_sub = FMED(37)

def th(text, f):
    b = d.textbbox((0, 0), text, font=f); return b[3] - b[1], b[1]

gap1, gap2, gap3 = 30, 30, 14
h_t = th(title, ft_title)[0]
h_s = th(l1, ft_sub)[0]
total = lh + gap1 + h_t + gap2 + 2 + gap3 + h_s + 12 + h_s
mid = (band_top + band_bot) / 2
y = mid - total / 2

canvas.alpha_composite(logo, (cx - lw // 2, int(y)))
y += lh + gap1
_, off = th(title, ft_title)
d.text((cx, y - off), title, font=ft_title, fill='white', anchor='ma')
y += h_t + gap2
d.line([(cx - 40, y), (cx + 40, y)], fill=(255, 255, 255, 200), width=2)
y += 2 + gap3
for line in (l1, l2):
    _, off = th(line, ft_sub)
    d.text((cx, y - off), line, font=ft_sub, fill=(255, 255, 255, 245), anchor='ma')
    y += h_s + 12

out = canvas.convert('RGB')
out.save(BASE + '/arte_post_v2.png', dpi=(300, 300))
out.save(BASE + '/arte_post_v2.pdf', resolution=300.0)
print('ok', out.size, cw, ch, ws, hs)
