# Estágio 4 — extração, crivo e parágrafos das 50 obras

**Lote:** `LOTE-GAVETA-HIS-ATHIS-R4-20261128` · **Commit:** ver `MANIFESTO_GAVETA.txt`

## Medição

| Etapa | Medida |
|---|---|
| Obras processadas | **50** de 50 custodiadas |
| Páginas | **7,533** |
| Blocos extraídos | **165,586** |
| Blocos de corpo (analisáveis) | **116,336** |
| **Parágrafos reconstruídos** | **18,175** |
| Blocos não-analisáveis com rótulo e motivo | **49,250** |

O crivo não apaga nada: cada bloco recebe rótulo (`corpo`, `referencia`, `legenda`, `numeracao`,
`agradecimento`, `fragmento`, `nao_analisavel`) e motivo escrito. O que o motor consome são os
**18,175 parágrafos**, com página de origem — não os 165,586 blocos.

## Por que parágrafo e não bloco

Medido no piloto e confirmado na gaveta: 116,336 blocos de corpo produzem
18,175 parágrafos — razão de 6.4 blocos por parágrafo.
Emitir sobre blocos multiplicaria as unidades por 6.4 e cada
"unidade" seria um pedaço de frase.

## Ordem de leitura — resolvida por ordenação de coluna

Quatro obras apresentavam páginas em que a extração intercalava colunas. Em vez de declarar a pendência,
o extrator passou a **detectar a coluna de cada bloco pela bbox e ordenar (coluna, y, x)**, com a
detecção declarada: só reordena página com dois grupos laterais claros e ≤25% dos blocos cruzando o meio.
Páginas efetivamente de duas colunas: **15** nas quatro obras.

- `sombrio-2025-melhoria-habitacional` — 5 páginas de duas colunas; parágrafos 680 → 682
- `castro-2026-athis` — 8 páginas de duas colunas; parágrafos 294 → 293
- `falcao-2020-assistencia-tecnica` — 1 páginas de duas colunas; parágrafos 587 → 587
- `lenoir-2025-regularizacao-fundiaria` — 1 páginas de duas colunas; parágrafos 934 → 934

Total do lote: **50 obras, 7,533 páginas, 18,176 parágrafos**,
ordem ambígua **0**. Amostra conferida em `castro-2026`: parágrafos começam e terminam íntegros.
