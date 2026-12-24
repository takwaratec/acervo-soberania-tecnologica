---
schema: ACERVO_NOTA_DE_ACATAMENTO_R1
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Acatamento do parecer Teco R1 — BAMBU-PLASTICO"
responsavel_curadoria: Fabio Takwara
data_revisao: 2026-12-23
gaveta: bambu-plastico
frente: BAMBU-PLASTICO
---

# Acatamento do parecer Teco R1

Parecer: `auditoria_interna_teco/PARECER_TECO_R1.md` (veredito: APROVADO COM RESSALVAS; despacho de
23/12/2026, `codex exec --sandbox read-only`, modelo gpt-6-luna, esforço medium, cópia congelada).

## Achado 1 — páginas da RDC 56/2012

**Não acatado, com medição.** O parecer diz que a referência 17260 (formaldeído) e a 25420 (melamina) estão
nas páginas 14 e 19 da extração. Medido agora na própria extração e no PDF (1-based, pymupdf):
17260 está na página 13 e 25420 na página 18 — igual ao que a ficha e o índice declaram
(`=== PAGE 13 ===` e `=== PAGE 18 ===` na extração; `page index0 17 → 18` no PDF). A ficha permanece.

## Achado 2 — número de linhas do manifesto

**Acatado como redação.** O parecer contou 35 linhas em `MANIFESTO_SHA256.txt` da cópia congelada da auditoria
(14 arquivos da gaveta + 21 extrações). As 27 linhas declaradas referem-se ao manifesto do diretório de
custódia privada (26 capturas + o registro). Registro corrigido: as duas frases agora dizem "do diretório de
custódia privada".

## Achado 3 — hashes de fonte e Comex fora da cópia

**Conferido, por desenho.** Hashes de fonte e os três JSON do Comex estão no diretório privado, fora da cópia
de auditoria. O parecer não podia conferi-los; não há alegação em contrário nas fichas.

## Itens INCONCLUSIVO

Página em fontes HTML: INCONCLUSIVO por desenho, aceito. Fatos externos: fora de escopo.

## O que o parecer sustenta

Citações e números principais conferidos: CE (748/644/104/580/21), BfR (1/3 vs 15%, 60×), Liu (35,90% /
2,33% / 0,00%; 0,17 / 0,07 / <0,01 mg/dm²; 0,2 mg/dm²), LGL (3/20; 333/266/191 mg/kg), GB 18580-2025
(datas), RDC 589/2021 item 13810, Q&A Q76 p. 41, divergência registrada da p. 40.
