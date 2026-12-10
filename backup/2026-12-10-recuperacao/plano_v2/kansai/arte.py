import sys; sys.path.insert(0,'/workspace/brand')
from texto_caixa import Caixas
from PIL import Image, ImageDraw, ImageFont, ImageStat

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

# Foto real do uniforme novo (YTV NEWS). Contain na área da foto (1060x836),
# para os 4 uniformes caberem inteiros; faixa clara em cima, faixa escura embaixo
# (fica com o crédito). A foto entra um pouco sob a diagonal, como nos outros posts.
ph0 = Image.open('/workspace/plano_v2/kansai/foto_uniforme_origem.jpg').convert('RGB')
pw = 1060
s = min(pw / ph0.width, H / ph0.height)
nw, nh = int(ph0.width * s), int(ph0.height * s)
ph = ph0.resize((nw, nh), Image.LANCZOS)
oy = (H - nh) // 2
top_avg = tuple(int(c) for c in ImageStat.Stat(ph.crop((0, 0, nw, 12))).mean)
canvas = Image.new('RGB', (pw, H), top_avg)
bot_h = H - (oy + nh)
if bot_h > 0:
    canvas.paste(Image.new('RGB', (pw, bot_h + 20), (12, 14, 18)), (0, oy + nh - 10))
canvas.paste(ph, ((pw - nw) // 2, oy))
im.paste(canvas, (W - pw, 0))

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
y = cx.texto(d, 'KANSAI ELECTRIC', F('Bold'), 26, (64, 190, 560, 230), AM, min_size=18)
y = cx.texto(d, 'Depois de 37 anos, o uniforme mudou.', F('ExtraBold'), 48, (64, 250, 540, 560), 'white', lh=1.15, min_size=28)
cx.texto(d, 'E você nem precisa de muito pra criar algo diferente.', F('Medium'), 28, (64, y + 24, 530, y + 160), 'white', lh=1.25, min_size=16)

cr = 'Foto: YTV NEWS'
f = F('Medium')(20)
tw = d.textbbox((0, 0), cr, font=f)[2]
d.rectangle((W - tw - 36, H - 46, W, H), fill=(0, 0, 0))
cx.texto(d, cr, F('Medium'), 20, (W - tw - 20, H - 38, W - 8, H - 8), 'white', min_size=14)

print(cx.checar('kansai'))
im.save('/workspace/plano_v2/kansai/arte_post.png', dpi=(300, 300))
im.save('/workspace/plano_v2/kansai/arte_post.pdf', resolution=300)
print('kansai ok', im.size)
