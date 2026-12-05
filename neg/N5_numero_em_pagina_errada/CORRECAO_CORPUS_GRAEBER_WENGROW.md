---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Correção do corpus Graeber e Wengrow: data, localização e capítulos"
fonte_primaria: "transcrição ODE-Q-B.txt (1.681.335 chars) conferida contra ode_B.pdf (712 p.)"
data_revisao: 2026-12-04
responsavel_curadoria: Fabio Takwara
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
---

# Correção do corpus Graeber e Wengrow

Decisão do soberano: usar o corpus **já transcrito**, porque é recente, e verificar a data contra a
Constituição R4. Verifiquei as duas coisas, e o resultado é este.

## 1. A data bate

| artefato | data | o que é |
|---|---|---|
| `CONSTITUICAO_R4_RELEASE_1.md` | **2026-11-12** | `STATUS=VIGENTE`, `SUBSTITUI=TODA a governança anterior` |
| Transcrição `ODE-Q-B.txt` | **2026-11-25** | 13 dias **depois** da Constituição |
| `VERIFICACAO_TRANSCRICAO_ODE.json` | 2026-11-25 | mesma data |
| `CHECAGEM_CAPITULOS_ODE.json` | 2026-11-25 | mesma data |
| `INDICE_CITACOES_ODE.json` | 2026-11-25 | mesma data |

A transcrição é posterior à Constituição e portanto foi feita sob a regência vigente. Não há
anacronismo de regime.

## 2. O corpus não sumiu — estava em outro worktree

A rodada anterior concluiu que a transcrição havia desaparecido. Não desapareceu: está em

```
~/Takwara/worktrees/gaveta-gw-r4-r1/projetos/gaveta-graeber-wengrow/06_Processados/texto_extraido/ODE-Q-B.txt
```

e **não** no worktree `his-athis-r4-r1`, onde o `ESTADO_DA_EXECUCAO.md` foi escrito. O documento
declarava a existência do derivado sem declarar o caminho, e o caminho é a única coisa que permite
reabri-lo. `_worktrees` de um repositório não são visíveis de outro, e o `.gitignore` da gaveta
mantém o `.txt` fora do rastreio de propósito — o texto integral da obra não pode estar no
repositório, porque a licença é `NAO_AUTORIZADA`.

Conferência de conteúdo: **1.681.335 caracteres**, exatamente o valor que a frente declarou. sha256
em `CUSTODIA_ODE.json`.

## 3. O defeito real: quatro capítulos estavam no sumário

O `CHECAGEM_CAPITULOS_ODE.json` declara `capitulos_localizados_pdf = 12`. Medi, e a declaração
está errada em quatro:

| capítulo | offset declarado | página declarada | onde o título realmente está |
|---|---|---|---|
| 1 — Farewell to Humanity's Childhood | 4927 | 9 | p. **17** (declarado aponta para o sumário) |
| 2 — Wicked Liberty | 4927 | 9 | p. **43** |
| 3 — Unfreezing the Ice Age | 4927 | 9 | p. **94** |
| 4 — Free People | 4927 | 9 | p. **136** |
| 5 — Many Seasons Ago | 404290 | 180 | p. 180 (correto) |
| 6 — Gardens of Adonis | 512244 | 226 | p. 226 (correto) |
| 7 — The Ecology of Freedom | 605047 | 265 | p. 265 (correto) |
| 8 — Imaginary Cities | 665807 | 292 | p. 292 (correto) |
| 9 — Hiding in Plain Sight | 5899 | 10 | p. **344** (sumário) |
| 10 — Why the State Has No Origin | 5899 | 10 | p. **375** (sumário) |
| 11 — Full Circle | 5899 | 10 | p. **457** (sumário) |
| 12 — Conclusion | 5899 | 10 | p. **509** (sumário) |

Oito capítulos estavam certos; quatro (9 a 12) e quatro do começo (1 a 4) caíram no índice, porque o
casamento do título pegou a primeira ocorrência no arquivo — e a primeira ocorrência de um título de
capítulo é sempre o sumário. A causa é a mesma nas duas pontas: **procurar o título sem exigir que
esteja fora do sumário**.

Corrigido em `fichar_ode_graeber_wengrow.py`: o título é procurado só depois da página 12 e antes da
página 600 (corpo, não notas), e a ficha só aceita o conjunto se as doze páginas estiverem em ordem
crescente. Resultado: **12/12 no corpo, em ordem crescente**.

## 4. As citações conferem

Das 16 citações do `INDICE_CITACOES_ODE.json`, **16 conferem** na página declarada contra o
binário `ode_B.pdf`. A primeira falha que apareceu era hifenização de fim de linha (`polit- ical`
por `political`), não página errada — desfeita a hifenização, fecha em 16/16.

O deslocamento entre página do arquivo e página impressa é **constante: +16**.

## 5. O que isso muda na ficha

A ficha `graeber-wengrow-2021-dawn-of-everything.md` passa a citar por **página impressa**, com os
doze capítulos na página real. O corpus é citável para análise interna; a licença `NAO_AUTORIZADA`
continua impedindo qualquer derivado em `docs/` público, no Acervo ou em PR público.
