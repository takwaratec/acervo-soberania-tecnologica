---
schema: ACERVO_INSTRUMENTO_PESQUISA_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
titulo: "As duas publicações de Faghih & Bahadori 2011 — comparação de conteúdo"
data_revisao: 2026-11-30
---

# Faghih & Bahadori 2011 — duas publicações, e o que a comparação encontrou

**Lacuna fechada por ordem do soberano (30/11/2026):** *"feche as duas lacunas baratas primeiro"*.

**O que estava em aberto:** a herança registrava as duas versões como `PRECURSOR_WORK` /
`PARALLEL_PUBLICATION`, `SAME_DATASET: LIKELY YES`, com a pendência *"to be verified via content
comparison"* — **nunca feita**. Esta é a comparação.

---

## 1. As duas obras, conferidas em fonte externa

|  | **versão de congresso** | **versão de periódico** |
|---|---|---|
| veículo | WREC 2011, *Linköping Electronic Conference Proceedings* | *Energy and Buildings* |
| DOI | `10.3384/ecp110571946` | `10.1016/j.enbuild.2011.01.002` |
| páginas | **1946–1953 (8 pp.)** | **1254–1263 (10 pp.)**, vol. 43, n. 6 |
| data | 2011-11-03 (congresso) | **2011-06** (periódico) |
| tipo Crossref | `proceedings-article` | `journal-article` |
| referências | conforme o PDF | **26** (Crossref) |
| acesso | **aberto** — PDF baixado e conferido | **fechado** (`oa_status: closed`, nenhum repositório) |

**Ordem cronológica que importa:** a versão de **periódico é de junho**; a de **congresso é de
novembro**. O periódico é **anterior**. A herança chamava a de congresso de "precursora" — **não é**:
ela veio depois.

**Conferência do binário local:** o PDF de `A04-S1` no pacote é **byte-idêntico** ao arquivo publicado
em `ep.liu.se` — `sha256 61b27a7550aaae51…`, 1.577.108 bytes, 8 páginas. O pacote tem a versão de
congresso genuína, não uma cópia adulterada.

## 2. O que a fonte de congresso diz, e que a ficha precisa preservar

Extraído por mim em 30/11, página a página (22.614 caracteres, 8 páginas):

| achado | onde | consequência para a ficha |
|---|---|---|
| **máxima temperatura do ar interno = 37,46 °C, às 15:09**, com vento e aberturas | p. 8 | é o **único número de resultado** do estudo |
| **sem aberturas, a máxima é 37,09 °C** | p. 8 | **a abertura PIORA o desempenho** (37,46 > 37,09) — o oposto do que a leitura apressada sugere |
| **vazão de ar pela rede de fluxo: 1,28 m³/s**, com velocidade de referência **15 m/s** | p. 8 | dado de modelo, não de campo |
| **sem vento, o prédio de cobertura plana tem desempenho MELHOR que o de domo** | p. 8, conclusões | **a vantagem do domo é condicional ao vento** |
| **direção do vento não é parâmetro importante** nos casos estudados | p. 8, conclusões | limita a extrapolação para outra rosa dos ventos |
| o domo é melhor "especialmente quando coberto com **telha vidrada**" | p. 8, conclusões | a vantagem térmica é do **revestimento**, não só da forma |

**A conclusão "a abertura ajuda conforto humano" convive com "a abertura piora a temperatura".** As
duas coisas estão no mesmo parágrafo, e não são contradição: a abertura piora a temperatura máxima e
melhora a **sensação** por movimento de ar. **Ficha que cite só a segunda metade está citando metade.**

## 3. Comparação de conteúdo — o que dá para afirmar e o que não

**O que a comparação permite afirmar:**

| afirmação | base | força |
|---|---|---|
| são **duas publicações distintas**, com DOIs e veículos diferentes | Crossref, ambos resolvem | **certo** |
| a de **periódico é anterior** (junho × novembro de 2011) | Crossref | **certo** |
| a de periódico é **mais longa** (10 × 8 páginas, 26 referências) | Crossref + PDF | **certo** |
| a de **congresso está aberta** e o pacote tem o binário íntegro | download + `sha256` | **certo** |
| a de periódico está **fechada** — sem acesso legítimo | OpenAlex `oa_status: closed` | **certo** |

**O que a comparação NÃO permite afirmar:**

- **se o conteúdo coincide.** O periódico está fechado. Comparar 8 páginas com 10 páginas exige ler as
  10 — e não há acesso legítimo. **Dizer `SAME_DATASET: LIKELY YES` continua sendo hipótese, não
  achado.**
- **se os números coincidem.** Os 37,46 °C e 37,09 °C são da versão de congresso. Não se sabe se a de
  periódico traz os mesmos valores, outros valores, ou mais casos.
- **se a de periódico tem os quatro achados condicionais** da seção 2. Uma versão de 10 páginas com 26
  referências costuma trazer **mais** análise; o que ela acrescenta é desconhecido.

## 4. O que isso faz com a ficha

A ficha atual (`fichas/faghih-bahadori-2011-thermal-performance-domed-roofs.md`) já declara: fichada a
**versão de congresso**, e a de periódico **não comparada**. Isso continua correto e agora está
**medido**, não suposto.

**O que a ficha precisa passar a dizer** — e ainda não diz:

1. **a versão de periódico é ANTERIOR**, não posterior — a herança chamava a de congresso de
   "precursora" e errava a ordem;
2. **o número de resultado é 37,46 °C contra 37,09 °C**, e a abertura **piora** a máxima;
3. **sem vento, a cobertura plana vence**;
4. **a vantagem do domo depende do revestimento vidrado**.

**Item 1 é o que mais importa:** o artigo proposto cita Faghih seis vezes. Se ele cita a versão de
congresso como precursora e a de periódico como definitiva, **a cronologia está invertida** e a citação
precisa ser reescrita — não por sutileza bibliográfica, mas porque "precursor" e "posterior" dizem
coisas diferentes sobre qual obra sustenta a afirmação.

## 5. Ação que resta, e de quem

| # | ação | dono | bloqueio |
|---|---|---|---|
| 1 | atualizar a ficha com os quatro achados acima | executor | nenhum |
| 2 | obter a versão de periódico para comparar de fato | **aquisição** | `oa_status: closed`; exige acesso institucional, compra ou pedido ao autor |
| 3 | só então decidir se `SAME_DATASET` é SIM ou NÃO | curadoria | depende do item 2 |

**O item 2 não é falha desta rodada: é o que a rodada prova que falta.** Fingir comparação com 8 páginas
contra 10 não lidas seria pior que declarar a lacuna com o motivo medido.

## 6. Fontes desta comparação

| objeto | onde | prova |
|---|---|---|
| PDF de congresso no pacote | `_privado/.../03_originais/A04-S1_Faghih_Bahadori_2011_WREC_Thermal_Performance_Domed_Roofs.pdf` | `sha256 61b27a7550aaae51…`, 1.577.108 B, 8 p. |
| PDF publicado (mesmo arquivo) | `http://ep.liu.se/ecp/057/vol8/027/ecp57vol8_027.pdf` | baixado em 30/11, `sha256` **idêntico** ao local |
| registro do periódico | Crossref `10.1016/j.enbuild.2011.01.002` | 43(6):1254–1263, junho/2011, 26 referências |
| estado de acesso | OpenAlex `doi:10.1016/j.enbuild.2011.01.002` | `is_oa: false`, `oa_status: closed`, `any_repository_has_fulltext: false` |
