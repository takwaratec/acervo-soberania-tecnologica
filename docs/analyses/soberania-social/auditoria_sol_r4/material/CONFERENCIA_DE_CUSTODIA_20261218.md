---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Conferência de custódia — o que a SOBERANIA-SOCIAL custodiou no Drive e o que ficou de fora"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-18
---

# Conferência de custódia do material da frente (2026-12-18)

Pergunta: o material citado pela frente está custodiado no Drive? Só conta como custódia
desta frente o que a SOBERANIA-SOCIAL custodou. As 34 fichas de outras gavetas que o
texto cita (percecao-social, avaliacao-pos-ocupacao, politica-habitacional,
reforma-agraria-agrofloresta, bioeconomia-amazonica, grandes-obras-amazonia) não entram
nesta conta: são material de outras frentes, custodiado por elas ou não.

## Atualização (2026-12-18, depois da #393)

Os 5 binários que a conferência não achou no canônico foram copiados do remoto histórico
`<remoto-historico>:CustodiaAcervo/soberania-social-auditoria-20261206/pdf/` para
`gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/soberania-social-auditoria-20261205/pdf/`,
por `rclone copyto`; sha256 lido de volta do canônico confere com o manifesto nos cinco.
A pasta fica com 46 arquivos; 45 batem com o manifesto e 1 diverge, o Graeber (abaixo) —
o exemplar dele já está no canônico em `lote-SOBERANIA-SOCIAL-graeber-wengrow-20261130/quarentena-obra-central/ode_B.pdf`.
Recibo: `RECIBO_CUSTODIA_5_FALTANTES_20261218.json`. O resultado acima é o estado anterior
a essa cópia.

## Atualização 2 (2026-12-18 — resolução Graeber)

O exemplar PDF (38.647.248 B, sha256 `62060f2c…`) foi copiado do remoto histórico para
`pdf/graeber-e-wengrow-2021.pdf`; a transcrição que ocupava esse nome (1.700.089 B, sha256
`6d97bc84…`) passou a `graeber-e-wengrow-2021-transcricao.txt`, na pasta da frente. O
`INDICE_CUSTODIA.json` do Drive foi corrigido (bytes, sha256 e total). A pasta `pdf/` tem agora
46 de 46 arquivos com sha256 igual ao manifesto. Recibo:
`RECIBO_RESOLUCAO_GRAEBER_20261218.json`.

## O que foi medido

- método: `rclone hashsum SHA256` de cada pasta `soberania-social-*` e de cada lote
  `SOBERANIA-SOCIAL-*` do canônico `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4`,
  casado por sha256 contra as 46 obras de `auditoria_sol_r1/MANIFESTO_FONTES_SOL.json`
  (a fonte citada pela frente na v12);
- pastas varridas: `soberania-social-auditoria-20261205/pdf/` (41 objetos),
  `lote-SOBERANIA-SOCIAL-fundamentos-20261130/` (19),
  `lote-SOBERANIA-SOCIAL-graeber-wengrow-20261130/` (22),
  `lote-SOBERANIA-SOCIAL-lacunas-20261130/` (6),
  `lote-SOBERANIA-SOCIAL-rousseau-20261130/` (2),
  `soberania-social-cpi-2026-12-06/` (5), `soberania-social-cpi-corpus-2026-12-16/` (42),
  `soberania-social-evidencia-fdd-20261218/` (34).
- total no canônico: 2.366 objetos na raiz, 2.086 sha256 distintos (recibo do dossiê,
  2026-12-18).

## Resultado

| conta | obras |
|---|---|
| obras no manifesto de fontes | 46 |
| sha256 achado no canônico | 41 |
| sha256 não achado no canônico | 5 |

Das 41 achadas, 40 estavam em `soberania-social-auditoria-20261205/pdf/`; a 41ª
(Graeber e Wengrow, 38.647.248 B) está em
`lote-SOBERANIA-SOCIAL-graeber-wengrow-20261130/quarentena-obra-central/ode_B.pdf`,
com o mesmo sha256 `62060f2c…` do manifesto (a ficha declara o exemplar em
`arquivo_caminho`, `ode_B.pdf`, e `regime_de_custodia: pagina-de-original`). O arquivo
`pdf/graeber-e-wengrow-2021.pdf` que hoje mora em `soberania-social-auditoria-20261205/pdf/`
é outro byte: 1.700.089 B, sha256 `6d97bc84…`, texto UTF-8 de extração (marcadores
`===== [PDF p.N] =====`), não o PDF. É o extrato, não o exemplar. O registro
`REGISTRO_DE_CUSTODIA_DOS_BINARIOS.json` de 2026-12-06 já anota que o binário anterior era o
extrato e que o exemplar é o `ode_B.pdf`.

