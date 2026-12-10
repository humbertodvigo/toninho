import sys; sys.path.insert(0,'/workspace/brand')
from texto_caixa import Caixas
from PIL import Image, ImageDraw, ImageFont, ImageOps
W,H=1600,836; AZ=(0x34,0x43,0xB5); AM=(255,214,0)
M='/usr/share/fonts/truetype/sand-box/google/Montserrat/Montserrat-VariableFont_wght.ttf'
def F(w):
    def f(s):
        ft=ImageFont.truetype(M,s)
        try: ft.set_variation_by_name(w)
        except Exception: pass
        return ft
    return f

im=Image.new('RGB',(W,H),(245,246,250))
d=ImageDraw.Draw(im)
d.rectangle((0,0,500,H),fill=AZ)
logo=Image.open('/workspace/brand/logo_tm_branca.png').convert('RGBA'); lw=190; logo=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
ly=H-logo.height-28
im.paste(logo,(36,ly),logo); d=ImageDraw.Draw(im)
cx=Caixas(W,H); cx.reservar((36,ly,36+lw,ly+logo.height),'logo')
d.rounded_rectangle((36,44,200,82),radius=6,fill='white')
cx.texto(d,'FIM DE ANO',F('Bold'),18,(44,50,192,76),AZ,min_size=12)
y=cx.texto(d,'6 ideias de brindes diferenciados',F('ExtraBold'),40,(36,110,475,270),'white',lh=1.15,min_size=24)
cx.texto(d,'que o time usa depois das festas.',F('Medium'),24,(36,y+14,475,y+80),AM,lh=1.25,min_size=16)
cx.texto(d,'Do catálogo T&M. Pense no uso, não só na embalagem.',F('Medium'),20,(36,y+100,475,y+190),'white',lh=1.3,min_size=14)
# site above logo to avoid overlap
cx.texto(d,'temgrupo.com.br',F('Medium'),18,(36,ly-40,380,ly-12),'white',min_size=12)

items=[
 ('1','Copo térmico 800 ml','fotos/copo-termico-800-ml-x09242.jpg'),
 ('2','Guarda-chuva automático','fotos/guarda-chuva-automatico-em-poliester-190t-com-pega-de-madeira-s99116.jpg'),
 ('3','Kit churrasco 9 peças','fotos/kit-churrasco-9-pecas-com-estojo-x09018.jpg'),
 ('4','Kit vinho bambu','fotos/kit-vinho-com-saca-rolhas-de-bambu-em-caixa-de-presente-akv0200p.jpg'),
 ('5','Caixa de som Bluetooth','fotos/caixa-de-som-bluetooth-tws-com-luzes-led-x08003.jpg'),
 ('6','Luminária de mesa','fotos/luminaria-de-mesa-portatil-em-abs-65-reciclado-com-140-lumen-s97141.jpg'),
]
x0,y0=530,28
cw,ch=340,380
gapx,gapy=18,14
for i,(num,label,path) in enumerate(items):
    col=i%3; row=i//3
    x=x0+col*(cw+gapx); y=y0+row*(ch+gapy)
    d.rounded_rectangle((x,y,x+cw,y+ch),radius=14,fill='white')
    ph=Image.open('/workspace/plano_v2/ideias_brindes/'+path).convert('RGB')
    box_w,box_h=cw-28,ch-96
    ph=ImageOps.contain(ph,(box_w,box_h),Image.LANCZOS)
    pad=Image.new('RGB',(box_w,box_h),'white')
    pad.paste(ph,((box_w-ph.width)//2,(box_h-ph.height)//2))
    im.paste(pad,(x+14,y+14))
    d=ImageDraw.Draw(im)
    d.ellipse((x+16,y+16,x+52,y+52),fill=AZ)
    nf=F('Bold')(18)
    bb=d.textbbox((0,0),num,font=nf)
    nw,nh=bb[2]-bb[0],bb[3]-bb[1]
    d.text((x+16+(36-nw)//2, y+16+(36-nh)//2 - 2), num, font=nf, fill='white')
    cx.texto(d,label,F('SemiBold'),18,(x+16,y+ch-72,x+cw-16,y+ch-16),AZ,lh=1.15,min_size=12)

cr='Foto ilustrativa: catálogo T&M'
f=F('Medium')(15); tw=d.textbbox((0,0),cr,font=f)[2]
d.rectangle((W-tw-24,H-30,W,H),fill=(0,0,0))
cx.texto(d,cr,F('Medium'),15,(W-tw-14,H-26,W-4,H-4),'white',min_size=11)
print(cx.checar('ideias'))
im.save('/workspace/plano_v2/ideias_brindes/arte_post.png',dpi=(300,300))
im.save('/workspace/plano_v2/ideias_brindes/arte_post.pdf',resolution=300)
print('ideias ok', im.size)
