import sys
sys.path.insert(0, '/workspace/brand')
from texto_caixa import Caixas
from PIL import Image, ImageDraw, ImageFont, ImageStat

W, H = 1600, 836
AZ = (0x34, 0x43, 0xB5)
AM = (255, 214, 0)
M = '/usr/share/fonts/truetype/sand-box/google/Montserrat/Montserrat-VariableFont_wght.ttf'
BLUE_TOP, BLUE_BOT, STRIPE = 560, 512, 18
X0, GAP_DIAG, TOP_M, BOT_M, LOGO_W = 52, 26, 40, 42, 220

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
    nw, nh = ph.size
    cw, ch = canvas.size
    if oy > 0:
        canvas.paste(ph.crop((0, 0, nw, 1)).resize((nw, oy), Image.Resampling.NEAREST), (0, 0))
    if oy + nh < ch:
        canvas.paste(ph.crop((0, nh - 1, nw, nh)).resize((nw, ch - (oy + nh)), Image.Resampling.NEAREST), (0, oy + nh))
    if ox > 0:
        canvas.paste(canvas.crop((ox, 0, ox + 1, ch)).resize((ox, ch), Image.Resampling.NEAREST), (0, 0))
    if ox + nw < cw:
        canvas.paste(canvas.crop((ox + nw - 1, 0, ox + nw, ch)).resize((cw - (ox + nw), ch), Image.Resampling.NEAREST), (ox + nw, 0))
    return canvas

def painel_foto(im, fotos, modo='contain', fundo=None, gap=14, anchor='center'):
    """Coloca uma ou mais fotos lado a lado na área à direita da listra."""
    x_vis = BLUE_TOP + STRIPE
    box_w, box_h = W - x_vis, H
    if isinstance(fotos, str):
        fotos = [fotos]
    n = len(fotos)
    cw = (box_w - gap * (n - 1)) // n
    area = Image.new('RGB', (box_w, box_h), (240, 240, 240))
    if fundo == 'blur':
        from PIL import ImageFilter, ImageEnhance
        b0 = Image.open(fotos[0]).convert('RGB') if isinstance(fotos[0], str) else fotos[0].convert('RGB')
        sb = max(box_w / b0.width, box_h / b0.height)
        bg = b0.resize((int(b0.width * sb) + 1, int(b0.height * sb) + 1), Image.LANCZOS)
        l = (bg.width - box_w) // 2; t = (bg.height - box_h) // 2
        bg = bg.crop((l, t, l + box_w, t + box_h)).filter(ImageFilter.GaussianBlur(40))
        area = ImageEnhance.Brightness(bg).enhance(0.92)
        fundo = None
        blur = True
    else:
        blur = False
    for i, f in enumerate(fotos):
        ph0 = Image.open(f).convert('RGB') if isinstance(f, str) else f.convert('RGB')
        if modo == 'cover':
            s = max(cw / ph0.width, box_h / ph0.height)
        elif modo == 'altura':
            s = box_h / ph0.height
        else:
            s = min(cw / ph0.width, box_h / ph0.height)
        nw, nh = int(ph0.width * s), int(ph0.height * s)
        ph = ph0.resize((nw, nh), Image.LANCZOS)
        if modo in ('cover', 'altura'):
            l = 0 if anchor == 'left' else max(0, (nw - cw) // 2); t = max(0, (nh - box_h) // 2)
            ph = ph.crop((l, t, l + cw, t + box_h))
            nw, nh = ph.size
        ox = 0 if anchor == 'left' else (cw - nw) // 2
        oy = (box_h - nh) // 2
        if blur:
            x = i * (cw + gap)
            area.paste(ph, (x + ox, oy))
            continue
        cell = Image.new('RGB', (cw, box_h), fundo if fundo else tuple(int(c) for c in ImageStat.Stat(ph.crop((0, 0, 20, 20))).mean))
        cell.paste(ph, (ox, oy))
        if modo not in ('cover', 'altura') and not fundo:
            cell = estender_bordas(cell, ph, ox, oy)
        area.paste(cell, (i * (cw + gap), 0))
    im.paste(area, (x_vis, 0))
    return im

def base():
    im = Image.new('RGB', (W, H), 'white')
    return im

def faixa(im):
    d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (BLUE_TOP, 0), (BLUE_BOT, H), (0, H)], fill=AZ)
    d.polygon([(BLUE_TOP, 0), (BLUE_TOP + STRIPE, 0), (BLUE_BOT + STRIPE, H), (BLUE_BOT, H)], fill='white')
    logo = Image.open('/workspace/brand/logo_tm_branca.png').convert('RGBA')
    logo = logo.resize((LOGO_W, int(logo.height * LOGO_W / logo.width)), Image.LANCZOS)
    im.paste(logo, (X0, TOP_M), logo)
    return logo.height

