# Revisão de percentual — o que a auditoria obrigou a corrigir

## O defeito

A primeira passagem classificou o tipo de cada unidade sem olhar o sinal `%`.
Duas consequências medidas pela auditoria:

1. **medida declarada como não-medida** — umidade de **43% e 64%** em `melo-2019` (p. 213);
2. **percentual tipado como contagem** — aumento de **40%** em `santos-2024` (p. 98), e a ficha
   preencheu uma base que o texto não dava ("acesso ao crédito rural antes do programa").

## A varredura

| Etapa | Obras | Unidades |
|---|---|---|
| Unidades com `%` e tipo diferente de PERCENTUAL | 47 | **468** |
| Unidades excluídas inteiras que ainda continham contagem | 35 | **131** |
| Total reexaminado | — | **599** |

Resultado da re-decisão: **71** percentuais com universo declarado voltaram como medida; **234** contagens
estavam certas e só mal tipadas; **158** percentuais sem universo foram excluídos com motivo; **127**
unidades mistas foram recuperadas — o percentual saiu, a contagem da mesma frase voltou (ex.: *"passou de
40% para 85%, com 165 milhões de pessoas"* preserva os 165 milhões); **5** decisões exigiram correção
manual do pai e estão registradas.

## O erro de desenho que a revisão expôs

Decidir por **unidade** quando a unidade tem vários números apaga medida boa junto com a ruim. Por isso
cada unidade aceita agora carrega `valores_excluidos`, com o valor e o motivo da exclusão — o número não
desaparece, ele é declarado insuficiente.

## Fichas

- **4 autorias corrigidas** na folha de rosto do PDF: Nádia de Oliveira Camacho, Fabiana Lemos Gonçalves,
  Rachel Benedet de Sousa Martins, Dayse Leite Pereira. A extração perdeu as capas porque o filtro de
  parágrafo exige 15 palavras — nome e título de capa ficaram fora do corpus.
- **614 denominadores** passaram a carregar `denominador_literal`, a frase exata do texto. O validador
  reprova denominador sem essa âncora.
- **1 achado inventado** removido dos quantitativos (`santos-2024`, base fabricada) e rebaixado a
  qualitativo, com a ressalva de que a obra não declara a base.

## Estado final

- Motor: **G1..G9 = 0** · 18.176 unidades · **4.213 ACEITA / 6.387 EXCLUIDA / 7.576 REVISAR**.
- Fichas: **50 válidas**, 1.497 quantitativos, 1.037 qualitativos, 2.534 citações, **0 problemas**.
