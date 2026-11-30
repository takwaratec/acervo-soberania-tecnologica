---
schema: ACERVO_FICHA_R1
ficha_id: FICHA_A04-S1_WREC_2011
titulo: "Thermal Performance Evaluation of Domed Roofs"
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
eixo: CUPULAS-GEODESICAS
tipo_documental: ficha-cientifica
estado_documental: em-revisao-documental
fonte_primaria: WREC 2011, Linköping Electronic Conference Proceedings, pp. 1946-1953
identificador: 10.3384/ecp110571946
doi: 10.3384/ecp110571946
source_url: https://doi.org/10.3384/ecp110571946
autor: "Ahmadreza K. Faghih; Mehdi N. Bahadori"
ano: 2011
origem_heranca: DOM-HAB-R1
origem_local: _privado/fontes-documentais/DOM-HAB-R1/03_originais/A04-S1_Faghih_Bahadori_2011_WREC_Thermal_Performance_Domed_Roofs.pdf
origem_sha256: 61b27a7550aaae51d2ce3b4b363c13e74dad27bee2074ec10c3d2fcefab87285
origem_bytes: 1577108
data_revisao: 2026-11-30
texto_extraido_sha256: 7b9940221588088360add49a6f7c5733e7339355d0a8558a06352606e42ab123
texto_extraido_paginas: 8
texto_extraido_chars: 22614
extracao_propria: fitz 1.27.2.3, pagina a pagina, em 2026-11-30 — NAO herdada de 04_canonical
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
proveniencia: fonte integral no pacote historico DOM-HAB-R1, conferida por sha256 em 2026-11-30
mediada_por_terceiro: false
homologacao_automatica: false
---

# Thermal Performance Evaluation of Domed Roofs

**Ahmadreza K. Faghih; Mehdi N. Bahadori** (2011) · WREC 2011, Linköping Electronic Conference Proceedings, pp. 1946-1953 · identificador `10.3384/ecp110571946`

## Escopo da ficha

Avaliação do desempenho térmico de coberturas em domo comparadas a cobertura plana, em clima quente e seco.

## Evidência principal

Modelagem por **rede térmica** e **rede de fluxo** de um prédio de cobertura em domo (DRB) contra prédio
de cobertura plana (FRB), em Yazd, Irã (31,54 N; 54,17 E), dia 6 de agosto.

**Os números de resultado — extraídos por mim em 30/11, p. 8:**

| caso | máxima temperatura do ar interno | leitura |
|---|---|---|
| **com vento e aberturas** | **37,46 °C**, às 15:09 | — |
| **com vento, SEM aberturas** | **37,09 °C** | **a abertura piora a máxima em 0,37 °C** |
| **sem vento** | FRB tem desempenho **melhor** que o DRB | **a vantagem do domo depende do vento** |

**Fato do modelo, não de campo:** a vazão de ar pela rede de fluxo dá **1,28 m³/s**, com velocidade de
referência de **15 m/s** adotada constante ao longo do dia.

## Limitações

**Sobre a versão:**
- É a versão de **CONGRESSO** (8 pp.), de **novembro de 2011**. Existe a versão de periódico — *Energy and
  Buildings* **43(6):1254–1263**, DOI `10.1016/j.enbuild.2011.01.002`, **junho de 2011** — e ela é
  **ANTERIOR**, não posterior. A herança do pacote chamava a de congresso de "precursora": **a cronologia
  está invertida.**
- **A comparação de conteúdo continua NÃO feita**, agora com motivo medido: a versão de periódico está
  **fechada** (`oa_status: closed`, nenhum repositório com texto completo). Registrada em
  `11-faghih-duas-publicacoes.md`.

**Sobre o desenho:**
- **A vantagem do domo é condicional**: some sem vento, e depende do **revestimento vidrado** — a
  conclusão dos autores diz "especialmente quando coberto com telha vidrada", o que faz a vantagem
  térmica ser do revestimento tanto quanto da forma.
- **A abertura piora a temperatura máxima** e melhora a **sensação** por movimento de ar. As duas coisas
  estão no mesmo parágrafo da fonte, e a ficha preserva as duas: citar só a segunda metade é citar metade.
- **Direção do vento não é parâmetro importante** nos casos estudados — extrapolar para outra rosa dos
  ventos não é sustentado.
- **Clima específico** (quente e seco, deserto central iraniano); não transfere para outras zonas sem
  reavaliação.

## Fonte

| item | valor |
|---|---|
| arquivo no pacote histórico | `_privado/fontes-documentais/DOM-HAB-R1/03_originais/A04-S1_Faghih_Bahadori_2011_WREC_Thermal_Performance_Domed_Roofs.pdf` |
| bytes | 1,577,108 |
| sha256 | `61b27a7550aaae51d2ce3b4b363c13e74dad27bee2074ec10c3d2fcefab87285` |
| texto canônico | `_privado/fontes-documentais/DOM-HAB-R1/04_canonical/A04-S1.canonical.txt` |
| extração | `_privado/fontes-documentais/DOM-HAB-R1/05_md/A04-S1.original.md` |

**A leitura foi feita sobre esta cópia, com este `sha256`.** O pacote `DOM-HAB-R1` é histórico: esta
ficha **cita** a fonte e **não** copia o binário.

## Declaração de estado

- **Não homologada.** `estado_documental: em-revisao-documental`.
- **Não substitui** a ficha herdada em `09_fichas/`, que segue intacta no pacote original.
- **Proveniência:** a fonte é de terceiro e o binário **não acompanha o repositório** (`_privado/` é
  ignorada). Quem clona vê esta ficha e **não vê o PDF**: a verificação do `sha256` é `NÃO MEDIDO` fora
  da base local.
