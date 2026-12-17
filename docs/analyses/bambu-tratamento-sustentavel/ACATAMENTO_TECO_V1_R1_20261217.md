---
tipo_documental: instrumento-de-pesquisa
titulo: "Acatamento da rodada 1 do Teco sobre a v1 do estado da arte do tratamento sustentável do bambu"
estado_documental: em-revisao-documental
gaveta: bambu-tratamento-sustentavel
ano: 2026
data_revisao: 2026-12-17
responsavel_curadoria: Fabio F. Resck
identificador: "acatamento Teco v1 — rodada 1 (parecer REPROVADO, 7 achados)"
declaracao_ia: "achados adjudicados contra as fichas; correções aplicadas à peça"
---

# Acatamento — parecer Teco do estado da arte v1 do tratamento sustentável (rodada 1)

Parecer: `PARECER_TECO_V1_R1_20261217.md` (veredito REPROVADO; 7 achados, E01–E07). Objeto auditado:
`estado-da-arte-tratamento-sustentavel.md`, versão 1, sha256
`1eb9d532c4cce105c998663c5b11232dff130f0f0f9b5370f5a1f4470af83d3b`.

| # | Achado | Decisão | Medição e ação |
|---|---|---|---|
| E01 | Páginas de Matsuoka & Beraldo são do PDF, não do fólio | **acatado** | Convertidas todas: PDF 1→fólio **11**, 3→**13**, 6→**16**, 7→**17**, 8→**18** (a ficha registra PDF 1–10 = fólios 11–20). |
| E02 | Páginas de Arsyad são do PDF, não do fólio | **acatado** | Convertidas todas: PDF 1–7 → fólio **641–647** (deslocamento +640). |
| E03 | Páginas de Silva são do PDF, não do fólio | **acatado** | Convertidas todas: fólio = PDF − 22. Exemplos: 59→**37**, 61→**39**, 65→**43**, 67→**45**, 72→**50**, 75→**53**, 80→**58**, 82–83→**60–61**, 84→**62**, 89→**67**, 95→**73**, 96→**74**, 97→**75**, 98→**76**, 99→**77**. |
| E04 | Citações literais traduzidas entre aspas e palavra trocada | **acatado** | "45% de umidade" e "por métodos gravimétricos" viraram paráfrase sem aspas; "bi-oleotérmico" virou o termo da ficha, `bi-oleothermal`; a citação de Pimentel passou a "dessa segunda fase", como impresso. |
| E05 | "Os tratamentos não se separaram da testemunha" amplo para Beraldo | **acatado** | A afirmação de 7.1 passou a declarar a medida: a testemunha não perdeu massa em 16 semanas, como nenhum tratamento, embora a concentração tenha tido efeito estatístico sobre Em0 e o tempo sobre Em0 e MOR; em Silva, nenhuma diluição se separou na classificação visual nem na VPU, embora o Tukey separe grupos tratados entre si. A de 7.2 foi qualificada do mesmo modo. |
| E06 | CL50 e CL90 sem explicação | **acatado** | Verbetes acrescentados ao glossário (§8.3), com a informação de que Arsyad et al. não as calculam (p. 646). |
| E07 | Subseção 7.5 não declarada na contagem | **acatado como defeito do BRIEF** | A peça tem 7.1–7.5 e o brief dizia 7.1–7.4. O brief da rodada 2 corrige a contagem; nada a alterar no texto. |

Depois das correções: `validate_frontmatter.py` → 0 erros; o texto não cita mais página de PDF; todas as
citações usam a paginação publicada (fólio). Rodada 2 despachada com o brief corrigido.
