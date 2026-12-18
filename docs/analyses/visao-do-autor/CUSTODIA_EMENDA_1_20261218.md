---
schema: ACERVO_REGISTRO_DE_CUSTODIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Custódia — emenda 1 da frente MTCC-MEMORIA-AUTORAL: a camada pública da frente (visao-do-autor) sobe ao Drive e o pacote de 5/12 é remedido"
gaveta: visao-do-autor
frente: MTCC-MEMORIA-AUTORAL
ano: 2026
data_revisao: 2026-12-18
responsavel_curadoria: Fabio F. Resck
declaracao_ia: "registro de upload executado e das medições de hash do provedor"
---

# Custódia — emenda 1: a conferência de 18/12 e a subida do `visao-do-autor`

A ordem de 18/12/2026 (com a credencial do `gdrive-pessoal-rw` renovada pelo titular) foi conferir se
todo o material da frente está custodiado no Drive e prosseguir. A conferência remedeu o pacote de
5/12 (`00_CUSTODIA_R4/memoria-autoral-20261205`) e mostrou que a frente cresceu depois dele: os 33
arquivos de texto da camada pública (`docs/analyses/visao-do-autor/**` na `main`, commit `70a563da`)
não estavam no Drive. Foram enviados nesta data. O manifesto de 5/12 **não** foi reescrito.

## 1. O que a conferência mediu no pacote de 5/12

`rclone lsjson --hash -R` do provedor: **848 objetos, 2.579.281.360 bytes**. Confronto com
`MANIFESTO_CUSTODIA_MEMORIA_AUTORAL_20261205.json` (842 entradas em `arquivos`):

- **842 / 842 presentes** no Drive, bytes e sha256 iguais ao manifesto; **0 ausentes, 0 divergentes**.
- **6 objetos na pasta fora de `arquivos`**: o próprio `MANIFESTO_CUSTODIA_MEMORIA_AUTORAL_20261205.json`,
  `INVENTARIO_CEFETMG_20261205.{json,md}`, `INVENTARIO_ICONOGRAFICO_20261205.{json,md}` e
  `anais-da-pesquisa-2018-2024.html` (este é declarado em `pastas`, que somam 843, e não entra em
  `arquivos`, que somam 842 — discrepância do manifesto de 5/12, registrada aqui e não corrigida
  nele).
- O `.DS_Store` da raiz do iCloud **existe e confere** (`icloud-ecolaborativa-CEFETMG/.DS_Store`,
  22.532 bytes, sha256 `1f9bbe7126b738e1…`): a primeira passagem da conferência o apontou como ausente
  por chave de caminho errada; a remedição o localiza e o hash bate.

Reabertura no pacote antigo (1 objeto por conjunto, 4/4): sha256 do download igual ao do manifesto.

## 2. O que a emenda subiu

```
gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/memoria-autoral-20261205/visao-do-autor/
```

**33 arquivos · 867.956 bytes** — a camada pública versionada da frente no commit `70a563da`:
`memoria-autoral/` (9: as fichas 00–06, `ESTADOS_EPISTEMICOS.json`, `REAPROVEITAMENTO.json`),
`estado-da-arte-anais-da-pesquisa.md`, `anais-da-pesquisa-2018-2024.md`, os cadernos 01–07 em pt/en, o
anexo em pt/en, `leitura-anais-pesquisa-2018-2024.md`, `LEITURA_anais-pesquisa-2018-2024.html`,
`PREVIA_estado-da-arte-anais-da-pesquisa.html`, os dois geradores e o `index.md`.

- `rclone copy --checksum` a partir de staging montado só com `git ls-files` (sem `__pycache__`, sem
  não rastreados);
- `rclone lsjson --hash`: **33/33** com bytes e sha256 iguais ao local;
- reabertura: `LEITURA_anais-pesquisa-2018-2024.html` (32.739 B, sha256 `aacaafaf…e44cd907`) e
  `memoria-autoral/ESTADOS_EPISTEMICOS.json` (54.867 B, sha256 `86c43fd9…f2d8f2b`) baixados de volta
  — sha256 igual.

Manifesto da emenda, gravado na raiz do pacote: `MANIFESTO_EMENDA_1_VISAO_DO_AUTOR_20261218.json`
(6.725 bytes, sha256 `bc9918e01de15c43088fddbbe4c254f130fc3c53217dc5c982cca02be7fddea7`,
drive_id `1W6trgo0mtzz6yF79db6cuTJcwWvkb8PL`).

## 3. Estado depois da emenda

`rclone size` do provedor: **882 objetos, 2.580.156.041 bytes** (848 + 33 + 1 manifesto).

## 4. O que continua fora do Drive — declarado

- **Os vídeos do YouTube (U56)** — a ordem de 17/12/2026 é baixar "em hora oportuna" e custodiar; não
  foi feito, e os arquivos dos três canais não estão no Drive.
- **`_privado` desta frente**: fica no repositório local e no pacote de 5/12 (os conjuntos
  `anais-pesquisa-takwara-2018-2024`, `acervo-autoral-fabio-takwara`, `memoriais-originais-20260809`,
  `icloud-ecolaborativa-CEFETMG`, o html dos anais). Não há `_privado/governanca-operacional/memoria-autoral/`
  neste repositório local (a pasta não existe); nada foi criado agora.
- **Os relatos que serviu de fonte em U57/U58** (`bem-vindo.md` e `Indigenas.md`) são de outro
  repositório (Takwara-Tech e UmB/Mulheres_Bioeconomia_Amazonia), fora do escopo deste pacote.

**Não se reescreve o histórico:** o manifesto de 5/12 e as fichas que dizem "custódia feita em
5/12/2026" continuam verdadeiros para o que então existia; esta emenda só registra o que foi medido e
subido em 18/12/2026.
