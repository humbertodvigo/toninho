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
im=Image.new('RGB',(W,H),'white')
# foto: kit generico T&M
ph=Image.open('/workspace/banco_imagens/temgrupo/kits/site-kits-corporativos-webp.webp').convert('RGB')
pw=1060; s=max(pw/ph.width,H/ph.height); ph=ph.resize((int(ph.width*s),int(ph.height*s)),Image.LANCZOS)
# center crop
l=max(0,(ph.width-pw)//2); t=max(0,(ph.height-H)//2)
ph=ph.crop((l,t,l+pw,t+H)); im.paste(ph,(W-pw,0))
d=ImageDraw.Draw(im)
d.polygon([(0,0),(700,0),(580,H),(0,H)],fill=AZ)
d.polygon([(700,0),(722,0),(602,H),(580,H)],fill='white')
logo=Image.open('/workspace/brand/logo_tm_branca.png').convert('RGBA'); lw=230; logo=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
im.paste(logo,(64,56),logo); d=ImageDraw.Draw(im)
cx=Caixas(W,H); cx.reservar((64,56,64+lw,56+logo.height),'logo')
y=cx.texto(d,'PESQUISA PLUXEE',F('Bold'),26,(64,190,560,230),AM,min_size=18)
y=cx.texto(d,'49% sem presente no fim de ano. E o conselho é começar pela mensagem.',F('ExtraBold'),48,(64,250,540,560),'white',lh=1.15,min_size=28)
cx.texto(d,'Comece pela mensagem, não pelo catálogo.',F('Medium'),28,(64,y+28,520,y+120),'white',lh=1.25,min_size=18)
cr='Foto ilustrativa: produção T&M'
f=F('Medium')(20); tw=d.textbbox((0,0),cr,font=f)[2]
d.rectangle((W-tw-36,H-46,W,H),fill=(0,0,0)); cx.texto(d,cr,F('Medium'),20,(W-tw-20,H-38,W-8,H-8),'white',min_size=14)
print(cx.checar('pluxee'))
im.save('/workspace/plano_v2/pluxee/arte_post.png',dpi=(300,300))
im.save('/workspace/plano_v2/pluxee/arte_post.pdf',resolution=300)
print('pluxee ok', im.size)
