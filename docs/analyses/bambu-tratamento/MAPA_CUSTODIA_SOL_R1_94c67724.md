---
schema: ACERVO_MAPA_DE_CUSTODIA_R1
tipo_documental: indice
gaveta: bambu-tratamento
frente: BAMBU-TRATAMENTO
titulo: "Mapa de custódia privada para o auditor (Sol) — BAMBU-TRATAMENTO, rodada R1"
estado_documental: em-revisao-documental
homologacao_automatica: false
versao: 1
data_revisao: 2026-12-24
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "mapa escrito por script a partir de rclone lsjson --hash e do repositorio; contagens conferidas no mesmo commit"
---

# Mapa de custódia — BAMBU-TRATAMENTO (Sol, rodada R1)

Selo sobre o commit `94c67724a53e88a2f6f948d0097ed2895a7ba949`; manifesto
`AUDITORIA_SOL_BAMBU-TRATAMENTO_MANIFEST_R1.json` (commit `5bb98684`, sha256
`d6e5c607ec7543acd940e28ad812c757187d8debcb2201f3df3e27164a3a0092`), PR #524,
merge `9a323e09`. Ponteiro em `ops/command-center/auditoria-atual/BAMBU-TRATAMENTO.json`
(repo de governança).

Este mapa diz **onde está o objeto custodiado** e como abri-lo. O material auditado
nesta rodada é o registro e a medição; o material de custódia é o corpus da frente.

## Onde está a custódia

Remote `gdrive-pessoal-rw`, base `TakwaraTec_Acervo/00_CUSTODIA_R4/`:

| pasta | drive_id | link | o que é |
|---|---|---|---|
| `tratamentos-bambu` | `1MUnDQzG4d5E8lufcPBrk0iYWot3UkEOE` | https://drive.google.com/drive/folders/1MUnDQzG4d5E8lufcPBrk0iYWot3UkEOE | lote consolidado da frente (MANIFESTO.json + 3 emendas + MANIFESTO_SHA256.txt) |
| `boomes-bambu-20261219` | `1XYfvVagO6mhXsnnrqFFE8yFv9LJ8tV-m` | https://drive.google.com/drive/folders/1XYfvVagO6mhXsnnrqFFE8yFv9LJ8tV-m | lote Boomes.eco (recibo próprio) |
| `tratamentos-bambu-20261208` | `16uNrux_WZ8WoUGjK22A_RueidBfqOdRn` | https://drive.google.com/drive/folders/16uNrux_WZ8WoUGjK22A_RueidBfqOdRn | lote anterior (com `fontes/`) — histórico |
| `tratamentos-liese-20261207` | `1O4QuR_xblhalnNIXzNqJLDre3vn_KHbZ` | https://drive.google.com/drive/folders/1O4QuR_xblhalnNIXzNqJLDre3vn_KHbZ | lote Liese — histórico |
| `boro-20261218` | `1YYYiawxbne0BFMwyWAlZbKF2WS6YD_CU` | https://drive.google.com/drive/folders/1YYYiawxbne0BFMwyWAlZbKF2WS6YD_CU | lote da gaveta `boro` (herdada) |

## Como abrir e conferir

```
rclone lsf  gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/tratamentos-bambu
rclone cat  gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/tratamentos-bambu/<arquivo> | shasum -a 256
rclone lsjson gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/tratamentos-bambu --hash
```

## Ponteiros de custódia (um objeto por item, com drive_id e sha256)

- [`CUSTODIA_PONTEIRO_tratamentos-bambu_20261224.json`](CUSTODIA_PONTEIRO_tratamentos-bambu_20261224.json)
  — sha256 `431647031dbf8cf20bcb025e281faa9e7f4d8fb222c9ec0058f8a5f46ad3a425`;
- [`CUSTODIA_PONTEIRO_boomes-bambu-20261219_20261224.json`](CUSTODIA_PONTEIRO_boomes-bambu-20261219_20261224.json)
  — sha256 `190f407887ac02bc6317f0853c58e3633d70a8aa17e89222ce0a5f5925494efd`.

Cada item traz `nome`, `storage_key`, `drive_id`, `drive_url`, `bytes`, `md5_drive`,
`sha256` (do provedor), `ficha` (nome da ficha que cita o objeto, quando o hash casa com
o `hash_sha256` do front matter) e `ficha_paths`.

Os números da medição estão em [`MEDICAO_CUSTODIA_20261224.json`](MEDICAO_CUSTODIA_20261224.json):
no lote `tratamentos-bambu`, o objeto de cada item do MANIFESTO confere com o sha256 do
provedor; no `boomes-bambu-20261219`, o recibo é o do próprio lote.

## O que NÃO está custodiado (ou não está confirmado)

1. **Fontes de 27 fichas de `boro` e `cobre`** cujo `hash_sha256` não aparece em nenhuma das
   duas pastas principais; a fonte declarada por cada ficha está em
   `MEDICAO_CUSTODIA_20261224.json` (`hash_fora_das_duas_pastas_detalhe`) e não foi conferida
   contra o Drive. Onde esses arquivos estão é a pendência aberta da conferência.
2. **Extração de texto** de cada fonte: vive em `_privado/governanca-operacional/extracoes/`
   (gitignored), não no Drive público.
3. **Fichas, peça, apêndices e instrumentos**: estão no repositório, não no Drive.
4. **Normas sem texto integral** (ex.: NBR 16143 pelo resumo público) e **creosoto em bambu**
   sem ensaio: ausência declarada, não perda.
