---
schema: ACERVO_RECORTE_BAMBU_CARBONO_R4
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Recorte da gaveta bambu-carbono pela leitura do corpo do corpus — 254 PDFs do Advances in Bamboo Science (R4, 24/12/2026)"
gaveta: bambu-carbono
frente: BAMBU-CARBONO
data_revisao: 2026-12-24
responsavel_curadoria: Fabio Takwara
declaracao_ia: "triagem assistida por inteligencia artificial sobre as extracoes custodiadas; conferencia humana pendente"
---

# Recorte da gaveta bambu-carbono — triagem pela leitura do corpo (R4)

> **O que este documento é.** Refaz, sobre o acervo inteiro de *Advances in Bamboo Science* (254 PDFs),
> a triagem de 20/12/2026 (`RECORTE_BAMBU-CARBONO_R1.json`), que tinha olhado só a página 1 (título e DOI).
> Aqui a triagem lê o **corpo** das 249 extrações EN custodiadas e conta, em cada obra, os termos da gaveta —
> antes de qualquer fichamento. O resultado são as obras que a triagem por título não via.

## 1. Medição

- **Corpus:** 254 PDFs do acervo `bambu-science-r1` (manifesto `MANIFESTO_BAMBOO_SCIENCE_254.json`).
- **Leitura:** 249 extrações EN integral do lote `lote_producao_final_2026-08-27` (cada uma com marcador
  de página), cortadas na seção de referências para não contar nome de obra citada.
- **5 PDFs sem extração custodiada** (excluídos como modelo de treino no inventário de 27/08/2026):
  *An overview of bamboo cultivation in Southern Italy* (100002), *Allometric models for estimating
  biomass storage and carbon* (100008), *Karyology of eight bamboo species…* (100022), *The use of a
  bamboo reinforced concrete foundation…* (100056), *A novel dataset for green bamboo compressive…*
  (100113). Dois deles (100002, 100008) interessam ao carbono e ficam registrados como lacuna de
  extração: não foram lidos e não entram em nenhuma contagem desta triagem.
- **Termos contados:** biochar; charcoal / carbonization / pyrolysis; activated carbon; carbon stock /
  storage / sequestration / content; allometric; carbon credit / market / trading / finance / offset /
  REDD / MRV / Verra / Gold Standard; ash (contexto de carvão).

## 2. Resultado

| Estado | Obras |
|---|---:|
| Fichadas em 20–23/12/2026 (recorte R1, leitura integral) | 25 |
| **Novas — fichadas em 24/12/2026 (R4, leitura integral)** | **19** |
| Novas triadas, sem ficha ainda | 4 |
| Fora (termos abaixo do limiar) | 201 |
| Sem extração custodiada | 5 |
| **Total** | **254** |

A triagem automática classifica em **forte** (`novo-A`: ≥25 menções somadas de produto — biochar, carvão,
carbonização, pirólise — **ou** ≥10 de alometria **ou** ≥10 de crédito com ≥10 de estoque) e **média**
(`novo-B`: ≥8 de produto, ou ≥15 de estoque+alometria, ou ≥4 de crédito). As classes que o script grava são só
essas duas, mais `fichada-25`, `fora` e `sem-extracao-custodiada`: "triada sem ficha" **não** é uma classe do
script, é decisão editorial tomada depois, na leitura do corpo.

Contagem do script: **10 forte + 13 média = 23 candidatas novas**. Delas, **19 foram fichadas** (9 das 10
fortes e 10 das 13 médias) e **4 ficaram triadas sem ficha** (3 de entrada média e 1 de entrada forte — a
100024, descartada na leitura). Ou seja: a entrada em ficha **não** é o limiar do script — o limiar só ordena a fila;
o que decide é a leitura do corpo. As 4 sem ficha ficaram pelo limite da evidência: 100024 (carvão *ativado*
em meio de cultura in vitro — é o insumo laboratorial, não o carbono), 100032 (revisão de potencial
ecológico, carbono em segundo plano), 100047 (governança e mercado, carbono marginal) e 100063 (composição de
bambu de savana, pirólise 16×). Ficam registradas para a próxima rodada, sem ficha.

## 3. As 19 fichas novas (leitura integral, R4)

