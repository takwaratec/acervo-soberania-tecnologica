---
schema: ACERVO_REGISTRO_DE_CUSTODIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "REFORMA-AGRARIA — custódia das duas fontes de agroenergia (cartilha PNPB/MDA e caderno ANA 2011) em pasta própria (20/12/2026)"
gaveta: reforma-agraria-agrofloresta
frente: REFORMA-AGRARIA
ano: 2026
data_revisao: 2026-12-20
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "registro das copias locais, da conferencia de hash e do ato do soberano"
---

# REFORMA-AGRARIA — custódia das duas fontes de agroenergia

As duas fontes que chegaram a esta gaveta em 19/12/2026 (ato do soberano: `PNPB/MDA` e caderno da
`ANA` saem de PU-VEGETAL e vêm para `reforma-agraria-agrofloresta`) foram custodiadas em 18/12/2026
sob a pasta de PU-VEGETAL. Em 20/12/2026 a custódia foi **copiada** para endereço próprio — as
pastas de PU-VEGETAL, local e Drive, ficaram intactas.

## O conjunto

| arquivo | bytes | sha256 |
|---|---:|---|
| `mda-cartilha-pnpb.pdf` | 9.836.899 | `e703f0ba3812a8c74557caf96f6fba25cbc46d8a3d7bfafa0d3a57e165013382` |
| `ana-caderno-comissao-agroenergia-2011.pdf` | 1.602.465 | `9b7c405014fc2f8cadae6e00ff92bf065da101f1120b7e9184317c330e19ec48` |

Total: 2 arquivos / 11.439.364 B.

- Local: `_privado/fontes-documentais/reforma-agraria-agrofloresta-refs2-20261218/` (cópia de
  `_privado/fontes-documentais/pu-vegetal-refs2-20261218/`).
- Origem: rodada 2 da busca externa (18/12/2026), registrada em
  [PU-VEGETAL — busca externa, segunda rodada](../pu-vegetal/CUSTODIA_REFS_EXTERNAS_FASE2_20261218.md).

## Conferência

- `cp -a`; `sha256` do destino = origem: **2/2**; os hashes são os do recibo de 18/12
  (`RECIBO_CUSTODIA_PU_VEGETAL_REFS2_20261218.json`).
- Nada foi apagado nem renomeado nas pastas de PU-VEGETAL.

## No Drive

Copiado em 20/12/2026 (`rclone copy --checksum`, sem `sync`; nada apagado na pasta de origem).
`lsjson --hash` do provedor = local em `sha256` + `sha1` + `md5` + tamanho: **2/2**.

- `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/reforma-agraria-agrofloresta-20261218-refs2/`
  — 3 arquivos / 11.440.688 B: as 2 fontes + `RECIBO_CUSTODIA_REFORMA_AGRARIA_AGROFLORESTA_20261220.json`.
- Recibo: `RECIBO_CUSTODIA_REFORMA_AGRARIA_AGROFLORESTA_20261220.json` (1.324 B, sha256
  `128ec4476284a5604e9476282829b038b399fd0f22eaba60a835862250747382`), na pasta e em
  `_privado/custodia-backup-001/`.

A pasta de PU-VEGETAL (`00_CUSTODIA_R4/pu-vegetal-20261218-refs2/`, 9 arquivos) continua como estava.

## Limites

- Nada aqui é homologação; as duas fichas são `em-revisao-documental`.
- Os documentos `CUSTODIA_*` de PU-VEGETAL são registro histórico daquela frente e não são
  reescritos.
- O lote R1 de 17/12 desta gaveta (30 PDFs, index §...) não é objeto deste registro; o que se
  registra aqui são só as duas fontes de agroenergia.
