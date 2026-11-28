# Brief — revisão de unidades com sinal de porcentagem

Uma auditoria externa encontrou dois erros de tipo no corpus: uma umidade medida (43% e 64%) foi
classificada como "não medida", e um aumento de 40% foi classificado como "contagem". A causa é a mesma:
o sinal `%` no texto não foi levado em conta ao decidir o tipo.

Você recebe **uma obra** com as unidades suspeitas. Não é para reler a obra inteira: só as unidades
listadas.

## O que decidir, por unidade

Leia o texto entre cercas. Responda:

- **Se o número principal do trecho é uma porcentagem** ("aumentou 40%", "43% de umidade", "73% dos
  moradores"), o tipo é `PERCENTUAL`:
  - se o trecho **declara o universo** (de quê, de quem, sobre qual total), `decisao: "ACEITA"` e
    `denominador` recebe **exatamente** o que o texto diz (palavras do próprio texto, sem deduzir);
  - se o trecho **não declara o universo**, `decisao: "EXCLUIDA"` e `motivo`: "percentual sem universo
    declarado no texto — não sustenta afirmação proporcional".
- **Se o número principal é uma contagem** ("561 palafitas", "3.000 unidades") e o `%` aparece apenas de
  passagem, o tipo é `CONTAGEM`, `decisao: "ACEITA"`, `variavel` e `unidade_de_medida` da contagem,
  `denominador: null`.
- **Se o `%` não mede nada** (percentual de página, símbolo em fórmula, numeração), `decisao:
  "EXCLUIDA"`, `motivo` curto explicando.

Nunca deduza denominador. Nunca invente variável: se o texto não diz o que é, `variavel: null` e
`decisao: "UNKNOWN"`.

## Saída

JSONL, uma linha por unidade:

```json
{"unidade_id":"<slug>:u0123","pagina":45,"tipo":"PERCENTUAL","variavel":"umidade relativa do ar",
 "unidade_de_medida":"%","denominador":null,"decisao":"ACEITA","motivo":""}
```

Ônus da prova é do texto: o que não está escrito não entra.
