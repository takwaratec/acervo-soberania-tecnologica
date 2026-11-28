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

## Ordem de leitura: 4 obras exigem cuidado

`ordem_ambigua` mede página em que a extração intercala colunas. **4 de 50** obras
apresentam intercalação, somando **115 ocorrências** e
**2,495 parágrafos** (de 18,175):

- `castro-2026-athis` — 70 intercalações em 129 páginas, 294 parágrafos
- `sombrio-2025-melhoria-habitacional` — 30 intercalações em 244 páginas, 680 parágrafos
- `falcao-2020-assistencia-tecnica` — 11 intercalações em 181 páginas, 587 parágrafos
- `lenoir-2025-regularizacao-fundiaria` — 4 intercalações em 310 páginas, 934 parágrafos

Essas quatro **não** podem entrar na análise semântica antes de a ordem ser conferida página a página: se
as colunas estão trocadas, o parágrafo existe mas diz outra coisa. As outras 46
passam com ordem íntegra.

## O que os artefatos contêm

- `LOTE_GAVETA.json` — totais e por obra (páginas, blocos, corpo, parágrafos, sha256 do PDF)
- `PARAGRAFOS/<obra>.json` — unidades com `unidade_id`, **página** e `trecho_literal`
- Em scratch (79 MB, não versionado): `ANCORAS.json` e `CRIVO.json` por obra, com bbox e sha do trecho

## O que ainda falta

1. **Análise semântica por parágrafo** — 18,175 unidades, com valor tipado, denominador e papel
   (estágio 7 do motor). É o maior passo e o único que produz afirmação.
2. **Fichas** com claims ancorados em página e `claims_que_nao_podem_ser_feitos`.
3. **Auditoria Teco** da análise e das fichas.
