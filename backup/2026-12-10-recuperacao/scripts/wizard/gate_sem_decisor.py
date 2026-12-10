#!/usr/bin/env python3
"""Portao da rotina "Prospeccao Wizard sem decisor". Sem IA, so le arquivos.
Imprime uma linha: "NADA <motivo>" ou "ENVIAR fila=... ordem=... alvo=... espera_s=N lock=livre|ocupado ...".
Nao altera nenhum arquivo e nao usa segredos."""
import csv, re, os, sys
from datetime import datetime, timedelta

BASE = "/workspace/abordagem"
LOCK = "/workspace/whatsapp/whatsapp.lock"
FERIADOS = "/workspace/scripts/wizard/feriados.txt"   # uma data AAAA-MM-DD por linha (opcional)
LIMITE_DIA = 15
META_RETOMADA = 8
GAP_MIN = 45          # intervalo minimo entre envios ativos (minutos)
GAP_PORTAO = 40       # o envio sai ~5 min depois do inicio da execucao; a rotina espera o resto (espera_s)
LOCK_MIN = 15
EXCLUIDAS = ("santa fe do sul", "santa fé do sul", "mandaguari")
RX = re.compile(r"(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2})")

def agora():
    if len(sys.argv) > 1:  # teste: gate_sem_decisor.py "2026-11-04 15:00"
        return datetime.strptime(sys.argv[1], "%Y-%m-%d %H:%M")
    return datetime.now()

def ler(nome):
    p = os.path.join(BASE, nome)
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def dts(txt):
    return [datetime.strptime(a + " " + b, "%Y-%m-%d %H:%M") for a, b in RX.findall(txt or "")]

def main():
    now = agora()
    if now.weekday() >= 5:
        return "NADA fim de semana"
    if not (8 <= now.hour < 20):
        return "NADA fora do horario 08h-20h"
    if os.path.exists(FERIADOS):
        with open(FERIADOS) as f:
            if now.strftime("%Y-%m-%d") in [l.split("#")[0].strip() for l in f]:
                return "NADA feriado"

    ret = ler("fila_decisor_retomada.csv")
    sem = ler("fila_sem_decisor.csv")
    novos = ler("fila_novos.csv")
    fim = ler("fila_fim_de_ano.csv")

    envios = []  # (datetime, tipo)  tipo: R = retomada, P = outros
    def add(rows, tipo, cols=("enviado_em", "lembrete_em")):
        for r in rows:
            for c in cols:
                for d in dts(r.get(c)):
                    envios.append((d, tipo))
    add(ret, "R"); add(sem, "P"); add(novos, "P"); add(fim, "P")
    p = os.path.join(BASE, "envios_extras.csv")
    if os.path.exists(p):
        for ln in open(p, encoding="utf-8"):
            low = ln.lower()
            if "resposta" in low or "não conta" in low or "nao conta" in low:
                continue
            for d in dts(ln):
                envios.append((d, "R" if "retomada" in low else "P"))

    hoje = [e for e in envios if e[0].date() == now.date()]
    total, nr = len(hoje), sum(1 for e in hoje if e[1] == "R")
    npr = total - nr
    resumo = f"hoje={total}/{LIMITE_DIA} retomadas={nr} prospeccoes={npr}"
    if total >= LIMITE_DIA:
        return f"NADA limite diario atingido ({resumo})"

    ultimo = max((e[0] for e in envios), default=None)
    espera = 0
    if ultimo:
        dif = (now - ultimo).total_seconds() / 60
        if dif < GAP_PORTAO:
            return f"NADA ultimo envio ativo {ultimo:%H:%M} ha {dif:.0f} min, faltam {GAP_PORTAO-dif:.0f} min ({resumo})"
        espera = max(0, int((GAP_MIN - dif) * 60))

    def prox(rows, nome_col):
        for r in rows:
            if (r.get("enviado") or "").strip():
                continue
            alvo = (r.get(nome_col) or "").strip()
            if any(x in alvo.lower() for x in EXCLUIDAS):
                continue
            return r, alvo
        return None, None

    r_ret, a_ret = prox(ret, "nome_whatsapp")
    r_sem, a_sem = prox(sem, "unidade")
    quer_ret = nr < META_RETOMADA and nr <= npr
    ordem = [("fila_decisor_retomada.csv", r_ret, a_ret), ("fila_sem_decisor.csv", r_sem, a_sem)]
    if not quer_ret:
        ordem.reverse()
    for f, r, a in ordem:
        if r:
            break
    else:
        f = None
    if not f:
        r_fim, a_fim = prox(fim, "unidade")
        if r_fim:
            f, r, a = "fila_fim_de_ano.csv", r_fim, a_fim
        else:
            return "NADA filas vazias: avisar o Antonio e pausar a rotina"
    lock = "livre"
    if os.path.exists(LOCK):
        try:
            t = datetime.strptime(open(LOCK).read().strip()[:16], "%Y-%m-%d %H:%M")
            if now - t < timedelta(minutes=LOCK_MIN):
                lock = "ocupado"
        except Exception:
            lock = "ocupado"
    return f"ENVIAR fila={f} ordem={r.get('ordem')} alvo={a} espera_s={espera} lock={lock} {resumo}"

if __name__ == "__main__":
    print(main())
