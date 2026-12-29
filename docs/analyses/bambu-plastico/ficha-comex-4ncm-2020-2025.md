---
schema: ACERVO_FICHA_R1
tipo_documental: instrumento-de-pesquisa
titulo: "Comex Stat (2020–2025): quatro NCM de mesa e cozinha e louça descartável — US$ 18,24 milhões importados em 2025, US$ 156,8 mil exportados"
titulo_original: "Comex Stat — exportação e importação por NCM (consulta API, 2020-01 a 2025-12)"
autores:
  - Ministério do Desenvolvimento, Indústria, Comércio e Serviços (MDIC) — Comex Stat
ano: 2026
veiculo: "API Comex Stat (api-comexstat.mdic.gov.br), consulta de 23/12/2026"
instituicao: "MDIC / Comex Stat"
identificador: "url:https://api-comexstat.mdic.gov.br/general"
paginas: "JSON (24 registros por fluxo)"
estado_documental: homologado-documentalmente
homologado_por: "Fabio Takwara (ato soberano expresso — PR #546, 2026-12-27/2026-12-29)"
homologacao_automatica: false
versao: 1
data_revisao: 2026-12-29
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA; conferência editorial e homologação documental soberana por Fabio Takwara (PR #546, 2026-12-27/2026-12-29)"
gaveta: bambu-plastico
frente: BAMBU-PLASTICO
fonte_primaria: "resposta JSON da API do Comex Stat; corpo da consulta salvo"
fonte_url: "https://api-comexstat.mdic.gov.br/general"
pacote_fonte_privado: "_privado/fontes-documentais/bambu-plastico-20261223/comex-4ncm-import-2020-2025.json"
hash_sha256: "87268e75c14d0ea2aca32392d648feceba9541c3d6165d5b3c979f62df368e56"
extracao: "_privado/fontes-documentais/bambu-plastico-20261223/comex-4ncm-import-2020-2025.json (e o de exportacao)"
declaracao_ia: "ficha produzida com assistencia de IA a partir dos JSONs capturados; homologada documentalmente por ato soberano expresso de Fabio Takwara (PR #546, 2026-12-27/2026-12-29)"
---

# Comex Stat (2020–2025): quatro NCM

## 1. O que a obra é

Consulta à API do Comex Stat (MDIC) em 23/12/2026, fluxos de importação e exportação, período 2020-01 a
2025-12, detalhe por NCM, métrica FOB (US$), para os quatro códigos: `44191900` (outros artigos de mesa ou
cozinha, de bambu), `44191100` (tábuas de cortar, de bambu), `44191200` (pauzinhos/hashi, de bambu) e
`48236100` (bandejas, travessas, pratos, xícaras, taças, copos e artigos semelhantes, de bambu).

## 2. O que a fonte afirma

Código e descrição (JSON, 2025):

> "Bandejas, travessas, pratos, xícaras (chávenas), taças, copos e artigos semelhantes, de bambu" (NCM `48236100`)

> "Outros artigos de madeira para mesa ou cozinha, de bambu" (NCM `44191900`)

Valores 2025 (US$ FOB, soma dos quatro códigos): importação 18 243 698; exportação 156 833.
Importação por código em 2025: 44191900 = 10 634 865; 44191100 = 4 169 571; 44191200 = 3 121 510;
48236100 = 317 752. Em 2020 a importação dos quatro códigos somava 8 231 243, e 48236100 somava 60 139.

## 3. Problema e método

Série anual do comércio exterior por NCM; a consulta recupera o valor FOB por código e ano. Não traz
composição do produto nem tratamento.

## 4. Principais achados (2025, US$)

- Importação total dos quatro: 18 243 698; exportação: 156 833.
- `48236100`: 317 752 importados; 60 139 em 2020 (cerca de 5,3 vezes em cinco anos); exportação 11 758.
- A série cobre 2020–2025 com 24 registros por fluxo.

## 5. Limites declarados e limites da ficha

- **Limites da fonte:** o código é por posição pautal; a descrição não distingue resina com pó de bambu de
  bambu prensado, nem dá composição; 48.23 é código do capítulo 48 (papelão/cartão) e o registro capturado
  o descreve como «de bambu», sem detalhar o material.
- **O que a obra não trata:** tratamento químico, importador, origem do bambu.
- **Limites desta ficha:** números agregados pela API; não se cruzou com ficha técnica de produto.

## 6. Verificação

Valores lidos diretamente dos JSONs custodiados (`comex-4ncm-import-2020-2025.json`,
`comex-4ncm-export-2020-2025.json`, `comex-request.json`); hash do arquivo de importação:
`87268e75c14d`.

## 7. Relação com a gaveta

Fonte P2-12; a P2 cita US$ 18,24 milhões importados e US$ 156 833 exportados em 2025, além de 48236100 de
US$ 60 139 em 2020 a US$ 317 752 em 2025 — conferido.

## 8. O que permite e o que não permite afirmar

- **Permite:** citar os valores e a série; mostrar que a importação de 48236100 cresceu cerca de 5,3 vezes
  em cinco anos.
- **Não permite:** concluir composição, tratamento ou desempenho dos produtos importados; nem usar o código
  como medida de produto «plástico com bambu».

## 9. Controle de revisão

- Ficha em `em-revisao-documental`.
- JSONs custodiados; hash no front matter.

## Autoria, assistência e responsabilidade

Curadoria assinada por Fabio Takwara. A IA leu os JSONs, calculou as somas e conferiu os números contra a
porta P2. Nenhuma homologação foi dada.
