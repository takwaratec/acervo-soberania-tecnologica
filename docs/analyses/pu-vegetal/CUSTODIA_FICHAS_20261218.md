---
schema: ACERVO_REGISTRO_DE_CUSTODIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Custódia no Drive dos PDFs das 36 fichas do recorte R1 do PU-VEGETAL — 18/12/2026"
gaveta: pu-vegetal
frente: PU-VEGETAL
ano: 2026
data_revisao: 2026-12-18
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "registro do upload executado e de la conferencia de hash do provedor"
---

# Custódia no Drive — as 36 fichas do recorte R1 do PU-VEGETAL

O `MAPA_DE_REPROCESSAMENTO_PU_VEGETAL_20261216.md` §2.3 declarou a custódia no Drive como
**não feita** (o `rclone` dava `invalid_grant` em 16/12). Com a credencial do `gdrive-pessoal-rw`
reconectada, os 36 PDFs das fichas do `RECORTE_PU_VEGETAL_R1.json` subiram em 18/12/2026, na
pasta da frente, ao lado dos 3 PDFs da extração mamona que já estavam lá.

## Correção de contagem da conferência de 18/12

A `CONFERENCIA_CUSTODIA_FRENTES_20261218.md` (merge `9e7f95c7`) escreveu "3 de 36" e "33 de 36 só
no disco". **Estava errado:** os 3 arquivos que estavam na pasta `pu-vegetal-20261218` eram da
extração `mamona-20261216` (`embrapa-comtec171-torta-de-mamona.pdf`, `rocha-2013-quimicanova-pu-mamona-energeticos.pdf`,
`univates-2012-oferta-mamona-1961-2012.pdf`) e cobriam **0 das 36** fichas por hash. Situação antes
deste upload: **0 de 36**; depois: **36 de 36**.

## Destino e contagem

```
gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/pu-vegetal-20261218/
```

- antes: 4 arquivos (3 PDFs da mamona + recibo daquela extração);
- depois: **41 arquivos / 153.030.392 bytes** (36 PDFs de ficha + `RECIBO_CUSTODIA_PU_VEGETAL_FICHAS_20261218.json`).

Nome no destino: `<slug da ficha>__<nome do arquivo no _privado>` (ex.:
`araujo-1992-pu-oleoquimicos__A01_Araujo_1992_PU_oleoquimicos.pdf`); o campo `origem` do recibo
traz o caminho relativo ao `_privado/`.

## Medição

- `rclone copy --checksum` (sem `sync`), a partir do staging; sonda de escrita apagada antes;
- `rclone hashsum SHA256` do provedor igual ao `sha256` do `RECORTE_PU_VEGETAL_R1.json` nas **36/36**;
- round-trip do maior arquivo (33.121.827 B): baixado de volta, sha igual;
- recibo: `RECIBO_CUSTODIA_PU_VEGETAL_FICHAS_20261218.json` (18.341 B, sha256
  `55134c909157df7a69df6eb167a30f50061ac185c58e9d57c21d7bef0b02e80a`);
- cópia local do recibo em `_privado/custodia-backup-001/`.

## Cobertura por pasta de origem (as 36)

| origem no `_privado/` | PDFs |
|---|---:|
| `fontes-cientificas/set_5_PU-Vegetal_Complementar/` | 14 |
| `fontes-documentais/pu-vegetal-2026-07-14/` | 11 |
| `fontes-documentais/DOM-HAB-R1/03_originais/` | 2 |
| `fontes-academicas/` | 8 |
| `fontes-documentais/reintegracao-2026-07-22/` | 1 |
| `fontes-documentais/caderno-02-2026-07-20/` | 1 |
| `fontes-documentais/chatbot-takwara-2026-07-14/` | 1 |
| **total** | **36** |

**Não se reescreve o histórico:** o mapa de 16/12 continua dizendo que o Drive estava pendente na
data dele — era verdade. Este registro fecha a pendência de custódia binária; não homologa ficha,
não muda estado documental e não toca as âncoras ou claims.
