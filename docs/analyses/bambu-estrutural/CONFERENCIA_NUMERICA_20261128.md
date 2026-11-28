---
tipo_documental: sintese-critica
titulo: "Conferência numérica da gaveta estrutural — 49 pares ficha × fonte"
autores: "Curadoria BAMBU-SCIENCE (Hermes) com leitura delegada em 7 lotes"
ano: 2026
estado_documental: em-revisao-documental
data_revisao: 2026-11-28
responsavel_curadoria: Fabio Takwara
---
# Conferência numérica da gaveta estrutural — 2026-11-28

Registro da rodada que fecha o corpus antes da produção (estado da arte, artigo e derivados).
49 pares ficha × fonte primária, distribuídos em sete lotes de leitura delegada, com brief único
(`BRIEF_CONFERENCIA_NUMERICA.md`) exigindo sete seções por registro, veredito em conjunto fechado e
declaração do eixo do sujeito e do eixo da unidade.

## O que foi medido

| grandeza | valor |
|---|---|
| pares ficha × fonte conferidos | **49 de 49** |
| afirmações numéricas em tabela | **996** |
| linhas com valor conferido | 929 |
| linhas com página errada | 46 |
| linhas com valor não localizado na fonte | 40 |
| linhas com valor divergente | 11 |
| citações literais conferidas | 67 |

Uma mesma linha pode acumular valor conferido e página errada — por isso as colunas não somam 996.

## Correções aplicadas nas fichas (15)

Todas verificadas por mim na fonte primária antes de tocar na ficha; nenhuma aplicada só por relato
do leitor.

| ficha | o que estava | o que a fonte diz |
|---|---|---|
| marçal-2018 | `Pág.` declarada como "impressa", com números do PDF | impressa = PDF − 16; 8 páginas corrigidas (116/122/123/131/134/136/138/139) e convenção declarada |
| marçal-2018 | Fp 1,4 MPa sem condição | vale para **entrenós preenchidos com argamassa de cimento** (nota das Tabelas 4 e 12) |
| ficha-chen-2015 | "a sigla BCF não é usada neste artigo" | é usada na discussão (p. 5), como sinônimo de BAF |
| cordero-1990 | "2,3% vs 3,8% da testemunha" como absorção | 3,8% é **evaporação**, dito pela fonte (p. 51); conclusão está na p. 111, não 112 |
| ficha-efecto-humedad-guadua-2014 | 12%–19% como intervalo do artigo | o artigo mede **11%–20%**; 12–19% é a faixa da NSR-10, que ele contradiz (p. 249) |
| silveira-2015 | "diferença entre alturas não significativa" | significativa a 5% (ANOVA): 1.964 capturas a 2,5 m × 1.337 a 1,5 m (p. 74) |
| adier-2023 | "Scopus e Web of Science, 2010–2023" | **Scopus, 57 artigos, 2003–2023**; WoS 0×, NBR 16828 0×, NSR-10 0× |
| ficha-heat-treatment-pdms | viscosidade a 25 °C | **250 °C** (p. 2) |
| mendonca-2018 | "uma única temperatura de calcinação (600 °C)" | **três**: 500, 600 e 700 °C; 600 escolhida para as dosagens |
| martins-2021 | "70% de perda; 117 kg CO₂" como achado próprio | são de **Restrepo et al. (2016)**, ACV na Colômbia, citados na p. 63 |
| santos-2023 | "o processo de polpação não foi executado" | **foi**: kraft, 8 cargas de álcali, 4 espécies (Tabela 9, p. 42); contradizia a §5 da própria ficha |
| chung-wang-2017 | "Correção publicada" com DOI | DOI não consta no PDF custodiado (0× *erratum/correction*): registro externo |
| bjb-2023 (coleobrocas) | "recebido 09/05/2020; aceito 12/02/2021" | o PDF não traz datas de recebimento nem de aceite |
| lima-2019 | "45% dos registros sem espécie declarada" | 185 de 407 (≈45%) eram **indícios**, não iniciativas confirmadas |
| tarverdi-2024 | cisalhamento 7,15 MPa | Tabela 11 dá 7,15 e o texto da p. 93 dá **7.015** — divergência interna da fonte, registrada sem eleição |

## Elo ficha × fonte: 7 elos falsos retirados

Sete fichas declaravam como `fonte_lida` um arquivo que **não é a fonte**:

