---
schema: ACERVO_CONFERENCIA_CUSTODIA_FRENTES
tipo_documental: instrumento-de-pesquisa
titulo: "Conferência de custódia das frentes bambu-tratamento, pu-vegetal, bambu-estrutural e tratamentos-naturais — 2026-12-18"
estado_documental: em-revisao-documental
data_revisao: 2026-12-18
responsavel_curadoria: Fabio F. Resck
declaracao_ia: "conferência medida com rclone hashsum/lsjson contra o Drive e com git show contra origin/main"
---

# Conferência de custódia das frentes — 18/12/2026

Pergunta do titular: "verifique as demais frentes, tratamento químico, polvo vegetal, bambu estrutural, veja se está tudo custodiado um por um".

Medido com: `rclone hashsum SHA256` e `rclone lsjson` contra `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/`, e `git show origin/main:` para cada ficha.

## 1. BAMBU-TRATAMENTO (tratamento químico) — **custodiada**

- Pasta no Drive: `00_CUSTODIA_R4/tratamentos-bambu` — **80 arquivos**, 165.555.020 bytes.
- `MANIFESTO.json` (52 PDFs, 159.554.584 bytes) x Drive: **52/52** hash do provedor igual ao do manifesto, 0 faltando.
- Fichas da gaveta (49 no topo): **46/49** têm `hash_sha256` (64 hex) no front matter, e cada um está no Drive; as 3 restantes são as de acabamento (CETOL, Osmocolor, Sayermar), cujos hashes estão no corpo da ficha (tabela §6), não no front matter — e os 6 objetos delas estão no Drive com hash, tamanho e prefixo batendo (2032–2037).
- Pendência declarada no próprio registro: `MANIFESTO.json` diz que 5 fichas não tinham PDF localizável (declarado, não custodiado por aquele lote) e que obras sem ficha (normas/leis) não entram no manifesto.
- As duas direivas da emenda 3 (2043, 2044) estão no Drive e conferidas (PR #392, merge `70a563da`).

## 2. PU-VEGETAL — **NÃO custodiado** (lacuna)

- `RECORTE_PU_VEGETAL_R1.json`: **36 fichas com PDF custodiado local** (36/36 existem no disco, 36/36 com hash local = `pdf_sha256`).
- Pasta no Drive: `00_CUSTODIA_R4/pu-vegetal-20261218` tem **4 arquivos**: um recibo e **3 PDFs** da extração `mamona-20261216` (`embrapa-comtec171`, `rocha-2013`, `univates-2012`).
- **O recibo cobre 0 das 36 fichas** por hash (os 3 PDFs são de fonte da agenda mamona, não os PDFs das fichas).
- Ou seja: **3 de 36** fichas custodiadas no Drive; **33 de 36** só existem localmente em `_privado/`. É a lacuna real encontrada nesta conferência.

## 3. BAMBU-ESTRUTURAL — **custodiada** (índice, 37 artefatos)

- `INDICE_CUSTODIA.json` (2026-12-05): **37 artefatos**, 326.699.904 bytes, em `00_CUSTODIA_R4/bambu-estrutural-auditoria-sol-20261205/pdf/`.
- Conferido item a item: **37/37** presentes no Drive, tamanho igual, `rclone hashsum SHA256` do provedor = `sha256` do índice, 0 extras, 0 ausentes.
- Também conferido: os 37 caminhos locais indicados (`caminho_no_acervo`) existem no disco e os hashes recalculados batem (37/37).
- As 43 fichas citadas pelo índice existem no repo (43/43).
- A pasta `bambu-estrutural-artigo-20261203` (lote antigo do artigo, 33 PDFs no manifesto) também está no Drive (46 arquivos, 324.168.672 bytes).

## 4. TRATAMENTOS-NATURAIS — **sem custódia** (frente nova)

- A frente nasceu em 16/12 (PR #323) e tem 6 documentos `.md` + HTML de leitura. **Nenhum objeto de custódia no Drive** (nenhuma pasta no `00_CUSTODIA_R4`, nenhum recibo).
- Os documentos declaram fontes externas por URL, sem ficha de custódia local. As fontes citadas no APROFUNDAMENTO D1 não foram custodiadas.

## 5. Resumo

| Frente | Fichas com PDF | PDFs no Drive | Situação |
|---|---:|---:|---|
| BAMBU-TRATAMENTO | 49 | 80 arquivos (52 do manifesto + 28 extras) | **ok** (as 3 de acabamento têm hash no corpo e estão lá) |
| PU-VEGETAL | 36 | **3 + recibo** | **lacuna**: 33 fichas só no disco |
| BAMBU-ESTRUTURAL | 37 artefatos | 37 | **ok** |
| TRATAMENTOS-NATURAIS | — | 0 | **sem custódia ainda** |

## 6. Próximos passos (se o titular aprovar)

1. Custodiar as **33 fichas do PU-VEGETAL** que estão só no disco (subir com `rclone copy --checksum`, conferir hash do provedor, recibo novo).
2. Definir com a frente TRATAMENTOS-NATURAIS se as fontes citadas vão ser custodiadas (o texto é de leitura pública, sem ficha por fonte).
