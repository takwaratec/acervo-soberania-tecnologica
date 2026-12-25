---
schema: ACERVO_GAVETA_R1
tipo_documental: indice
titulo: "Passivo químico e responsabilidade ambiental do bambu"
gaveta: bambu-passivo-ambiental
frente: BAMBU-PASSIVO-AMBIENTAL
estado_documental: em-revisao-documental
versao: 1
data_revisao: 2026-12-23
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
objeto: "transmissão do conhecimento sobre os passivos químicos da preservação do bambu — resíduos, toxicidade e exposição, perdas, efluentes, beneficiamento, lixiviação, pós-uso, ciclo de vida, recuperação e destinação, infraestrutura, responsabilização, custos, currículos e certificações — de Walter Liese ao presente, com prioridade às obras que influenciam pequenos produtores e comunidades rurais"
frente_relacionada: BAMBU-TRATAMENTO
declaracao_ia: "indice escrito com assistencia de IA a partir da medicacao do proprio acervo; conferencia humana pendente"
---

# Passivo químico e responsabilidade ambiental do bambu

Esta gaveta reúne o que se sabe sobre o passivo químico da preservação do bambu: o que se perde no
preparo, no tratamento, na limpeza e no armazenamento; o que sobra no beneficiamento, no uso e no
pós-uso; quem responde por limpar, transportar, receber e pagar; e o que a formação técnica, os
manuais e as certificações ensinam — ou deixam de ensinar — a respeito. O recorte não é o produto
comercial nem o elemento químico isolado. É a trajetória do agente e a responsabilidade por seus
resíduos ao longo da cadeia do bambu.

A frente foi aberta no ledger `r4-claims` em 2026-12-23 (commit `382e69bf6`, 41 frentes_abertas,
por ato do soberano sobre o handoff R2 `BAMBU_PASSIVO_AMBIENTAL_LIESE_WBO_CUSTODIA_FICHAMENTO_R2`).
A separação da frente BAMBU-TRATAMENTO foi aprovada em princípio; a gaveta começa vazia e começa
pelo registro do que já existe custodiado.

## Fronteira com BAMBU-TRATAMENTO

- Preservação, fitossanidade, agente e processo, penetração, retenção, eficácia, durabilidade,
  ensaios e adequação técnica ficam em [BAMBU-TRATAMENTO](../bambu-tratamento/README.md).
- Passivo, resíduo, toxicidade e exposição, perdas, efluentes, beneficiamento, lixiviação, pós-uso,
  ciclo de vida, recuperação e destinação, infraestrutura, responsabilização, custos, currículos e
  certificações (inclusive WBO) ficam nesta gaveta.
- Obras de escopo misto (Liese 1981/1994/2003, Kumar/Compendium, manuais EBF/UNIDO/INBAR, Kaminski,
  Kouyoumji) preservam a ficha canônica onde ela existe e recebem aqui vínculo secundário e análise
  temática; a mesma edição e o mesmo hash não geram dois registros primários.
- BORO segue como subtema de BAMBU-TRATAMENTO e, quanto a seus passivos, desta frente. Nada é
  apagado nem reclassificado por conta própria.

## Estado do lote 0 (2026-12-23)

Aberto o registro, o primeiro lote é o que já estava levantado no handoff R2 e foi custodiado em
área privada (`_privado/fontes-documentais/bambu-passivo-ambiental-20261223/`, gitignored):

- 14 PDFs novos custodiados (sha256 no inventário), 6 originais idênticos a arquivos já custodiados
  em `_privado` (D02, D03, D04, D12, D22, D24 — reaproveitados pelo mesmo hash, sem duplicar
  binário) — ver [`CUSTODIA_LOTE0_20261223.json`](CUSTODIA_LOTE0_20261223.json).
- 17 linhas de primeira passagem na [`MATRIZ_CONTINUIDADE_LOTE0_20261223.csv`](MATRIZ_CONTINUIDADE_LOTE0_20261223.csv),
  com página, hash e classificação de continuidade (T/P/A/O/E/I); é leitura de texto extraído, com
  conferência visual das páginas ainda pendente.
- Pendências de aquisição e tentativas registradas em
  [`PENDENCIAS_AQUISICAO_20261223.json`](PENDENCIAS_AQUISICAO_20261223.json) — entre elas INBAR 2022,
  UNIDO/KEFRI BamCraft 2012, Bamboo U (módulo 3, lição 2 e roadmap), Kaminski 2022, van der Lugt e
  King 2019, Arup 2018, INBAR TR22 (Compendium), EBF 2003/2005, INBAR TR20 e o bloco Liese
  1959–1987/2004–2015.

## Estado do lote 1 (2026-12-23)

Entraram na gaveta, ainda em revisão documental:

- Dez fichas novas, com fontes conferidas contra as extrações: D04 (TR15), D08 (ECHO), D10 (Unido/
  Vanuatu), D11 (FODER/Camarões), D19 (Bharat Skills), D23 (Kouyoumji 2022), D28 (EPA), D29 (OMS),
  W03 (WBO Requirements) e W04/W05 (WBO Prospecto, duas edições numa ficha, declarado).
- [`estado-da-arte-passivo-bambu.md`](estado-da-arte-passivo-bambu.md), em prosa.
- Correção de registro: o arquivo então nomeado D27 não é a resenha do *Bamboo Preservation Compendium*
  — é a resenha da FAO de *Paragons of forest management in Central Africa* (Unasylva 214/215, 2003);
  foi renomeado e a pendência da resenha do Compendium ficou registrada.

