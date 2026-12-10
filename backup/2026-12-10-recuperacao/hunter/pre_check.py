#!/usr/bin/env python3
"""Pre-checagem mecânica das rotinas do Hunter (sem IA, sem rede).
Uso: pre_check.py fluxo|respostas [--marcar] [--agora "AAAA-MM-DD HH:MM"]
Imprime "NADA" (única linha) quando a rotina deve encerrar; motivo vai para stderr."""
import csv, json, os, re, sys, unicodedata
from datetime import datetime, timedelta

BASE = "/workspace/hunter"
ESTADO = os.path.join(BASE, "estado_checagem.json")
CAP = 20
INTERVALO = {"fluxo": timedelta(hours=5), "respostas": timedelta(hours=4)}
MAX_NOMES_LINHA = 12

def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z ]", "", s.lower()).split()

def chave(nome):
    p = norm(nome)
    return (p[0], p[-1]) if p else ("", "")

def parse_dt(s):
    s = (s or "").strip()
    for f in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M",
              "%Y-%m-%d", "%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M", "%d/%m/%Y", "%d/%m/%y %H:%M"):
        try:
            return datetime.strptime(s[:19] if "T" in s else s, f)
        except ValueError:
            pass
    try:
        d = datetime.fromisoformat(s)
        return d.replace(tzinfo=None)
    except ValueError:
        return None

def ler_csv(nome):
    p = os.path.join(BASE, nome)
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))

STATUS_NOVO = re.compile(r"^\s*(enviad|n[aã]o\b|pendente|erro|pulad|falh|aguard|a enviar)", re.I)

def ler_envios():
    """Retorna lista de dicts: nome, tipo, status, obs, dt. Suporta os dois formatos."""
    linhas = ler_csv("envios_log.csv")
    out = []
    for r in linhas[1:]:
        if len(r) < 4 or not r[0].strip():
            continue
        r = r + [""] * (6 - len(r))
        dt = parse_dt(r[3])
        if dt is None:  # procura data em qualquer coluna
            for c in r:
                dt = parse_dt(c)
                if dt:
                    break
        if STATUS_NOVO.match(r[4]):  # Nome,Empresa,tipo,data,status
            tipo, status, obs, novo = r[2], r[4], ",".join(r[5:]), True
        else:                         # nome,empresa,status,data,observacao
            tipo, status, obs, novo = r[2], r[2], ",".join(r[4:]), False
        out.append(dict(nome=r[0].strip(), tipo=tipo.lower(), status=status.lower(), obs=obs.lower(), dt=dt, novo=novo))
    return out

ACAO = re.compile(r"convite|mensagem|personalizada|coment|^d7|^d14|agradecimento|enviad", re.I)
NAO_ENV = re.compile(r"pulad|erro|^n[aã]o|retirad|removid|respond|aceit|liberad|_anterior", re.I)

def enviado(e):
    s = e["status"]
    if e["novo"]:
        return s.startswith("enviad") or s.startswith("pendente")
    # formato antigo: coluna 3 é status OU o tipo da ação registrada (= enviada)
    return bool(ACAO.search(s)) and not NAO_ENV.search(s)

def eh_convite(e):
    return "convite" in e["tipo"] and "retirad" not in e["tipo"]

def convite_pendente(e):
    return eh_convite(e) and (enviado(e) or "pendente_anterior" in e["tipo"])

def desfecho(e):
    t = e["tipo"] + " " + e["status"]
    return any(k in t for k in ("aceit", "respond", "removid", "retirad", "saiu_do_fluxo"))

def nomes_csv(arq):
    return {chave(r[0]) for r in ler_csv(arq)[1:] if r and r[0].strip()}

def nomes_respostas():
    rows = ler_csv("respostas.csv")[1:]
    vistos, ordem = set(), []
    for r in rows:
        if r and r[0].strip() and chave(r[0]) not in vistos:
            vistos.add(chave(r[0])); ordem.append(r[0].strip())
    return vistos, ordem

def estado():
    try:
        with open(ESTADO, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}

def no_horario(agora):
    d, h = agora.weekday(), agora.hour + agora.minute / 60
    if d <= 4:
        return 8 <= h < 19
    if d == 5:
        return 8 <= h < 12
    return False

def nada(motivo):
    print("NADA")
    print("motivo: " + motivo, file=sys.stderr)
    sys.exit(0)

