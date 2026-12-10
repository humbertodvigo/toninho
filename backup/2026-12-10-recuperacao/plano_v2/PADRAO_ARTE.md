# Padrão de arte estática (LinkedIn do Antônio)

Definido em 23/11/2026, a partir do ajuste da arte da Hero Store (`hero_store/`, v2). Pedido do Antônio: a faixa azul não pode ficar “grandona”, com muito vazio; o texto precisa ocupar a altura da faixa, e este layout vira o padrão das próximas artes.

Referência visual e código: `/workspace/plano_v2/hero_store/arte_post.png` e `arte.py` (a v1, larga demais, está em `arte_post_v1.png` / `arte_v1.py`).

Helper de texto: `/workspace/brand/texto_caixa.py` (`Caixas`). Logo: `/workspace/brand/logo_tm_branca.png`. Fonte: Montserrat variável em `/usr/share/fonts/truetype/sand-box/google/Montserrat/Montserrat-VariableFont_wght.ttf`.

## Formato de exportação

- Proporção 800×418, exportada em 2×: **1600×836 px**, **300 DPI**, **PNG e PDF**.
- Azul da faixa: `#3443B5`. Amarelo de acento (rótulo, barrinha e fio): `#FFD600`.
- Texto da arte e do post: nenhum travessão (— ou –).
- Sempre abrir o PNG e conferir visualmente: nenhum texto saindo da faixa ou atravessando a diagonal; nenhum recorte acidental de pessoa ou produto na foto.

## Faixa azul (lado esquerdo)

A faixa é um trapézio, um pouco mais larga no topo do que na base, com uma listra branca fina na diagonal.

| Medida | v1 (não usar) | **Padrão v2** |
|---|---|---|
| Largura no topo | 700 px (43,8%) | **560 px (35,0%)** |
| Largura na base | 580 px (36,2%) | **512 px (32,0%)** |
| Largura no meio | 640 px (40,0%) | **536 px (33,5%)** |
| Listra branca | 22 px | **18 px** |

Constantes: `BLUE_TOP = 560`, `BLUE_BOT = 512`, `STRIPE = 18`. A faixa deve permanecer entre **30% e 35%** da largura do canvas. Não voltar ao recorte antigo (700/580).

A foto começa à direita da listra (`x_vis = BLUE_TOP + STRIPE`, hoje 578). A colagem ou a foto entra em *contain* nessa área, **inteira**, sem cortar pessoas nem produtos. A folga do *contain* (se houver) se preenche repetindo a borda da foto, não com uma barra de cor sólida.

## Margens e coluna de texto

- Margem esquerda (`X0`): **52 px**.
- Margem superior: **40 px**. Margem inferior: **42 px**.
- Folga entre o texto e a diagonal: **26 px**. A borda direita da coluna é `blue_right(H - margem_inferior) - 26`, para o texto não encostar na listra nem no ponto mais estreito da faixa. Na Hero, a coluna ficou com 436 px (`x1 = 488`).
- Logo T&M branca, largura **220 px**, no canto superior esquerdo, alinhada a `X0` e à margem superior. Reservar essa caixa no `Caixas` para o texto não invadir a logo.
- Crédito da foto: corpo 20 px Medium, branco, sobre tarja preta no canto inferior direito da foto (altura da tarja 46 px). Formato: `Foto: <fonte>`.

## Tipografia e preenchimento vertical

O bloco de texto tem que ocupar a altura da faixa de forma equilibrada, sem grande vazio em cima ou embaixo. Medir cada bloco com `Caixas` (`draw=False`) e repartir o espaço livre entre os vãos (logo→rótulo, rótulo/barrinha→headline, headline→subtítulo, subtítulo→fio, fio→rodapé), com pesos próximos de iguais (cerca de 35 a 50 px na Hero).

Ordem de cima para baixo:

1. **Logo** (220 px de largura).
2. **Rótulo** (kicker), Montserrat Bold **28**, amarelo `#FFD600`. Ex.: o nome da marca ou do tema, em caixa alta (`HERO SEGUROS`).
3. **Barrinha amarela** de 5 px, com a mesma largura do rótulo, 8 px abaixo dele.
4. **Headline**, Montserrat ExtraBold, alvo **56 a 62**, entrelinha 1,12, branco. Pedir um ponto acima (62) e deixar o `Caixas` reduzir se a coluna apertar; na Hero coube em **57**, em duas linhas: “O brinde virou coleção.” Headline curta e direta.
5. **Subtítulo**, Montserrat Medium **32 a 34**, entrelinha 1,25 a 1,28, branco. Mais longo que uma frase curta: cerca de **1,5 a 2 vezes** o tamanho de um subtítulo de uma linha (na prática, **65 a 85 caracteres**), em 3 a 5 linhas, com quebra manual para não deixar palavra órfã. Só fatos da fonte; nenhum travessão. Na Hero (82 caracteres, 34 px, 5 linhas): “Quando a rede pede a marca, a loja vira incentivo, reconhecimento e pertencimento.”
6. **Fio amarelo** de 3 px, com cerca de 70% da largura da coluna, logo acima do rodapé.
7. **Rodapé** curto, Montserrat SemiBold **22**, branco, 1 ou 2 linhas. Pode levar a oferta da T&M quando ela couber no tema. Na Hero: “Loja corporativa T&M: sem custo de implantação”.

Se o `Caixas` recusar um texto que “cabe” visualmente, teste se a primeira letra tem rolagem esquerda negativa (ex.: “A”); nesse caso, evite começar a linha com essa letra ou desenhe com uma folga de 1 a 2 px.

## O que não muda

- Azul `#3443B5`, logo T&M, crédito visível, 1600×836 / 300 DPI, PNG+PDF.
- Foto real, com crédito. Não inventar dado na arte.
- Conferência visual obrigatória do PNG antes de dar a arte como pronta.
