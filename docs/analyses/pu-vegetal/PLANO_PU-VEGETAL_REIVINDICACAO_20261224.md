---
schema: ACERVO_NOTA_R1
gaveta: pu-vegetal
frente: PU-VEGETAL
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
data_revisao: 2026-12-24
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
titulo: "Reivindicacao da gaveta pu-vegetal e recebimento do handoff de BAMBU-PASSIVO-AMBIENTAL — plano de trabalho 2026-12-24"
versao: 1
---

# Plano de trabalho — regencia PU-VEGETAL, 2026-12-24

## 1. Ato e escopo

- **Ato**: o soberano declarou a frente **PU-VEGETAL** regente de si mesma nesta rodada ("voce assume
  agora como editor, executor, regente da frente PU Vegetal") e autorizou verificar o PR 480
  (handoff de BAMBU-PASSIVO-AMBIENTAL), conferir a custodia do material historico e o reprocessamento
  pela R4, varrer o acervo Advances in Bamboo Science (254 PDFs) por citacao de PU vegetal, aprofundar
  a pesquisa e reivindicar a gaveta.
- **Escopo de escrita**: `docs/analyses/pu-vegetal/**`. Nada de outra frente foi alterado.
- **O que esta rodada NAO faz**: nao altera `_privado/`, nao cria frente nova, nao promove estado
  documental a homologado, nao substitui ficha existente, nao apaga duplicata.

## 2. Recebimento do PR 480 (BAMBU-PASSIVO-AMBIENTAL -> PU-VEGETAL)

O PR 480 entrou em `main` em 1a886801 (merge 2026-12-24). Conteudo conferido: `HANDOFF_PU-VEGETAL_20261224.md`
na gaveta de origem, com apontador no README. O handoff e insumo de leitura, nao ordem; a decisao de
incorporar e desta frente. Decisoes tomadas agora:

| item do handoff | decisao | onde |
|---|---|---|
| Lopes et al. (2021) x `lopes-2020-osb-residuos-bambu.md` (mesmo trabalho, dissertacao anterior) | **nao duplicar**; manter a ficha da dissertacao (2020); registrar no indice que o artigo e a mesma autoria/linha | esta nota |
| Zaia et al. (2015) sem ficha propria | **pendente** — criar ficha propria a partir do PDF ja custodiado V03 no lote R4 da frente emissora, apos confirmar hash no `CUSTODIA_R4_20261224.json` pelo proprio PDF | fila |
| Bertolini (2011) CCB/Pinus + PU mamona; Bertolini et al. (2014) CCA/Pinus | **citar** como antecedentes de PU de mamona com residuo preservado (CCB/CCA), separados do residuo de bambu sem preservante; ficha propria nesta gaveta na rodada seguinte | fila |
| Pendentes de aquisicao (Kartal 2001; Clausen 2006; zinco-borato 2014; Bertolini 2014 tese; chopstick 2025; OSHA; patente BR) | **leitura**: ficam na frente emissora; esta frente consulta se sobreviverem | nada |
| Limite: PU vegetal nao neutraliza preservante; destinação do residuo tratado e da frente emissora | **acatado** como limite declarado | esta nota |

## 3. Custodia do material historico e reprocessamento R4

Medido em `main` 1a886801:

- `RECORTE_PU_VEGETAL_R1.json`: 42 arquivos `.md` herdados da R1, 36 fichas, 36 PDFs custodiados localmente,
  1.981 paginas; 0 PDFs no Drive no recorte; 21 fichas sem ancora de pagina; 1 hash declarado em ficha
  nao confere; 2 fichas em `homologado-documentalmente` (a corrigir por reconciliacao).
- `CUSTODIA_FICHAS_20261218.md`: os 36 PDFs subiram ao Drive em 18/12/2026 (36 de 36), com correcao de
  contagem registrada (antes 0 de 36).
- `MAPA_DE_REPROCESSAMENTO_PU_VEGETAL_20261216.md` declarava a custodia no Drive como nao feita; esta
  declaracao esta desatualizada pelo registro de 18/12 e sera reconciliada na proxima rodada.
- **Conclusao medida**: a custodia local e a do Drive estao feitas para o recorte herancado; o
  reprocessamento pela R4 (re-extracao, ancoras de pagina, claims tipados, OCR so onde houver texto
  citavel) permanece pendente para as 21 fichas sem ancora e para o hash discrepante.

## 4. Gaveta Advances in Bamboo Science (254 PDFs) — resultado da varredura

Ver `VARREDURA_BAMBOO_SCIENCE_254_PU_VEGETAL_20261224.json`. 254/254 sha256 conferidos contra
`MANIFESTO_BAMBOO_SCIENCE_254.json`. Achado primario:

- **Napolitano et al. (2024), Advances in Bamboo Science 9:100115, DOI 10.1016/j.bamboo.2024.100115** —
  paineis sanduiche com pele de aluminio, nucleo de aneis de Bambusa tuldoides e adesivo PU de oleo
  de mamona fornecido pela Imperveg (Brasil, composicao A:B 1:1,2). Envelhecimento em umidade: o PU
  ganha propriedades com exposicao a agua (modulo compressivo +261 %, resistencia +373 % em 30 dias
  a 100 % RH; tracao +38,5 % modulo, resistencia sem mudanca significativa), atribuido a trimerizacao
  de isocianato; os paineis perdem carga maxima a 100 % RH/30 dias. **Nao fichado** em pu-vegetal ate
  24/12/2026.
- Oito outros PDFs mencionam "polyurethane" ou "castor oil", todos em revisao, referencia, adesivo de
  prateleira ou TPU termoplastico; nenhum outro com PU de mamona em bambu.

## 5. Fila da frente (para a proxima rodada, dentro do write_scope)

1. Ficha propria de Napolitano et al. 2024 (fonte custodiada no lote de 254; sha no manifesto).
2. Ficha propria de Zaia et al. 2015 e fichas ou citacoes de Bertolini 2011 e 2014 (fontes V03-V01-V02
   do lote R4 da frente emissora no `_privado`).
3. Reprocessamento R4 das 21 fichas sem ancora de pagina e do hash discrepante do recorte R1.
4. Reconciliacao da declaracao "custodia no Drive nao feita" no `MAPA_DE_REPROCESSAMENTO_...`.

## 6. O que este documento nao e

Nao e homologacao, nao e parecer de auditoria, nao autoriza publicacao, nao substitui ficha de fonte.
