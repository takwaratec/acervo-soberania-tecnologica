---
tipo_documental: instrumento-de-pesquisa
titulo: "Fecho da auditoria Teco da v6 do estado da arte estrutural: rodada 4, veredito APTO"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-17
responsavel_curadoria: Fabio Takwara
identificador: "fecho Teco v6 — rodada 4 APTO (ciclo de 4 rodadas, esforço high)"
declaracao_ia: "registro do ciclo de auditoria; o parecer que decide é o da rodada 4, reproduzido em PARECER_TECO_V6_R4_20261217.md"
---

# Fecho da auditoria Teco da v6

Quatro rodadas com `gpt-6-luna`, esforço **high**, sobre cópia congelada da peça, 88 fichas citadas e 72 textos
extraídos das fontes Advances:

| rodada | veredito | achados | parecer |
|---|---|---|---|
| 1 | REPROVADO | 6 (A01–A06) | `PARECER_TECO_V6_20261217.md` |
| 2 | REPROVADO | 4 (B01–B04) | `PARECER_TECO_V6_R2_20261217.md` |
| 3 | REPROVADO | 2 (C01–C02) | `PARECER_TECO_V6_R3_20261217.md` |
| 4 | **APTO** | 0 | `PARECER_TECO_V6_R4_20261217.md` |

Três rodadas de acatamento; 12 achados, todos acatados e corrigidos no texto (registros em
`ACATAMENTO_TECO_V6_R1_20261217.md`, `..._R2_...`, `..._R3_...`). O parecer de fecho verifica os reparos C01 e C02 e
uma amostra numérica de cinco grupos, e declara o que não prova (não reauditou as 100 fichas linha a linha nem as 102
entradas bibliográficas). A peça segue `em-revisao-documental`; a auditoria cobre o texto contra as fichas e as fontes
extraídas, não a homologação das fichas.

Medições finais da peça: `guarda_contagem_v5.py` → contagens consistentes (102 entradas; PASS 81, REVISAO 17, ÁREA
VIZINHA 2, EXTERNA 2); `validate_frontmatter.py` → Erros 0; `mkdocs build --strict` → exit 0;
`verificar_ancoras.py` → 132 âncoras, 257 páginas, 37 FALHA herdadas da v5 (as mesmas de antes; nenhuma nova).
