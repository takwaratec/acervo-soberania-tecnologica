---
schema: ACERVO_REGISTRO_DE_CUSTODIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "PU-VEGETAL — o bulk do FAOSTAT sobe ao Drive e os cinco fechados da busca externa seguem fechados (19/12/2026)"
gaveta: pu-vegetal
frente: PU-VEGETAL
ano: 2026
data_revisao: 2026-12-19
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "registro de upload, conferencia de hash e nova tentativa de acesso"
---

# PU-VEGETAL — bulk FAOSTAT e recheque dos cinco fechados

Depois de [as duas rodadas da busca externa](CUSTODIA_REFS_EXTERNAS_20261218.md) ficaram dois pontos
abertos: o bulk do FAOSTAT, baixado e conferido mas **não enviado** (34 MB), e cinco itens sem cópia.
Esta nota fecha um e mede o outro.

## 1. Bulk FAOSTAT: subiu

`faostat-production-crops-livestock-bulk-20261218.zip`, 33.921.825 B, sha256
`c5835418c18f9322e7decbd6800f93a216eaae3cdfa31acb08f0518c0c6d6853` (hash do provedor = local), em
`00_CUSTODIA_R4/pu-vegetal-20261218-refs/`. É o `Production_Crops_Livestock_E_All_Data_(Normalized)`,
baixado de `bulks-faostat.fao.org/production/…(Normalized).zip` em 18/12/2026; o zip traz cinco
arquivos, sendo o principal um CSV de 545.005.770 B descompactado. A pasta `refs` passou a ter
**20 arquivos / 74.523.815 B** (os 17 documentos, o recibo da 1.ª rodada, o zip e o recibo dele).

Os números que o arquivo sustenta e a divergência que ele expõe já estavam registrados: Brasil 2024
39.844 t; mundo 2023 2.187.618,15 t e 2024 1.815.008,59 t (batem com a tabela do capítulo); **Índia
2023: 1.958.765,380 t no FAOSTAT contra 1.979.718 t na tabela do capítulo** (que veio do IJAM 2025) —
cerca de 21 mil t de diferença, mantida declarada.

Recibo: `RECIBO_CUSTODIA_FAOSTAT_BULK_20261218.json` (1.750 B, sha
`139273323c60016e752963b3df89b95dab21b3bc3491df2eeba4726ce8f2d288`), no Drive e em
`_privado/custodia-backup-001/`.

## 2. Os cinco que fecharam — recheque

| item | o que se checou agora | resultado |
|---|---|---|
| Copley et al. 2005 (10.1039/B500403A) | OpenAlex: `oa_status: closed`, `any_repository_has_fulltext: false`; a página de Bristol existe como registro, não como PDF | fechado (RSC) |
| Lansdown & Lee, cap. 11 | busca OpenAlex por título/autores não devolve o capítulo em acesso aberto | fechado (Springer) |
| SAE 810849, *A History of Aircraft Piston Engine Lubricants* (1981) | OpenAlex: `closed`; o que há custodiado é só a página do editor com o resumo | fechado (SAE) |
| Tridge, castor oil | sem snapshot no Wayback (`cdx` devolve vazio) | página atrás de guarda |
| GlobalStatsX, castor beans | sem snapshot no Wayback (`cdx` devolve vazio) | 403 |

A busca por Semantic Scholar bateu em limite de taxa (429) e não foi usada como prova. Nenhuma das
cinco tem rota livre conhecida; só acesso institucional, compra ou empréstimo — é decisão do titular.

## 3. O que isto muda

Não muda o estatuto de nenhuma citação do [capítulo da mamona](../mamona-agroenergia/CAPITULO_MAMONA_GRAXAS_COMBUSTIVEL_RICINA_20261216.md).
O bulk passa a estar no Drive com recibo; as duas rodadas de custódia (17 + 8 documentos) seguem
como estavam. Nada homologado.