- `10.1016/j.bamboo.2022.100009` — Fighting climate change with bamboo in Africa: The case of Kyela, Rungwe (Vol1/Fighting-climate-change-with-bamboo-in-Africa--The-case-o_2022_Advances-in-B.pdf)
- `10.1016/j.bamboo.2022.100005` — Review (Vol1/The-current-status-and-potential-research-directions-of_2022_Advances-in-Bam.pdf)
- `10.1016/j.bamboo.2025.100126` — Bamboo forests in Anji, China: An emerging nature-based solution to tackle climate change (Vol10/Bamboo-forests-in-Anji--China--An-emerging-nature-based_2025_Advances-in-Bam.pdf)
- `10.1016/j.bamboo.2025.100173` — Harnessing the potentials of bamboo as a sustainable feedstock for (Vol12/Harnessing-the-potentials-of-bamboo-as-a-sustainable-f_2025_Advances-in-Bamb.pdf)
- `10.1016/j.bamboo.2025.100205` — Assessment of Bambusa vulgaris Schrad. ex J.C. Wendl., Dendrocalamus asper (Schult. & Schult.f.) Backer and Dendrocalamu (Vol13/Assessment-of-Bambusa-vulgaris-Schrad--ex-J-C--Wendl---Dendroc_2025_Advances.pdf)
- `10.1016/j.bamboo.2025.100209` — Beyond carbon: Navigating ecosystem service synergies and trade-offs in bamboo expansion (Vol13/Beyond-carbon--Navigating-ecosystem-service-synergies-a_2025_Advances-in-Bam.pdf)
- `10.1016/j.bamboo.2026.100259` — Effect of soil mounding on growth and barrier formation of bamboo bio-fence under close spacing in semi-arid conditions (Vol16/Effect-of-soil-mounding-on-growth-and-barrier-formation-of_2026_Advances-in-.pdf)
- `10.1016/j.bamboo.2026.100253` — Harnessing the potential of bamboo for sustainable livelihoods in (Vol16/Harnessing-the-potential-of-bamboo-for-sustainable-livel_2026_Advances-in-Ba.pdf)
- `10.1016/j.bamboo.2026.100250` — Palms and bamboos of Tanzania: Ecological, conservation and utilization structure (Vol16/Palms-and-bamboos-of-Tanzania--Ecological--conservati_2026_Advances-in-Bambo.pdf)
- `10.1016/j.bamboo.2026.100256` — Recent advances in the synthesis and application of bamboo-based (Vol16/Recent-advances-in-the-synthesis-and-application-of-bamboo-_2026_Advances-in.pdf)
- `10.1016/j.bamboo.2022.100012` — Review (Vol2/Potential-application-and-regeneration-of-bamboo-biocha_2023_Advances-in-Bam.pdf)
- `10.1016/j.bamboo.2023.100029` — June 2023 2773-1391/© 2023 The Author(s). Published by Elsevier B.V. This is an open access article under the CC BY lice (Vol4/Evaluation-of-the-biomass--carbon-sequestered-and-microbiot_2023_Advances-in.pdf)
- `10.1016/j.bamboo.2023.100049` — November 2023 2773-1391/© 2023 The Authors. Published by Elsevier B.V. This is an open access article under the CC BY-NC (Vol5/Use-of-the-Wise-method-as-a-pretreatment-for-the-selective_2023_Advances-in-.pdf)
- `10.1016/j.bamboo.2023.100054` — December 2023 2773-1391/© 2023 The Author(s). Published by Elsevier B.V. This is an open access article under the CC BY- (Vol6/Advancing-circular-economy-for-the-growth--root-development-_2024_Advances-i.pdf)
- `10.1016/j.bamboo.2024.100060` — February 2024 2773-1391/© 2024 The Author(s). Published by Elsevier B.V. This is an open access article under the CC BY- (Vol6/Integrated-CO2-hydrothermal-carbonization-and-high-temperat_2024_Advances-in.pdf)
- `10.1016/j.bamboo.2023.100055` — January 2024 2773-1391/© 2023 The Author(s). Published by Elsevier B.V. This is an open access article under the CC BY-N (Vol6/Remote-sensing--allometry--and-carbon-stocks-of-Phyllosta_2024_Advances-in-B.pdf)
- `10.1016/j.bamboo.2024.100067` — March 2024 2773-1391/© 2024 The Authors. Published by Elsevier B.V. This is an open access article under the CC BY-NC li (Vol7/Valorization-of-bamboo-charcoal-as-a-low-cost-adsorbent-_2024_Advances-in-Ba.pdf)
- `10.1016/j.bamboo.2024.100105` — Solid residues after gasification of agricultural residues as scalable and economical CO2 adsorption materials (Vol8/Solid-residues-after-gasification-of-agricultural-residue_2024_Advances-in-B.pdf)
- `10.1016/j.bamboo.2025.100219` — Transforming economic and environmental sustainability through bamboo: (vol14/Transforming-economic-and-environmental-sustainability-_2026_Advances-in-Bam.pdf)

