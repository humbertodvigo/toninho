# Carrossel post 15 PPAI "The Merch Effect 2027" - padrão dos carrosséis T&M (post07/post05):
# fundo azul-marinho com círculos finos, fonte Poppins, logo branca embaixo à esquerda, paginação n/N.
# 1600x836 renderizado em 2x = 3200x1672 px, 300 DPI.
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 1  # 1600x836 (padrão escrito; carrosséis antigos eram 3200x1672 = 2x disto)
W, H = 1600 * S, 836 * S
BG_L = (0, 43, 146)
BG_R = (0, 22, 100)
Y = (255, 201, 60)
WHITE = (255, 255, 255)
P = '/usr/share/fonts/truetype/sand-box/google/Poppins/Poppins-'
def F(name, size):
    return ImageFont.truetype(P + name + '.ttf', int(size * S))

OUT = '/workspace/plano_v2/ppai_merch_effect/carrossel'
TOT = 8
LOG = []

def background():
    g = Image.new('RGB', (W, H))
    px = g.load()
    for x in range(W):
        t = x / W
        col = tuple(int(BG_R[i] + (BG_L[i] - BG_R[i]) * t) for i in range(3))
        for y in range(H):
            px[x, y] = col
    c = g.convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for cx, cy, r in [(1500, 120, 520), (1500, 120, 760), (60, 820, 420)]:
        d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], outline=(255, 255, 255, 28), width=3 * S)
    c.alpha_composite(ov)
    return c

def logo(c, w=200, x=80, y=700):
    lw = Image.open('/workspace/brand/logo_tm_branca.png').convert('RGBA')
    lw = lw.crop(lw.getbbox())
    nh = round(w * S * lw.height / lw.width)
    lw = lw.resize((w * S, nh), Image.LANCZOS)
    c.alpha_composite(lw, (x * S, y * S))

def pager(c, n):
    ImageDraw.Draw(c).text((1520 * S, 768 * S), f'{n}/{TOT}', font=F('SemiBold', 26), fill=(255, 255, 255, 210), anchor='rs')

def credit(c, txt):
    d = ImageDraw.Draw(c)
    f = F('Medium', 20)
    tw = d.textbbox((0, 0), txt, font=f)[2]
    d.rectangle((W - tw - 40 * S, H - 46 * S, W, H), fill=(0, 0, 0))
    d.text((W - tw - 20 * S, H - 23 * S), txt, font=f, fill='white', anchor='lm')

def kicker(c, x, y, txt, size=26):
    d = ImageDraw.Draw(c)
    f = F('Bold', size)
    d.text((x * S, y * S), txt, font=f, fill=Y)
    bb = d.textbbox((x * S, y * S), txt, font=f)
    d.rectangle((x * S, bb[3] + 10 * S, bb[2], bb[3] + 15 * S), fill=Y)
    return bb[3] / S + 15

def lines(c, x, y, ls, font, fill=WHITE, lh=1.15, anchor='la'):
    """Desenha linhas; devolve y abaixo da última. Registra caixas para checagem."""
    d = ImageDraw.Draw(c)
    for l in ls:
        d.text((x * S, y * S), l, font=font, fill=fill, anchor=anchor)
        bb = d.textbbox((x * S, y * S), l, font=font, anchor=anchor)
        LOG.append((l, bb))
        y += font.size * lh / S
    return y

