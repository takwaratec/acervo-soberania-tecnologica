---
schema: ACERVO_REGISTRO_DE_CUSTODIA
gaveta: pu-vegetal
frente: PU-VEGETAL
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
data_revisao: 2026-12-24
responsavel_curadoria: "Fabio F. Resck"
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "registro de medicao feita em 24/12/2026 com rclone e sha256 local; nao e homologacao"
titulo: "Custodia reconciliada do PU-VEGETAL — 36 de 36 PDFs no Drive, hash contra o recorte R1 — 24/12/2026"
versao: 1
---

# Custódia reconciliada — PU-VEGETAL, 24/12/2026

## 1. O que estava declarado (16/12/2026) e o que ficou medido

O `MAPA_DE_REPROCESSAMENTO_PU_VEGETAL_20261216.md` §2.3 declarou a custódia no Drive como **não feita**
(`rclone` com `invalid_grant`). Em 18/12/2026 o `CUSTODIA_FICHAS_20261218.md` registrou a subida das 36
fichas. Em 24/12/2026, reaberta a credencial, a medição direta do provedor confirmou:

- `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/pu-vegetal-20261218/` tem **52 arquivos**:
  36 PDFs das fichas + 13 arquivos da extração `mamona-20261216` + 3 recibos (`RECIBO_CUSTODIA_PU_VEGETAL_20261218.json`,
  `..._FICHAS_20261218.json`, `..._WEB_E_MARINHO_20261218.json`).
- `rclone hashsum sha256` do provedor × `pdf_sha256` do `RECORTE_PU_VEGETAL_R1.json`: **35 de 36**
  conferem byte a byte. O único divergente é **`marinho-pu-mamona-bambu-polimeros`**: o recorte
  guarda o hash antigo com padding (`805b96eb…`, 4.194.304 B); o Drive tem o arquivo reobtido do
  SciELO (`092addc3…`, 2.627.558 B), que é o mesmo hash declarado na ficha e já registrado no
  `CUSTODIA_WEB_E_MARINHO_20261218.md`.
- Confirmação local: `_privado/fontes-academicas/2013-marinho-pu-mamona-particulas-bambu/original.pdf`
  tem hoje `092addc3…` (2.627.558 B) — o mesmo do Drive; o antigo com padding (`805b96eb…`) está
  preservado como réplica `original_padding_4194304_805b96eb.pdf`.
- Os 36 PDFs do recorte existem no disco local (`_privado/`), caminho a caminho.

**Conclusão:** custódia local **36/36**, custódia no Drive **36/36** (conferida por hash do provedor
em 24/12/2026). A única divergência de hash é a do recorte desatualizado do Marinho — **a corrigir
no próprio `RECORTE_PU_VEGETAL_R1.json`** (trocar `pdf_sha256`/`pdf_bytes` para `092addc3…`/2.627.558),
o que fecha a lacuna "1 hash divergente". O registro de 16/12 permanece no documento de origem
(não se reescreve histórico).

## 2. Reprocessamento R4 — estado medido em 24/12/2026

| critério | medido 16/12 | medido 24/12 |
|---|---:|---:|
| fichas com PDF custodiado local | 36 | 36 |
| PDFs no Drive conferidos por hash | 0 | 35 de 36 (1 recorte desatualizado; Drive já reobtido) |
| fichas com âncora de página | 15 | 15 (não alterado nesta rodada) |
| fichas sem âncora de página | 21 | 21 |
| hash declarado na ficha confere | 6 | 6 (7 declarados; o 7º é Marinho: recorte 805b → ficha 092addc3, Drive 092addc3) |
Mudança de fato nesta rodada: **a lacuna "Drive" fecha** (35/36 + 1 com explicação) e a lacuna
"1 hash divergente" deixa de ser um **arquivo** divergente e passa a ser **um registro** (o recorte).
As 21 fichas sem âncora de página seguem abertas; o protocolo R4 exige citação literal com página de
leitura do PDF, e não há escrita de claims nesta rodada (o fichamento por claims tipados é etapa
própria, não se fabrica quote).

## 3. O que esta nota não é

Não é homologação, não reescreve os registros anteriores, não altera o recorte (a correção do
`RECORTE_PU_VEGETAL_R1.json` é proposta — fica por executar na esfera de curação), não atesta o
conteúdo dos PDFs além do hash.
