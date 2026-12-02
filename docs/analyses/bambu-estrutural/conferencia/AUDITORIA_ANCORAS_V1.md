---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Auditoria por âncora — estado da arte v1 (42 fichas)"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-11-30
responsavel_curadoria: Fabio Takwara
declaracao_ia: "auditoria produzida por agente de IA; achados conferidos pelo curador contra as fichas"
---

> **Nota de escopo:** esta auditoria foi feita sobre a **versão 1** do estado da arte (42 fichas),
> porque os textos da versão 2 ainda não existiam quando ela rodou. Os achados valem para a v1.
> Ela mesma detectou a contradição dos meus números de escopo — e estava certa, como se confirma
> na correção registrada em ESCOPO_FRENTE_ESTRUTURAL.md.

# AUDITORIA por âncora — estado da arte bambu ESTRUTURAL (r1)

**Auditor:** subagente verificador (não reescreveu o texto).
**Objeto auditado** (caminhos reais; `ESTADO2/` **não existe** — os textos estão em `ESTADO/`):
- `/tmp/teco-bambu-estrutural-r1/ESTADO/eixo-material.md` (86 linhas)
- `/tmp/teco-bambu-estrutural-r1/ESTADO/eixo-sistemas.md` (106 linhas)
- `/tmp/teco-bambu-estrutural-r1/ESTADO/intro.md` (65 linhas)

**Fonte de verdade:** 24 fichas do núcleo em `repo/docs/analyses/bambu-estrutural/`, mapeadas por numeração do registro `conferencia/curadoria-bambu-estrutural.json`:
04 scharfenberg-2024 · 05 rmat-2024 · 07 godoy-junior-2024 · 08 sa-2022 · 12 santos-2020 · 17 tarverdi-2024 · 21 santos-2024 · 26 marcal-2018 · 28 rusch-2019 · 29 alves-2025 · 30 china-bamboo-connections-review-2019 · 32 ruggiero-2021 · 34 gutiérrez-2014 (guadua-umidade) · 36 cordero-1990 · 38 bussinger-2024 · 39 reghin-2018 · 41 contecc-quiosque · 43 puma-2014 · 44 mendonça-2018 · 45 martins-2021 · 46 contecc-nativas · 47 pereira-2012 · 51 pandoli-2023 · 53 moreira-silva-2022.

**Método.** Extração por regex de toda âncora `slug (p. N)`; conferência de que "p. N" aparece no texto da ficha (passos com tolerância a `p.`/`pp.`/faixa); busca literal dos números/unidades da afirmação no texto integral da ficha (tolerando separador milhar e vírgula/ponto decimal); conferência de família de unidade (MPa/GPa/kg-m³/%/kN/J-mm²/kJ-m²).

---

## 1. Tabela de âncoras (124 linhas)

