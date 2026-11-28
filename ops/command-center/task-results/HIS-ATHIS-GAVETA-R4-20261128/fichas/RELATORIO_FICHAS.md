# Fichas do corpus HIS/ATHIS — 50 obras

## Números medidos

| Medida | Valor |
|---|---|
| Fichas | **50** (uma por obra custodiada) |
| Achados quantitativos | **1.498** |
| Achados qualitativos | **1.036** |
| Citações totais | **2.534** |
| Citações reprovadas na conferência | **0** |
| Limites por ficha (`claims_que_nao_podem_ser_feitos`) | mínimo 6, máximo 16, média 9,3 |
| Achados quantitativos por ficha | mínimo 8, máximo 60, média 30 |

## O que o validador exige, e ele é o mesmo para todas

1. JSON válido, objeto na raiz, campos obrigatórios presentes.
2. `obra` igual ao nome do arquivo.
3. **Todo `unidade_id` existe no lote do motor** — citação órfã reprova.
4. **Página da citação igual à página da unidade** — trocar de página reprova.
5. Achado quantitativo **só de unidade `ACEITA`**, com o **valor aparecendo literalmente** no texto daquela unidade.
6. `claims_que_nao_podem_ser_feitos` não vazio.

## Distribuição do acervo

- **Escopo declarado:** ATHIS 27, HIS 16, **ATER 5**, outro 2. As cinco de ATER (extensão rural) estão
  fichadas como ATER, não como ATHIS — pertinência declarada, decisão de curadoria pendente.
- **Tipo:** dissertação 37, artigo 8, tese 5.
- **Anos:** 2010 a 2026.
- **Sem DOI ou URL declarado pela obra:** 44 das 50.

## Um defeito encontrado e corrigido

`paim-2019` trazia **um** achado com três percentuais empilhados ("23,89% / 31,88% / 40,34%"). O
validador reprovou porque o valor composto não existe no texto. Em vez de afrouxar a regra, o achado foi
**desdobrado em três afirmações**, cada uma com seu valor, sua página e denominador explícito (área total
da ARIS). Três percentuais numa linha só não podem ser conferidos um a um.

## O que ainda falta

- **Auditoria Teco** sobre corpus, lote e fichas — inclusive sobre as duas mudanças de gate
  (`NAO_MEDIDA` e G5 só para percentual).
- Peça pública consolidada (HTML autossuficiente).
- Decisão de curadoria sobre as 5 obras de ATER e as 2 de escopo "outro".
