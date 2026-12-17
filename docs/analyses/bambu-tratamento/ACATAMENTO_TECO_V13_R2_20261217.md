---
tipo_documental: instrumento-de-pesquisa
titulo: "Acatamento da rodada 2 do Teco sobre a v13 do estado da arte do tratamento do bambu"
estado_documental: em-revisao-documental
gaveta: bambu-tratamento
ano: 2026
data_revisao: 2026-12-17
responsavel_curadoria: Fabio F. Resck
identificador: "acatamento Teco v13 — rodada 2 (parecer APTO_COM_RESSALVA, resíduo de E05)"
declaracao_ia: "acatamento do achado residual medido; correção aplicada à peça e à LEITURA derivada, e HTML público regerado"
---

# Acatamento — parecer Teco da v13 do estado da arte do tratamento (rodada 2)

Parecer: `PARECER_TECO_V13_R2_20261217.md` (veredito **APTO_COM_RESSALVA**; E01–E04 e E06–E09 fechados, sem
achado novo; E05 fechado em parte).

| # | Achado | Decisão | Medição e ação |
|---|---|---|---|
| E05 | resíduo: `gaveta: bambu-tratamento` no front matter e "PDF custodiado" na entrada da CONAMA 357 | **acatado** | Removido o campo `gaveta` da peça (não é campo obrigatório do validador; permanece o `fontes_custodiadas`, dado de escopo). A entrada da CONAMA 357 passou a "O capítulo de lançamento da edição de 2005 foi substituído pela Resolução 430/2011, e não há padrão de lixiviado de madeira." |
| E01–E04, E06–E09 | — | **fechados** | O parecer registra o reparo como fechado em cada item, e E06 (parágrafo duplicado) foi confirmado como única ocorrência na §8.2. |

Depois do reparo: `custodi` só resta no campo `fontes_custodiadas` do front matter; `gaveta` não aparece na peça.
`validate_frontmatter.py` → 0 erros; `gerar_leitura_com_apendices.py` → TODOS OS CHECKS VERDES.
Rodada 3 despachada para confirmação do fecho do E05.