Os 5 não achados no canônico estão só no scratch de sessão
`~/.hermes/cache/scratch/auditoria-sol/` (podado por ociosidade), com o sha256 do
manifesto batendo:

| obra | sha256 (prefixo) | onde |
|---|---|---|
| arinos-1937-indio-brasileiro-revolucao-francesa | dbf38bacdd48f9b2 | scratch de sessão; fora do Drive |
| brasil-2022-ec-127 | 75e95fe4d64f1552 | scratch de sessão; fora do Drive |
| dela-bandera-2025-tupinamba-wendat | 8c94eb7bb2363809 | scratch de sessão; fora do Drive |
| lahontan-1704-dialogues-avec-un-sauvage | 904f2b6a1c8d7b09 | scratch de sessão; fora do Drive |
| oswald-1928-manifesto-antropofago | 951c09fd85b83691 | scratch de sessão; fora do Drive |

Eles completam a chamada "os cinco extras" do manifesto: não têm linha no índice
`INDICE_CUSTODIA.json` porque não têm ficha na gaveta; a ficha existe em
`docs/analyses/soberania-social/` com `arquivo_caminho` apontando para
`_privado/fontes-documentais/soberania-social-auditoria-20261206/`, pasta que não existe
no disco. Ou seja: citados, com ficha, sem binário no Drive nem no disco fora do scratch.

## O que ainda não está custodiado

1. **5 binários** (lista acima). Estão no scratch de sessão, que some; precisam ir ao
   canônico em `soberania-social-auditoria-20261205/` ou pasta própria da frente.
2. **O extrato `pdf/graeber-e-wengrow-2021.pdf`** (1.700.089 B) não é o exemplar; o exemplar
   está custodiado em `lote-SOBERANIA-SOCIAL-graeber-wengrow-20261130/quarentena-obra-central/ode_B.pdf`.
   O extrato pode ficar como derivado, com nome que não diga "pdf"; o nome atual induz a erro.

## Fora desta conta, por decisão do soberano (2026-12-18)

As 34 fichas cuja ficha mora em outra gaveta (`reforma-agraria-agrofloresta` 9,
`politica-habitacional` 8, `percecao-social` 6, `avaliacao-pos-ocupacao` 4,
`bioeconomia-amazonica` 4, `grandes-obras-amazonia` 3) são material de outras frentes e
não são custódia desta frente. Classificadas por dono para não misturar:

| gaveta dona | obras |
|---|---|
| reforma-agraria-agrofloresta | 9 |
| politica-habitacional | 8 |
| SOBERANIA-SOCIAL | 7 |
| percecao-social | 6 |
| avaliacao-pos-ocupacao | 4 |
| bioeconomia-amazonica | 4 |
| grandes-obras-amazonia | 3 |

## Anexo — as 46 obras