| ficha (nº) | arquivo/linha | âncora | página | conformidade | número(s) achado(s) na fonte | veredito |
|---|---|---|---|---|---|---|
| 01 | eixo-material.md:19 | `santos-2023` | p. 37 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO · **FALHA DE ESCOPO** |
| 04 | eixo-material.md:19 | `scharfenberg-2024` | p. 7 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 47 | eixo-material.md:19 | `pereira-2012` | s/p. | s/p (ficha sem paginação interna) | — (afirmação nominal: espécies/nomes) | ACHADO |
| 36 | eixo-material.md:19 | `cordero-1990` | p. 70 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 34 | eixo-material.md:19 | `ficha-efecto-humedad-guadua-gutierrez-2014` | p. 249 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 01 | eixo-material.md:20 | `santos-2023` | p. 37 | CONFORME | 0,481, 0,556 | ACHADO · **FALHA DE ESCOPO** |
| 04 | eixo-material.md:21 | `scharfenberg-2024` | p. 7 | CONFORME | 7,61, 22,82, 173,84, 367,13 | ACHADO |
| 47 | eixo-material.md:22 | `pereira-2012` | s/p. | s/p (ficha sem paginação interna) | 12, 70,3, 63,4, 167,0, 112,1, 245,4 | ACHADO |
| 34 | eixo-material.md:23 | `ficha-efecto-humedad-guadua-gutierrez-2014` | p. 249 | CONFORME | 11, 20 | ACHADO |
| 08 | eixo-material.md:27 | `sa-2022` | p. 46 | CONFORME | 140, 5, 0,79, 0,92, 0,99 | ACHADO |
| 08 | eixo-material.md:28 | `sa-2022` | p. 59 | CONFORME | 170,10, 241,30, 311,80, 23,11, 27,13, 31,44 | ACHADO |
| 08 | eixo-material.md:29 | `sa-2022` | p. 48 | CONFORME | 45, 17,5, 9 | ACHADO |
| 08 | eixo-material.md:30 | `sa-2022` | p. 7 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 07 | eixo-material.md:31 | `godoy-junior-2024` | p. 74 | CONFORME | 2,5, 0,4, 17, 7, 13,4, 50 | ACHADO |
| 07 | eixo-material.md:32 | `godoy-junior-2024` | p. 73 | CONFORME | 266,7, 144,6, 190,9, 29, 46, 19,2 | ACHADO |
| 17 | eixo-material.md:36 | `tarverdi-2024` | p. 83 | CONFORME | 1,102, 1,255 | ACHADO |
| 17 | eixo-material.md:37 | `tarverdi-2024` | p. 88 | CONFORME | 239,24, 25.032, 107,31, 131,97, 2.237, 3.373 | ACHADO |
| 17 | eixo-material.md:38 | `tarverdi-2024` | p. 88 | CONFORME | 5, 11 | ACHADO |
| 17 | eixo-material.md:39 | `tarverdi-2024` | p. 84 | CONFORME | 4,47, 24, 14,21 | ACHADO |
| 17 | eixo-material.md:40 | `tarverdi-2024` | p. 94 | CONFORME | 6,53, 7,15 | ACHADO |
| 28 | eixo-material.md:41 | `rusch-2019` | s/p. | s/p (ficha sem paginação interna) | 0,75, 0,79, 146,8, 6,36, 3.852 | ACHADO |
| 47 | eixo-material.md:42 | `pereira-2012` | s/p. | s/p (ficha sem paginação interna) | 65,5, 98,9, 143,7, 0,79 | ACHADO |
| 05 | eixo-material.md:46 | `rmat-2024` | p. 10 | CONFORME | 13, 10,42, 2,87, 28, 9,04, 2,71 | ACHADO |
| 05 | eixo-material.md:47 | `rmat-2024` | p. 11 | CONFORME | 45,66, 48 | ACHADO |
| 12 | eixo-material.md:48 | `santos-2020` | p. 167 | CONFORME | 19,54, 41,07, 20, 3, 15, 150,94 | ACHADO |
| 36 | eixo-material.md:50 | `cordero-1990` | p. 70 | CONFORME | 1990, 2,3, 3,8 | ACHADO |
| 46 | eixo-material.md:51 | `contecc-2025-especies-nativas-amazonia-construcao` | p. 3 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 04 | eixo-material.md:55 | `scharfenberg-2024` | p. 13 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 04 | eixo-material.md:56 | `scharfenberg-2024` | p. 12 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 04 | eixo-material.md:57 | `scharfenberg-2024` | p. 13 | CONFORME | 0,150 | ACHADO |
| 04 | eixo-material.md:58 | `scharfenberg-2024` | p. 2 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 08 | eixo-material.md:59 | `sa-2022` | p. 8 | CONFORME | 47, 124, 44,80, 26,20 | ACHADO |
| 08 | eixo-material.md:60 | `sa-2022` | p. 46 | CONFORME | 10,8, 34, 25 | ACHADO |
| 08 | eixo-material.md:60 | `sa-2022` | p. 66 | CONFORME | 10,8, 34, 25 | ACHADO |
| 07 | eixo-material.md:61 | `godoy-junior-2024` | p. 74 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 17 | eixo-material.md:62 | `tarverdi-2024` | p. 94 | CONFORME | 7,15, 7,015 | ACHADO |
| 12 | eixo-material.md:63 | `santos-2020` | p. 8 | CONFORME | 38,56 | ACHADO |
| 46 | eixo-material.md:64 | `contecc-2025-especies-nativas-amazonia-construcao` | p. 3 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 36 | eixo-material.md:65 | `cordero-1990` | p. 51 | CONFORME | 3,8, 1990, 2,3 | ACHADO |
| 05 | eixo-material.md:66 | `rmat-2024` | p. 10 | CONFORME | 13, 10,42, 28, 9,79, 90 | ACHADO |
| 04 | eixo-material.md:70 | `scharfenberg-2024` | p. 7 | CONFORME | 7,61 | ACHADO |
| 08 | eixo-material.md:70 | `sa-2022` | p. 59 | CONFORME | 31,44 | ACHADO |
| 04 | eixo-material.md:71 | `scharfenberg-2024` | p. 7 | CONFORME | 10, 1, 40, 12, 5 | ACHADO |
| 34 | eixo-material.md:72 | `ficha-efecto-humedad-guadua-gutierrez-2014` | p. 249 | CONFORME | 10, 20 | ACHADO |
| 46 | eixo-material.md:73 | `contecc-2025-especies-nativas-amazonia-construcao` | p. 3 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 08 | eixo-material.md:74 | `sa-2022` | p. 59 | CONFORME | 170,10, 311,80 | ACHADO |
| 17 | eixo-material.md:75 | `tarverdi-2024` | p. 88 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 34 | eixo-material.md:79 | `ficha-efecto-humedad-guadua-gutierrez-2014` | p. 249 | CONFORME | 5525 | ACHADO |
| 17 | eixo-material.md:80 | `tarverdi-2024` | p. 94 | CONFORME | 6,53, 7,15 | ACHADO |
| 34 | eixo-material.md:81 | `ficha-efecto-humedad-guadua-gutierrez-2014` | p. 249 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 08 | eixo-material.md:82 | `sa-2022` | p. 7 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 12 | eixo-material.md:83 | `santos-2020` | p. 166 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 05 | eixo-material.md:84 | `rmat-2024` | p. 3 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 01 | eixo-material.md:85 | `santos-2023` | p. 44 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO · **FALHA DE ESCOPO** |
| 04 | eixo-material.md:86 | `scharfenberg-2024` | p. 7 | CONFORME | 40, 12 | ACHADO |
| 08 | eixo-material.md:86 | `sa-2022` | p. 37 | CONFORME | 40, 12 | ACHADO |
| 38 | eixo-sistemas.md:13 | `bussinger-2024-bambu-sistemas-estruturais` | p. 7 | CONFORME | 16, 2003, 2023 | ACHADO |
| 38 | eixo-sistemas.md:14 | `bussinger-2024-bambu-sistemas-estruturais` | p. 72 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 38 | eixo-sistemas.md:15 | `bussinger-2024-bambu-sistemas-estruturais` | p. 122 | CONFORME | 2003 | ACHADO |
| 21 | eixo-sistemas.md:16 | `santos-2024-poetica-narrativa-tectonica-bambu` | p. 164 | CONFORME | 2 | ACHADO |
| 21 | eixo-sistemas.md:17 | `santos-2024-poetica-narrativa-tectonica-bambu` | p. 110 | CONFORME | 2021, 19, 14 | ACHADO |
| 21 | eixo-sistemas.md:18 | `santos-2024-poetica-narrativa-tectonica-bambu` | p. 111 | CONFORME | 70 | ACHADO |
| 30 | eixo-sistemas.md:22 | `china-bamboo-connections-review-2019` | s/ p. na ficha | s/p (ficha sem paginação interna) | 73 | ACHADO |
| 30 | eixo-sistemas.md:23 | `china-bamboo-connections-review-2019` | s/ p. na ficha | s/p (ficha sem paginação interna) | 29, 250 | ACHADO |
| 30 | eixo-sistemas.md:24 | `china-bamboo-connections-review-2019` | s/ p. na ficha | s/p (ficha sem paginação interna) | 18,4, 40 | ACHADO |
| 30 | eixo-sistemas.md:25 | `china-bamboo-connections-review-2019` | s/ p. na ficha | s/p (ficha sem paginação interna) | 2,5 | ACHADO |
| 30 | eixo-sistemas.md:26 | `china-bamboo-connections-review-2019` | s/ p. na ficha | s/p (ficha sem paginação interna) | — (afirmação nominal: espécies/nomes) | ACHADO |
| 26 | eixo-sistemas.md:30 | `marcal-2018-normas-internacionais-bambu` | p. 122 | CONFORME | 10, 15, 100, 5 | ACHADO |
| 26 | eixo-sistemas.md:31 | `marcal-2018-normas-internacionais-bambu` | p. 116 | CONFORME | 1,4 | ACHADO |
| 26 | eixo-sistemas.md:32 | `marcal-2018-normas-internacionais-bambu` | p. 131 | CONFORME | 30 | ACHADO |
| 38 | eixo-sistemas.md:33 | `bussinger-2024-bambu-sistemas-estruturais` | p. 128 | CONFORME | 2020, 16828, 1, 2, 2023, 17043 | ACHADO |
| 38 | eixo-sistemas.md:34 | `bussinger-2024-bambu-sistemas-estruturais` | p. 101 | CONFORME | 22156, 2021, 12, 20, 20, 30 | ACHADO |
| 38 | eixo-sistemas.md:35 | `bussinger-2024-bambu-sistemas-estruturais` | p. 99 | CONFORME | 22156, 2021, 16828, 1 | ACHADO |
| 29 | eixo-sistemas.md:36 | `alves-2025-bambu-engenheirado-clb` | p. 372 | CONFORME | 5, 5456, 47 | ACHADO |
| 43 | eixo-sistemas.md:40 | `ficha-desempenho-sismico-bambu-concreto-puma-2014` | s/ p. na ficha | s/p (ficha sem paginação interna) | 1, 20 | ACHADO |
| 43 | eixo-sistemas.md:41 | `ficha-desempenho-sismico-bambu-concreto-puma-2014` | s/ p. na ficha | s/p (ficha sem paginação interna) | 2,3, 7,6, 1000 | ACHADO |
| 43 | eixo-sistemas.md:42 | `ficha-desempenho-sismico-bambu-concreto-puma-2014` | s/ p. na ficha | s/p (ficha sem paginação interna) | — (afirmação nominal: espécies/nomes) | ACHADO |
| 29 | eixo-sistemas.md:43 | `alves-2025-bambu-engenheirado-clb` | p. 381 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 41 | eixo-sistemas.md:47 | `contecc-2025-patologias-quiosque-coco-rio-branco` | p. 4 | CONFORME | 100, 55, 11 | ACHADO |
| 41 | eixo-sistemas.md:48 | `contecc-2025-patologias-quiosque-coco-rio-branco` | p. 4 | CONFORME | 100, 98 | ACHADO |
| 41 | eixo-sistemas.md:49 | `contecc-2025-patologias-quiosque-coco-rio-branco` | p. 5 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 41 | eixo-sistemas.md:50 | `contecc-2025-patologias-quiosque-coco-rio-branco` | p. 4 | CONFORME | 6, 1 | ACHADO |
| 38 | eixo-sistemas.md:51 | `bussinger-2024-bambu-sistemas-estruturais` | p. 119 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 38 | eixo-sistemas.md:52 | `bussinger-2024-bambu-sistemas-estruturais` | p. 120 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 38 | eixo-sistemas.md:53 | `bussinger-2024-bambu-sistemas-estruturais` | p. 124 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 32 | eixo-sistemas.md:57 | `ruggiero-2021-estruturas-reticuladas-bambu-laminado` | p. 239 | CONFORME | 445, 892, 1.355, 13,94, 3,76, 1,71 | ACHADO (1355 sem milhar na fonte) |
| 53 | eixo-sistemas.md:58 | `moreira-silva-2022-bambu-protendido` | p. 1 | CONFORME | 1106035, 2, 1, 2011, 2022 | ACHADO |
| 53 | eixo-sistemas.md:59 | `moreira-silva-2022-bambu-protendido` | s/ p. na ficha | s/p (ficha sem paginação interna) | 6, 2, 10,73, 122 | ACHADO |
| 53 | eixo-sistemas.md:60 | `moreira-silva-2022-bambu-protendido` | pp. 11–13 | CONFORME | 14 | ACHADO |
| 51 | eixo-sistemas.md:61 | `pandoli-ghavami-sa-2023-microrreator-bambu` | p. 1 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 45 | eixo-sistemas.md:65 | `martins-2021-industrializacao-bambu-laminado` | p. 47 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 45 | eixo-sistemas.md:66 | `martins-2021-industrializacao-bambu-laminado` | p. 101 | CONFORME | 30 | ACHADO |
| 45 | eixo-sistemas.md:67 | `martins-2021-industrializacao-bambu-laminado` | p. 56 | CONFORME | 7190 | ACHADO |
| 45 | eixo-sistemas.md:68 | `martins-2021-industrializacao-bambu-laminado` | p. 101 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 29 | eixo-sistemas.md:69 | `alves-2025-bambu-engenheirado-clb` | p. 170 | CONFORME | 20, 13 | ACHADO |
| 29 | eixo-sistemas.md:70 | `alves-2025-bambu-engenheirado-clb` | p. 378 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 26 | eixo-sistemas.md:74 | `marcal-2018-normas-internacionais-bambu` | p. 122 | CONFORME | 12, 5, 15 | ACHADO |
| 03 | eixo-sistemas.md:75 | `adier-2023-propriedades-tratamento-bambu` | p. 24 | CONFORME | 50, 220 | ACHADO (4,4× = razão derivada 220/50) · **FALHA DE ESCOPO** |
| 38 | eixo-sistemas.md:76 | `bussinger-2024-bambu-sistemas-estruturais` | p. 79 | CONFORME | 2023 | ACHADO |
| 30 | eixo-sistemas.md:77 | `china-bamboo-connections-review-2019` | s/ p. na ficha | s/p (ficha sem paginação interna) | — (afirmação nominal: espécies/nomes) | ACHADO |
| 43 | eixo-sistemas.md:78 | `ficha-desempenho-sismico-bambu-concreto-puma-2014` | s/ p. na ficha | s/p (ficha sem paginação interna) | 1, 20 | ACHADO |
| 32 | eixo-sistemas.md:79 | `ruggiero-2021-estruturas-reticuladas-bambu-laminado` | p. 239 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 38 | eixo-sistemas.md:80 | `bussinger-2024-bambu-sistemas-estruturais` | p. 124 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 41 | eixo-sistemas.md:81 | `contecc-2025-patologias-quiosque-coco-rio-branco` | p. 3 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 29 | eixo-sistemas.md:82 | `alves-2025-bambu-engenheirado-clb` | p. 378 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 26 | eixo-sistemas.md:83 | `marcal-2018-normas-internacionais-bambu` | p. 134 | CONFORME | 63, 10 | ACHADO |
| 53 | eixo-sistemas.md:84 | `moreira-silva-2022-bambu-protendido` | s/ p. na ficha | s/p (ficha sem paginação interna) | — (afirmação nominal: espécies/nomes) | ACHADO |
| 21 | eixo-sistemas.md:85 | `santos-2024-poetica-narrativa-tectonica-bambu` | p. 146 | CONFORME | — (afirmação nominal: espécies/nomes) | NAO_ACHADO (ficha não menciona 2003 nem abandono) |
| 38 | eixo-sistemas.md:89 | `bussinger-2024-bambu-sistemas-estruturais` | p. 124 | CONFORME | 16 | ACHADO |
| 30 | eixo-sistemas.md:90 | `china-bamboo-connections-review-2019` | s/ p. na ficha | s/p (ficha sem paginação interna) | — (afirmação nominal: espécies/nomes) | ACHADO |
| 26 | eixo-sistemas.md:91 | `marcal-2018-normas-internacionais-bambu` | p. 116 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 53 | eixo-sistemas.md:92 | `moreira-silva-2022-bambu-protendido` | pp. 11–13 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 32 | eixo-sistemas.md:93 | `ruggiero-2021-estruturas-reticuladas-bambu-laminado` | p. 239 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 29 | eixo-sistemas.md:94 | `alves-2025-bambu-engenheirado-clb` | p. 381 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 26 | eixo-sistemas.md:98 | `marcal-2018-normas-internacionais-bambu` | p. 131 | CONFORME | 30 | ACHADO |
| 43 | eixo-sistemas.md:99 | `ficha-desempenho-sismico-bambu-concreto-puma-2014` | s/ p. na ficha | s/p (ficha sem paginação interna) | 1, 20 | ACHADO |
| 29 | eixo-sistemas.md:100 | `alves-2025-bambu-engenheirado-clb` | p. 369 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 29 | eixo-sistemas.md:101 | `alves-2025-bambu-engenheirado-clb` | p. 379 | CONFORME | 198, 789, 392, 2718 | ACHADO |
| 41 | eixo-sistemas.md:102 | `contecc-2025-patologias-quiosque-coco-rio-branco` | p. 3 | CONFORME | 5674 | ACHADO |
| 38 | eixo-sistemas.md:103 | `bussinger-2024-bambu-sistemas-estruturais` | p. 122 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 38 | eixo-sistemas.md:104 | `bussinger-2024-bambu-sistemas-estruturais` | p. 72 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |
| 26 | intro.md:28 | `marcal-2018` | p. 122 | CONFORME | 3 | ACHADO |
| 17 | intro.md:29 | `tarverdi-2024` | p. 88 | CONFORME | 25,0 | ACHADO (2.237 MPa = 2,24 GPa) |
| 41 | intro.md:52 | `contecc-2025` | p. 4 | CONFORME | — (afirmação nominal: espécies/nomes) | ACHADO |

