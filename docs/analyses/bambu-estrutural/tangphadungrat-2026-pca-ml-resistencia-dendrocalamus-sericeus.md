---
tipo_documental: ficha-academica
historico: false
estado_documental: em-revisao-documental
fonte_primaria: "PDF integral conferido (11 páginas)"
titulo: "Estrutura de aprendizado de máquina assistida por PCA para a predição não destrutiva de múltiplas resistências do bambu estrutural (Dendrocalamus sericeus Munro)"
titulo_original: "A PCA-assisted machine learning framework for non-destructive multi-strength prediction of structural bamboo (Dendrocalamus sericeus Munro)"
autores:
  - Tangphadungrat, Panumat
  - Buachart, Chinnapat
  - Suwan, Teewara
  - Khamaksorn, Achara
  - O'Brien, Timothy E.
  - Hansapinyo, Nutt
  - Sae-Long, Worathep
  - Hansapinyo, Chayanon
ano: 2026
instituicao: "Chiang Mai University, Faculdade de Engenharia e Excellence Centre in Infrastructure Technology and Transportation Engineering, Chiang Mai (Tailândia); veículo: Advances in Bamboo Science, v. 16, art. 100260 (Elsevier)"
tipo: artigo
doi: 10.1016/j.bamboo.2026.100260
licenca: "CC BY-NC 4.0, declarada na p. 1"
palavras_chave:
  - colmos-de-bambu
  - aprendizado-de-maquina
  - propriedades-mecanicas
  - avaliacao-nao-destrutiva
  - avaliacao-em-campo
data_revisao: 2026-12-16
responsavel_curadoria: Fabio Takwara
fonte_lida: "fontes-documentais/advance-bamboo-science-collection/Vol16/A-PCA-assisted-machine-learning-framework-for-non-destructi_2026_Advances-in.pdf"
hash_sha256: "3b6c9d5a884438c29aa09df04c7f836f6cd63f338daf978914a1e9099bdf0dbf"
fonte_bytes: 3523245
declaracao_ia: "produção assistida por inteligência artificial; conferência na fonte e responsabilidade de homologação são humanas"
---

> **Síntese:** Artigo de 11 páginas que mede **45 colmos** de *Dendrocalamus sericeus* Munro, na Tailândia, e treina **oito algoritmos** de aprendizado de máquina para prever capacidade à compressão (116 corpos), tração (32) e cisalhamento (51) a partir de 15 variáveis físicas e geométricas (p. 4–5).
> As resistências médias são **55,6 MPa** (compressão), **155,8 MPa** (tração) e **2,1 MPa** (cisalhamento), com densidade de **830,81 kg/m³** a 12 % de umidade (Tabela 1, p. 5).
> Modelos lineares regularizados generalizam melhor que ensembles: no teste, R² de **0,89** (compressão, Ridge), **0,71** (tração, Lasso) e **0,68** (cisalhamento, Ridge) (Tabela 2, p. 6).
> A PCA retém 3–4 componentes (77,8 % a 86,4 %) e serve de porteira de domínio por T² de Hotelling; a obra **não mede módulo de elasticidade nem flexão** e deixa os dados "on request" (p. 10).

# Ficha: Tangphadungrat et al. (2026) — PCA e aprendizado de máquina na predição de resistências de *Dendrocalamus sericeus*

## 1. Dados gerais

| Campo | Dado |
|---|---|
| **Autor** | Panumat Tangphadungrat; Chinnapat Buachart; Teewara Suwan; Achara Khamaksorn; Timothy E. O'Brien; Nutt Hansapinyo; Worathep Sae-Long; Chayanon Hansapinyo (autor correspondente, chayanon@eng.cmu.ac.th) |
| **Instituição** | Chiang Mai University, Faculdade de Engenharia (Chiang Mai, Tailândia); veículo: *Advances in Bamboo Science* 16 (2026) 100260 |
| **Ano** | 2026 (recebido 04/03/2026; aceito 14/08/2026; disponível on-line em 16/08/2026) |
| **Tipo** | artigo (open access, CC BY-NC 4.0) |
| **Páginas** | 11 páginas de PDF; paginação impressa 1–11 coincidente com a do PDF |
| **Idioma** | inglês |
| **DOI** | 10.1016/j.bamboo.2026.100260 (p. 1) |

## 2. Estrutura e organização