### 3.1. As 4 triadas e não fichadas

- `10.1016/j.bamboo.2023.100024` — In vitro cloning of Bambusa vulgaris Schrad. ex J. C. Wendl.: Effect of culture (Vol3/In-vitro-cloning-of-Bambusa-vulgaris-Schrad--ex-J--C--Wendl_2023_Advances-in.pdf) — termos: {'carvao': 26}
- `10.1016/j.bamboo.2023.100032` — June 2023 2773-1391/© 2023 The Authors. Published by Elsevier B.V. This is an open access article under the CC BY licens (Vol4/Potentials-of-bamboo-and-its-ecological-benefits-_2023_Advances-in-Bamboo-Sc.pdf) — termos: {'biochar': 1, 'carvao': 4, 'ativado': 2, 'estoque': 25, 'credito': 8}
- `10.1016/j.bamboo.2023.100047` — October 2023 2773-1391/© 2023 The Author(s). Published by Elsevier B.V. This is an open access article under the CC BY l (Vol5/Determinants-and-governance-of-bamboo-production-and-ma_2023_Advances-in-Bam.pdf) — termos: {'carvao': 12, 'estoque': 10, 'credito': 3}
- `10.1016/j.bamboo.2024.100063` — February 2024 2773-1391/© 2024 The Author(s). Published by Elsevier B.V. This is an open access article under the CC BY- (Vol6/The-chemical-composition-of-Savannah-bamboo--Oxytenanthera-ab_2024_Advances-.pdf) — termos: {'carvao': 11}

## 4. O que a triagem por corpo encontrou que a por título não via

A triagem de 20/12 só olhava o **título** e achou 25 obras. A leitura do corpo mostrou outras **19**, e o
motivo é a distância entre título e objeto: título sem a palavra "carbono" que, no corpo, trata de
carvão, biocarvão, pirólise, alometria ou crédito:

- **100012** — "potential application and regeneration of bamboo biochar for wastewater treatment":
  biochar de bambu 228 vezes no corpo; título só dizia "biochar" no meio da frase.
- **100205** — carvão de três espécies em Uganda; título sem a palavra carbono.
- **100256** — "bamboo-based carbonaceous materials for environmental remediation": revisão de 16
  páginas com biochar, carvão ativado, hidrochar; título sem "carbon".
- **100029** — estoque de *B. vulgaris* na Nigéria; título sem "carbon".
- **100009** — bambu na Tanzânia para a AFR100; título sem "carbon".
- **100259** — cerca viva de bambu com amontoamento; título sem "carbon", corpo com 26 menções a crédito
  e 15 a sequestro.

## 5. O que muda na contagem da gaveta

- **Fichas científicas do acervo Bamboo Science:** 25 → **44**.
- **Sublinhas:** a por-corpo acrescenta massa em `biochar` (100012, 100054), `produto` (100067, 100205,
  100173, 100256, 100049, 100060, 100105) e `estoque` (100009, 100055, 100029, 100005, 100209, 100259),
  e põe a primeira obra de `credito` do Bamboo Science além do 100179 (100253, 100126, 100250).
- **Lacuna que permanece:** cinza (0 nas 254) e os 5 PDFs sem extração — dois deles de carbono (100002,
  100008).

## 6. Limite da triagem

A contagem é por ocorrência de termo, não por relevância: uma obra pode citar "carbon stock" de
passagem e ainda assim ficar fora (foi o caso das 201). A leitura integral e o resumo de cada ficha são
o que transforma a contagem em achado. Os 201 ficam fora com a palavra registrada no JSON do recorte
(`recorte_r4.json`), para que a próxima triagem possa baixar o limiar sem reabrir o PDF.

## 7. Controle de revisão

- Instrumento em `em-revisao-documental`; homologação é ato humano.
- Script: `registro/triagem_carbono_corpo_20261224.py` (reproduz esta contagem a partir das extrações).
- JSON do recorte: `RECORTE_BAMBU-CARBONO_R4.json` — 254 linhas com estado e contagem de termos por obra.
- Revisão Codex e chancela humana: pendentes.
