# pesq.py — parte mecânica das rotinas do Pesquisador (sem IA)
Uso: `python3 /workspace/scripts/pesquisador/pesq.py <comando>`. Saída: 0 ok · 1 falha parcial/link morto · 2 uso inválido/recusado · 3 nada novo.
- `log "texto"` → linha "- HH:MM texto" em /workspace/logs-bots/pesquisador/AAAA-MM-DD.md (recusa senha/token/chave)
- `imagens <pasta> --fonte "texto" URL...` → baixa para referencias/imagens/<pasta>/ e registra em FONTES.md
- `links URL...` → código HTTP; 404/410/DNS = MORTO, 403/timeout/5xx = INCERTO
- `novos-links URL...` → só URLs que não aparecem em nenhum .md de referencias/
- `compradores arq.json [--gravar AAAA-MM-DD]` → novos (JSON) e repetidos vs LISTA-GERAL.md; grava com numeração seguinte
- `ultima merch|linkedin|compradores` → data do arquivo mais recente e dias desde então
- `nova-rodada merch` → cria NN-rodada-AAAA-MM-DD.md com as seções da última rodada
JSON de compradores: lista de {nome, cidade_uf, o_que_compra, fonte, email, telefone, classificacao, tipo_saldo}.
Testes: defina PESQ_REF=/tmp/copia-referencias e PESQ_LOGS=/tmp/logs para não tocar nos dados reais.
