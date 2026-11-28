# Revisão de percentual — três rodadas até ficar correto

## O defeito original

A primeira classificação não olhava o sinal `%`. Resultado: medida física declarada "não medida" e
percentual tipado como contagem — e uma ficha chegou a **inventar a base** ("acesso ao crédito rural antes
do programa" não está no texto).

## As três rodadas

| Rodada | Obras | Unidades | O que corrigiu |
|---|---|---|---|
| 1 | 47 | 468 | unidades com `%` e tipo errado |
| 2 | 35 | 131 | unidades excluídas inteiras que ainda continham contagem |
| 3 | 34 | 146 | proporção com base escrita × grandeza física × nada |

## O erro de desenho que apareceu no meio

Decidir por **unidade** quando a unidade tem vários números apaga medida boa junto com a ruim: *"passou de
40% para 85%, com 165 milhões de pessoas"* perdeu os 165 milhões. Correção: unidade aceita carrega
`valores_excluidos` — o número não desaparece, é declarado insuficiente.

Segundo erro de desenho: `%` era tratado como uma coisa só. Umidade relativa de 43% não é fração de nada;
é grandeza medida. Criado o tipo **GRANDEZA** para área, dinheiro, tempo, distância e percentual físico —
**839 unidades** reclassificadas de `CONTAGEM` para `GRANDEZA` (e 11 devolvidas, quando o prefixo de
magnitude não mudava a natureza da contagem).

## Estado final do lote

- Unidades: **18.176**
- Aceitas: **4249** · Excluídas: **6351** · Em revisão (prosa sem número): **7576**
- Gates G1..G9: **todos em zero**

## O que a revisão não resolve

A decisão de cada unidade foi tomada por leitura delegada. O pai conferiu **formato, literalidade, página e
coerência de tipo** — não conferiu a semântica de cada uma das 745 unidades. Amostragem independente do
auditor é o que mede essa camada.
