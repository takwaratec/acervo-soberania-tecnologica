---
schema: ACERVO_REGISTRO_DE_CUSTODIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "MAMONA-AGROENERGIA — custódia da gaveta própria: as 6 fontes da 2.ª rodada e os 13 arquivos da extração do capítulo (20/12/2026)"
gaveta: mamona-agroenergia
frente: MAMONA-AGROENERGIA
ano: 2026
data_revisao: 2026-12-20
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "registro das copias locais, da conferencia de hash e do ato do soberano"
---

# MAMONA-AGROENERGIA — custódia da gaveta própria

Ato do soberano de 20/12/2026 (DM Telegram: «Vai!»): a custódia das fontes desta gaveta sai do
endereço herdado de PU-VEGETAL e é copiada para o endereço próprio. **Cópia, não retirada**: as
pastas de PU-VEGETAL continuam como estão (o que sai de lá, se sair, é ato separado).

## Os dois conjuntos

| conjunto | origem (PU-VEGETAL) | destino (MAMONA-AGROENERGIA) | arquivos | bytes |
|---|---|---|---|---:|
| 6 fontes da 2.ª rodada (18/12) | `_privado/fontes-documentais/pu-vegetal-refs2-20261218/` | `_privado/fontes-documentais/mamona-agroenergia-refs2-20261218/` | 6 | 124.413.192 |
| extração do capítulo (16/12) | `_privado/governanca-operacional/extracoes/pu-vegetal/mamona-20261216/` | `_privado/governanca-operacional/extracoes/mamona-agroenergia/mamona-20261216/` | 13 | 7.307.258 |

O destino da extração é o caminho que o `write_scope` da frente já declarava
(`_privado/governanca-operacional/extracoes/mamona-agroenergia/**`).

## As 6 fontes (`mamona-agroenergia-refs2-20261218/`)

| arquivo | bytes | sha256 |
|---|---:|---|
| `iranica-lighting-equipment-and-heating-fuel.html` | 404.437 | `b061897a192c78940acc13e80b7adba9bbcce1d9451762300ba9e7dc7069c2cb` |
| `miniaci-et-al-2018-arts-of-making-ancient-egypt.pdf` | 8.835.684 | `ccd74b543afad17af6f825c9e15227a664db4d14245be2080a99864a59cb95cb` |
| `sae-810849-pagina-do-editor-resumo.html` | 62.815 | `5b2bb4371dcb787f7a8f23df44d58780f92316223ad959fdb3850ab65becbd34` |
| `travancore-state-manual-vol1.pdf` | 33.061.129 | `44203caceb3c0770ba3dfd2300e7c6ee7e701cf2ada1128b6749245f2e76a7b9` |
| `travancore-state-manual-vol2.pdf` | 54.337.224 | `d0aaf2d776db88e0476704b97595d331b5041620cf5ceb64106c06539af9a7b0` |
| `travancore-state-manual-vol3.pdf` | 27.711.903 | `5175ac997d20faf60fbd4a291930a9a08f12087f71171207636993e96e2cb7e4` |

## A extração de 16/12 (`extracoes/mamona-agroenergia/mamona-20261216/`)

13 arquivos: `MANIFESTO_FONTES_MAMONA_20261216.json` (5.019 B) + 12 fontes web/PDF. O manifesto
traz `sha256` e `bytes` de cada uma; a cópia foi conferida **item a item** contra ele — 12/12,
0 divergências. As 3 fontes web/PDF que já constavam da 1.ª rodada de custódia (Embrapa ComTec
171, Rocha 2013, Sowa-Rogozińska 2019) seguem também em `00_CUSTODIA_R4/pu-vegetal-20261218/`,
no Drive.

## Conferência

- `cp -a` dos dois conjuntos; `sha256` do destino = origem: **6/6** e **13/13**.
- Manifesto de 16/12: 12 itens, `sha256` e `bytes` iguais — 0 divergências.
- Nada foi apagado nem renomeado nas pastas de PU-VEGETAL.

## No Drive

Copiado em 20/12/2026 (`rclone copy --checksum`, sem `sync`; nada apagado nas pastas de
origem). `lsjson --hash` do provedor = local em `sha256` + `sha1` + `md5` + tamanho: **6/6** e
**13/13**.

- `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/mamona-agroenergia-20261218-refs2/` —
  7 arquivos / 124.420.516 B: as 6 fontes + `RECIBO_CUSTODIA_MAMONA_AGROENERGIA_20261220.json`.
- `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/mamona-agroenergia-20261216-extracoes/` —
  14 arquivos / 7.314.582 B: os 13 da extração + o recibo.
- Recibo: `RECIBO_CUSTODIA_MAMONA_AGROENERGIA_20261220.json` (7.324 B, sha256
  `5435cd3d57160f2082f6f8a95e5a06a1083d575aca473e34195ae03a96cbf377`), nas duas pastas e em
  `_privado/custodia-backup-001/`.

As pastas de PU-VEGETAL continuam no Drive como estavam (`pu-vegetal-20261218/`, 52 arquivos;
`pu-vegetal-20261218-refs2/`, 9) — a retirada de lá, se houver, é ato separado.

## Limites

- Nada aqui é homologação.
- O recibo de 18/12 (`RECIBO_CUSTODIA_PU_VEGETAL_REFS2_20261218.json`) e os documentos
  `CUSTODIA_*` de PU-VEGETAL são registro histórico do ato daquela frente e não são reescritos.
- As pastas de PU-VEGETAL seguem como registro do ato daquela frente; o recibo de 20/12 é o desta custódia.
