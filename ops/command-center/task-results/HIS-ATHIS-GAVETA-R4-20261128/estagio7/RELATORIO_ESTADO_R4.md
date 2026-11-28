# Estado do lote depois da auditoria R4 — o que foi corrigido e o que ficou aberto

## O achado que mudou o corpus

A auditoria R4 mostrou que **3.070 unidades aceitas diziam a variável e a unidade da medida, mas não
diziam qual número era a medida**. Isso não é tipagem: é rótulo. O gate foi endurecido — valor tipado sem
número, literal no texto, reprova (`VALOR_AUSENTE` / `VALOR_NAO_LITERAL`).

## O que foi feito

| Ação | Unidades |
|---|---|
| Número preenchido por ser o único do trecho (sem escolha, sem invenção) | 743 |
| Recuperadas com o número que a própria ficha já citava (literal já conferido) | 1.014 |
| Demovidas para `REVISAR` — número não identificado, fila de leitura aberta | 1.313 |
| Demovidas para `REVISAR` — tipagem legada sem número | 41 |
| Segundas medidas registradas em `outras_medidas` | 316 em 252 unidades |

## Estado atual, medido

- **18.176 unidades** · **3.034 ACEITA** · **6.351 EXCLUIDA** · **8.791 REVISAR**
- Gates G1..G9: **todos em zero** (o gate agora reprova valor sem número)
- Fichas: **50 válidas**, 1.497 quantitativos, 1.037 qualitativos, 2.534 citações, **0 problemas**
- Riscos declarados (âncora de base sem eco nas palavras do denominador): **104**

## Dívida aberta, com número

1. **1.313 unidades** com variável e unidade declaradas, mas sem o número da medida — em leitura agora.
2. **295 unidades aceitas** contêm percentual que não está registrado como medida principal nem como
   segunda medida: subcobertura conhecida, não convertida em "nada há aqui".
3. **104 denominadores** com âncora literal que não ecoa as palavras da base — âncora existe, vínculo
   semântico é leitura.
4. O que o corpus **não** prova, em nenhuma hipótese: que os dados de terceiros citados pelas obras sejam
   verdadeiros, nem que as relações causais que elas afirmam existam.

## Por que o corpus encolheu em vez de crescer

Antes: 4.249 aceitas. Agora: 3.034. A diferença não é perda de trabalho — é retirada de rótulo que se
apresentava como medida sem mostrar o número. Um corpus menor e conferível vale mais que um maior e
opaco; e as 1.313 unidades voltam à medida que a leitura fecha.