**Nota sobre 3 "NAO_ACHADO" falsos em busca literal (conferidos à mão):**
- `eixo-sistemas.md:57` "1.355 kg" → a fonte grafa **1355 kg** (sem milhar): ACHADO.
- `eixo-sistemas.md:75` "4,4 vezes" → razão derivada 220/50 da própria ficha: ACHADO.
- `intro.md:29` "2,24 GPa" → a fonte traz **2.237 MPa** = 2,24 GPa: ACHADO (conversão correta).
- `eixo-sistemas.md:85` "2003" → **o único NAO_ACHADO real** (ver defeito nº1).

---

## 2. Contagem

| métrica | valor |
|---|---|
| **Total de âncoras** | **124** (eixo-material 56 · eixo-sistemas 65 · intro 3) |
| Página conforme (p. N presente na ficha) | **106** |
| Ausentes de página (`s/p.` declarado, ficha sem paginação interna) | **18** |
| NAO_ACHADO (trecho factual não localizado na ficha) | **1** (+3 falsos positivos de busca resolvidos à mão) |
| **Âncoras fora das 24 (falha de escopo)** | **4** |
| Afirmações sem âncora | ver §4 |

> As 18 âncoras `s/p.` **não são invenção de página** — estão declaradas (`s/p.` / `s/ p. na ficha`) e correspondem a fichas de revisão/patente sem paginação interna. Conformidade: OK; o achado aqui é de **explorabilidade**, não de fabricação.

