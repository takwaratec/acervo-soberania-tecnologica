---
tipo_documental: instrumento-de-pesquisa
gaveta: bambu-exotico-e-nativo
frente: BAMBU-EXOTICO-NATIVO
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-16
---

# BRIEF — auditoria externa (Sol), rodada R1 — Estado da arte: o bambu exótico medido em pontos

Você audita **um documento**: um estado da arte em prosa sobre o bambu exótico e o nativo do Brasil.
O resto do pacote é material de consulta, não objeto.

**Você tem permissão escrita para me contradizer.** Se concluir que estou errado, escreva isso em maiúsculas
antes de qualquer outra coisa. O que se pede é que esteja certo o que se publica, não que a minha tese passe.

## Objeto

`material/PUBLICADO_prosa.md` — **47.372 bytes**, sha256 `bccd92f4af1933b1…`. Só ele é objeto.
A versão de leitura é derivada: `material/PUBLICADO_leitura.html`, sha256 `13c2f8b9cbcac291…`,
gerada de `material/gerar_html_estado_da_arte.py` (rodar dentro do diretório: regera o mesmo html e
confere o sha do fonte). Conferência de fidelidade entre `.md` e `.html`: 95 de 95 blocos com
recuperação de vocabulário ≥ 0,98; um `<h1>`, 11 `<h2>`, 145 `<strong>`, 73 `<em>`, 12 âncoras de
índice que resolvem; `scrollWidth == clientWidth` em 1280 e 390 px.

| arquivo | o que é |
|---|---|
| `material/PUBLICADO_prosa.md` | o objeto |
| `material/PUBLICADO_leitura.html` | a mesma peça em HTML para leitura |
| `material/gerar_html_estado_da_arte.py` | gerador determinístico (md → html) |
| `material/mapa-de-lacunas.md` | as lacunas declaradas, item por item |
| `material/politica-de-alcance.md` | o que a frente é e o que não é |
| `material/fichas/*.md` | as 31 fichas do eixo: as 19 usadas no texto, as 4 da triagem de Advances in Bamboo Science (2026-12-18) e as 8 das fontes custodiadas em 2026-12-20 |
| `material/CONFERENCIA_PAGINA_CUSTODIADA_20261218.json` | conferência de página das 29 citações de web aberta contra os 17 arquivos custodiados |
| `material/conferir_pagina_custodiada_20261218.py` | o script que faz a conferência (roda com os arquivos custodiados; os arquivos não viajam) |
| `material/MANIFESTO_FONTES_WEB_20261216.json` | 8 fontes web da primeira rodada (URL + sha256) |
| `material/MANIFESTO_FONTES_WEB_20261216_RODADA2.json` | 9 fontes web da segunda rodada (URL + sha256) |
| `material/MANIFESTO_FONTES_WEB_RMC_20261220.json` | 12 fontes web da terceira rodada, custodiadas em 2026-12-20 (URL + sha256) |

## A tese em cinco frases (é isto que você testa)

1. O país mede o **nativo** em escala — 4.563.688 ha (28% do Acre), 800,1 milhões de m³, 21,8 bilhões de hastes
   (Embrapa Acre, 2023) — e mede o **exótico invasor** em pontos: 34,72 ha de *Bambusa vulgaris* na Mata do
   Junco (SE) e cerca de 3 ha de *Phyllostachys pubescens* na ESECAE (DF).
2. Não existe área nacional nem por estado de bambu exótico; a lista federal de 2025 é registro por unidade,
   sem data, método e área (28 registros em 24 UCs).
3. A norma federal (Portaria ICMBio 510/2025) trata o exótico como nocivo e o caminho dele é o controle; a
   única exceção de uso que a busca encontrou está no Paraná (Portaria IAP 59/2015, art. 3º, §1º: produtos do
   controle e espécimes mortos como matéria-prima).
4. Existiu um **plantio comercial** de *B. vulgaris* no Nordeste (Grupo João Santos, Portela/PE e Itapagé/MA),
   com hectare declarado em dezenas de milhares, feito para celulose e papel; a fábrica do MA fechou em 2005-
   2006 e a de PE passou a papel reciclado; a recuperação judicial do grupo foi homologada em 7/2/2025; há
   relato de continuidade de vendas de bambu e destinação setorial a biomassa.
5. O **desperdício** de biomassa que a norma não alcança: o uso primário (carvão, cavaco, briquete) já é o que
   o mercado comprou onde havia comprador; o que falta é norma que diga o que se pode fazer com o bambu de
   controle, e essa norma só foi encontrada no Paraná.

## O que conferir, e onde está

