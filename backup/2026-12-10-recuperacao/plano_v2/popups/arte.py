import sys; sys.path.insert(0,'/workspace/brand')
from texto_caixa import Caixas
from PIL import Image, ImageDraw, ImageFont
W,H=1600,836; AZ=(0x34,0x43,0xB5); AM=(255,214,0)
M='/usr/share/fonts/truetype/sand-box/google/Montserrat/Montserrat-VariableFont_wght.ttf'
def F(w):
    def f(s):
        ft=ImageFont.truetype(M,s)
        try: ft.set_variation_by_name(w)
        except Exception: pass
        return ft
    return f
im=Image.new('RGB',(W,H),AZ)
d=ImageDraw.Draw(im)
d.polygon([(700,0),(W,0),(W,H),(580,H)],fill=(0x1E,0x2A,0x7A))
d.polygon([(700,0),(722,0),(602,H),(580,H)],fill='white')
logo=Image.open('/workspace/brand/logo_tm_branca.png').convert('RGBA'); lw=230; logo=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
im.paste(logo,(64,56),logo); d=ImageDraw.Draw(im)
cx=Caixas(W,H); cx.reservar((64,56,64+lw,56+logo.height),'logo')
# Bold (não ExtraBold): ExtraBold tem bearing negativo e falha no Caixas
y=cx.texto(d,'CURIOSIDADE · LOJA OFICIAL',F('Bold'),22,(64,200,520,238),AM,min_size=14)
y=cx.texto(d,'Loja abriu antes do show.',F('Bold'),44,(64,255,500,480),'white',lh=1.2,min_size=24)
cx.texto(d,'Zayn e BTS em SP: duas pop-ups, duas lições pra evento.',F('Medium'),24,(64,y+20,480,y+150),'white',lh=1.25,min_size=14)
cx.texto(d,'ZAYN',F('Bold'),60,(780,200,1520,280),AM,min_size=32)
cx.texto(d,'Galeria do Rock · antes do show 10/10',F('Medium'),24,(780,295,1520,370),'white',lh=1.2,min_size=14)
cx.texto(d,'BTS',F('Bold'),60,(780,450,1520,530),AM,min_size=32)
cx.texto(d,'MIS Experience · 22/10 a 22/11 · hora marcada',F('Medium'),24,(780,545,1520,640),'white',lh=1.2,min_size=14)
print(cx.checar('popups'))
im.save('/workspace/plano_v2/popups/arte_post.png',dpi=(300,300))
im.save('/workspace/plano_v2/popups/arte_post.pdf',resolution=300)
print('popups ok', im.size)