---

## 3. Violações de escopo (âncora a ficha fora das 24)

- `eixo-material.md:19` → ficha **01** (`santos-2023`) — p. 37
- `eixo-material.md:20` → ficha **01** (`santos-2023`) — p. 37
- `eixo-material.md:85` → ficha **01** (`santos-2023`) — p. 44
- `eixo-sistemas.md:75` → ficha **03** (`adier-2023-propriedades-tratamento-bambu`) — p. 24

**Análise.** 4/124 = 3,2% fora do núcleo.
- **3 das 4** são `santos-2023` (nº 01) em `eixo-material.md`. Mas todo o `eixo-material.md` está **integralmente dentro de comentário HTML** (`<!-- ... -->`, linhas 1–7 e 8+: a nota diz "ANEXO RETIRADO — não é estado da arte desta frente"). Se o anexo é material retirado, a violação é de *processo* (o arquivo ainda circula com âncoras fora do núcleo), não de conteúdo publicado.
- **1 das 4** está em `eixo-sistemas.md:75` (`adier-2023`, nº 03). O próprio cabeçalho do arquivo (linhas 1–4) **já declara** essa âncora e diz que "deve ser removida ou reancorada". Violação conhecida e auto-registrada, mas presente no texto.

---
## 4. Afirmações sem âncora

