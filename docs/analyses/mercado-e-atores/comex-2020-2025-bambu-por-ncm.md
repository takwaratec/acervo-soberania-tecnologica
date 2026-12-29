---
tipo_documental: ficha-cientifica
estado_documental: em-revisao-documental
versao: 2
versao_anterior: "v1 (homologada documentalmente em 2026-12-29, PR #574, snapshot eae8dbbb)"
homologacao_automatica: false
fonte_primaria: "base bruta do Comex Stat (MDIC), arquivos anuais de exportação e importação 2020-2025 + NCM"
identificador: "https://comexstat.mdic.gov.br/"
proveniencia: "15 arquivos custodiados com sha256 em CUSTODIA_COMEX/REGISTRO_CUSTODIA.json; ~118 MB por ano de bruto; recorte por lista de 18 NCM de bambu"
hash_sha256: "32ab18a470110c1f64f88871d7c5ea62f4a95b36eab76f9fe8224c8d753e98a0"
data_revisao: 2026-12-29
responsavel_curadoria: Fabio Takwara
gaveta: mercado-e-atores
frente: MERCADO-E-ATORES
---

# Comércio exterior de bambu por NCM — Comex Stat (2020-2025)

## 1. Identificação e contexto

| Campo | Informação conferida |
|---|---|
| Fonte | Comex Stat — Ministério do Desenvolvimento, Indústria, Comércio e Serviços |
| Base | arquivos anuais brutos de exportação e importação, 2020 a 2025, mais a tabela de NCM |
| Recorte | **18 NCM distintos** no período, lista custodiada em `BAMBU_POR_NCM_2020_2025.csv` (união anual com valor positivo: **17** em 2020–2022 e **18** em 2023–2025; importação: 16 em 2020–2022, 18 em 2023–2024 e **17** em 2025; exportação: 15 em 2020–2021, 14 em 2022 e 16 em 2023–2025) |
| Cobertura temporal de 2025 | **Ano completo (meses 1 a 12)**, confirmado por script em `IMP_2025.csv` (`CO_MES` = 1..12) |
| Unidade | US$ FOB e quilograma líquido |
| Extensão | 193 linhas no recorte agregado; a base bruta é de ~118 MB por ano |
| Menções a bambu | o recorte é integralmente de bambu |

**O que esta ficha mede e o que ela não mede.** Mede **o que entrou e saiu do país declarado sob os 18 códigos do período**. Não mede a produção nacional, não
mede o mercado interno e **não mede o bambu que entrou classificado como madeira, plástico ou móvel genérico** — bambu não tem NCM próprio.

## 2. Estrutura e organização

A base é relacional: um registro por NCM, por fluxo e por ano, com valor em dólar e peso em quilo. O recorte agregado tem 193 linhas. **Reconciliação por script sobre o CSV custodiado:** a união anual de códigos com valor positivo soma **17 NCM em 2020, 2021 e 2022** e **18 NCM em 2023, 2024 e 2025**. O código **`4418.73.00`** (*piso de bambu*) já registra movimento desde **2020**; o 18º código, **`4418.91.00`** (*obras de carpintaria de bambu*, distinto de `4421.91.00`, *outras obras em bambu*), tem sua **primeira ocorrência no fluxo em 2023** (2023–2025), e em 2025 registrou apenas exportação (US$ 306; 20 kg) e zero importação. Essa distinção separa a primeira ocorrência no fluxo da data de vigência na nomenclatura e explica por que 2025 tem **17 códigos na importação** e **16 na exportação**. **Ressalva declarada:** a passagem de 2022 para 2023 mistura variação real de fluxo com a entrada de `4418.91.00` na série.

## 3. Problema e objetivos

**Pergunta:** quanto vale o bambu que o Brasil compra e vende, de que tipo, e o saldo melhora ou piora?

**Por que importa para o eixo:** é a **única medição em valor** que existe da cadeia nacional. A tese de 2019 mede atores; esta base mede **dinheiro**,
e é anual.

## 4. Referencial

Estatística de comércio exterior por Nomenclatura Comum do Mercosul (NCM, base SH). A limitação estrutural do referencial é conhecida: **código
não é produto**, e produto de bambu se distribui entre códigos genéricos.

## 5. Metodologia

1. **Seleção dos NCM** que declaram bambu na descrição (**18 códigos distintos no período 2020–2025**: 17 com movimento em 2020–2022 e 18 em 2023–2025, de bambu bruto para cestaria a móveis, obras de carpintaria e pasta para papel).
2. **Extração** dos arquivos anuais brutos do Comex Stat (`IMP_2020.csv` a `IMP_2025.csv` e `EXP_2020.csv` a `EXP_2025.csv`, confirmando meses 1–12 em 2025), sem filtro de valor mínimo.
3. **Agregação** por ano e fluxo, somando valor FOB (US$) e peso líquido (kg) dos códigos com registro positivo em cada ano.
4. **Conferência** por sha256 dos 15 arquivos custodiados antes da soma.

