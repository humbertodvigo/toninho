"""Gera slides 1080x1350 no formato twitter branco.
Lê perfil.json ({"nome": "...", "arroba": "@..."}) e avatar.png da pasta de trabalho; as fontes ficam em fonts/ ao lado deste script.
Uso: python3 render.py slides.json saida/
slides.json: lista de {"layout": "texto"|"imagem"|"fechamento", "html": "...", "imagem": "caminho opcional"}
Negrito com <b>, quebras de parágrafo com linha em branco (\n\n), quebra simples com \n.
"""
import json, sys, os, base64, html as H
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE = Path(__file__).parent
F = BASE / "fonts/lato/package/files"
FP = BASE / "fonts/poppins/package/files"
def b64(p): return base64.b64encode(Path(p).read_bytes()).decode()
PF = json.loads((Path.cwd()/"perfil.json").read_text())
AV = b64(Path.cwd() / "avatar.png")
CSS = f"""
@font-face{{font-family:Lato;font-weight:400;src:url(data:font/woff2;base64,{b64(F/'lato-latin-400-normal.woff2')})}}
@font-face{{font-family:Lato;font-weight:700;src:url(data:font/woff2;base64,{b64(F/'lato-latin-700-normal.woff2')})}}
@font-face{{font-family:Poppins;font-weight:400;src:url(data:font/woff2;base64,{b64(FP/'poppins-latin-400-normal.woff2')})}}
@font-face{{font-family:Poppins;font-weight:600;src:url(data:font/woff2;base64,{b64(FP/'poppins-latin-600-normal.woff2')})}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#fff;color:#111;overflow:hidden}}
.wrap{{position:absolute;left:110px;right:170px;top:108px;bottom:60px;display:flex;flex-direction:column}}
.wrap.imagem{{right:85px;bottom:28px}}
.wrap.fechamento{{left:92px;right:95px;top:290px}}
.head{{display:flex;align-items:center;gap:26px;margin-bottom:50px}}
.head img{{width:120px;height:120px;border-radius:50%}}
.name{{font-family:Poppins;font-weight:600;font-size:46px;line-height:1.15;color:#111}}
.at{{font-family:Poppins;font-weight:400;font-size:40px;line-height:1.15;color:#8a8a8a;margin-top:2px}}
.fechamento .head{{gap:32px;margin-bottom:46px}}
.fechamento .head img{{width:150px;height:150px}} .fechamento .name{{font-size:58px}} .fechamento .at{{font-size:48px}}
.txt{{font-family:Lato;font-weight:400;font-size:49px;line-height:60px;letter-spacing:-1px}}
.fechamento .txt{{font-size:60px;line-height:75px;letter-spacing:-1.6px}}
.txt p+p,.txt p+.p,.txt .p+p,.txt .p+.p{{margin-top:60px}}
.txt b{{font-weight:700}}
.wrap.largo{{right:100px}}
.ck{{display:flex;gap:22px;align-items:flex-start;margin-top:16px}}
.ck:first-child{{margin-top:0}}
.cb{{flex:0 0 36px;height:36px;border:4px solid #111;border-radius:8px;margin-top:11px}}
.pic{{margin-top:auto;border-radius:32px;overflow:hidden;flex:0 0 auto;margin-left:-24px}}
.pic.auto{{margin-top:48px;flex:1 1 0;min-height:0}}
.pic img{{width:100%;height:100%;object-fit:cover;display:block}}
.ph{{margin-top:auto;height:460px;border-radius:32px;border:4px dashed #ccc;display:flex;align-items:center;justify-content:center;font-family:Lato;font-size:34px;color:#aaa;margin-left:-24px}}
"""
def para(t):
    t = t.replace("-", "‑").replace(" →", "\u00a0→")  # evita quebra em palavras com hífen
    out=[]
    for p in t.split("\n\n"):
        ls=p.split("\n")
        if all(l.startswith("[] ") for l in ls):
            out.append("<p>"+"".join(f'<div class="ck"><span class="cb"></span><span>{l[3:]}</span></div>' for l in ls)+"</p>")
        else: out.append(f"<p>{p.replace(chr(10),'<br>')}</p>")
    return "".join(out).replace("<p><div","<div class=\"p\"><div").replace("</div></p>","</div></div>")
def page(s):
    lay = s.get("layout","texto")
    pic = ""
    if lay == "imagem":
        if s.get("imagem") and os.path.exists(s["imagem"]):
            st = f'height:{s["altura"]}px' if s.get("altura") else ''
            cls = "pic" if s.get("altura") else "pic auto"
            pic = f'<div class="{cls}" style="{st}"><img style="object-position:{s.get("pos","center")}" src="data:image/jpeg;base64,{b64(s["imagem"])}"></div>'
        else:
            pic = '<div class="ph">imagem aqui</div>'
    return f"""<html><head><style>{CSS}</style></head><body><div class="wrap {lay}{" largo" if s.get("largo") else ""}">
<div class="head"><img src="data:image/png;base64,{AV}"><div><div class="name">{PF["nome"]}</div><div class="at">{PF["arroba"]}</div></div></div>
<div class="txt">{para(s['html'])}</div>{pic}</div></body></html>"""
slides = json.loads(Path(sys.argv[1]).read_text())
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1350})
    for i, s in enumerate(slides, 1):
        pg.set_content(page(s)); pg.wait_for_timeout(150)
        tb=pg.evaluate("document.querySelector('.txt').getBoundingClientRect().bottom")
        ph=pg.evaluate("(()=>{const e=document.querySelector('.pic');return e?e.getBoundingClientRect().height:null})()")
        pt=pg.evaluate("(()=>{const e=document.querySelector('.pic');return e?e.getBoundingClientRect().top:null})()")
        if tb>1295 or (ph is not None and (ph<330 or pt-tb<34)): print(f"  AVISO slide {i}: texto até {tb:.0f}, foto h={ph} gap={None if pt is None else round(pt-tb)}")
        pg.screenshot(path=str(out/f"slide-{i:02d}.png"))
    b.close()
print("ok", len(slides))
