#!/usr/bin/env python3
"""Pesquisador: tarefas mecânicas (sem IA). Ver README.md.
Códigos de saída: 0 ok; 1 falha parcial/algo morto; 2 uso inválido/recusado; 3 nada encontrado."""
import argparse, datetime, json, os, re, sys, unicodedata, urllib.request, urllib.error, socket
from urllib.parse import urlparse, urlunparse, parse_qsl, urlencode, unquote
from zoneinfo import ZoneInfo

REF = os.environ.get("PESQ_REF", "/workspace/referencias")
LOGS = os.environ.get("PESQ_LOGS", "/workspace/logs-bots/pesquisador")
TZ = ZoneInfo("America/Sao_Paulo")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
SEGREDO = re.compile(r"sk-[A-Za-z0-9]|password|senha\s*[:=]|token\s*=|bearer\s|api[_-]?key|secret\s*=|ghp_|xox[bp]-|AKIA[0-9A-Z]{12}", re.I)
IMG_EXT = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".avif", ".svg", ".bmp"}
CT_EXT = {"image/jpeg": ".jpg", "image/png": ".png", "image/gif": ".gif", "image/webp": ".webp",
          "image/avif": ".avif", "image/svg+xml": ".svg", "image/bmp": ".bmp"}

def agora(): return datetime.datetime.now(TZ)

def cmd_log(a):
    t = " ".join(a.texto).strip()
    if not t: print("ERRO: texto vazio"); return 2
    if SEGREDO.search(t): print("RECUSADO: texto parece conter senha/token/chave"); return 2
    os.makedirs(LOGS, exist_ok=True)
    n = agora(); p = os.path.join(LOGS, n.strftime("%Y-%m-%d") + ".md")
    with open(p, "a", encoding="utf-8") as f: f.write(f"- {n:%H:%M} {t}\n")
    print(f"OK {p}"); return 0

def nome_seguro(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[^A-Za-z0-9._-]+", "-", s).strip("-.")
    return s[:80] or "img"

def cmd_imagens(a):
    pasta = nome_seguro(a.pasta)
    d = os.path.join(REF, "imagens", pasta); os.makedirs(d, exist_ok=True)
    ok, falha, linhas = [], [], []
    for u in a.urls:
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=a.timeout)
            ct = (r.headers.get("Content-Type") or "").split(";")[0].strip().lower()
            dados = r.read(25 * 1024 * 1024)
            base = os.path.basename(unquote(urlparse(u).path)) or "img"
            raiz, ext = os.path.splitext(base); ext = ext.lower()
            if not ct.startswith("image/") and ext not in IMG_EXT:
                falha.append(f"{u} (não é imagem: {ct or '?'})"); continue
            if ext not in IMG_EXT: ext = CT_EXT.get(ct, ".img")
            nome = nome_seguro(raiz) + ext; i = 1
            while os.path.exists(os.path.join(d, nome)):
                nome = f"{nome_seguro(raiz)}-{i}{ext}"; i += 1
            p = os.path.join(d, nome)
            with open(p, "wb") as f: f.write(dados)
            tam = "?"
            try:
                from PIL import Image
                with Image.open(p) as im: tam = f"{im.width}x{im.height}px"
            except ImportError: pass
            except Exception:
                if ext != ".svg":
                    os.remove(p); falha.append(f"{u} (arquivo não abre como imagem)"); continue
            linhas.append(f"- `{nome}` · {tam} · [origem]({u}) · {a.fonte}\n")
            ok.append(f"{nome} ({tam})")
        except Exception as e:
            falha.append(f"{u} ({type(e).__name__}: {e})")
    if linhas:
        with open(os.path.join(d, "FONTES.md"), "a", encoding="utf-8") as f: f.writelines(linhas)
    print(f"Pasta: {d}")
    for x in ok: print("BAIXOU", x)
    for x in falha: print("FALHOU", x)
    return 0 if not falha else (1 if ok else 3)