def pill(c, x, y, txt, size=26, bg=Y, fg=(10, 25, 90)):
    d = ImageDraw.Draw(c)
    f = F('Bold', size)
    bb = d.textbbox((0, 0), txt, font=f)
    w = bb[2] - bb[0] + 44 * S
    h = int(size * S * 1.9)
    d.rounded_rectangle((x * S, y * S, x * S + w, y * S + h), radius=h // 2, fill=bg)
    d.text((x * S + w / 2, y * S + h / 2), txt, font=f, fill=fg, anchor='mm')
    return w / S, h / S

def photo_card(c, path, box, radius=28, border=14, fit='cover', focus=(0.5, 0.5)):
    x0, y0, x1, y1 = [v * S for v in box]
    bw, bh = int(x1 - x0), int(y1 - y0)
    iw, ih = bw - 2 * border * S, bh - 2 * border * S
    im = Image.open(path).convert('RGB')
    if fit == 'cover':
        r = max(iw / im.width, ih / im.height)
    else:
        r = min(iw / im.width, ih / im.height)
    assert r <= 1.25, f'upscale {r:.2f}'
    print(f'  foto {os.path.basename(path)} escala {r:.2f}')
    im2 = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    if fit == 'cover':
        cx = int((im2.width - iw) * focus[0]); cy = int((im2.height - ih) * focus[1])
        im2 = im2.crop((cx, cy, cx + int(iw), cy + int(ih)))
    card = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
    m = Image.new('L', (bw, bh), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, bw - 1, bh - 1), radius=radius * S, fill=255)
    white = Image.new('RGBA', (bw, bh), (255, 255, 255, 255))
    card.paste(white, (0, 0), m)
    inner = Image.new('L', im2.size, 0)
    ImageDraw.Draw(inner).rounded_rectangle((0, 0, im2.width - 1, im2.height - 1), radius=(radius - 8) * S, fill=255)
    card.paste(im2, (int((bw - im2.width) / 2), int((bh - im2.height) / 2)), inner)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    shm = Image.new('L', (bw, bh), 0)
    ImageDraw.Draw(shm).rounded_rectangle((0, 0, bw - 1, bh - 1), radius=radius * S, fill=110)
    sh.paste((0, 0, 0, 255), (int(x0), int(y0) + 14 * S), shm)
    sh = sh.filter(ImageFilter.GaussianBlur(18 * S))
    c.alpha_composite(sh)
    c.alpha_composite(card, (int(x0), int(y0)))

PECAS = f'{OUT}/fotos/gerada_pecas_v3.jpg'

def base(n, lg=True):
    c = background()
    if lg:
        logo(c)
    pager(c, n)
    return c