## Estado da R2 (2026-12-23)

Substituição da prosa do estado da arte e da edição de leitura pelas redações candidatas R2
(`Síntese Curatorial Baseada em Evidências`), que incorporam a linha do tempo probatória de
1951 a 2026 e a genealogia Liese–INBAR–EBF–extensão rural–WBO:

- [`estado-da-arte-passivo-bambu.md`](estado-da-arte-passivo-bambu.md) — versão 2, com a
  cronologia marcada por tipo de evidência (B, D, F, E, P), mapa de confiança e agenda científica.
- [`LEITURA_estado-da-arte-passivo-ambiental.md`](LEITURA_estado-da-arte-passivo-ambiental.md) e
  o HTML derivado, regerado pelo mesmo gerador (que passou a converter os links do markdown e
  teve o gate de conteúdo ajustado: o texto R2 cita o Acervo, as fichas e permalinks).
- `MATRIZ_CONTINUIDADE_LOTE0_20261223.csv` cresceu de 17 para 36 linhas (antecedentes 1959–2003 e
  itens pendentes); `PENDENCIAS_AQUISICAO_20261223.json` passou a 20 itens, com a resenha da FAO de
  p. 82 localizada e custodiada.
- Nota de conferência: [`NOTA_R2_CONFERENCIA_20261223.md`](NOTA_R2_CONFERENCIA_20261223.md).

## Estado da R3 e da R4 (2026-12-23)

- R3 (PR #473): custódia de Liese 1980 (pp. 165–172), Liese 2019, manual IStructE 2025 (188 p.) e
  reconferência de Kouyoumji 2022 — [`CUSTODIA_R3_20261223.json`](CUSTODIA_R3_20261223.json),
  [`NOTA_R3_FECHAMENTO_20261223.md`](NOTA_R3_FECHAMENTO_20261223.md),
  [`PENDENCIAS_AQUISICAO_R3_20261223.json`](PENDENCIAS_AQUISICAO_R3_20261223.json).
- R4 (esta rodada): alinhamento da prosa à evidência nova — a advertência sanitária e a provisão
  pública estão em Liese 1980, p. 172 (não nascem em 1981); edição brasileira do manual é de maio de
  2004, do Instituto do Bambu (Maceió; CNPJ baixado em 20/06/2025); manual IStructE 2025, §§A5.4 (pp. 59–60) e A5.7.3 (p. 63), entra no corpo da leitura e na
  ficha [`ficha-istructe-2025-manual-iso22156.md`](ficha-istructe-2025-manual-iso22156.md); matriz e referências ajustadas —
  [`NOTA_R4_ALINHAMENTO_20261223.md`](NOTA_R4_ALINHAMENTO_20261223.md).

## O que ainda não existe

O dossiê WBO (portal e listas de acreditados) e a conferência página por página dos novos
originais de 1959–2003 ainda não foram feitos. As aquisições pendentes estão em
[`PENDENCIAS_AQUISICAO_20261223.json`](PENDENCIAS_AQUISICAO_20261223.json). Nada é homologado:
o estado documental de todos os arquivos é em-revisão-documental.

## Regra de leitura

A matriz desta gaveta distingue formulação, agente, concentração, massa, condições de uso e país;
trata evidência de ausência em uma página como ausência na página examinada, nunca no curso ou na
obra inteira; e não converte recomendação histórica de destinação em procedimento contemporâneo.

## Lote de valorização (2026-12-24)

Novo lote R4 (`CUSTODIA_R4_20261224.json`): P01–P04 custodiados e fichados —
Bertolini (2011, USP/CCB em Pinus), Bertolini et al. (2014, CCA), Zaia et al. (2015, bambu sem
preservante) e Lopes et al. (2021, fibra residual de bambu/OSB). Quadro comparativo em
`QUADRO_COMPARATIVO_VALORIZACAO_PU_VEGETAL_20261224.csv`; pendências complementares em
`PENDENCIAS_VALORIZACAO_20261224.json`. A hipótese de valorização (PU vegetal) entra no estado da
arte e na LEITURA (seção 11) como hipótese autoral em investigação, não como solução.

### Indicação a PU-VEGETAL (2026-12-24)

A sobreposição com a gaveta `pu-vegetal` (Lopes 2021 × `lopes-2020-osb-residuos-bambu.md`;
Zaia et al. 2015 só citado no Barbirato; Bertolini 2011/2014 ausentes) está registrada no
`HANDOFF_PU-VEGETAL_20261224.md`, endereçado ao regente da frente PU-VEGETAL. Nada foi escrito
em `docs/analyses/pu-vegetal/` por esta frente.

### Nota de contagem (F05, parecer Sol R5)

O manifesto do pacote Sol contabiliza 35 objetos documentais: 16 fichas (documentos derivados) e 19
PDFs (obras custodiadas). Não são 35 obras distintas — as fichas não contam como fonte primária no
critério do próprio manifesto. Contagem de obras = 19 custodiadas neste pacote; o acervo da gaveta
tem mais obras do que as fichadas aqui.

### Homologação (2026-12-24)

O soberano homologou a curadoria da gaveta — 16 fichas, estado da arte e edição de leitura passam a
`estado_documental: homologado-documentalmente` (ver `ATA_DE_HOMOLOGACAO_20261224.md`). Base: parecer
Teco R3 (ressalvas BAIXO), parecer Sol R5 (APROVADO COM RESSALVAS; F01–F05 acatados em `ac067bce`),
selo R6. Homologação documental não é validação experimental nem autoriza publicação ou depósito.
