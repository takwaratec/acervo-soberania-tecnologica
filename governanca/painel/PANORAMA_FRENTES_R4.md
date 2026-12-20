---
tipo_documental: indice
estado_documental: em-revisao-documental
titulo: "Panorama das frentes R4 — o que cada frente tem em main (19/12/2026)"
gaveta: governanca
frente: REGENCIA
data_revisao: 2026-12-19
responsavel_curadoria: REGENCIA
---

# Panorama das frentes R4 — medido em main

Retrato de **19/12/2026**, `main` `7d0c79bb`, registro vivo `r4-claims` `4bd8ad509` (37 frentes, 25 ABERTA).
Medido arquivo por arquivo em `docs/analyses/**` — não pela tabela do cockpit.

## Frentes ABERTA com material (17)

| frente | fichas | estado da arte | homologadas doc. | auditoria externa (Sol) | gavetas |
|---|---:|---:|---:|---|---|
| BAMBU-SCIENCE | 134 | 10 | 1 | sim — 17 arq. (R1–R9) | bambu-estrutural, bambusc-catalogo |
| REFORMA-AGRARIA | 118 | 4 | 0 | não | reforma-agraria-agrofloresta |
| BAMBU-TRATAMENTO | 74 | 9 | 0 | sim — 29 arq. (R1–R14, acatamentos) | bambu-tratamento, -sustentavel, boro, cobre |
| POVOS-INDIGENAS | 43 | 0 | 0 | não | povos-indigenas |
| BAMBU-EXOTICO-NATIVO | 38 | 2 | 0 | **pacote R1 enviado, sem parecer** | bambu-exotico-e-nativo |
| SANEAMENTO | 37 | 0 | 0 | não | saneamento |
| PU-VEGETAL | 33 | 5 | 2 | não | pu-vegetal |
| CUPULAS-GEODESICAS | 14 | 5 | 12 | sim — 6 arq. (R1, R2 + acatamento) | cupulas-geodesicas |
| BIOECONOMIA-AMAZONICA | 12 | 6 | 0 | não | bioeconomia-amazonica |
| EDUCACAO-CATEDRA | 7 | 1 | 0 | não | educacao-catedra |
| BAMBU-BOTANICA | 6 | 2 | 0 | não | bambu-botanica |
| HIS-ATHIS | 0 | 1 | 0 | não | athis |
| TRATAMENTOS-NATURAIS | 0 | 1 | 0 | não | tratamentos-naturais |
| MTCC-MEMORIA-AUTORAL | 0 | 13 | 0 | **pacote R1 enviado (hoje), sem parecer** | visao-do-autor |
| ORCID-ZENODO-R1 | 0 | 13 | 0 | — (duplica MTCC-MEMORIA-AUTORAL) | visao-do-autor |
| BAMBU-POLITICA (sem campo estado) | 0 | 1 | 0 | não | regulamentacao-lei-bambu |
| SOBERANIA-SOCIAL (EM_SEMENTE) | 71 | 6 | 6 | sim — 4 arq. (R1 + RESPOSTA) | soberania-social, fundamentos |

## Frentes ABERTA sem material de eixo (8)

ALMANAKE, BEM-VIVER, CALCULADORA, CIENCIA-CIDADA, COCKPIT, EDITORIAL, INTEGRACAO_MIDIAS_SOCIAIS, MAMONA-AGROENERGIA, MTCC-MOBILE, REGENCIA — nenhuma tem gaveta em `docs/analyses/` (serviço ou escopo fora do acervo).

## Auditoria externa (Sol) — só estas têm evidência em main

- **BAMBU-SCIENCE** — 17 arquivos de auditoria Sol (manifestos/hashes R1–R9) + auditoria Teco de 17/12
- **BAMBU-TRATAMENTO** — 29 arquivos (R1, R2, v10–v14, 4 acatamentos)
- **CUPULAS-GEODESICAS** — 6 arquivos (R1 hashes, R2 brief/manifesto + acatamento)
- **SOBERANIA-SOCIAL** — 4 arquivos (R1 brief/manifesto + RESPOSTA_SOL_R1, veredito CORRIGIR_ANTES)
- **BAMBU-EXOTICO-NATIVO** — pacote R1 **enviado** (brief + manifesto), sem parecer
- **MTCC-MEMORIA-AUTORAL / ORCID-ZENODO-R1** — pacote R1 **enviado hoje** (#411), sem parecer
- **MERCADO-E-ATORES** — pacote v1 enviado (fora do ledger; frente herdada)

**Sem auditoria externa:** REFORMA-AGRARIA, POVOS-INDIGENAS, SANEAMENTO, PU-VEGETAL, BIOECONOMIA-AMAZONICA, EDUCACAO-CATEDRA, BAMBU-BOTANICA, HIS-ATHIS, TRATAMENTOS-NATURAIS, BAMBU-POLITICA.

## Por que a tabela do cockpit dava zero

O retrato da página é de **16/12 09:44** (`5cf709f2`) e não foi regerado. Nesse instante BAMBU-BOTANICA e EDUCACAO-CATEDRA tinham 0 fichas (`9ff41304` e `633abd7b` são de 12/12–16/12; as fichas entraram em `2ba312c3` e `cade0fcc`, em 16/12). O motor lê `r4-claims` e a `main` **do instante do retrato**, não do agora.