Onze páginas em formato IMRaD com seções numeradas: introdução (p. 1–2); estrutura preditiva e de controle de confiabilidade (p. 2–4), com pré-processamento, modelos supervisionados, PCA, validação e fluxo de campo; programa experimental e desempenho dos modelos (p. 4–6), com construção do conjunto, resultados por propriedade e avaliação visual; análise de componentes principais (p. 6–9); implementação em campo (p. 9–10); conclusões (p. 10); declarações, disponibilidade de dados e referências (p. 10–11).

Cinco tabelas: Tabela 1 (estatísticas descritivas físicas e mecânicas, p. 5), Tabela 2 (R², RMSE e MAE dos oito algoritmos em treino, validação e teste para as três propriedades, p. 6), Tabela 3 (autovalores e taxa de contribuição dos componentes, p. 7), Tabela 4 (medições de campo e Z-scores, p. 9), Tabela 5 (projeção PCA, T², modelo escolhido, capacidade prevista e margem, p. 10). Cinco figuras (fluxo metodológico, fluxo de campo, ensaios, dispersão observado × previsto, cargas dos autovetores).

## 3. Problema e perguntas de pesquisa

O ponto de partida é que a variabilidade do bambu dificulta a normalização estrutural (p. 1) e que os estudos de aprendizado de máquina existentes tratam uma única propriedade, ignoram a representatividade do conjunto, a interpretabilidade multivariada e a validação do domínio estatístico: "Although ML-based approaches improve predictive accuracy, limited attention has been paid to dataset representativeness, multivariate interpretability and statistical domain validation, issues that are particularly critical for naturally variable materials such as bamboo." (p. 2). Os objetivos declarados são quatro: comparar oito algoritmos para prever simultaneamente compressão, tração e cisalhamento a partir de medições não destrutivas; ampliar a base de propriedades de *D. sericeus*; quantificar as fontes de variância por PCA; e demonstrar o fluxo de campo com verificação de domínio por T² de Hotelling (p. 2).

## 4. Referencial teórico

Apoia-se em: crescimento de 3–5 anos e adoção crescente do bambu como material estrutural (p. 1); normas ISO 22157:2019 (ensaio) e ISO 22156:2021 (cálculo), cuja aplicação prática é dificultada pela heterogeneidade (p. 1); limitações de enfoques estatísticos e empíricos lineares (p. 2); estudos anteriores de ML em bambu — SVM e LASSO em *Guadua angustifolia* (Correal et al., 2022), ELM para compressão (Dubey et al., 2024), regressão de crista e por componentes principais em mosso (Du et al., 2024) (p. 2); PCA por SVD (Pearson, 1901; Hotelling, 1933; Abdi e Williams, 2010; Greenacre et al., 2022) (p. 2, p. 4); estatística T² de Hotelling como teste de domínio (p. 2, p. 4). A obra registra que o cálculo estrutural exige compressão, tração, flexão e cisalhamento (p. 2), mas modela apenas três.

## 5. Metodologia

| Item | Dado | Página |
|---|---|---|
| **Espécie** | *Dendrocalamus sericeus* Munro | p. 4 |
| **Colmos** | 45 colmos de 6 m; tratamento em solução de boro–bórax (1:1,5); secagem ao ar | p. 4 |
| **Local, idade e touceiras** | **não informa** | p. 4 |
| **Norma de ensaio** | ISO 22157:2019 | p. 4 |
| **Corpos de prova** | 116 de compressão, 32 de tração (corpo em haltere) e 51 de cisalhamento | p. 5 |
| **Propriedades físicas** | diâmetro externo, espessura da parede, umidade, ovalidade, densidade (ao ar, seco em estufa, a 12 % MC) e massa linear (ao ar, seco, a 12 % MC) | p. 4–5 |
| **Variáveis de entrada** | 15: V1 diâmetro externo, V2 espessura, V3 umidade, V4–V6 densidade (3 estados), V7–V9 massa linear (3 estados), V10 ovalidade, V11–V13 posição (base, meio, topo), V14 entrenó, V15 nó | p. 6 |
| **Pré-processamento** | padronização z-score com média e desvio **só do treino**; partição 80/20; validação cruzada de 5 partes no treino; otimização bayesiana de hiperparâmetros | p. 2, p. 4 |
| **Algoritmos** | 8: Decision Tree, Random Forest, GBDT, XGBoost, CatBoost, Ridge, Lasso e ElasticNet | p. 2–3 |
| **Métricas** | R², RMSE e MAE, em treino, validação e teste | p. 4 |
| **PCA** | SVD da matriz padronizada; retêm-se PCs com variância acumulada ≥ 85 % e autovalor > 1,0; executada por propriedade; **não** usada para transformar entradas | p. 4, p. 7 |
| **Domínio de aplicabilidade** | T² de Hotelling contra T²crit = [k(n−1)/(n−k)]·Fα,k,n−k, α = 0,05 | p. 4, p. 10 |
| **Margem estatística** | MAE do teste, em kN e em % da capacidade prevista | p. 9 |
| **Segurança** | cita fatores de segurança da ISO 22156 "typically ranging from 2 to 4" (p. 9); **não informa** o fator adotado nem a capacidade de projeto resultante | p. 9 |
| **Fluxo de campo** | diâmetro externo, espessura, comprimento e massa; densidade aparente, massa linear e ovalidade; z-score; projeção em PCs; T²; predição | p. 9 |
| **Dados e código** | "Data will be made available on request"; hiperparâmetros não reportados | p. 10 |

