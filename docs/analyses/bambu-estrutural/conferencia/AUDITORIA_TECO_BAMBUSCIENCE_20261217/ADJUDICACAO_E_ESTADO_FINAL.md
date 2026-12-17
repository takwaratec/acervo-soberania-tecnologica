---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Parecer Teco — ADJUDICACAO_E_ESTADO_FINAL — coleção Advances in Bamboo Science"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
auditor: "Teco (codex exec, gpt-6-luna, esforço medium)"
data_auditoria: 2026-12-17
responsavel_curadoria: Fabio Takwara
fonte_primaria: "48 originais custodiados em _privado/fontes-documentais/advance-bamboo-science-collection"
---

# Auditoria Teco — lote Bambu Science (gaveta bambu-estrutural)

## Objeto

48 fichas novas da coleção *Advances in Bamboo Science* (Elsevier), gravadas em `docs/analyses/bambu-estrutural/` em 17/12/2026, mais o manifesto `conferencia/LOTE_BAMBUSCIENCE_20261217.json`.

## Despacho

- Auditor: Codex CLI, `gpt-6-luna`, esforço `medium`.
- Rodada 1: 12 lotes de 4 fichas, cada um em cópia congelada (ficha + texto extraído da fonte com marcadores `=== p. N ===` + `LOTE.json`). Lotes 02, 03, 04, 06, 07, 08, 10, 11 e 12 em `--sandbox read-only`; lotes 01, 05 e 09 fecharam em `workspace-write` na cópia congelada, antes da troca de sandbox — mesmo modelo, mesmo esforço e mesmo brief.
- Rodadas 2 a 4: `--sandbox read-only`, parecer por `--output-last-message`.
- Régua por ficha: sujeito é o que a fonte diz; dose/condição sobreviveu; leitura × inferência; medida × índice; a página fecha.

## Rodada 1 — resultado

| Lote | Veredito | Fichas |
|---|---|---|
| 01 | PASS | shikur-2026, tangphadungrat-2026, inzunza-aragon-2026, kalanzi-2023 |
| 02 | FAIL | franck-2024 (DIVERGE), demais FIEL |
| 03 | PASS | 4 FIEL |
| 04 | FAIL | kelkar-2023, thakur-2024, rivera-segura-2024, nisha-2025 (DIVERGE) |
| 05 | RESSALVA | seixas-2024, kumar-2024 (FIEL_COM_RESSALVA) |
| 06 | FAIL | harries-2023 (DIVERGE) |
| 07 | PASS | 4 FIEL |
| 08 | FAIL | atoyebi-2023 (DIVERGE) |
| 09 | FAIL | reddy-2025 (DIVERGE) |
| 10 | FAIL | goonewardena-2024 (DIVERGE); 3 FIEL_COM_RESSALVA |
| 11 | RESSALVA | 4 FIEL_COM_RESSALVA |
| 12 | FAIL | ranjan-2024 (DIVERGE) |

Totais: 29 FIEL · 9 FIEL_COM_RESSALVA · 10 DIVERGE; 38 achados (15 VALOR, 10 RESSALVA, 5 PAGINA, 4 ADERENCIA, 2 INVERSAO, 1 SUJEITO, 1 ELO).

## Correções após a rodada 1

- 18 fichas editadas: franck-2024, kelkar-2023, rivera-segura-2024, nisha-2025, harries-2023, atoyebi-2023, reddy-2025, goonewardena-2024, ranjan-2024, seixas-2024, kumar-2024, jimenez-2025, sarmah-2025, cerron-oyague-2025, vasconcelos-2026, hindman-2024, fuqaha-2025, awotwe-mensah-2023.
- Achado da rodada 1 não acolhido: `thakur-2024-dataset-resistencia-compressao-bambu-verde` — o parecer dizia que a taxa de 1 MPa/s não estava sustentada; a fonte a informa na p. 6 ("controlled movement of the machine's head at a consistent rate of 0.01 mm/s, with a uniform loading speed of 1 MPa/s applied to all specimens until failure"), e a ficha já citava a p. 6. Ficha mantida; achado tido por improcedente.