def checar(u, timeout):
    for metodo in ("HEAD", "GET"):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, method=metodo, headers={"User-Agent": UA}), timeout=timeout)
            return r.status, None
        except urllib.error.HTTPError as e:
            if metodo == "HEAD" and e.code in (403, 405, 400, 501, 404, 429): continue
            return e.code, None
        except urllib.error.URLError as e:
            rs = e.reason
            if isinstance(rs, socket.gaierror): return None, "DNS"
            if isinstance(rs, (socket.timeout, TimeoutError)): return None, "TIMEOUT"
            if metodo == "HEAD": continue
            return None, f"ERRO {rs}"
        except (socket.timeout, TimeoutError):
            if metodo == "HEAD": continue
            return None, "TIMEOUT"
        except Exception as e:
            if metodo == "HEAD": continue
            return None, f"ERRO {e}"
    return None, "ERRO"

def cmd_links(a):
    mortos = 0
    for u in a.urls:
        c, err = checar(u, a.timeout)
        if c in (404, 410) or err == "DNS": st = "MORTO"; mortos += 1
        elif c == 403 or err == "TIMEOUT" or c == 429 or (c and c >= 500) or err: st = "INCERTO"
        else: st = "OK"
        print(f"{st}\t{c or err}\t{u}")
    return 1 if mortos else 0

URL_RE = re.compile(r"https?://[^\s)\]>\"'<`]+")
def norm(u):
    u = u.strip().rstrip(".,;")
    p = urlparse(u if "://" in u else "http://" + u)
    host = p.netloc.lower()
    if host.startswith("www."): host = host[4:]
    q = urlencode([(k, v) for k, v in parse_qsl(p.query) if not k.lower().startswith("utm_")])
    return urlunparse(("", host, unquote(p.path).rstrip("/"), "", q, "")).lstrip("/")

def cmd_novos_links(a):
    vistos = set()
    for raiz, _, fs in os.walk(REF):
        for f in fs:
            if f.endswith(".md"):
                with open(os.path.join(raiz, f), encoding="utf-8", errors="ignore") as h:
                    for m in URL_RE.findall(h.read()): vistos.add(norm(m))
    novos = [u for u in a.urls if norm(u) not in vistos]
    for u in novos: print(u)
    print(f"# {len(novos)} novo(s) de {len(a.urls)}", file=sys.stderr)
    return 0 if novos else 3

def nnome(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)|\[.*?\]", " ", s)
    s = re.sub(r"\b(ltda|me|eireli|s/?a|cia|e|de|da|do|dos|das)\b", " ", s)
    return re.sub(r"[^a-z0-9]", "", s)

GENERICOS = {"gmail.com", "hotmail.com", "outlook.com", "yahoo.com", "yahoo.com.br", "live.com", "bol.com.br", "uol.com.br", "icloud.com", "terra.com.br"}
def dominio(email):
    d = email.split("@")[-1].lower().strip() if email and "@" in email else ""
    return "" if d in GENERICOS else d

def digitos(t):
    d = re.sub(r"\D", "", t or "")
    if d.startswith("55") and len(d) in (12, 13): d = d[2:]
    return d

def wa(tel):
    d = digitos(tel)
    if len(d) == 11 and d[2] == "9": return f"[wa.me/55{d}](https://wa.me/55{d})"
    if len(d) == 10: return f"({d[:2]}) {d[2:6]}-{d[6:]}"
    return tel or ""

def lista_geral(): return os.path.join(REF, "compradores-saldos", "LISTA-GERAL.md")

