---
schema: ACERVO_FICHA_R1
ficha_id: FICHA_A03-S1_Park_2022_Wind_Pressure_Spherical_Domes
titulo: "Wind Pressure Characteristics Based on the Rise–Span Ratio of Spherical Domes with Openings on the Roof"
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
eixo: CUPULAS-GEODESICAS
tipo_documental: ficha-cientifica
estado_documental: em-revisao-documental
fonte_primaria: Buildings 12(5):576
identificador: 10.3390/buildings12050576
doi: 10.3390/buildings12050576
source_url: https://doi.org/10.3390/buildings12050576
autor: "Min Jae Park; Sung Won Yoon; Yong Chul Kim; Dong Jin Cheon"
ano: 2022
origem_heranca: DOM-HAB-R1
origem_local: _privado/fontes-documentais/DOM-HAB-R1/03_originais/A03-S1_Park_2022_Wind_Pressure_Spherical_Domes.pdf
origem_sha256: cb8fcd20809d9ac75ab9d4cc8226b8575e103505b049a608b5a0d5aa145fbd5b
origem_bytes: 9760777
data_revisao: 2026-11-30
texto_extraido_sha256: fe2920c02f3e103f37f92469bdcb28ecdaff99be7de4792c61c40766a3f6d93d
texto_extraido_paginas: 19
texto_extraido_chars: 82814
extracao_propria: fitz 1.27.2.3, pagina a pagina, em 2026-11-30 — NAO herdada de 04_canonical
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
proveniencia: fonte integral no pacote historico DOM-HAB-R1, conferida por sha256 em 2026-11-30
mediada_por_terceiro: false
homologacao_automatica: false
---

# Wind Pressure Characteristics Based on the Rise–Span Ratio of Spherical Domes with Openings on the Roof

**Min Jae Park; Sung Won Yoon; Yong Chul Kim; Dong Jin Cheon** (2022) · Buildings 12(5):576 · identificador `10.3390/buildings12050576`

## Escopo da ficha

Ensaio em túnel de vento de cúpula esférica com abertura central de 50% no topo, medindo pressão externa, interna e líquida em 56 tomadas e 7 direções de vento.

## Evidência principal

56 tomadas de pressão, 7 direções, topografia urbana alfa=0,21, escala 1/150, f/D 0,05 e H/D 0,1-0,5.
Coeficientes de pressão medidos, não simulados.

**Coeficientes que a extração herdada não continha (§3.4 do artigo, perda de 41 % medida):**

- **coeficiente de pressão líquida de pico negativo** (`Cpn,min`) e **de pico positivo** (`Cpn,max`),
  ambos medidos — não só os coeficientes médios
- o pico líquido é **menor em módulo** que o pico **externo** correspondente; a tendência de variação se
  mantém, o valor absoluto cai
- na radius normalizada 0,5 da linha L7, `Cpn,min` e `Cpn,max` têm **valor absoluto 1,2** — a região onde
  o fluxo desviado suprime a pressão positiva externa, e é o **líquido** que cresce por interação entre
  pressão externa e interna
- **o f/D = 0,05 deste estudo é um ponto dentro de uma série**: o artigo compara com Cheon et al. [13]
  para **f/D = 0,1**, com todas as outras condições iguais. Isolar f/D = 0,05 é ler metade do desenho.

## Limitações

Cúpula ABERTA com abertura no topo — não é a hemisférica fechada. Escala de túnel não reproduz cúpula real em terreno complexo. Não cobre vento de tempestade com detritos.

## Fonte

| item | valor |
|---|---|
| arquivo no pacote histórico | `_privado/fontes-documentais/DOM-HAB-R1/03_originais/A03-S1_Park_2022_Wind_Pressure_Spherical_Domes.pdf` |
| bytes | 9,760,777 |
| sha256 | `cb8fcd20809d9ac75ab9d4cc8226b8575e103505b049a608b5a0d5aa145fbd5b` |
| texto canônico | `_privado/fontes-documentais/DOM-HAB-R1/04_canonical/A03-S1.canonical.txt` |
| extração | `_privado/fontes-documentais/DOM-HAB-R1/05_md/A03-S1.original.md` |

**A leitura foi feita sobre esta cópia, com este `sha256`.** O pacote `DOM-HAB-R1` é histórico: esta
ficha **cita** a fonte e **não** copia o binário.

## Declaração de estado

- **Não homologada.** `estado_documental: em-revisao-documental`.
- **Não substitui** a ficha herdada em `09_fichas/`, que segue intacta no pacote original.
- **Proveniência:** a fonte é de terceiro e o binário **não acompanha o repositório** (`_privado/` é
  ignorada). Quem clona vê esta ficha e **não vê o PDF**: a verificação do `sha256` é `NÃO MEDIDO` fora
  da base local.