## 6. Principais resultados

**A série completa, em US$ FOB:**

| ano | exportação | importação | saldo |
|---|---|---|---|
| 2020 | 140.499 | 19.114.266 | −18.973.767 |
| 2021 | 283.808 | 27.491.405 | −27.207.597 |
| 2022 | 322.565 | 28.578.817 | −28.256.252 |
| 2023 | 334.899 | 29.634.761 | −29.299.862 |
| 2024 | 383.832 | 38.518.861 | −38.135.029 |
| 2025 | 483.285 | 42.405.196 | −41.921.911 |

**A importação mais que dobrou em cinco anos** (×2,22) e o **déficit chegou a US$ 41,9 milhões em 2025** (×2,21 em relação a 2020). A exportação cresceu
mais em proporção (×3,44) e continua **88 vezes menor** que a importação em valor.

**Composição da importação em 2025 (17 NCM com importação positiva; `4418.91.00` teve apenas exportação em 2025):**

| NCM | descrição | US$ | % do total | US$/kg |
|---|---|---|---|---|
| 4421.91.00 | outras obras em bambu | 17.948.292 | **42,3%** | 1,22 |
| 4419.19.00 | outros artigos de mesa ou cozinha | 10.634.865 | **25,1%** | 2,49 |
| 4419.11.00 | tábua de cortar | 4.169.571 | 9,8% | 1,72 |
| 4602.11.00 | obras de cestaria | 3.744.697 | 8,8% | 2,22 |
| 4419.12.00 | hashi (pauzinho) | 3.121.510 | 7,4% | 1,18 |
| demais 12 códigos com importação positiva em 2025 | madeira perfilada (`4409.21.00`), móveis (`9403.82.00`), bambu bruto (`1401.10.00`), louça descartável (`4823.61.00`), pasta para papel (`4706.30.00`), compensado (`4412.10.00`), esteiras/divisórias (`4601.21.00`), piso (`4418.73.00`), assentos (`9401.52.00`), matérias para entrançar (`4601.92.00`), carvão (`4402.10.00`) e broto preparado (`20059100`) | 2.786.261 | 6,6% | — |

**Classificação 96,2% / 3,8% em 2025 (importação):** seis códigos classificados como matéria-prima ou insumo semiacabado (`4409.21.00`, `1401.10.00`, `4706.30.00`, `4412.10.00`, `4601.92.00` e `4402.10.00`) somam **US$ 1.606.711 (3,79% ≈ 3,8%)**; os demais 11 códigos importados somam **US$ 40.798.485 (96,21% ≈ 96,2%)** em bens transformados ou manufaturados.

**Os cinco primeiros códigos concentram 93,4% do valor importado.** Em peso líquido, o Brasil importou **27.159.957 kg (27.160 t)** e exportou **127.269 kg (127,3 t)** em 2025 — a tonelagem exportada equivale a **0,47%** da importada.

**O achado do preço por quilo:** em 2025 o Brasil **importou a US$ 1,56/kg e exportou a US$ 3,80/kg**. A diferença reflete pautas heterogêneas (importação de alto volume e baixo valor unitário versus exportação diminuta de itens de maior preço por quilo, sem que isso demonstre valor agregado industrial sistêmico). A pauta exportadora em 2025 é liderada pela mesma NCM `4421.91.00` (US$ 281.543, 58,3% do total), seguida de artigos de mesa ou cozinha (`4419.19.00`, US$ 85.895 a **US$ 11,54/kg**) e cestaria (`4602.11.00`, US$ 15.087 a **US$ 29,82/kg**).

## 7. Avaliação crítica e limitações

**O que a base faz bem:** é oficial, anual e auditável ao longo de seis anos (2020–2025), com ampliação de 17 códigos ativos (2020–2022) para 18 (2023–2025) pela entrada no fluxo de `4418.91.00`. Mede **valor FOB e peso líquido**, permitindo calcular o preço médio por quilo de cada código e acompanhar a redução da razão importação/exportação (de 136:1 em 2020 para 87,7:1 em 2025), ainda que o desequilíbrio permaneça muito grande.

**Limites que a ficha declara:**