- seis apontavam para a **renderização HTML da própria ficha** (rodapé literal: "Gerado de
  `ficha-….md` (commit f97a1322). Nenhuma frase foi reescrita na conversão");
- uma (`pereira-2012`) apontava para outra **ficha candidata**, que por sua vez declara que o PDF
  original não foi localizado.

Esses sete elos foram retirados, o `fonte_primaria` deixou de declarar "PDF integral conferido" e
passou a `nao-custodiada`, com o vestígio nomeado em `vestigio_custodiado`. Fonte que não está no
acervo não sustenta elo, e hash de renderização não é prova de leitura.

## Achados de leitor **rejeitados** na verificação

A conferência do pai contra a fonte derrubou quatro achados dos leitores. Ficam registrados para não
voltarem como pendência:

| achado do leitor | o que a fonte diz |
|---|---|
| Bussinger: "L/100 deveria ser L/1000" | a fonte diz **L/100** (3 cm em 3 m = L/100); o leitor errou a aritmética |
| Chen 2015: "Tabela 3 rotulada Tabela 2" | Table 2 é biomassa/clorofila e Table 3 é concentração/BAF — a ficha está certa |
| Pimentel: "ficha diz 3 de 6 trincaram" | a ficha diz "três após sete minutos" **e** "ao final, somente uma das seis não trincou" — correto |
| Ruggiero: "ficha apresenta simulação como desempenho" | a ficha diz "valida a viabilidade … por simulações (Karamba 3D)" — correto |

## Custódia das sete fontes ausentes — fechada em 28/11

As sete fichas sem fonte primária foram supridas: os PDFs originais foram obtidos em repositório ou
editora, com licença aberta declarada, e custodiados em
`_privado/fontes-academicas/<ano>-<slug>/original.pdf` com sha256 registrado no front matter de cada ficha.

| ficha | fonte obtida | licença | páginas | bytes |
|---|---|---|---|---|
| china-bamboo-connections-review-2019 | Hong et al., *J. Renewable Materials* v. 7 n. 8 | acesso aberto TSP | 18 | 2.440.404 |
| ficha-acv-bambu-unesp-araujo2025 | Araujo et al., *Brazilian Journal of Science* 4(4) | acesso aberto | 16 | 427.717 |
| ficha-effects-heat-treatment-bamboo-scrimber | Shangguan et al., *J. Wood Sci.* 2016 | CC BY (híbrido) | 9 | 1.671.282 |
| ficha-high-temperature-saturated-steam-moso-bamboo | Wang et al., *J. Wood Sci.* 66:52 (2020) | CC BY (GOLD) | 9 | 2.360.308 |
| oliveira-2025-tratamentos-termicos-durabilidade | Oliveira et al., *Ambiente Construído* 25 (2025) | SciELO acesso aberto | 13 | 959.437 |
| ficha-rocket-stove-cfd | Stefanditya et al., *AISR* (2023) | acesso aberto Atlantis | 8 | 536.506 |
| pereira-2012-projeto-bambu | Pereira, Livre-Docência Unesp/Bauru 2012 | repositório Unesp | 210 | 2.391.412 |

**Conferência refeita contra os PDFs.** Números afirmados nas sete fichas foram medidos no texto integral:
todos localizados, exceto duas referências bibliográficas (faixa de páginas 713–730 de Hong et al. e o
ISSN 2352-5401 da série AISR, que não é impresso no artigo — agora marcado como metadado externo).
As 36 linhas antes declaradas `NAO_ENCONTRADO` deixam de existir como lacuna: eram ausência de fonte, não
divergência de ficha.

**Defeito de elo, segunda forma:** em `oliveira-2025` o `hash_sha256` registrado era o **do PDF do SciELO**
(`fcf4d56d…`), enquanto o `fonte_lida` apontava para o HTML da ficha (`218207f2…`). Caminho e hash
apontavam para objetos diferentes — o hash provava a existência de um arquivo que não era o declarado.

## Aberto, nomeado

- **Tarverdi:** divergência interna da fonte (7,015 no texto × 7,15 na Tabela 11) sem eleição de valor.
- **Guadua 2014:** "10 colmos" — o resumo sugere 10 no total, o método lê-se como 10 por região (30).
  Fonte ambígua; a ficha não elege valor.
- **Sá 2022:** §7 e "Relações" afirmam uso direto para dimensionamento de painéis, contradizendo a §8
  desta rodada. Pendente de decisão de redação.
- **Laroque 2022:** *Pinus elliottii*, zero ocorrências de "bambu" — o par não pertence ao eixo bambu.
- **Custódia externa:** `drive:` segue em `invalid_grant`; as sete fontes estão custodiadas no acervo
  local e **não** no drive eleito `TakwaraTec_Acervo/00_CUSTODIA_R4/`. Sincronizar exige reconexão OAuth.

## Estado

- 49 fichas `em-revisao-documental`; **nenhuma homologada** nesta rodada (a PDMS segue homologada por
  ato anterior, não por este trabalho).
- **49 de 49 com fonte primária custodiada**, hash verificado e números conferidos contra o texto.
