---
schema: ACERVO_INDICE_R1
gaveta: bambu-passivo-ambiental
frente: BAMBU-PASSIVO-AMBIENTAL
titulo: "Mapa de custódia privada para o auditor (Sol) — rodada R3"
tipo_documental: indice
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio F. Resck
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 1
data_revisao: 2026-12-24
---

# Mapa de custódia privada — BAMBU-PASSIVO-AMBIENTAL (Sol, rodada R3)

Pacote selado sobre o commit de conteúdo `d9bb8cfa` (branch `hermes/bambu-passivo-ambiental-r5-20261224`,
PR #477). Este mapa é gerado do manifesto selado; o par manifesto + resposta é:

- `AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_MANIFEST_R1_d9bb8cfa.json` — sha256 `0f4a4538596d71be9bec3ed78978ea555d11cb2342ffcdaab3f688b0ca25db9c` (28583 B)
- `AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_HASHES_RESPONSE_R1_d9bb8cfa.json` — sha256 `3c6a3e1b5c4a54f93a38af24eae4864ee637052a1685f1759a32cada7769061e`

## Onde está a custódia

- Remote rclone: `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-passivo-ambiental-auditoria-20261223/pdf/`
- Link navegável: https://drive.google.com/open?id=1mJn-TavoSzCUAvIOBrG5oRzGTPvFyoAm
- Conteúdo: 15 PDFs em custódia privada, 45357698 B.

A pasta foi conferida em 2026-12-24 baixando os 15 arquivos do remote e recalculando o sha256 do
byte baixado: 15/15 iguais aos declarados no manifesto (0 divergentes, 0 ausentes).

## Listagem e conferência (comandos)

```
rclone lsf gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-passivo-ambiental-auditoria-20261223/pdf
rclone cat gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-passivo-ambiental-auditoria-20261223/pdf/<arquivo> | shasum -a 256
```

## Tabela (do manifesto)

| arquivo no remote | bytes | sha256 | referência no repositório |
|---|---|---|---|
| `D01_liese-1981-gate-bamboo-methods-treatment-preservation.pdf` | 10.027.353 B | `8a67444bbc1657788f2c6c48fc7f51000fd5bdab1738599824f29eb3bc180ce1` | `docs/analyses/bambu-passivo-ambiental/ficha-liese-1981-methods-treatment-preservation.md` |
| `03_BAMBOO_AS_A_BUILDING_MATERIAL_INBAR_sem_pagina_de_rosto.pdf` | 1.872.909 B | `86adc39a06516a7e77ee3c02685437e046f01def12e56db484e5760a2056423f` | `docs/analyses/bambu-passivo-ambiental/ficha-jayanetti-follett-1998-bamboo-in-construction.md` |
| `D28_epa-boron-health-advisory-ccl2.pdf` | 35.262 B | `2bb9d7d6d07918b7007b615beefa20cd7fb1fc98f98fd8292a6b2929e7929723` | `docs/analyses/bambu-passivo-ambiental/ficha-epa-2008-boron-health-advisory.md` |
| `D29_who-boron-chemical-fact-sheet.pdf` | 68.945 B | `edff699e55696b39e90c4f7715e904b8253013c421d6ba97a74b00246d6d061b` | `docs/analyses/bambu-passivo-ambiental/ficha-who-2009-boron-drinking-water.md` |
| `D08_singer-echo-asia-notes-4-preserving-bamboo-borates.pdf` | 153.847 B | `2bb8e1c350aae1492e88e646f7530321a9329f89205fc13319529a7553bf4d2d` | `docs/analyses/bambu-passivo-ambiental/ficha-singer-2010-echo-asia-notes-boratos.md` |
| `D10_unido-vanuatu-2018-bamboo-treatment-user-guide.pdf` | 2.283.647 B | `2742d1b72255f572c82caf6efcd88ad6d62ddadf5be12036352f51271f2f13b4` | `docs/analyses/bambu-passivo-ambiental/ficha-stamm-vahanvati-2018-guia-vanuatu.md` |
| `D11_foder-2019-cameroon-bamboo-primary-processing-training-manual.pdf` | 7.096.387 B | `a0e328775154edee2f422fdecb41f916f1c283f08ab1cfa8ac1d953748f9e257` | `docs/analyses/bambu-passivo-ambiental/ficha-mankou-2019-foder-camaroes.md` |
| `D23_kouyoumji-heisel-lopez-2022-biosourced-material-wbworkshop.pdf` | 224.509 B | `3892e1eb98c53e90bbf0451ffcc1c4fa2bc765f72e707a12cfbdc41a9cdb966a` | `docs/analyses/bambu-passivo-ambiental/ficha-kouyoumji-heisel-lopez-2022-tratamento-industrial.md` |
| `D19_bharat-skills-bamboo-works-cts-3.0.pdf` | 582.840 B | `c04d2e7676f15685d675da867ac4e734a4883ce9503a95f542e8dd13d641d4d7` | `docs/analyses/bambu-passivo-ambiental/ficha-bharat-skills-bamboo-works-curriculo.md` |
| `W03_wbo-requirements-2026.pdf` | 436.635 B | `8d6499933b6ab3a4cb608f600b9f8c8d1ac1c940c1ac1fe94cff2585879da853` | `docs/analyses/bambu-passivo-ambiental/ficha-wbo-2026-requirements.md` |
| `W04_wbo-prospecto-2026-13p.pdf` | 5.213.326 B | `bcd6730a94e488f35bbb943d62854e79cd70ea539e77c6d885406e5d3d62414e` | `docs/analyses/bambu-passivo-ambiental/ficha-wbo-2026-prospecto-duas-edicoes.md#W04` |
| `W05_wbo-prospecto-breve-2026-12p.pdf` | 7.384.519 B | `15b348481e1a4fc9b0517fd86003d873cea863859931ebba1bca5b9733ce1ba4` | `docs/analyses/bambu-passivo-ambiental/ficha-wbo-2026-prospecto-duas-edicoes.md#W05` |
| `ISTRUCTE_2025_Manual-for-the-design-of-bamboo-structures_ISO22156.pdf` | 7.856.938 B | `e485fc674fce7434718364711a7749df4b86563c78829bd9481efa5b9b4bd86b` | `docs/analyses/bambu-passivo-ambiental/ficha-istructe-2025-manual-iso22156.md` |
| `IDRC_1980_Bamboo-Research-in-Asia_LIESE_Preservation-of-Bamboos_pp165-172+frontmatter.pdf` | 341.122 B | `54168297ea874dbc61ee25f4f48033cfb8dd1f9496e7b75e3b7c15b24f0ad3cd` | `docs/analyses/bambu-passivo-ambiental/estado-da-arte-passivo-bambu.md` |
| `LIESE_2019_A-Glimpse-on-65-Years_MRP11_62-68.pdf` | 1.779.459 B | `9a0f0e9b8f34e8988f22f5b6e38ea7b15f766675d42e6110ac005e27ab866442` | `docs/analyses/bambu-passivo-ambiental/estado-da-arte-passivo-bambu.md` |

## Limites

Os PDFs são de terceiros e não entram no repositório público; a custódia privada com sha256 é o
que permite conferir sem redistribuir. O manifesto cobre 27 fontes: 12 documentos no repositório e 15 PDFs privados.
