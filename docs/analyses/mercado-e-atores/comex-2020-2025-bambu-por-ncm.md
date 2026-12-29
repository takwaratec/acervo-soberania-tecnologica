---
tipo_documental: ficha-cientifica
estado_documental: em-revisao-documental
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
| Recorte | **18 NCM distintos** no período, lista custodiada em `BAMBU_POR_NCM_2020_2025.csv` (16 em 2020 e 2021; 17 em 2022; 18 em 2023-2025) |
| Unidade | US$ FOB e quilograma líquido |
| Extensão | 193 linhas no recorte agregado; a base bruta é de ~118 MB por ano |
| Menções a bambu | o recorte é integralmente de bambu |

**O que esta ficha mede e o que ela não mede.** Mede **o que entrou e saiu do país declarado sob os 18 códigos do período**. Não mede a produção nacional, não
mede o mercado interno e **não mede o bambu que entrou classificado como madeira, plástico ou móvel genérico** — bambu não tem NCM próprio.

## 2. Estrutura e organização

A base é relacional: um registro por NCM, por fluxo e por ano, com valor em dólar e peso em quilo. O recorte agregado tem 193 linhas. **A pauta cresce com o tempo**: 16 NCM em 2020 e 2021, 17 em 2022, e 18 de 2023 a 2025. Os dois códigos que
entram depois são 4418.73.00 (piso de bambu, de 2021 em diante) e 4418.91.00 (de 2023 em diante). **Isso é ressalva declarada**: a variação
de 2020 para 2021 e de 2022 para 2023 mistura crescimento real com ampliação de pauta.

## 3. Problema e objetivos

**Pergunta:** quanto vale o bambu que o Brasil compra e vende, de que tipo, e o saldo melhora ou piora?

**Por que importa para o eixo:** é a **única medição em valor** que existe da cadeia nacional. A tese de 2019 mede atores; esta base mede **dinheiro**,
e é anual.

## 4. Referencial

Estatística de comércio exterior por Nomenclatura Comum do Mercosul (NCM, base SH). A limitação estrutural do referencial é conhecida: **código
não é produto**, e produto de bambu se distribui entre códigos genéricos.

## 5. Metodologia

1. **Seleção dos NCM** que declaram bambu na descrição (até 18 códigos no período: 16 em 2020 e 2021, 17 em 2022 e 18 de 2023 a 2025, de bambu bruto para cestaria a móveis e pasta para papel).
2. **Extração** dos arquivos anuais brutos do Comex Stat, sem filtro de valor mínimo.
3. **Agregação** por ano e fluxo, somando valor e peso dos códigos vigentes em cada ano do recorte.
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

**Composição da importação em 2025 (18 NCM):**

| NCM | descrição | US$ | % do total | US$/kg |
|---|---|---|---|---|
| 4421.91.00 | outras obras em bambu | 17.948.292 | **42,3%** | 1,22 |
| 4419.19.00 | outros artigos de mesa ou cozinha | 10.634.865 | **25,1%** | 2,49 |
| 4419.11.00 | tábua de cortar | 4.169.571 | 9,8% | 1,72 |
| 4602.11.00 | obras de cestaria | 3.744.697 | 8,8% | 2,22 |
| 4419.12.00 | hashi (pauzinho) | 3.121.510 | 7,4% | 1,18 |
| demais códigos da pauta (soma residual em 2025) | móveis, assentos, perfilado, carvão, broto, pasta, compensado, piso, esteiras, divisórias, entrançar (nota: os 5 códigos acima somam US$ 39.618.935 e o residual fecha em US$ 2.786.261; conferir na auditoria externa contra `BAMBU_POR_NCM_2020_2025.csv` quantos dos 13 códigos restantes tiveram importação positiva em 2025) | 2.786.261 | 6,6% | — |

**Os cinco primeiros códigos concentram 93,4% do valor importado.**

**O achado do preço por quilo:** em 2025 o Brasil **importou a US$ 1,56/kg e exportou a US$ 3,80/kg**. O país **compra volume manufaturado barato e
vende pouco, de maior valor agregado**. A pauta exportadora em 2025 é liderada pela mesma NCM 4421.91.00 (US$ 281.543, 58% do total), seguida de
artigos de mesa ou cozinha (US$ 85.895 a **US$ 11,54/kg**) e cestaria (US$ 15.087 a **US$ 29,82/kg**).

## 7. Avaliação crítica e limitações

**O que a base faz bem:** é oficial, anual, auditável e comparável — seis anos com os mesmos códigos. Mede **valor e peso**, o que permite a pergunta
que o valor sozinho não permite: **a que preço por quilo**.

**Limites que a ficha declara:**

- **Não há NCM de bambu.** O recorte é uma **lista de até 18 códigos no período** (16 em 2020–2021, 17 em 2022, 18 em 2023–2025), e produto de bambu fora dela não aparece. **O número é piso, não total.**
- **Importação não significa consumo final**: parte do que entra é insumo para indústria nacional.
- **Preço por quilo agrega produtos heterogêneos** — comparar 1,56 com 3,80 dólares por quilo compara pautas diferentes, não competitividade da mesma
  coisa.
- **Peso bruto e líquido não são a mesma coisa**: a base traz quilo líquido, e embalagem fica fora.
- **Nada aqui diz quem importa** — não há importador na base pública.
- **A série de 2025 pode ser parcial**, dependendo do mês de extração; conferir a data de fechamento antes de citar o ano como completo.

## 8. Inserção no estado da arte

É a **segunda fonte primária do eixo** e a única em valor. Serve a quatro usos:

1. **Medir o déficit** — US$ 41,9 milhões em 2025, o dobro de 2020.
2. **Mostrar a composição** — o país compra obra acabada, não matéria-prima: **84,6%** do valor está em obras e artigos de mesa e cozinha (4421.91, 4419.19, 4419.11 e 4419.12).
3. **Cruzar com a tese** — Lima (2019) mostra, pela Tabela 15 (p. 207), que a demanda é por atributo técnico **independente de origem**; esta base é a
   tradução em valor disso.
4. **Sustentar a pergunta de política**: se o produto entra pronto a US$ 1,56/kg e sai a US$ 3,80/kg, a leitura mais provável, e não a conclusão do recorte, é que o gargalo está na indústria e não no mercado.

**O que ela não sustenta:** produção nacional, mercado interno, número de empregos, ou que todo bambu do país esteja contabilizado.

## Referências

- BRASIL. Ministério do Desenvolvimento, Indústria, Comércio e Serviços (MDIC). *Comex Stat — Base de dados brutos de exportação e importação por NCM (2020–2025) e tabela NCM*. Disponível em: https://comexstat.mdic.gov.br/. Recorte custodiado em `BAMBU_POR_NCM_2020_2025.csv` (`sha256: 32ab18a470110c1f64f88871d7c5ea62f4a95b36eab76f9fe8224c8d753e98a0`).
- LIMA, I. M. *Bambus nativos do Brasil: panorama das iniciativas*. Tese (Doutorado), Universidade Estadual de Campinas (Unicamp), 2019, Tabela 15, p. 207.