Filtro: linhas de corpo com conteúdo factual (número, nome próprio ou juízo de valor forte) sem nenhum `slug (p. N)` na própria linha.

### 4a. Fato específico sem âncora (defeito)
- **`intro.md:27`** — "a mesma *Guadua angustifolia*, no mesmo 12% de umidade, é dimensionada com 5 MPa ou 15 MPa … fator 3". Os números 5 e 15 MPa aparecem **sem âncora na própria frase**; a âncora (`marcal-2018 (p. 122)`) só vem na linha 28 junto de outro dado (tarverdi). Quem lê o parágrafo não vê a ficha da afirmação mais forte do intro. (O dado é real — verificado em marcal-2018 —, mas a âncora está desacoplada do número.)
- **`eixo-material.md:11`** — "Este eixo reúne **treze fichas**…": são **12** fichas distintas citadas (`01 04 07 08 12 17 28 34 36 46 47` + `05`). Contagem errada e sem âncora.
- **`eixo-material.md:42`** — "O laminado colado de ***D. giganteus*** …": a ficha `pereira-2012` (§6, BLaC) **não nomeia a espécie** do laminado colado. A espécie "D. giganteus" é atribuição do redator, não da fonte. (Ficha §5 é ripa de *D. giganteus*; §6 só diz "BLaC".)