def cmd_compradores(a):
    try:
        itens = json.load(open(a.arquivo, encoding="utf-8"))
        assert isinstance(itens, list)
    except Exception as e: print(f"ERRO JSON: {e}"); return 2
    txt = open(lista_geral(), encoding="utf-8").read()
    nomes, emails, doms, tels, maxn = set(), set(), set(), set(), 0
    for linha in txt.splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*([^|]+)\|", linha)
        if m: maxn = max(maxn, int(m.group(1))); nomes.add(nnome(m.group(2)))
    for e in re.findall(r"[\w.+-]+@[\w.-]+\.\w+", txt): emails.add(e.lower()); doms.add(dominio(e))
    for h in re.findall(r"https?://(?:www\.)?([^/\s)]+)", txt):
        if not re.search(r"wa\.me|linkedin|b2blue|topanuncio|exa\.ai|guiafacil|google|instagram|facebook", h): doms.add(h.lower())
    for t in re.findall(r"wa\.me/(\d+)|\((\d\d)\)\s*([\d\s-]{8,11})", txt):
        tels.add(digitos(t[0]) if t[0] else digitos(t[1] + t[2]))
    doms.discard("")
    novos, rep = [], []
    for it in itens:
        n = nnome(it.get("nome")); em = (it.get("email") or "").lower(); dm = dominio(em)
        fd = urlparse(it.get("fonte") or "").netloc.lower().removeprefix("www.")
        tl = digitos(it.get("telefone"))
        if (n and n in nomes) or (em and em in emails) or (dm and dm in doms) or (tl and len(tl) >= 10 and tl in tels) or (fd and fd in doms and fd not in ("",)):
            rep.append(it.get("nome"))
        else:
            novos.append(it); nomes.add(n)
    print(json.dumps(novos, ensure_ascii=False, indent=1))
    print("REPETIDOS: " + (", ".join(rep) if rep else "nenhum"))
    if a.gravar and novos:
        try: dt = datetime.date.fromisoformat(a.gravar)
        except ValueError: print("ERRO: --gravar precisa de AAAA-MM-DD"); return 2
        br = dt.strftime("%d/%m/%Y")
        cab = "| # | Empresa | Cidade/UF | O que compra | Tipo de saldo | Contato | Fonte |\n|---|---|---|---|---|---|---|\n"
        rows = []
        for i, it in enumerate(novos, maxn + 1):
            cl = (it.get("classificacao") or "").strip()
            oq = f"**{cl.capitalize()}**: {it.get('o_que_compra','')}" if cl else it.get("o_que_compra", "")
            ct = " · ".join(x for x in [it.get("email") or "e-mail não confirmado", wa(it.get("telefone")) or "telefone não confirmado"] if x)
            f = it.get("fonte") or ""
            fl = f"[fonte]({f})" if f.startswith("http") else (f or "não confirmado")
            cel = lambda s: str(s or "não confirmado").replace("|", "/").replace("\n", " ")
            rows.append(f"| {i} | {cel(it.get('nome'))} | {cel(it.get('cidade_uf'))} | {cel(oq)} | {cel(it.get('tipo_saldo'))} | {cel(ct)} | {fl} |\n")
        dia = os.path.join(REF, "compradores-saldos", f"{dt}.md")
        novo_dia = not os.path.exists(dia)
        with open(dia, "a", encoding="utf-8") as h:
            if novo_dia: h.write(f"# Compradores de saldos têxteis – pesquisa semanal {br} (Grupo T&M)\nSó compradores NOVOS (não repetem a LISTA-GERAL). Nenhum contato foi feito.\n\n")
            h.write(cab); h.writelines(rows)
        with open(lista_geral(), "a", encoding="utf-8") as h:
            h.write(f"\n---\n\n# Pesquisa {br}\nDetalhes em {dt}.md.\n{cab}"); h.writelines(rows)
        print(f"GRAVADO: #{maxn+1} a #{maxn+len(novos)} em {dia} e LISTA-GERAL.md")
    return 0 if novos else 3