| obra | arquivo no manifesto | sha256 | dono da ficha | estado | onde |
|---|---|---|---|---|---|
| Abreu 2025 | abreu-2025.pdf | 50e2cc58f96bd0f2 | avaliacao-pos-ocupacao | CONFERIDO | soberania-social-auditoria-20261205/pdf/abreu-2025.pdf |
| Agriculturas 2007 | agriculturas-2007.pdf | 3d3ea023cdbe583d | reforma-agraria-agrofloresta | CONFERIDO | soberania-social-auditoria-20261205/pdf/agriculturas-2007.pdf |
| arinos-1937-indio-brasileiro-revolucao-francesa | arinos-1937-indio-brasileiro-revolucao-francesa.pdf | dbf38bacdd48f9b2 | sem ficha no indice | NAO_ACHADO_NO_CANONICO |  |
| brasil-2022-ec-127 | brasil-2022-ec-127.pdf | 75e95fe4d64f1552 | sem ficha no indice | NAO_ACHADO_NO_CANONICO |  |
| dela-bandera-2025-tupinamba-wendat | dela-bandera-2025-tupinamba-wendat.pdf | 8c94eb7bb2363809 | sem ficha no indice | NAO_ACHADO_NO_CANONICO |  |
| Ferreira 2023 | ferreira-2023.pdf | 1561eb2ca1fbb998 | politica-habitacional | CONFERIDO | soberania-social-auditoria-20261205/pdf/ferreira-2023.pdf |
| Freitas et al. 2026 | rodrigues-2026.pdf | 04af62a6c3b2dee3 | bioeconomia-amazonica | CONFERIDO | soberania-social-auditoria-20261205/pdf/rodrigues-2026.pdf |
| Furtado 1959 | furtado-1959.pdf | 9b616675c8a013a5 | SOBERANIA-SOCIAL | CONFERIDO | soberania-social-auditoria-20261205/pdf/furtado-1959.pdf |
| Garrefa 2021 | garrefa-2021.pdf | 9f50c60d46e6c0c7 | percecao-social | CONFERIDO | soberania-social-auditoria-20261205/pdf/garrefa-2021.pdf |
| Graeber e Wengrow 2021 | graeber-e-wengrow-2021.pdf | 62060f2cda6b4576 | SOBERANIA-SOCIAL | CONFERIDO | lote-SOBERANIA-SOCIAL-graeber-wengrow-20261130/ode_B.pdf |
| Hillenkamp 2025 | hillenkamp-2025.pdf | 288cf7533fbdb2bd | reforma-agraria-agrofloresta | CONFERIDO | soberania-social-auditoria-20261205/pdf/hillenkamp-2025.pdf |
| Ipea e FBSP 2024 | ipea-e-fbsp-2024.pdf | fb858b4777eba3da | SOBERANIA-SOCIAL | CONFERIDO | soberania-social-auditoria-20261205/pdf/ipea-e-fbsp-2024.pdf |
| Joyce e Santos 2009 | joyce-e-santos-2009.pdf | 9b99f1747cfd6c07 | percecao-social | CONFERIDO | soberania-social-auditoria-20261205/pdf/joyce-e-santos-2009.pdf |
| lahontan-1704-dialogues-avec-un-sauvage | lahontan-1704-dialogues-avec-un-sauvage.pdf | 904f2b6a1c8d7b09 | sem ficha no indice | NAO_ACHADO_NO_CANONICO |  |
| Lassance 2026 | lassance-2026.pdf | 35119875b20400ec | SOBERANIA-SOCIAL | CONFERIDO | soberania-social-auditoria-20261205/pdf/lassance-2026.pdf |
| Machin Sosa 2012 | machin-sosa-2012.pdf | cf2fc80e2f0cf386 | reforma-agraria-agrofloresta | CONFERIDO | soberania-social-auditoria-20261205/pdf/machin-sosa-2012.pdf |
| Maia 2021 | maia-2021.pdf | 2551cad3d99a4a45 | bioeconomia-amazonica | CONFERIDO | soberania-social-auditoria-20261205/pdf/maia-2021.pdf |
| Maricato 2000 | maricato-2000.pdf | 0200d0273608923e | politica-habitacional | CONFERIDO | soberania-social-auditoria-20261205/pdf/maricato-2000.pdf |
| Maricato 2003 | maricato-2003.pdf | f0a392b25334b66d | politica-habitacional | CONFERIDO | soberania-social-auditoria-20261205/pdf/maricato-2003.pdf |
| Maricato 2011 | maricato-2011.pdf | 8b9ebf073dbdb0a8 | politica-habitacional | CONFERIDO | soberania-social-auditoria-20261205/pdf/maricato-2011.pdf |
| Marini 1973 | marini-1973.pdf | 62801e03439a488e | SOBERANIA-SOCIAL | CONFERIDO | soberania-social-auditoria-20261205/pdf/marini-1973.pdf |
| Miccolis 2016 | miccolis-2016.pdf | 27783eb4143cb7c1 | reforma-agraria-agrofloresta | CONFERIDO | soberania-social-auditoria-20261205/pdf/miccolis-2016.pdf |
| Monteiro 2022 | monteiro-2022.pdf | 43189ded51186129 | percecao-social | CONFERIDO | soberania-social-auditoria-20261205/pdf/monteiro-2022.pdf |
| Oliveira 2020 | oliveira-2020.pdf | 0d6c242cec5e84f9 | politica-habitacional | CONFERIDO | soberania-social-auditoria-20261205/pdf/oliveira-2020.pdf |
| Oliveira e Villa 2024 | oliveira-e-villa-2024.pdf | b2cea4fcfb6a78dc | percecao-social | CONFERIDO | soberania-social-auditoria-20261205/pdf/oliveira-e-villa-2024.pdf |
| oswald-1928-manifesto-antropofago | oswald-1928-manifesto-antropofago.pdf | 951c09fd85b83691 | sem ficha no indice | NAO_ACHADO_NO_CANONICO |  |
| Otoni e Villa 2024 | otoni-e-villa-2024.pdf | 4a013c2a30b2d97b | avaliacao-pos-ocupacao | CONFERIDO | soberania-social-auditoria-20261205/pdf/otoni-e-villa-2024.pdf |
| Pazos 2025 | pazos-2025.pdf | e14880dd395cd510 | percecao-social | CONFERIDO | soberania-social-auditoria-20261205/pdf/pazos-2025.pdf |
| Pereira 2023 | pereira-2023.pdf | a76ccbebe79d1b80 | grandes-obras-amazonia | CONFERIDO | soberania-social-auditoria-20261205/pdf/pereira-2023.pdf |
| Pessoa 1997 | pessoa-1997.pdf | b20a890660af4b38 | reforma-agraria-agrofloresta | CONFERIDO | soberania-social-auditoria-20261205/pdf/pessoa-1997.pdf |
| Petersen 2017 | petersen-2017.pdf | e6d9dca0fbadb0f9 | reforma-agraria-agrofloresta | CONFERIDO | soberania-social-auditoria-20261205/pdf/petersen-2017.pdf |
| Petrone 1966 | petrone-1966.pdf | 30d2269a690b8682 | reforma-agraria-agrofloresta | CONFERIDO | soberania-social-auditoria-20261205/pdf/petrone-1966.pdf |
| Porangaba 2020 | porangaba-2020.pdf | 0e3cfbf9bb7af4ef | politica-habitacional | CONFERIDO | soberania-social-auditoria-20261205/pdf/porangaba-2020.pdf |
| Rangel 2020 | rangel-2020.pdf | e0cba9fe8497e849 | avaliacao-pos-ocupacao | CONFERIDO | soberania-social-auditoria-20261205/pdf/rangel-2020.pdf |
| RECA 2016 | reca-2016.pdf | 768cb8c150cc84d3 | reforma-agraria-agrofloresta | CONFERIDO | soberania-social-auditoria-20261205/pdf/reca-2016.pdf |
| Rodrigues et al. 2024 | silva-2024.pdf | 830e4924a63ddb6a | bioeconomia-amazonica | CONFERIDO | soberania-social-auditoria-20261205/pdf/silva-2024.pdf |
| Rolnik 1999 | rolnik-1999.pdf | f33fe3d87b95fe74 | politica-habitacional | CONFERIDO | soberania-social-auditoria-20261205/pdf/rolnik-1999.pdf |
| Rousseau 1755 | rousseau-1755.pdf | ba9f8df9dd4684e2 | SOBERANIA-SOCIAL | CONFERIDO | soberania-social-auditoria-20261205/pdf/rousseau-1755.pdf |
| Rousseau 1762 | rousseau-1762.pdf | 3ecafea343ab07ff | SOBERANIA-SOCIAL | CONFERIDO | soberania-social-auditoria-20261205/pdf/rousseau-1762.pdf |
| Schäfer e Gomide 2014 | souza-2014.pdf | 0426a9e340e1824d | percecao-social | CONFERIDO | soberania-social-auditoria-20261205/pdf/souza-2014.pdf |
| Scott 2025 | scott-2025.pdf | 6d0833bb3ef287f7 | grandes-obras-amazonia | CONFERIDO | soberania-social-auditoria-20261205/pdf/scott-2025.pdf |
| Silva et al. 2025 | nascimento-2025.pdf | f609df07a427f714 | bioeconomia-amazonica | CONFERIDO | soberania-social-auditoria-20261205/pdf/nascimento-2025.pdf |
| Simões e Leder 2024 | sim-es-e-leder-2024.pdf | 8923a32550331829 | politica-habitacional | CONFERIDO | soberania-social-auditoria-20261205/pdf/sim-es-e-leder-2024.pdf |
| Thielke 2021 | thielke-2021.pdf | 8f0270e7dcc5493d | avaliacao-pos-ocupacao | CONFERIDO | soberania-social-auditoria-20261205/pdf/thielke-2021.pdf |
| Torné Açu 2009 | torn-a-u-2009.pdf | 1d55ab89f9347cec | reforma-agraria-agrofloresta | CONFERIDO | soberania-social-auditoria-20261205/pdf/torn-a-u-2009.pdf |
| Wood 2021 | wood-2021.pdf | 8dfce555f983c894 | grandes-obras-amazonia | CONFERIDO | soberania-social-auditoria-20261205/pdf/wood-2021.pdf |
