---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Lote de revisão das frentes abertas — inventário de custódia, ficha, extração e conferência de página (2026-12-16)"
data_revisao: 2026-12-16
responsavel_curadoria: Fabio F. Resck
frente: BAMBU-BOTANICA
gaveta: bambu-botanica
publico_alvo: "o soberano e a regência — o que cada frente aberta tem medido e o que falta"
escopo: "inventário das 22 frentes ABERTA do registro vivo (r4-claims:frentes_abertas, 32 registradas) quanto a: registro, gaveta, ficha, extração, conferência de página e selo do motor"
fonte: "docs/painel-do-dia/index.html (aba 'as frentes abertas') em origin/main 4a2e1e3b; árvore de origin/main; registro vivo r4-claims"
---

# Lote de revisão das frentes abertas

Regra do soberano (16/12/2026): o motor é regra da casa — toda frente aberta, todo material baixado, lido e extraído passa pelo motor. Frente sem ficha custodiada não tem documento de custódia.

## O que o registro vivo declara (r4-claims, 32 registradas)

- **22 frentes ABERTA** no painel de 2026-12-16 09:41; **23** pela árvore de `origin/main` depois de `PU-VEGETAL` (registrada em PR #346, posterior ao retrato). A tabela abaixo tem 23 linhas: as 22 do painel mais `PU-VEGETAL`.
- **Seis sem um arquivo do próprio escopo em main** (`ALMANAKE`, `BEM-VIVER`, `CIENCIA-CIDADA`, `INTEGRACAO_MIDIAS_SOCIAIS`, `MTCC-MOBILE`, `POVOS-INDIGENAS`) — abertas no papel; o painel conta 4 e declara exceção para CIENCIA-CIDADA.
- **10 não declaram o que falta para fechar**; **1 não registra data de abertura**.

## Medido por frente (árvore de origin/main @ 4a2e1e3b)

| frente | estado | arquivos no escopo | fichas | ficha com selo do motor (R38) |
|---|---|---|---|---|
| BAMBU-BOTANICA | ABERTA | 11 | 6 | **6** |
| BAMBU-EXOTICO-NATIVO | ABERTA | 60 | 19 (em `auditoria_sol_r1/material/fichas`) | 0 |
| BAMBU-SCIENCE | ABERTA | 223 (4 gavetas) | 86 (10 em `bambu-estrutural`) | 0 |
| BAMBU-TRATAMENTO | ABERTA | 160 | 74 | 0 |
| BIOECONOMIA-AMAZONICA | ABERTA | 20 | 12 | 0 |
| CUPULAS-GEODESICAS | ABERTA | 160 | 14 | 0 |
| REFORMA-AGRARIA | ABERTA | 71 | 64 | 0 |
| PU-VEGETAL | ABERTA | 45 | 3 | 0 |
| MTCC-MEMORIA-AUTORAL | ABERTA | 27 | 0 | 0 |
| HIS-ATHIS | ABERTA | 3 | 0 | 0 |
| REGENCIA | ABERTA | 4 | 0 | 0 |
| EDUCACAO-CATEDRA | ABERTA | 5 | 0 | 0 |
| TRATAMENTOS-NATURAIS | ABERTA | 3 | 0 | 0 |
| SANEAMENTO | ABERTA | 1 | 0 | 0 |
| COCKPIT | ABERTA | 1 | 0 | 0 |
| ALMANAKE | ABERTA | 0 | — | — |
| BEM-VIVER | ABERTA | 0 | — | — |
| CIENCIA-CIDADA | ABERTA | 0 | — | — |
| INTEGRACAO_MIDIAS_SOCIAIS | ABERTA | 0 | — | — |
| MTCC-MOBILE | ABERTA | 0 | — | — |
| POVOS-INDIGENAS | ABERTA | 0 | — | — |
| CALCULADORA | ABERTA | 1270 (`docs/**`) | — | — |
| EDITORIAL | ABERTA | 0 | — | — |

## Achado que fecha o pedido

**Só `BAMBU-BOTANICA` tem ficha pelo motor R38** (6 fichas: Carvalho 2013, Fadrique 2021, Miranda e Silva 2020, Hao e Shinohara 2026, Kunth 1822, Humboldt e Bonpland 1808 — cada uma com `selo_documento`, âncoras por bloco, crivo e selo; lote `LOTE-MTCC-BAMBU-BOTANICA-20261216-R1`, 9.014 unidades, 37 ACEITA / 8.704 REVISAR / 273 EXCLUÍDA, 6 selos).

As outras 21 frentes abertas (22 com PU-VEGETAL) **não têm ficha pelo motor** (`selo_documento` ausente; o grep de `Registro do motor`/`MTCC R38` só acha `bambu-botanica`). Delas, sete têm fichas humanas (algumas com `schema: ACERVO_FICHA_R1` e `texto_extraido_sha256`): BAMBU-EXOTICO-NATIVO, BAMBU-SCIENCE, BAMBU-TRATAMENTO, CUPULAS-GEODESICAS, BIOECONOMIA-AMAZONICA, REFORMA-AGRARIA e PU-VEGETAL; seis têm zero fichas (MTCC-MEMORIA-AUTORAL, HIS-ATHIS, REGENCIA, EDUCACAO-CATEDRA, TRATAMENTOS-NATURAIS, SANEAMENTO); COCKPIT tem 1 arquivo e zero fichas; oito aparecem sem fichas medidas na tabela do painel (ALMANAKE, BEM-VIVER, CIENCIA-CIDADA, INTEGRACAO_MIDIAS_SOCIAIS, MTCC-MOBILE, POVOS-INDIGENAS, CALCULADORA, EDITORIAL).

## O que o lote de revisão precisa (ordem)

1. **BAMBU-BOTANICA** — fechada (lote R38, selos, Teco PASS, PRs #330, #335, #342 mergeados).
2. **Frentes com fichas e sem selo** (BAMBU-EXOTICO-NATIVO 19; BAMBU-SCIENCE 86; BAMBU-TRATAMENTO 74; CUPULAS-GEODESICAS 14; BIOECONOMIA-AMAZONICA 12; REFORMA-AGRARIA 64; PU-VEGETAL 3): rodar o motor R38 (âncoras → crivo → emissor → motor → selo) sobre as fontes custodiadas de cada uma; ou declarar formalmente que a régua delas é a herdada R1 (ACERVO_FICHA_R1), se for decisão do soberano.
3. **Frentes sem ficha**: EDUCACAO-CATEDRA, TRATAMENTOS-NATURAIS, SANEAMENTO, HIS-ATHIS, REGENCIA, COCKPIT, MTCC-MEMORIA-AUTORAL — abrir gaveta e começar pelo primeiro documento custodiado.
4. **Frentes abertas no papel** (ALMANAKE, BEM-VIVER, CIENCIA-CIDADA, INTEGRACAO_MIDIAS_SOCIAIS, MTCC-MOBILE, POVOS-INDIGENAS): ou fecha com `CANCELADA`/`ABSORVIDA` se não houver escopo a medir, ou abre a gaveta com o primeiro documento.

## Limites declarados

- Contagens de "arquivos no escopo" são as do painel do dia (retrato de 2026-12-16 09:41) em `origin/main` 4a2e1e3b; a árvore pode ter andado desde então.
- `ALMANAKE` e `CALCULADORA` aparecem "nao medido" no painel para fichas; não foram medidos aqui.
- Este documento não é homologação: declara o estado e a lacuna; a decisão de escopo/donor é do soberano.