### 4b. Síntese legítima (não é defeito — registrado para transparência)
`intro.md:37,40,43,45,50,53,55,56,60-65` e `eixo-sistemas.md:81` são juízos de conjunto ("a conexão é o gargalo", "não há série de exposição longa", "quase toda medição é de uma espécie"). São afirmações de escopo do corpus, não citações; é aceitável que não tragam página. Ressalva: `intro:53` "um sensor no topo" — a ficha `puma-2014` registra **sensor de smartphone** e deriva "estimada"; o "no topo" é detalhe que a ficha não confirma literalmente.

---

## 5. Contradições internas e unidades

### 5a. Contradição interna (afirma A e depois não-A)
1. **Cabeçalho de `eixo-material.md:4` vs realidade medida.** O cabeçalho diz: *"O eixo do material teve **43 de 50 âncoras (86%)** vindas de ficha fora do núcleo; o eixo do território, 68 de 68 (100%)"*. Medição real: **eixo-material tem 56 âncoras, e só 3 (5%) estão fora do núcleo**; `eixo-territorio.md` não faz parte destes três arquivos auditados. O próprio arquivo, portanto, subdeclara a si mesmo — contradiz o número que apresenta.
2. **`eixo-sistemas.md:1` (cabeçalho) vs corpo.** O cabeçalho afirma "**64 das 65 âncoras (98%)** vêm do núcleo … 1 âncora fora (03)". Medição: **65 âncoras, 64 do núcleo, 1 fora** — este confere. (Contraste com o item 1: o cabeçalho de sistemas é honesto; o de material não.)
3. **`eixo-material.md:11` "treze fichas" vs 12 fichas efetivamente citadas** (ver §4a).

