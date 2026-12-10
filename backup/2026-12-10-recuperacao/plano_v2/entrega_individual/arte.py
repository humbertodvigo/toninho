import sys; sys.path.insert(0,'/workspace/brand')
from texto_caixa import Caixas
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 836
AZ = (0x34, 0x43, 0xB5)
AM = (255, 214, 0)
M = '/usr/share/fonts/truetype/sand-box/google/Montserrat/Montserrat-VariableFont_wght.ttf'

def F(w):
    def f(s):
        ft = ImageFont.truetype(M, s)
        try:
            ft.set_variation_by_name(w)
        except Exception:
            pass
        return ft
    return f

im = Image.new('RGB', (W, H), 'white')

# Foto do kit real (Lastro). Encaixa o kit inteiro na área visível à direita
# da faixa diagonal, para nenhum item ficar escondido sob o azul.
ph = Image.open('/workspace/plano_v2/entrega_individual/foto_kit_origem.png').convert('RGB')
bg = ph.getpixel((8, 8))
# Limite visível aproximado depois da faixa branca (x≈610 no meio da tela)
x_vis = 610
box_w, box_h = W - x_vis, H
# fundo da área da foto, na cor do estúdio
fundo = Image.new('RGB', (box_w, box_h), bg)
# contain: o kit cabe inteiro, com uma margem
marg = 24
s = min((box_w - 2 * marg) / ph.width, (box_h - 2 * marg) / ph.height)
nw, nh = int(ph.width * s), int(ph.height * s)
ph = ph.resize((nw, nh), Image.LANCZOS)
ox = (box_w - nw) // 2
oy = (box_h - nh) // 2
fundo.paste(ph, (ox, oy))
im.paste(fundo, (x_vis, 0))

d = ImageDraw.Draw(im)
d.polygon([(0, 0), (700, 0), (580, H), (0, H)], fill=AZ)
d.polygon([(700, 0), (722, 0), (602, H), (580, H)], fill='white')

logo = Image.open('/workspace/brand/logo_tm_branca.png').convert('RGBA')
lw = 230
logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
im.paste(logo, (64, 56), logo)
d = ImageDraw.Draw(im)

cx = Caixas(W, H)
cx.reservar((64, 56, 64 + lw, 56 + logo.height), 'logo')
y = cx.texto(d, 'ENTREGA INDIVIDUAL', F('Bold'), 26, (64, 190, 560, 230), AM, min_size=18)
y = cx.texto(d, 'Um kit por pessoa. Um endereço por pessoa.', F('ExtraBold'), 52, (64, 250, 540, 560), 'white', lh=1.15, min_size=30)
cx.texto(d, 'Nenhuma caixa no escritório do RH.', F('Medium'), 28, (64, y + 28, 520, y + 120), 'white', lh=1.25, min_size=18)

cr = 'Foto: kit produzido pela T&M'
f = F('Medium')(20)
tw = d.textbbox((0, 0), cr, font=f)[2]
d.rectangle((W - tw - 36, H - 46, W, H), fill=(0, 0, 0))
cx.texto(d, cr, F('Medium'), 20, (W - tw - 20, H - 38, W - 8, H - 8), 'white', min_size=14)

print(cx.checar('entrega'))
im.save('/workspace/plano_v2/entrega_individual/arte_post.png', dpi=(300, 300))
im.save('/workspace/plano_v2/entrega_individual/arte_post.pdf', resolution=300)
print('entrega ok', im.size, im.info.get('dpi'))