def linhas_nomes(rotulo, nomes):
    if not nomes:
        return [f"{rotulo}: nenhum"]
    out = [f"{rotulo} ({len(nomes)}):"]
    for i in range(0, min(len(nomes), MAX_NOMES_LINHA * 4), MAX_NOMES_LINHA):
        out.append("  " + ", ".join(nomes[i:i + MAX_NOMES_LINHA]))
    if len(nomes) > MAX_NOMES_LINHA * 4:
        out.append(f"  ... +{len(nomes) - MAX_NOMES_LINHA * 4}")
    return out

def ultima_checagem(est, modo):
    v = est.get(modo)
    return parse_dt(v) if isinstance(v, str) else None

def main():
    args = sys.argv[1:]
    agora = None
    if "--agora" in args:
        i = args.index("--agora"); agora = parse_dt(args[i + 1]); del args[i:i + 2]
        if agora is None:
            sys.exit("data inválida em --agora")
    marcar = "--marcar" in args
    args = [a for a in args if a != "--marcar"]
    if not args or args[0] not in ("fluxo", "respostas"):
        sys.exit(__doc__)
    modo = args[0]
    agora = agora or datetime.now()  # relógio da box está em America/Sao_Paulo

    if marcar:
        est = estado(); est[modo] = agora.isoformat(timespec="minutes")
        tmp = ESTADO + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(est, f, ensure_ascii=False, indent=1)
        os.replace(tmp, ESTADO)
        print(f"marcado {modo} = {est[modo]}")
        return

    if not no_horario(agora):
        nada(f"fora do horário ({agora:%a %d/%m %H:%M})")

    envios = ler_envios()
    removidos = nomes_csv("removidos.csv")
    resp_set, resp_ordem = nomes_respostas()
    ult = ultima_checagem(estado(), modo)
    recente = ult is not None and timedelta(0) <= agora - ult < INTERVALO[modo]

    if modo == "respostas":
        if recente:
            nada(f"última checagem respostas {ult:%d/%m %H:%M} (< 4h)")
        vistos, aguardando = set(), []
        for e in envios:
            k = chave(e["nome"])
            if enviado(e) and k not in vistos and k not in resp_set and k not in removidos:
                vistos.add(k); aguardando.append(e["nome"])
        out = ["CHECAR CAIXA DE ENTRADA"]
        out += linhas_nomes("Sem resposta registrada (do log)", aguardando[::-1])
        out += linhas_nomes("Já registrados em respostas.csv (não reportar de novo)", resp_ordem)
        print("\n".join(out[:40]))
        return

    # modo fluxo
    hoje = agora.date()
    n_hoje = sum(1 for e in envios if e["dt"] and e["dt"].date() == hoje and enviado(e))
    restante = max(0, CAP - n_hoje)
    # convites pendentes
    ultimo_desfecho = {}
    for e in envios:
        if desfecho(e):
            k = chave(e["nome"]); d = e["dt"] or datetime.min
            ultimo_desfecho[k] = max(ultimo_desfecho.get(k, datetime.min), d)
    pend, vistos = [], set()
    for e in envios:
        if not convite_pendente(e):
            continue
        k = chave(e["nome"])
        if k in vistos or k in removidos or k in resp_set:
            continue
        if k in ultimo_desfecho and ultimo_desfecho[k] >= (e["dt"] or datetime.min):
            continue
        vistos.add(k); pend.append(e["nome"])
    # ações aprovadas ainda não enviadas
    # marcação explícita no status (formato novo), ex.: "aprovada; aguardando envio"
    aprov = [e["nome"] for e in envios if e["novo"]
             and re.search(r"aguard|a enviar|pendente.{0,3}envio", e["status"]) and not enviado(e)
             and not re.search(r"enviad|^n[aã]o", e["status"])]

    if recente and not aprov:
        nada(f"última checagem fluxo {ult:%d/%m %H:%M} (< 5h) e nenhuma ação aprovada pendente")
    if restante == 0 and not pend:
        nada("cap de 20 atingido e nenhum convite pendente")

    out = [f"ENVIOS HOJE: {n_hoje}/{CAP} (restam {restante})"]
    out += linhas_nomes("CONVITES PENDENTES - checar aceite (1 varredura: convites enviados + conexões recentes)", pend)
    out += linhas_nomes("AÇÕES APROVADAS NÃO ENVIADAS", aprov)
    out.append("LEMBRETE: D7, D14 e novos D0 PAUSADOS (não listar devidos)")
    print("\n".join(out[:40]))

if __name__ == "__main__":
    main()
