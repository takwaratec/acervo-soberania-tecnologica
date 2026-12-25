---
schema: ACERVO_ATA_HOMOLOGACAO_R1
tipo_documental: documento-institucional
titulo: "Ata de homologação — gaveta bambu-passivo-ambiental, 2026-12-24"
gaveta: bambu-passivo-ambiental
frente: BAMBU-PASSIVO-AMBIENTAL
estado_documental: homologado-documentalmente
autoridade: soberano (Fabio Takwara)
data: 2026-12-24
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
homologacao_automatica: false
versao: 1
data_revisao: 2026-12-24
---

# Ata de homologação — gaveta `bambu-passivo-ambiental`

## 1. O ato

Em **24 de dezembro de 2026**, o soberano **Fabio Takwara** determinou por ordem expressa:
"Homologar". O ato alcança a curadoria da frente **BAMBU-PASSIVO-AMBIENTAL** — o estado da arte em
prosa, a edição de leitura e as 16 fichas da gaveta —, produzida entre 23 e 24 de dezembro de 2026 e
corrida por:

- **auditoria interna adversarial (Teco, leitura apenas)**: R1 reprovou com defeitos de conferência,
  corrigidos; R2 aprovou com ressalva, acatada; R3 (alvo `d9bb8cfa`) — **APROVADO COM RESSALVAS**, só
  notas de nível BAIXO (`auditoria_interna_teco/PARECER_TECO_R3.md`);