### 5b. Coerência de unidade — **CONFORME**
Todas as todas as afirmações com unidade (MPa, GPa, kg/m³, %, kN, J/mm², kJ/m²) usam a **mesma família de unidade da ficha**. A única "discordância" detectada por script (`intro:29`, GPa) é conversão correta de 2.237 MPa → 2,24 GPa. Nenhuma inversão MPa↔GPa, nenhum kg/m³ vs g/cm³ trocado:
- g/cm³ (densidade) na fonte ≡ g/cm³ no texto (`sa-2022`, `tarverdi`, `pereira`);
- MPa (tensão) e GPa (módulo) consistentes (`godoy`, `sa-2022`, `scharfenberg`);
- kN (`moreira-silva` 10,73 kN) e kJ/m²/J-mm² (`santos-2020`, `sa-2022`) coerentes.

---
## 6. Os 5 defeitos mais graves

| # | linha | defeito | motivo |
|---|---|---|---|
| **1** | `eixo-sistemas.md:85` | "A 'boca de peixe', **abandonada em São Paulo desde 2003**, segue em uso em obra recente no Cerrado goiano" — `santos-2024` (p. 146) | **NAO_ACHADO.** A ficha `santos-2024` documenta o uso de boca de peixe no Refúgio das Borboletas (p.146) mas **não afirma abandono nem 2003**. O "abandonada desde 2003" é importado de outra ficha (`bussinger-2024`, cujo recorte é 2003–2023) e colado na âncora errada. Afirmação histórica causal sem fonte — o pior tipo, porque parece ancorada. |
| **2** | `eixo-material.md:4` | Cabeçalho: "o eixo do material teve **43 de 50 âncoras (86%)** vindas de ficha fora do núcleo" | **Contradição interna medida.** As 56 âncoras reais do arquivo têm só **3 fora do núcleo (5%)**; e o número "50" não corresponde a nenhuma contagem do arquivo. O cabeçalho que deveria advertir sobre escopo apresenta um número que a leitura desmente. Sugere que o corte de escopo não foi refeito sobre o texto atual. |
| **3** | `intro.md:3` | "**42 fichas, 3.349 páginas** de original" | **Aritmética do denominador despareada.** 42 fichas confere (58 − 16 de tratamento). As páginas, não: o registro `curadoria-bambu-estrutural.json` soma **4.332 páginas** para as 58 fichas; mesmo o subconjunto de 42 dá **3.471**. O "3.349" não é reproduzível a partir da fonte de verdade — número publicitário sem lastro. |
| **4** | `eixo-sistemas.md:75` | "A resistência à flexão na literatura varia de 50 a 220 MPa, faixa de 4,4 vezes" — `adier-2023` (**p. 24**) | **Falha de escopo** (ficha 03, fora das 24) e número derivado disfarçado. O 50–220 MPa é de uma **linha da Tabela 6 citando referência [53] chinesa**, não de medição própria nem do núcleo; "4,4×" é razão calculada pelo redator. O próprio cabeçalho do arquivo admite que a âncora precisa ser removida/reancorada e ela continua lá. |
| **5** | `eixo-material.md:11` + `:42` | "Este eixo reúne **treze** fichas" (são 12) e "laminado colado de ***D. giganteus***" | **Contagem errada sem âncora + espécie atribuída pela redação.** A ficha `pereira-2012` §6 (BLaC) só lista 65,5/98,9/143,7 MPa e 0,79 g/cm³ **sem nomear a espécie**; "D. giganteus" vem da seção §5 (ripa), não do laminado. O estado da arte atribui ao BLaC uma espécie que a fonte não declara. |