def arte(saida, fotos, kicker, head, sub, foot, credito=None, modo='contain', fundo=None, head_size=60, sub_size=33, gap=14, play=False, anchor='center'):
    im = base()
    painel_foto(im, fotos, modo=modo, fundo=fundo, gap=gap, anchor=anchor)
    logo_h = faixa(im)
    d = ImageDraw.Draw(im)
    x1 = int(blue_right(H - BOT_M) - GAP_DIAG)
    cx = Caixas(W, H)
    cx.reservar((X0, TOP_M, X0 + LOGO_W, TOP_M + logo_h), 'logo')
    def medida(txt, fonte, size, lh, mn):
        return Caixas(W, H).texto(d, txt, fonte, size, (X0, 0, x1, H), 'white', lh=lh, min_size=mn, draw=False)
    kh = medida(kicker, F('Bold'), 28, 1.15, 18)
    hh = medida(head, F('ExtraBold'), head_size, 1.12, 36)
    sh = medida(sub, F('Medium'), sub_size, 1.28, 20) if sub else 0
    fh = medida(foot, F('SemiBold'), 22, 1.28, 14) if foot else 0
    BAR_H, RULE_H, BAR_GAP = 5, 3, 8
    used = logo_h + kh + BAR_H + BAR_GAP + hh + sh + (RULE_H if foot else 0) + fh
    flex = (H - TOP_M - BOT_M) - used
    pesos = [1.0, 0.95, 0.85, 1.1, 1.1] if foot else [1.0, 0.95, 0.85]
    if not sub:
        pesos = pesos[:2] + pesos[3:]
    soma = sum(pesos)
    gaps = [int(round(flex * p / soma)) for p in pesos]
    gaps[-1] += flex - sum(gaps)
    gi = iter(gaps)
    y = TOP_M + logo_h + next(gi)
    y = cx.texto(d, kicker, F('Bold'), 28, (X0, y, x1, y + kh + 4), AM, lh=1.15, min_size=18)
    kw = d.textbbox((0, 0), kicker, font=F('Bold')(28))[2]
    d.rectangle((X0, y + BAR_GAP, X0 + kw, y + BAR_GAP + BAR_H), fill=AM)
    y = y + BAR_GAP + BAR_H + next(gi)
    y = cx.texto(d, head, F('ExtraBold'), head_size, (X0, y, x1, y + hh + 8), 'white', lh=1.12, min_size=36)
    if sub:
        y = y + next(gi)
        y = cx.texto(d, sub, F('Medium'), sub_size, (X0, y, x1, y + sh + 8), 'white', lh=1.28, min_size=20)
    if foot:
        y = y + next(gi)
        rule_w = int((x1 - X0) * 0.70)
        d.rectangle((X0, y, X0 + rule_w, y + RULE_H), fill=AM)
        y = y + RULE_H + next(gi)
        cx.texto(d, foot, F('SemiBold'), 22, (X0, y, x1, H - BOT_M + 4), 'white', lh=1.28, min_size=14)
    if credito:
        f = F('Medium')(20)
        tw = d.textbbox((0, 0), credito, font=f)[2]
        d.rectangle((W - tw - 36, H - 46, W, H), fill=(0, 0, 0))
        cx.texto(d, credito, F('Medium'), 20, (W - tw - 20, H - 38, W - 8, H - 8), 'white', min_size=14)
    if play:
        # botão de play discreto no centro da área de foto
        x_vis = BLUE_TOP + STRIPE
        cxp, cyp, r = W - 120, H - 130, 56
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        od.ellipse((cxp - r, cyp - r, cxp + r, cyp + r), fill=(52, 67, 181, 225), outline=(255, 255, 255, 255), width=6)
        od.polygon([(cxp - 20, cyp - 32), (cxp - 20, cyp + 32), (cxp + 34, cyp)], fill=(255, 255, 255, 255))
        im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
    print(saida, cx.checar(saida))
    im.save(saida + '.png', dpi=(300, 300))
    im.save(saida + '.pdf', resolution=300)
    return im