| Afirmação a conferir | Onde está |
|---|---|
| áreas, volumes e densidades | linha 18; Bayma et al., 2023; Silva et al., 2021 (fichas) |
| registros em UC federal | linha 18; `icmbio-lista-eei-uc-federais-2025-xlsx.md` |
| norma federal e a exceção do Paraná | linhas 46–54; `icmbio-portaria-510-2025.md`; `iap-pr-portaria-59-2015-execucao.md` e `-lista-eei.md` |
| plantio comercial, RJ e biomassa | linhas 32–44; `MANIFESTO_FONTES_WEB_20261216_RODADA2.json` (URL + sha de cada fonte) |
| o que o controle mecânico mede | `scielo-2020-vila-velha-controle-mecanico-p-aurea.md` |
| o que o texto diz que não sabe | `mapa-de-lacunas.md`; seção "O que se autoriza afirmar, e o que não" |

## Defeitos conhecidos, escritos aqui para que você não os descubra sozinho

0. **Arundo donax não é bambu.** A lista do ICMBio (ICMBio/Dibio, 2025) traz 28 registros no grupo "Bambu" em
   24 UCs; quatro deles são *Arundo donax*, outra Poaceae (cana-de-sete-metros), agrupada no grupo pela planilha.
   A prosa agora declara isso: são 24 registros de bambu e 4 de uma parente que só se parece com ele. A ficha da
   lista tem a mesma advertência.
1. **27 das 42 entradas da bibliografia são fontes da web aberta: 18 lidas em 16/12/2026 e 9 em 20/12/2026.**
   As de 16/12/2026 têm 17 arquivos custodiados (Drive `00_CUSTODIA_R4/bambu-exotico-e-nativo-20261218`,
   `MANIFESTO_CUSTODIA_DRIVE.json`, 17/17 sha256 conferidos); as de 20/12/2026 têm 12 arquivos custodiados
   (Drive `00_CUSTODIA_R4/bambu-exotico-e-nativo-rmc-20261220`, `material/MANIFESTO_FONTES_WEB_RMC_20261220.json`,
   12/12 sha256 conferidos; um deles, a dissertação da UFPR, obtido pelo Wayback porque o endereço do IAP dá 404).
   Cada citação de página das fontes de 16/12/2026 foi conferida contra o arquivo custodiado
   (`material/CONFERENCIA_PAGINA_CUSTODIADA_20261218.json`: 29 checagens, 28 achadas, 1 ausência esperada,
   12 páginas conferidas, 0 divergências). O auditor não recebe os PDFs (direito de terceiro); recebe o
   JSON da conferência e o par URL + sha. Quatro citações de página foram corrigidas nesta rodada porque
   citavam a página do arquivo, não a página impressa (Silva et al.: p. 10→11 e p. 1→2; Rios & Farias:
   p. 1 e 8→312 e 319; Antar et al.: p. 53→73; Relatório da Administração Judicial: p. 4→p. 5 do arquivo).
2. **As fichas do eixo não contêm as páginas integralmente** — contêm âncora, trecho e página. A conferência
   literal contra o PDF só é possível na custódia.
3. **"Cerca de 3 ha" e "cerca de 1 ha" da ESECAE** vêm de registros de projeto de extensão do autor
   (LaPeCFaS/UnB, 2018 e 2019), sem método de medição declarado; a divergência está declarada no texto e não
   reconciliada.
4. **A divergência da planilha federal sobre *Phyllostachys reticulata*** (5 UCs na aba "Lista Flora" × 15
   UCs na aba "Ajustes entre ciclos") permanece declarada e não resolvida.
5. **A frase "o país mede o exótico em pontos" vale para o exótico invasor**; o texto separa o plantio
   comercial em seção própria. Um leitor que busque só a primeira seção pode ler "pontos" como se valesse para
   todo exótico.
6. **As estimativas de área do plantio comercial divergem entre fontes** (25–30 mil ha em 2008; 50 mil ha em
   três décadas; 15 mil no MA + 22 mil em PB/PE + 3,5 mil na BA; ~30 mil ha). Todas declaradas; nenhuma
   medição.

Uma lista de defeito conhecido vazia seria sinal de que ninguém procurou. Esta tem seis itens porque
procuramos, e você deve encontrar outros.

## O que pedimos que você NÃO faça

- Não julgue estilo nem formatação.
- Não reescreva o texto por mim: aponte e diga a linha.
- Não trate este material como publicado em nome de vocês. Você é auditor, não coautor.

## Formato do parecer

- `VEREDITO: OK | CORRIGIR_ANTES`, na primeira linha.
- Para cada uma das cinco frases da tese: `CONFIRMADO | CONTRADITO | INCONCLUSIVO — motivo` com a linha.
- `FONTES:` quais das fontes web você conseguiu abrir pelo manifesto e quais não.
- `INVENCAO:` onde o texto diz o que a fonte não diz.
- `NAO_CONSEGUI_CONFERIR:` o que você tentou e não achou, com o motivo.

## O que não deve estar aqui, e por que não pode

- **Não há PDFs de terceiros no pacote.** Eles vivem em custódia privada com sha256; o manifesto diz a URL.
- **Não há estimativa nacional de área de bambu exótico.** Se você procurar e não achar, isso é o achado do
  texto, não falha de entrega.