## 6. Principais achados

> Os itens abaixo são afirmações da fonte, não validações da curadoria.

- **O conjunto tem 199 corpos de prova em três solicitações** (116 compressão, 32 tração, 51 cisalhamento) extraídos de 45 colmos (p. 4–5). A dispersão geométrica é ampla: diâmetro externo de **74,60 a 109,29 mm** (média 90,28; DP 7,93) e espessura de parede de **6,78 a 27,03 mm** (média 12,59; DP 3,96) (Tabela 1, p. 5).
- **As resistências médias são 55,6 MPa (compressão), 155,8 MPa (tração) e 2,1 MPa (cisalhamento)**, com capacidades médias de 169,1 kN, 5,4 kN e 10,2 kN, respectivamente (Tabela 1, p. 5). A obra atribui a diferença à transferência de carga pelas fibras na tração e a mecanismos dominados pela matriz no cisalhamento (p. 5).
- **Modelos lineares regularizados generalizam melhor que ensembles**: os modelos de árvore atingem R² de treino ≈ 1,0 e perdem desempenho em validação e teste (p. 6). Literal: "Regularized linear models outperformed ensemble approaches, demonstrating superior robustness against noise inherent in natural bamboo datasets" (p. 1).
- **Melhor resultado por propriedade (conjunto de teste)**: compressão, Ridge, **R² = 0,89**, RMSE 14,46 kN, MAE 11,56 kN; tração, Lasso, **R² = 0,71**, RMSE 0,95 kN, MAE 0,76 kN; cisalhamento, Ridge, **R² = 0,68**, RMSE 1,97 kN, MAE 1,65 kN (Tabela 2, p. 6). Para o cisalhamento, "no model achieved a testing R2 greater than 0.70" (p. 6).
- **A tração é o caso que mais desaconselha ensemble**: "The results for tensile capacity provided the most definitive evidence against the indiscriminate use of machine learning models." (p. 6), com R² de teste caindo de 0,97–1,00 (treino) para 0,42–0,68 nos modelos não lineares (Tabela 2, p. 6).
- **A PCA concentra a variância em 3–4 componentes**: compressão, 4 PCs = **86,4 %** (PC1 39,9 %, PC2 28,1 %, PC3 11,1 %, PC4 7,3 %); tração, 3 PCs = **85,8 %**; cisalhamento, 3 PCs = **77,8 %** (Tabela 3, p. 7).
- **As cargas de PC1 na compressão vêm da massa linear** (V7 = 0,40; V8 = 0,39; V9 = 0,39) **e da espessura** (V2 = 0,34); **PC2 é dominada pela densidade** (V4 = V5 = V6 = 0,47) (p. 8). Tração e cisalhamento têm a densidade dominando PC1 (p. 8). PC3 associa-se à posição no colmo e à geometria; PC4, à ovalidade (p. 8).
- **A interpretação física é declarada conservadora**: "bamboo's structural performance is primarily governed by mass-related parameters rather than isolated geometric dimensions" (p. 10).
- **O exemplo de campo passa no teste de domínio**: T² = **5,15** (compressão; crítico 10,09), **0,09** (tração; crítico 12,00) e **3,97** (cisalhamento; crítico 10,97) (Tabela 5, p. 10). Predições: **168,76 kN (39,44 MPa)**, **5,48 kN (70,98 MPa)** e **10,08 kN (3,15 MPa)**; margens de ± 11,56 kN (6,85 %), ± 0,76 kN (13,87 %) e ± 1,65 kN (16,37 %) (p. 10).
- **A margem de MAE não é fator de segurança**: "This margin reflects model uncertainty rather than structural safety." (p. 9); a obra separa as duas camadas e lembra que a ISO 22156 pede fatores de 2 a 4 (p. 9).