## Rodada 2 — 18 fichas corrigidas, 4 lotes

- Lote 01: franck-2024 FIEL_COM_RESSALVA; kelkar-2023 FIEL; rivera-segura-2024 DIVERGE (restava "270 no total" sem qualificar o n por ensaio); nisha-2025 FIEL.
- Lote 02: harries-2023 FIEL; atoyebi-2023 DIVERGE (restava atribuir "resumo: J" ao mínimo de 24 h); reddy-2025 FIEL; goonewardena-2024 DIVERGE (leitura da Eq. (1) ainda apresentada como fato; a RESSALVA sobre 66 % e 50 % foi rejeitada — a p. 2 traz os dois números com Wu et al. (2022) e Wang et al. (2021), e a ficha já os nomeava); ranjan-2024 FIEL.
- Lote 03: seixas-2024, kumar-2024, jimenez-2025, sarmah-2025, cerron-oyague-2025 — todos FIEL.
- Lote 04: vasconcelos-2026 DIVERGE (a tabela do §6.1 ainda trazia 14,23 sem a ressalva da média calculada); hindman-2024, fuqaha-2025, awotwe-mensah-2023 — FIEL.

Ajustes aplicados depois da rodada 2: rivera-segura-2024 (qualificado o n de 270 em síntese, §5 e §7); atoyebi-2023 (retirado "resumo: J" do mínimo de 24 h); goonewardena-2024 (§9.1 reescrito como condicional, sem a expressão de bastidor "até conferência no PDF"); vasconcelos-2026 (célula da Tabela 4 com "impresso; média das três vigas: 14,13, §9"); mebratie-2023 (fora das rodadas anteriores: limpeza de uma frase de bastidor na §7).

## Rodada 3 — 5 fichas reeditadas, 1 lote

- rivera-segura-2024, atoyebi-2023, goonewardena-2024, vasconcelos-2026: FIEL_COM_RESSALVA — sem achado material novo; as ressalvas remanescentes são de manutenção das ressalvas da própria ficha.
- mebratie-2023: DIVERGE — a síntese convertia 193,3 GPa (valor impresso na p. 9) para MPa sem marcar a conversão; e o "+46,6 %" da fibra única não distinguia percentual declarado de razão direta (45,9 %).

Ajustes aplicados: mebratie-2023 (síntese distingue MPa do resumo × GPa da p. 9; +46,6 % marcado como declarado, com razão direta 45,9 %).

## Rodada 4 — fecho de mebratie-2023

- FIEL_COM_RESSALVA: restava explicitar que o "+50,0 %" da flexão é percentual declarado pela fonte (razão direta: 49,3 %). Ajustado na síntese. Nenhum achado nas duas edições anteriores.

## Estado final (após adjudicação)

- 42 FIEL · 6 FIEL_COM_RESSALVA · 0 DIVERGE.
- Fichas com ressalva de redação: franck-2024, rivera-segura-2024, atoyebi-2023, goonewardena-2024, vasconcelos-2026, mebratie-2023. Todas mantêm no corpo a ressalva apontada; nenhuma tem número, sujeito ou página divergente em aberto.
- O achado de `thakur-2024` foi adjudicado como improcedente com a fonte à vista.

## Limites

- O auditor conferiu o texto extraído das fontes; não inspecionou visualmente figuras nem tabelas dos PDFs.
- As rodadas 2 a 4 conferiram os trechos alterados e a coerência local, não refizeram a auditoria integral de cada ficha.
- A rodada 2 não cobriu `thakur-2024` (ficha não editada).
- Rodada 1, lotes 01, 05 e 09: rodaram em `workspace-write` na cópia congelada, e não em `read-only`.

## Arquivos

- `RODADA1/PARECER_lote_01.md` … `PARECER_lote_12.md`
- `RODADA2/PARECER_r2_lote_01.md` … `PARECER_r2_lote_04.md`
- `RODADA3/PARECER_r3_lote_01.md`
- `RODADA4/PARECER_r4_lote_01.md`
- `AUDITORIA_CONSOLIDADA.json` (vereditos e achados da rodada 1, extraídos dos pareceres)