# ---------- slide 1: gancho ----------
def s1():
    c = base(1)
    kicker(c, 80, 70, 'KIT DE FIM DE ANO')
    lines(c, 80, 200, ['82%'], F('ExtraBold', 170), lh=1.0)
    lines(c, 80, 420, ['preferem 1 brinde', 'de qualidade a', 'vários baratos.'], F('Bold', 58), lh=1.18)
    photo_card(c, PECAS, (760, 70, 1540, 655), fit='cover')
    d = ImageDraw.Draw(c)
    # rótulos das peças
    for cx, t in [(900, 'Puffer'), (1150, 'Corta-vento'), (1395, 'Moletom')]:
        f = F('SemiBold', 24)
        bb = d.textbbox((0, 0), t, font=f)
        w = bb[2] - bb[0] + 36 * S
        h = 48 * S
        d.rounded_rectangle((cx * S - w / 2, 690 * S, cx * S + w / 2, 690 * S + h), radius=h // 2, fill=Y)
        d.text((cx * S, 690 * S + h / 2), t, font=f, fill=(10, 25, 90), anchor='mm')
    credit(c, 'Imagem ilustrativa')
    return c

# ---------- slide 2: fonte ----------
def s2():
    c = base(2)
    kicker(c, 80, 80, 'A PESQUISA')
    lines(c, 80, 200, ['The Merch', 'Effect 2027,', 'da PPAI.'], F('ExtraBold', 80), lh=1.12)
    lines(c, 80, 520, ['A PPAI é a associação de produtos promocionais', 'dos EUA. O estudo saiu em 3 de dezembro de 2026.'], F('Medium', 34), lh=1.3)
    # caixa de destaque
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((1010 * S, 200 * S, 1520 * S, 620 * S), radius=28 * S, outline=Y, width=5 * S)
    d.text((1265 * S, 350 * S), '+1.500', font=F('ExtraBold', 110), fill=Y, anchor='mm')
    d.text((1265 * S, 480 * S), 'consumidores\nnos EUA, ouvidos\nem outubro', font=F('SemiBold', 38), fill=WHITE, anchor='mm', align='center', spacing=10 * S)
    return c

# ---------- slide 3: mesmo custo ----------
def s3():
    c = base(3)
    kicker(c, 80, 80, 'QUALIDADE X QUANTIDADE')
    lines(c, 80, 200, ['Mesmo custo total', 'para a empresa.'], F('ExtraBold', 72), lh=1.12)
    lines(c, 80, 420, ['82%'], F('ExtraBold', 150), fill=Y, lh=1.0)
    lines(c, 80, 585, ['preferiram um produto de qualidade', 'a vários mais baratos.'], F('SemiBold', 36), lh=1.3)
    photo_card(c, PECAS, (880, 120, 1540, 640), fit='cover')
    return c

# ---------- slide 4: escolha ----------
def s4():
    c = base(4)
    kicker(c, 80, 70, 'ESCOLHA')
    lines(c, 80, 180, ['76%'], F('ExtraBold', 150), fill=Y, lh=1.0)
    lines(c, 80, 370, ['querem decidir', 'o que recebem.'], F('ExtraBold', 64), lh=1.15)
    d = ImageDraw.Draw(c)
    # duas caixas
    boxes = [(850, '45%', ['preferem escolher', 'o próprio item']), (1200, '31%', ['preferem escolher numa', 'lista selecionada', 'pela empresa'])]
    for x, num, ls in boxes:
        d.rounded_rectangle((x * S, 170 * S, (x + 320) * S, 640 * S), radius=28 * S, outline=Y, width=4 * S)
        d.text(((x + 160) * S, 290 * S), num, font=F('ExtraBold', 100), fill=WHITE, anchor='mm')
        yy = 400
        for l in ls:
            d.text(((x + 160) * S, yy * S), l, font=F('Medium', 30), fill=WHITE, anchor='mm')
            yy += 44
    return c

# ---------- slide 5: categorias ----------
def s5():
    c = base(5)
    kicker(c, 80, 70, 'CATEGORIAS')
    lines(c, 80, 170, ['Vestuário lidera', 'o interesse.'], F('ExtraBold', 70), lh=1.12)
    lines(c, 80, 370, ['Cada pessoa podia marcar até', '3 categorias que gostaria', 'de receber para uso pessoal.'], F('Medium', 34), lh=1.35)
    data = [('Vestuário', 32.0), ('Copos e garrafas', 24.9), ('Bonés e chapéus', 23.7), ('Acessórios de moda', 21.9), ('Bolsas e viagem', 18.3)]
    d = ImageDraw.Draw(c)
    x0, xmax = 800, 1440
    y = 120
    for i, (name, v) in enumerate(data):
        d.text((x0 * S, y * S), name, font=F('SemiBold', 32), fill=WHITE)
        by = y + 50
        bw = (xmax - x0) * v / 32.0
        col = Y if i == 0 else (255, 255, 255)
        d.rounded_rectangle((x0 * S, by * S, (x0 + bw) * S, (by + 34) * S), radius=17 * S, fill=col)
        d.text(((x0 + bw + 16) * S, (by + 17) * S), f'{v:.1f}'.replace('.', ',') + '%', font=F('Bold', 30), fill=col, anchor='lm')
        y += 112
    return c

# ---------- slide 6: o que fica ----------
def s6():
    c = base(6)
    kicker(c, 80, 70, 'O QUE FICA')
    lines(c, 80, 170, ['A entrega é só', 'o começo.'], F('ExtraBold', 72), lh=1.12)
    lines(c, 80, 380, ['Entre quem recebeu vestuário', 'por último, 82% ainda têm a peça.', 'Bonés e chapéus: 73%. Copos e', 'garrafas: 68%.'], F('Medium', 36), lh=1.35)
    d = ImageDraw.Draw(c)
    rows = [(170, '69%', ['ainda têm o último', 'brinde que receberam']), (415, '62%', ['usaram ou vestiram','o último brinde em','3 dias ou mais dos','30 anteriores'])]
    for y, num, ls in rows:
        d.rounded_rectangle((880 * S, y * S, 1530 * S, (y + 225) * S), radius=28 * S, outline=Y, width=4 * S)
        d.text((1010 * S, (y + 112) * S), num, font=F('ExtraBold', 96), fill=Y, anchor='mm')
        yy = y + 112 - (len(ls) - 1) * 21
        for l in ls:
            d.text((1130 * S, yy * S), l, font=F('Medium', 28), fill=WHITE, anchor='lm')
            yy += 42
    return c

# ---------- slide 7: nuance ----------
def s7():
    c = base(7)
    kicker(c, 80, 70, 'UMA RESSALVA')
    lines(c, 80, 180, ['35%'], F('ExtraBold', 170), fill=Y, lh=1.0)
    lines(c, 80, 400, ['preferiram receber um item', 'de maior qualidade', 'como surpresa.'], F('ExtraBold', 58), lh=1.18)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((930 * S, 170 * S, 1520 * S, 640 * S), radius=28 * S, outline=Y, width=4 * S)
    d.text((1225 * S, 250 * S), 'Cenário separado\nde orçamento', font=F('Bold', 36), fill=Y, anchor='mm', align='center', spacing=8 * S)
    ls = ['Escolher nem sempre', 'é o melhor caminho.', 'Uma surpresa bem pensada', 'também funciona, e a PPAI', 'lembra de entender quando', 'cada uma faz sentido.']
    yy = 350
    for l in ls:
        d.text((1225 * S, yy * S), l, font=F('Medium', 30), fill=WHITE, anchor='mm')
        yy += 44
    return c

# ---------- slide 8: aplicação + CTA ----------
def s8():
    c = base(8)
    kicker(c, 80, 70, 'COMO APLICAR')
    lines(c, 80, 165, ['Deixe a pessoa', 'escolher a peça.'], F('ExtraBold', 66), lh=1.12)
    items = ['Loja corporativa T&M sem custo de implantação',
             'Cada pessoa escolhe o item e o tamanho numa lista curta',
             'Envio para a casa de cada pessoa',
             'T&M Studio: a partir de 1 unidade']
    d = ImageDraw.Draw(c)
    y = 360
    for it in items:
        d.ellipse((84 * S, (y + 12) * S, 104 * S, (y + 32) * S), fill=Y)
        d.text((124 * S, y * S), it, font=F('Medium', 29), fill=WHITE)
        y += 62
    # pergunta
    d.rounded_rectangle((1010 * S, 150 * S, 1520 * S, 640 * S), radius=28 * S, fill=Y)
    q = ['No kit de fim', 'de ano, a pessoa', 'vai poder escolher', 'a própria puffer,', 'o corta-vento ou', 'o moletom?']
    yy = 215
    for l in q:
        d.text((1265 * S, yy * S), l, font=F('Bold', 40), fill=(10, 25, 90), anchor='mm')
        yy += 62
    pill(c, 1010, 675, 'Conheça mais em temgrupo.com.br', size=26, bg=(255, 255, 255), fg=(10, 25, 90))
    return c

pages = [s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8()]
rgb = [p.convert('RGB') for p in pages]
for i, p in enumerate(rgb, 1):
    p.save(f'{OUT}/ppai_carrossel_p{i:02d}.png', dpi=(300, 300))
rgb[0].save(f'{OUT}/ppai_carrossel.pdf', save_all=True, append_images=rgb[1:], resolution=300)
t = 560; gap = 24
cols = 4; rows = 2
th = int(t * 836 / 1600)
cs = Image.new('RGB', (gap + cols * (t + gap), gap + rows * (th + gap)), (235, 236, 242))
for i, p in enumerate(rgb):
    cs.paste(p.resize((t, th), Image.LANCZOS), (gap + (i % cols) * (t + gap), gap + (i // cols) * (th + gap)))
cs.save(f'{OUT}/ppai_carrossel_folha_contato.png')
bad = [l for l, bb in LOG if bb[0] < 0 or bb[1] < 0 or bb[2] > W or bb[3] > H]
print('fora do slide:', bad)
print('ok', rgb[0].size)
