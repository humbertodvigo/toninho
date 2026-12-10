# Verificação Hero Store / Hero Seguros — rascunho (pedido do Antônio em 23/11/2026)

Nada deste pacote foi publicado. Texto, arte e comentário estão só em `/workspace/plano_v2/hero_store/`. O `plano.md` não foi alterado.

## Fontes

Fonte única dos fatos da notícia, lida em 23/11/2026 (WebFetch): [PANROTAS, 12/11/2026, 11h31, atualizada às 11h51](https://www.panrotas.com.br/mercado/cartoes-de-assistencia/2026/11/de-seguros-a-moletons-hero-destaca-colecao-propria-no-1111-e-leva-produtos-a-festuris_233585.html). Apoio de contexto (não usado como fonte de dado novo): seção Hero de `/workspace/referencias/29-rodada-2026-11-22.md`.

Foto real usada na arte: `/workspace/referencias/imagens/2026-11-22-hero-store/default.jpg` (1200×900, colagem 37 do editorial; crédito em `FONTES.md`: Divulgação Hero Seguros via PANROTAS, 12/11/2026). Cópia local: `foto_origem.jpg`. A outra imagem da pasta (`default-1.jpg`, boné e meias) ficou de fora: a colagem mostra melhor a coleção (roupa, mala e item para pet) e é a imagem de abertura da matéria.

## Cada dado do texto

| Afirmação no texto | Veredito | Trecho / base |
|---|---|---|
| A Hero Seguros fez o caminho inverso; peças de evento e do dia a dia passaram a ser pedidas por agências, corretores e visitantes do escritório | OK | “A origem está no relacionamento com a rede de distribuição. Ao longo dos anos, bonés, camisetas e outras peças criadas para eventos e para o cotidiano da Hero passaram a despertar pedidos de agências, corretores e visitantes do escritório.” |
| Em vez de só distribuir brinde, abriu a Hero Store e lançou uma coleção própria | OK | “em vez de apenas distribuir brindes, a empresa abriria uma loja para disponibilizar a coleção”; a matéria trata a iniciativa como coleção própria / Hero Store |
| A loja virtual entrou no ar em novembro, na Purple Friday | OK | “A loja virtual, lançada neste mês durante a Purple Friday”; a campanha ocorre de 6 a 30 de novembro (a janela completa não entra no post) |
| Camisetas, moletons, bonés, bolsas, copos, garrafas e itens para pet | OK | “a curadoria inicial reúne camisetas, moletons, bonés, bolsas, copos, garrafas e acessórios, inclusive para pets.” |
| A coleção foi ao estande da Festuris, em Gramado | OK | “experiência presencial com os produtos na Festuris, de 12 a 15 de novembro, em Gramado (RS)”; “os participantes poderão conhecer os itens de perto no estande da Hero”. Datas da feira não entram no post (já tinham passado em 23/11). |
| O co-CEO Guilherme Wroclawski disse que a loja não é outra fonte de receita; é branding, reconhecimento e pertencimento | OK, paráfrase | “nossa intenção nunca foi criar outra fonte de receita”; “Para nós, a Store é branding, reconhecimento e pertencimento”, afirma Guilherme Wroclawski, cofundador e co-CEO. Não usamos aspas no post porque o trecho foi condensado. |
| Agências que passam de [valor omitido] em vendas líquidas de seguro viagem no mês ganham um voucher de 50% na loja | OK, resumido | “Agências que ultrapassarem [valor omitido] em vendas líquidas (NET) de seguro viagem no mês terão direito a um voucher de 50% de desconto, de uso único, para uma compra na Hero Store.” O post omite “de uso único, para uma compra” só por limite de caracteres; o fato permanece verdadeiro e não foi alterado. |
| O próximo passo, ainda sem data, é trocar pontos da Hero Academy por produtos exclusivos | OK, resumido | A empresa planeja que engajamento em treinamentos, conclusão de cursos e interação na comunidade rendam pontos que poderão desbloquear produtos exclusivos da Store. “A integração é um próximo passo planejado, ainda sem data divulgada.” O post não detalha as três origens dos pontos. |

## O que é tese do Antônio (não é dado da notícia)

- Abertura “Brinde que ninguém pede é custo.” e fechamento “Quando o parceiro quer vestir a marca, o brinde deixa de ser custo e vira coleção desejada.” Ângulo pedido: loja de marca como incentivo e engajamento da rede; o brinde deixa de ser custo e vira coleção desejada.
- “Não é varejo por varejo, né?” Ponte de voz a partir da fala do co-CEO (a loja não é outra fonte de receita).
- Fechamento T&M: “a gente cria, fabrica e opera a loja corporativa, sem custo de implantação.” Oferta da T&M, não afirmação sobre a Hero. “Cria, fabrica e opera” é o posicionamento 360 já usado em posts (ex.: Tecnoshow). “Sem custo de implantação” foi confirmado pelo Antônio em 19/11/2026 (memória compartilhada: o Grupo T&M não cobra para montar a loja corporativa do cliente). Nenhum número da T&M entra no texto.
- CTA “Guarde este exemplo se a sua rede já pede o brinde.” Não é pergunta genérica de encerramento.

## O que não entra (de propósito)

- URL herostore.com.br e qualquer outro link no corpo (fonte vai no primeiro comentário).
- 11.11, Club Avolta, salas VIP, plataforma Xavier, Purple Tickets no estande: fatos da matéria, fora do ângulo.
- “De uso único, para uma compra” e as três origens dos pontos da Academy: verdadeiros, cortados por tamanho.
- Cases da T&M (Senior, Wizard, Tecnoshow/Comigo, Ilegra, Lastro, Soucloud): não eram necessários. Site da loja da Senior, WayUp e Cora não aparecem.
- Travessões (— ou –): nenhum no texto nem na arte.

## Arte

- Formato 1600×836 px (2× de 800×418), 300 DPI, PNG e PDF, logo T&M branca, azul #3443B5, padrão da faixa diagonal (mesmo recorte de `kansai/arte.py` e `entrega_individual/arte.py`).
- Headline: “O brinde virou coleção.” Subtítulo: “Quando a rede pede, a loja vira incentivo.” Crédito: “Foto: Hero Seguros/PANROTAS”, conforme o exemplo do briefing e o `FONTES.md`.
- A colagem inteira cabe na área visível à direita da faixa (contain), para o modelo, as camisetas e o cão não ficarem escondidos sob o azul. Checagem de overflow: `Caixas.checar('hero_store')` ok; conferência visual do PNG em 23/11/2026, sem texto saindo da caixa.

## Comentário

`comentario_publicar.md` traz só a fonte da matéria. `https://temgrupo.com.br/lojas` respondeu 404 no curl de 23/11/2026. Existe a página `https://temgrupo.com.br/loja-corporativa-b2b` (200, redirecionamento a partir de `/loja-corporativa`), mas o briefing pedia incluir o site da T&M só se `/lojas` existisse.

## Data sugerida (sem alterar o plano)

Já programados: seg 23/11 10h (6 ideias) e qui 26/11 16h (Kansai). Em dezembro, na sequência: ter 01/12 TBT Globant (pendente, eterno); sex 04/12 última chamada do kit de fim de ano (sensível a prazo, arte ainda a fazer); seg 07/12 vídeo Wizard.

Sugestão principal: **segunda 30/11/2026, às 10h (horário de Brasília)**, deslocando o TBT da Globant para um slot posterior. Motivo: a Hero ainda cai no último dia da Purple Friday (6 a 30/11); a semana de 30/11 fica com 2 posts (Hero + última chamada do kit); o TBT é eterno e ainda depende de aprovação; não se troca a última chamada nem o vídeo da Wizard, que têm prazo. Evita também dois posts estáticos de curiosidade/notícia em dias seguidos (Kansai na quinta e Hero na sexta).

Alternativas: sexta 27/11 16h, como 3º post da semana de 23/11 (mais fresco, ainda na campanha; o custo é ficar no dia seguinte da Kansai). Ou trocar com o TBT e publicar a Hero na terça 01/12 10h (a Purple Friday já terá acabado, e a matéria terá cerca de 3 semanas).
