---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Auditoria Teco do pacote Sol R3 — rodadas T1 a T4, acatamento e fecho"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-18
---

# Auditoria Teco do pacote Sol R3 (consultoria editorial do Release 2)

Quatro rodadas do Teco sobre o pacote que vai ao Sol na R3. Objeto de cada rodada: a cópia
congelada sem `.git` em 18/12/2026; dados do objeto e do manifesto em `INDICE_R3.md` e
`MANIFESTO_AUDITORIA_SOL_R3.json`.

## Rodadas e vereditos

| rodada | veredito | achados | acatamento |
|---|---|---|---|
| T1 | `CORRIGIR_ANTES_PACOTE` | brief citava `CONFERENCIA_DE_CUSTODIA_20261218.md`, `REVISITA_FRENTES_20261218.md` e `MANIFESTO_FONTES_SOL.json` sem cópia no material do pacote; e caminho do manifesto sem prefixo | os três entraram em `material/` (total 45 → 48) e o brief/índice passaram a apontar `material/...`; mapa sem `git log` |
| T2 | `CORRIGIR_ANTES_PACOTE` | (a) índice com caminho duplicado/sem prefixo: `auditoria_sol_r3/material/...` e `auditoria_sol_r1/MANIFESTO_FONTES_SOL.json`; (b) brief dizia "absorvida" no mapa e "ainda não absorvida" no defeito 5 sobre `fundamentos`; (c) não conseguiu rodar o gerador por sandbox | (a) caminhos corrigidos; (b) os dois trechos dizem agora "absorção declarada por ato de 17/12/2026, vale pelo `write_scope`, migração dos .md ainda não feita"; (c) R3 com `workspace-write` e saída em `../saida_gerador_T3.html` |
| T3 | `CORRIGIR_ANTES_PACOTE` | mapa do corpus: 1.215 `.md` e contagens por tipo não fechavam com a cópia (1.263 `.md`, 47 do próprio pacote) | mapa declara o escopo: 1.216 `.md` na `main` antes do pacote, 1.263 na cópia (1.216 + 47 do pacote); contagens por `tipo_documental` refeitas na `main` antes do pacote (329 / 278 / 214 / 62 / 51 / 46 / 40 / 30 / 24) |
| T4 | **`OK`** | nenhum achado; T1–T7 todos OK | — |

## O que a T4 não prova

Histórico Git e ref `main` original: a cópia congelada não tem `.git`; as comparações históricas
ficaram limitadas aos artefatos incluídos (limite declarado pelo auditor).

## Fecho

T4 `OK` encerra a auditoria interna do pacote. O parecer não homologa a v12 nem constitui o
parecer do Sol (consultoria editorial, R3) — a consultoria externa é a rodada seguinte, e a
decisão de encaminhar é do soberano.