### 6.1 Tabela consolidada (Tabela 1, p. 5)

| Propriedade | Mín | Máx | Média | DP |
|---|---|---|---|---|
| Diâmetro externo (mm) | 74,60 | 109,29 | 90,28 | 7,93 |
| Espessura da parede (mm) | 6,78 | 27,03 | 12,59 | 3,96 |
| Umidade (%) | 10,03 | 19,70 | 12,56 | 1,98 |
| Densidade a 12 % MC (kg/m³) | 544,16 | 1 121,52 | 830,81 | 111,08 |
| Capacidade à compressão (kN) | 71,9 | 256,9 | 169,1 | 41,6 |
| Resistência à compressão (MPa) | 36,2 | 71,9 | 55,6 | 8,2 |
| Capacidade à tração (kN) | 2,5 | 8,7 | 5,4 | 1,8 |
| Resistência à tração (MPa) | 75,6 | 233,7 | 155,8 | 49 |
| Capacidade ao cisalhamento (kN) | 4,3 | 18,6 | 10,2 | 3,5 |
| Resistência ao cisalhamento (MPa) | 0,9 | 3,8 | 2,1 | 0,6 |

## 7. Avaliação crítica

**Aderência à gaveta bambu-estrutural:** média — Fornece dados de resistência de colmos de *D. sericeus* ensaiados sob ISO 22157 e uma cadeia de predição/verificação de domínio útil para controle de material, mas o mérito central é metodológico (comparação de algoritmos e PCA), não a verificação de um elemento, ligação ou sistema estrutural.

**Potencialidades:** conjunto de 199 corpos de *D. sericeus* em três solicitações, resultado negativo honesto sobre ensembles (Tabela 2, p. 6); separação explícita entre margem estatística e fator de segurança (p. 9); a PCA é usada como teste de aplicabilidade, não como redutor cego; o exemplo de campo é numérico e rastreável (Tabelas 4–5, p. 9–10); o fluxo de campo proposto se limita a paquímetro, trena e balança (p. 9).

**Limitações:** (i) 32 corpos de tração e 51 de cisalhamento, com partição 80/20 e uma única semente — o conjunto de teste tem cerca de 6 corpos de tração; (ii) não há validação externa em outro sítio, outra safra ou outra touceira, nem repetição de partições; (iii) os modelos usam 15 variáveis, entre elas densidade **seca em estufa** (V5), massa linear seca (V8), densidade a 12 % MC (V6) e massa linear a 12 % MC (V9), além de posição no colmo, entrenó e nó (V11–V15), que **não** se obtêm no fluxo de campo descrito (quatro medições, p. 9); (iv) o fluxo de campo diz enviar os escores de PC ao modelo (p. 9), contra a afirmação de que os modelos usam as 15 variáveis padronizadas (p. 4, p. 7) — ver §9; (v) a capacidade prevista é a de **corpos de prova** do ensaio ISO 22157, não a de um colmo de 6 m como membro; (vi) não informa idade, sítio de colheita, número de touceiras, adesivo/tratamento com boro-bórax além da razão 1:1,5 (p. 4); (vii) não apresenta hiperparâmetros, código nem dados (p. 10); (viii) só reporta margem MAE, não intervalo de predição nem valor característico; (ix) a flexão é citada como requisito e como conjunto de PCA (p. 2, p. 7), mas não há ensaio de flexão.

## 8. O que esta obra não autoriza afirmar

