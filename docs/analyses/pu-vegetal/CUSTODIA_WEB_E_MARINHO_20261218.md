---
schema: ACERVO_REGISTRO_DE_CUSTODIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "PU-VEGETAL — custódia do que faltava: 10 recortes web da mamona e o PDF do Marinho reobtido sem padding (18/12/2026)"
gaveta: pu-vegetal
frente: PU-VEGETAL
ano: 2026
data_revisao: 2026-12-18
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "registro de upload e conferencia de hash do provedor"
---

# PU-VEGETAL — o que ainda faltava na custódia

Autorizado pelo titular em 18/12/2026 ("Resolver PU Vegetal com a custódia desses que estão
faltando."). A custódia anterior ([CUSTODIA_FICHAS_20261218.md](CUSTODIA_FICHAS_20261218.md))
mandou ao Drive os 36 PDFs das fichas (36/36). Faltavam duas coisas, medidas agora:

1. **Os recortes web da rodada mamona** (extração `mamona-20261216`, 13 arquivos): só 3 PDFs
   tinham subido; os **10 arquivos restantes** (9 páginas HTML + `MANIFESTO_FONTES_MAMONA_20261216.json`)
   sustentam o [capítulo da mamona](../mamona-agroenergia/CAPITULO_MAMONA_GRAXAS_COMBUSTIVEL_RICINA_20261216.md) e só
   existiam no disco.
2. **O PDF do Marinho com padding**: a ficha declara `092addc3…`, o arquivo custodiado tinha
   `805b96eb…` (4.194.304 B com 1.534.469 B de zeros depois do `%%EOF`). Reobtido do SciELO.

## 1. Recortes web da mamona (10) — subiram

Nome no destino `mamona-20261216__<arquivo>`, cópia byte a byte de
`_privado/governanca-operacional/extracoes/pu-vegetal/mamona-20261216/`:

| arquivo | tipo |
|---|---|
| `embrapa-ageitec-oleo-e-coprodutos.html` | página web |
| `embrapa-mamona-sem-ricina-gm.html` | página web |
| `sowa-rogonzinska-2019-toxins-ricin.html` | página PMC |
| `frus-d86-markov.html` | arquivo diplomático |
| `ncm-15153000-oleo-de-ricino.html` | página web |
| `ncm-12073090-sementes-de-ricino.html` | página web |
| `biomercado-mamona-2025.html` | página web |
| `embrapa-ageitec-estatisticas-mamona.html` | página web |
| `biodieselbr-mamona-2009.html` | página web |
| `MANIFESTO_FONTES_MAMONA_20261216.json` | manifesto da extração (sha256 dos 13) |

Os 3 PDFs da mesma extração (`embrapa-comtec171-torta-de-mamona.pdf`, `rocha-2013-…pdf`,
`univates-2012-…pdf`) já estavam no Drive desde 18/12 (recibo `RECIBO_CUSTODIA_PU_VEGETAL_20261218.json`).
Agora a extração inteira tem os 13 no Drive.

## 2. Marinho et al. (2013) — PDF reobtido, hash passa a bater

- Declarado na ficha: `092addc3841aafeddd5cb538faadb2e0765f3f19b7fc2f9287c8b022da3ba7df`.
- Antes: `original.pdf` de 4.194.304 B, sha `805b96eb…`, 1.534.469 B de zeros após o `%%EOF`.
- Agora: PDF do SciELO (`https://www.scielo.br/j/po/a/qdLxjK4LzjNcz5r9rzZXKcC/?format=pdf&lang=pt&ilang=pt_BR`)
  de **2.627.558 B**, sha **`092addc3…`** — o mesmo da ficha. 5 páginas, 24.104 caracteres
  extraíveis (como o antigo); a diferença de texto entre os dois é de **4 caracteres**, no DOI da
  p. 1: o antigo trazia o DOI velho `10.4322/…` e o novo o vigente `10.1590/…`.
- O arquivo com padding foi **preservado** em
  `_privado/fontes-academicas/2013-marinho-pu-mamona-particulas-bambu/original_padding_4194304_805b96eb.pdf`;
  o `MANIFESTO.json` local foi atualizado (novo sha/bytes, origem da reobtenção, registro do anterior).
- O objeto no Drive `marinho-pu-mamona-bambu-polimeros__original.pdf` foi substituído pelo PDF
  reobtido; `rclone hashsum` do provedor = `092addc3…`.

## 3. Contagem do Drive (antes → depois)

`gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/pu-vegetal-20261218/`

| | arquivos | bytes |
|---|---:|---:|
| antes | 41 | 153.030.392 |
| depois | **52** | **156.363.639** |

(aumento: 10 recortes web + manifesto, o Marinho trocado por um arquivo menor, e o recibo da emenda).

## 4. Recibo e medição

- Recibo: `RECIBO_CUSTODIA_PU_VEGETAL_WEB_E_MARINHO_20261218.json` (4.734 B, sha256
  `428f9aa2a144f351b9fb34fbc9264dbdb255d926d58dae4c47705b21246263dd`), no Drive e em
  `_privado/custodia-backup-001/`.
- `rclone copy --checksum` (sem `sync`), sonda de escrita apagada antes; hash do provedor = local
  nos 10 itens (10/10) e no Marinho; round-trip conferido no Marinho e no maior HTML (1.910.080 B).
- O PDF de 4.194.304 B **não está** mais no Drive (substituído); a réplica fica no `_privado/`.

## 5. O que ainda não está custodiado

As referências citadas no capítulo da mamona **sem cópia local** (§8 do capítulo: IJAM 39(3):83,
Tridge, GlobalStatsX, FGV/Agroanalysis, NCDEX, tese FUGR, caderno ANA, Decreto 5.297/2004, Embrapa
2007, cartilha MDA, SAE 810849, Lansdown & Lee, Penrite, tese UFRJ, J. Synthetic Lubrication) e as
referências dos artigos fichados que o mapa de 16/12 listou como não levantadas (pendência 2).
Isto é aquisição, não upload: exige busca e leitura, e fica nomeado.