---

## 7. Observações de processo (fora do escopo pedido, relevantes)

- **`ESTADO2/` não existe.** Os três arquivos auditados estão em `ESTADO/`. Rodei a auditoria sobre lá; se `ESTADO2/` for criado depois em paralelo, esta auditoria não o cobre.
- **`eixo-material.md` está 100% em comentário HTML** ("ANEXO RETIRADO — não é estado da arte desta frente"). Tratar suas 56 âncoras como texto publicado é categoria errada; mas o arquivo ainda circula no diretório de entrega — risco de alguém renderizá-lo sem remover os comentários.
- **`eixo-territorio.md` existe em `ESTADO/`** e não estava na lista de auditoria (a tarefa pediu material, sistemas, intro). O cabeçalho de `eixo-material.md` referencia um número de âncoras do território ("68 de 68") que não pude conferir por não ser objeto.
- **3 âncoras legítimas foram falso-negativo** na busca literal (1355, 220/50, 2.237 MPa→2,24 GPa). Registro para que o "1 NAO_ACHADO" não seja lido como subcontagem.
- **Divergências de página menores, não contadas como ausentes:** `eixo-material.md:32` cita `godoy (p.73)` para MOR/MOE que a ficha registra em **p.73–74**; `:62` cita `tarverdi (p.94)` para o par 7,15/7,015 MPa cuja divergência está em **p.93** (tabela em 94–95). Ambas apontam a ficha certa; o localizador é parcial, não inventado.

---

## 8. Veredito de conjunto

**Fiel nos números, frágil nas bordas.** As 121 âncoras com trecho localizado (97,6%) batem: os valores de MPa, GPa, g/cm³, % e kN que verifiquei dentro das fichas existem e com a unidade certa. Não há número fabricado em afirmação ancorada. O defeito está em três frentes: (a) **1 afirmação histórica ancorada na ficha errada** (`eixo-sistemas:85`), (b) **números de processo que a própria leitura desmente** (cabeçalho de material, "3.349 páginas" do intro), e (c) **4 âncoras fora do núcleo**, uma delas não sinalizada no corpo de `eixo-sistemas`. A peça não está homologável como está: exige o corte de escopo refeito nos dois eixos e o recomputo do denominador de páginas.