def datas(rodada):
    out = []
    if rodada == "merch":
        for f in os.listdir(REF):
            m = re.fullmatch(r"\d+-rodada-(\d{4}-\d\d-\d\d)\.md", f)
            if m: out.append((m.group(1), f))
    else:
        d = os.path.join(REF, "posts-linkedin-diario" if rodada == "linkedin" else "compradores-saldos")
        pat = r"(\d{4}-\d\d-\d\d)\.md" if rodada == "linkedin" else r"(\d{4}-\d\d-\d\d).*\.md"
        for f in os.listdir(d) if os.path.isdir(d) else []:
            m = re.fullmatch(pat, f)
            if m: out.append((m.group(1), f))
    return sorted(out)

def cmd_ultima(a):
    ds = datas(a.rodada)
    if not ds: print("nenhum arquivo"); return 3
    d, f = ds[-1]
    dias = (agora().date() - datetime.date.fromisoformat(d)).days
    print(f"{d} ({dias} dia(s) atrás) {f}"); return 0

def cmd_nova_rodada(a):
    fs = sorted((int(m.group(1)), f) for f in os.listdir(REF) if (m := re.fullmatch(r"(\d+)-rodada-\d{4}-\d\d-\d\d\.md", f)))
    todos = [int(m.group(1)) for f in os.listdir(REF) if (m := re.match(r"(\d+)-", f))]
    hoje = agora().date()
    if fs and fs[-1][1].endswith(f"{hoje}.md"): print(f"JÁ EXISTE {os.path.join(REF, fs[-1][1])}"); return 2
    nn = max(todos or [0]) + 1
    ult_data = re.search(r"(\d{4})-(\d\d)-(\d\d)", fs[-1][1]) if fs else None
    secs = [l.rstrip() for l in open(os.path.join(REF, fs[-1][1]), encoding="utf-8") if l.startswith("## ")] if fs else []
    secs = secs or ["## Uniformes e RH", "## Lojas e brindes em eventos", "## Artistas, marcas e coleções", "## Setor", "## Concorrentes em destaque nesta rodada", "## Performance no LinkedIn", "## Descartados nesta rodada"]
    desde = f"{ult_data.group(3)}/{ult_data.group(2)}/{ult_data.group(1)}" if ult_data else "?"
    corpo = f"# Rodada de referências — {hoje:%d/%m/%Y}\n\nCobertura: novidades desde a rodada de {desde}. Links abertos em {hoje:%d/%m/%Y}.\n\n" + "".join(f"{s}\n\n" for s in secs)
    p = os.path.join(REF, f"{nn:02d}-rodada-{hoje}.md")
    with open(p, "x", encoding="utf-8") as h: h.write(corpo)
    print(p); return 0

def main():
    ap = argparse.ArgumentParser(prog="pesq.py", description="Tarefas mecânicas do Pesquisador")
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("log"); s.add_argument("texto", nargs="+"); s.set_defaults(f=cmd_log)
    s = sp.add_parser("imagens"); s.add_argument("pasta"); s.add_argument("--fonte", required=True); s.add_argument("--timeout", type=float, default=15); s.add_argument("urls", nargs="+"); s.set_defaults(f=cmd_imagens)
    s = sp.add_parser("links"); s.add_argument("--timeout", type=float, default=10); s.add_argument("urls", nargs="+"); s.set_defaults(f=cmd_links)
    s = sp.add_parser("novos-links"); s.add_argument("urls", nargs="+"); s.set_defaults(f=cmd_novos_links)
    s = sp.add_parser("compradores"); s.add_argument("arquivo"); s.add_argument("--gravar", metavar="AAAA-MM-DD"); s.set_defaults(f=cmd_compradores)
    s = sp.add_parser("ultima"); s.add_argument("rodada", choices=["merch", "linkedin", "compradores"]); s.set_defaults(f=cmd_ultima)
    s = sp.add_parser("nova-rodada"); s.add_argument("tipo", choices=["merch"]); s.set_defaults(f=cmd_nova_rodada)
    a = ap.parse_args(); sys.exit(a.f(a))

if __name__ == "__main__": main()