- **Não autoriza citar módulo de elasticidade**: a obra não reporta MOE nem qualquer ensaio de rigidez; os termos "modulus" e "elastic" não aparecem no texto.
- **Não autoriza citar resistência à flexão**: só há ensaios de compressão, tração e cisalhamento (p. 4–5); a flexão é apenas listada como exigência de projeto (p. 2).
- **Não autoriza valores característicos, admissíveis ou de projeto**: as cifras são capacidades médias de corpos de prova; a ISO 22156 é citada, mas nenhum fator de segurança é aplicado a um número (p. 9–10).
- **Não autoriza chamar de não destrutivas todas as 15 entradas**: densidade e massa linear secas em estufa, densidade a 12 % MC, posição no colmo, entrenó e nó exigem seccionamento e/ou secagem de laboratório; o fluxo de campo descrito produz apenas quatro medições e três derivadas (p. 9).
- **Não autoriza extrapolar fora do domínio**: diâmetro externo 74,60–109,29 mm, espessura 6,78–27,03 mm, umidade 10,03–19,70 %, densidade a 12 % 544,16–1 121,52 kg/m³ (Tabela 1, p. 5), e T² abaixo do crítico (p. 10).
- **Não autoriza transpor a outra espécie, a outro tratamento ou a outro sítio**: a obra é de uma espécie, com colmos tratados em boro–bórax e secos ao ar, sem informar local nem idade (p. 4).
- **Não autoriza ler a PCA como causalidade**: a obra fala em "dominant contributors to variance" e em índices latentes (p. 1, p. 8), não em causa.
- **Não autoriza usar a margem de MAE como intervalo de confiança**: é a média do erro absoluto no teste (p. 9), não um quantil de predição.

## 9. Divergências internas e em relação ao corpus

**a) Contra o corpus.** A ficha thakur-2024-dataset-resistencia-compressao-bambu-verde (lida nesta revisão) publica 100 corpos de prova individuais, por espécie e terço do colmo, de quatro espécies de Arunachal Pradesh, com *Bambusa vulgaris* em 34,45 N/mm² no estado verde (26,45 %–85,55 % de umidade). Não é confronto de valor — espécie e umidade são outras; o contraste é de abertura de dados: aqui os dados ficam "on request" (p. 10) e os hiperparâmetros não são publicados.

**b) Divergências internas da obra:**

1. **Flexão aparece na PCA**: o texto diz que a PCA foi conduzida "separately for each mechanical property dataset (compression, flexure, shear, tension)" (p. 7), mas a obra só ensaiou e modelou três propriedades; a Tabela 3 tem três colunas (p. 7).
2. **PC4 do cisalhamento**: o texto afirma que "the first 4 PCs explaining 87.7% of the variance for shear" (p. 7), mas a Tabela 3 traz, para o cisalhamento, apenas PC1–PC3, com 77,8 % acumulados e sem linha de PC4 (p. 7).
3. **Contagem de compressão na Tabela 5**: o teste de domínio usa F0,05,4,114 = 2,46, isto é, n − k = 114 com k = 4, logo n = 118 (p. 10); o programa declara 116 corpos de compressão (p. 5). Tração (n − k = 28) e cisalhamento (n − k = 47) fecham com 32 e 51.
4. **k da tração**: T²crit da tração usa k = 4 (F0,05,4,28, p. 10), mas são listados só PC1–PC3 (p. 10) e a retenção declarada para tração é de 3 PCs (85,8 %, p. 7).
5. **Entrada do modelo**: a §5.1 diz que, após o T², "principal component scores are input into the optimal ML model" (p. 9); a §2.3, a §4.2 e a §5.2 dizem que os modelos foram treinados nas 15 variáveis originais e que "the full set of 15 standardized physical and geometric variables is input directly into the optimal predictive models" (p. 9). As duas descrições do mesmo fluxo se contradizem.
6. **Variáveis não descritas no programa experimental**: a §4.1 lista 15 variáveis, incluindo posição no colmo (V11–V13), entrenó (V14) e nó (V15) (p. 6), mas a §3.1 só descreve espessura, diâmetro externo, umidade, ovalidade, densidade e massa linear (p. 4–5); a origem e a unidade de V14 e V15 não são informadas.

## 10. Citação pronta

> TANGPHADUNGRAT, Panumat et al. **A PCA-assisted machine learning framework for non-destructive multi-strength prediction of structural bamboo (Dendrocalamus sericeus Munro)**. Advances in Bamboo Science, v. 16, art. 100260, 2026. DOI: 10.1016/j.bamboo.2026.100260. Artigo, Chiang Mai University (Chiang Mai, Tailândia). p. 1–11.