- **Não há NCM exclusivo para toda a cadeia do bambu.** O recorte é uma **lista de 18 códigos no período** (17 com movimento em 2020–2022; 18 em 2023–2025), e produto de bambu fora dela não aparece. **O número é piso, não total.**
- **Importação não significa consumo final nem dimensão do mercado interno**: parte do que entra pode ser insumo ou revenda, e a base não mede produção doméstica.
- **Preço por quilo agrega produtos heterogêneos** — comparar US$ 1,56/kg com US$ 3,80/kg compara pautas diferentes, não competitividade nem valor agregado do mesmo produto.
- **Peso bruto e líquido não são a mesma coisa**: a base traz quilo líquido, e embalagem fica fora.
- **Nada aqui diz quem importa** — não há importador na base pública.
- **Cobertura temporal de 2025:** a conferência por script sobre `IMP_2025.csv` confirmou os 12 meses completos (`CO_MES` 1 a 12) para a importação; a cobertura mensal individual de `EXP_2025.csv` não foi reprocessada nesta rodada e fica declarada sem extrapolar além do verificado.

### 7.1 Limites da classificação aduaneira sobre composição material, biomassa efetiva e passivo ambiental

A NCM é um instrumento fiscal e estatístico de classificação de mercadorias, não um laudo químico ou de composição material. Por isso, quatro separações científicas são obrigatórias ao usar esta ficha:

1. **Valor FOB não equivale a peso, e peso líquido de mercadoria não equivale a massa de biomassa de bambu:** os percentuais **96,2%** (bens transformados/manufaturados, 11 NCM) e **3,8%** (matéria-prima/insumo semiacabado, 6 NCM) referem-se ao **valor FOB em dólares**, não à tonelagem. As **27.160 toneladas** importadas em 2025 representam o peso líquido total das mercadorias declaradas, incorporando resinas, adesivos, polímeros, vernizes, metais de fixação ou preservantes presentes nos produtos industrializados.
2. **Bens transformados não equivalem integralmente a *Bambu-Ware*:** a pauta aduaneira não permite separar quantitativamente que fração das entradas corresponde a bambu maciço, laminado colado (BLC), bambu engenheirado ou compósitos de resina melamina-formaldeído com carga de pó de bambu (*Bambu-Ware*). Não se pode afirmar que toda a pauta seja plástico recoberto por nomenclatura de bambu nem que todos os produtos sejam contaminados.
3. **Processos de tratamento e toxicidade não constam do Comex Stat:** a base não informa preservantes utilizados, teores de formaldeído/melamina, condições fabris na origem nem rotas de descarte pós-consumo no Brasil.
4. **Impacto potencial não é medição aduaneira:** a distinção entre impactos gerados na industrialização no exterior e responsabilidades de uso e destinação pós-consumo no Brasil pertence às frentes científicas dedicadas — ver sínteses homologadas de Bambu-Plástico ([estado-da-arte-bambu-plastico-unificado-r1.md](../bambu-plastico/estado-da-arte-bambu-plastico-unificado-r1.md)) e de Passivo Ambiental ([estado-da-arte-passivo-bambu.md](../bambu-passivo-ambiental/estado-da-arte-passivo-bambu.md)). Esta ficha não estima volume nem toxicidade de passivo ambiental.

## 8. Inserção no estado da arte

É a **segunda fonte primária do eixo** e a única em valor. Serve a quatro usos:

1. **Medir o déficit** — US$ 41,9 milhões em 2025 (mais que o dobro de 2020), mesmo com a razão importação/exportação caindo de 136:1 para 87,7:1.
2. **Mostrar a composição** — predominam largamente bens transformados ou manufaturados (**96,2%** em 11 NCM, com destaque para os quatro códigos de obras e artigos de mesa/cozinha, que somam **84,6%**), frente a **3,8%** em matéria-prima ou insumo semiacabado (6 NCM), sem equiparar todo o recorte a produto acabado.
3. **Cruzar com a tese** — Lima (2019, Tabela 15, p. 207) registra demanda por atributo técnico **independente de origem**; esta base traduz esse quadro em fluxos aduaneiros.
4. **Sustentar a pergunta de política**: com a importação concentrada em manufaturados a US$ 1,56/kg e a exportação em pequena escala a US$ 3,80/kg, abre-se uma hipótese coerente sobre gargalos de capacidade industrial e logística — sem que o recorte aduaneiro prove causalidade ou meça o mercado interno.

**O que ela não sustenta:** produção nacional, mercado interno, número de empregos, ou que todo bambu do país esteja contabilizado.

## Referências

- BRASIL. Ministério do Desenvolvimento, Indústria, Comércio e Serviços (MDIC). *Comex Stat — Base de dados brutos de exportação e importação por NCM (2020–2025) e tabela NCM*. Disponível em: https://comexstat.mdic.gov.br/. Recorte custodiado em `BAMBU_POR_NCM_2020_2025.csv` (`sha256: 32ab18a470110c1f64f88871d7c5ea62f4a95b36eab76f9fe8224c8d753e98a0`).
- LIMA, Aline Lopes e. *Bambus nativos do Brasil: panorama das iniciativas para uma cadeia produtiva integrada à conservação*. Tese (Doutorado em Ambiente e Sociedade), IFCH/Unicamp, Campinas, 2019, Tabela 15, p. 207.