- **auditoria externa (Sol)**, rodada R5 (alvo `74ad64b7`, PR #484) — **APROVADO COM RESSALVAS**,
  F01 (ALTO, bloqueava a homologação) e F02–F05, todos acatados pontualmente em `ac067bce`
  (`auditoria_sol_r5/PARECER_SOL_R5.md`, `NOTA_R6_CORRECAO_SOL_20261224.md`);
- **selo R6** sobre o commit de acatamento `ac067bce` (manifesto `fea2501408a14f99…`, 35.026 B;
  resposta `9d0cc7272daaef1d…`; `SELOS.md` com 6 selos, 0 órfãos);
- **custódia privada das 19 obras** (53.690.252 B) conferida por sha256, 19/19 no disco e 19 no remote
  (`gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-passivo-ambiental-auditoria-20261223/pdf`).

## 2. O que este ato homologa

**Homologar a ficha homologa o instrumento de leitura; não homologa a fonte no corpus.**

| objeto | estado após este ato |
|---|---|
| 16 fichas (`ficha-*.md`) | `homologado-documentalmente` |
| estado da arte em prosa (195 l.) | `homologado-documentalmente` |
| edição de leitura (`LEITURA_…md` e `.html`, 15 seções) | `homologado-documentalmente` |
| 19 PDFs custodiados | **não homologados** — privados, de terceiros, proveniência por sha256 |
| selos R1–R6 e pacotes das rodadas anteriores | **preservados**; nenhum sobrescrito |
| notas de rodada, custódias, pendências, instrumentos | permanecem ferramentas de registro |

## 3. O escopo — e ele é restritivo

O que este ato autoriza: tratar a curadoria da gaveta como **homologada documentalmente** para o
fechamento editorial da frente e para a redação derivada (peça Almanakê, artigos).

O que este ato **não** autoriza nem valida:

- substituição do corpus do Acervo Soberania Tecnológica;
- publicação, depósito Zenodo ou divulgação por conta do ato;
- validação experimental de qualquer resultado: nem do PU vegetal como imobilizador de borato, nem do
  CCB/CCA em painéis, nem do tratamento em campo;
- homologação das obras de outras gavetas (`bambu-tratamento`, `pu-vegetal`), tocadas apenas por
  referência ou pelo `HANDOFF_PU-VEGETAL_20261224.md`;
- homologação das fontes que permanecem **pendentes de aquisição** (`PENDENCIAS_*`).

## 4. O que fica homologado, ficha a ficha

| ficha | ano | custódia |
|---|---|---|
| Liese 1981 — métodos de tratamento e preservação | 1981 | D01 |
| Jayanetti & Follett 1998 — bambu na construção | 1998 | D04 |
| EPA 2008 — boro, saúde | 2008 | D28 |
| OMS 2009 — boro (ficha química) | 2009 | D29 |
| Singer 2010 — notas sobre preservação com boratos | 2010 | D08 |
| Stamm & Vahanvati 2018 — guia de tratamento (Vanuatu) | 2018 | D10 |
| Mankou (FODER) 2019 — treinamento nos Camarões | 2019 | D11 |
| Bharat Skills — Bamboo Works 3.0 (currículo) | 2025 | D19 |
| Kouyoumji, Heisel & Lopez 2022 — caso filipino | 2022 | D23 |
| WBO 2026 — requisitos de certificação | 2026 | W03 |
| WBO 2026 — prospecto das duas edições | 2026 | W04/W05 |
| IStructE 2025 — manual de aplicação da ISO 22156:2021 | 2025 | R3 |
| Bertolini 2011 — Pinus/CCB + PU de mamona | 2011 | V01 |
| Bertolini et al. 2014 — Pinus/CCA + PU de mamona | 2014 | V02 |
| Zaia et al. 2015 — partículas de bambu + PU de mamona | 2015 | V03 |
| Lopes et al. 2021 — fibra residual de bambu × OSB | 2021 | V04 |

## 5. Achados que a homologação congela

- **Bertolini (2011)** — a fonte declara perda de **19 %** de boro na prensagem; os valores da Tabela
  31 (4,7 → 4,1; 2,1 → 1,6; 0,7 → 0,4 kg/m³) dão **42,9 %** para o boro (12,8 % CrO₃; 23,8 % CuO). A
  divergência está registrada na ficha sem escolha; não é balanço de massa fechado nem emissão.
- **Envelhecimento** — ASTM G155, equivalente a 1 ano, sem perda de MOR/MOE à flexão; é
  físico-mecânico, não liberação de contaminante.
- **WBO** — programa lançado em 20/01/2026; Sumatra abr/2026 reconhecida como «World Bamboo Certified
  Training»; jul/2025 anterior ao lançamento, reconhecimento não confirmado.
- **Hipótese autoral** — PU vegetal como imobilizador de borato é hipótese em investigação, sem
  demonstração em nenhum dos quatro estudos; a matriz não a apresenta como solução.
- **Terminologia** — «sem preservante declarado» onde o artigo não declara; 35 objetos documentais
  (16 fichas + 19 PDFs), não 35 obras.

## 6. O que permanece aberto (e não impede a homologação)

- aquisição: relatórios e compêndios listados em `PENDENCIAS_AQUISICAO_20261223.json`,
  `PENDENCIAS_AQUISICAO_R3_20261223.json` e `PENDENCIAS_VALORIZACAO_20261224.json` (INBAR 2022, FAO
  1106/1959, Grover 1961–1968, Compendium 2003, TGN03/Arup, Kartal 2001, Clausen 2006, zinco-borato
  2014, tese Bertolini 2014, chopstick 2025, OSHA, patente BR);
- dossiê curricular da WBO (ementas, rubricas, substância e Resíduo por tratamento);
- agenda experimental E0–E6 da hipótese de valorização;
- parecer Teco próprio sobre V01–V04 (não houve; o parecer Sol R5 examinou os quatro originais).

## 7. Próximo passo autorizado

Fechamento editorial da frente: a peça do Almanakê e o relatório final podem ser redigidos a partir
das fichas homologadas. Qualquer alteração substantiva posterior à homologação reabre a ficha
afetada e volta a `em-revisao-documental`.

---

**Base técnica do ato:** `SELOS.md` (6 selos, 0 órfãos) · selo R6 sobre `ac067bce` ·
`auditoria_sol_r5/PARECER_SOL_R5.md` (APROVADO COM RESSALVAS) ·
`auditoria_interna_teco/PARECER_TECO_R3.md` (APROVADO COM RESSALVAS, só BAIXO) ·
`NOTA_R6_CORRECAO_SOL_20261224.md` · `MAPA_CUSTODIA_SOL_R6_ac067bce.md` · branch
`hermes/bambu-passivo-homologacao-20261224`.
