# Brief — última revisão de percentual: proporção, grandeza ou nada

Duas rodadas anteriores erraram em direções opostas. A primeira tirou medida válida; a segunda excluiu
percentual **com base declarada** ("18% da população economicamente ativa", "16,1% do número total de
crianças e jovens atualmente sem educação"). Esta é a rodada de fechamento, e a regra é uma só: **ler o
trecho e dizer o que o número é.**

## Três desfechos possíveis, e só três

**1. Proporção com base declarada → `PERCENTUAL` + `ACEITA`.**
A base precisa estar **escrita no trecho**. Copie a frase que a declara em `denominador_literal`, palavra
por palavra. `denominador` recebe a base em forma curta ("população economicamente ativa").
Exemplos de base declarada: "da população economicamente ativa", "do total de crianças e jovens sem
educação", "dos domicílios brasileiros", "da área total do assentamento", "do déficit habitacional".

**2. Percentual que mede uma grandeza física → `GRANDEZA` + `ACEITA`, unidade `%`.**
Umidade relativa, declividade, taxa de juros, teor de umidade, inclinação. Não é fração de um todo — é
uma medida, e medida não pede denominador. `denominador: null`.

**3. Proporção sem base declarada, ou `%` que não mede nada → `EXCLUIDA`.**
Se o trecho diz "aumentou 40%" e não diz de quê, não há afirmação proporcional: exclui com motivo.
Se o `%` é código de URL, símbolo de fórmula, número de página, exclui com motivo.

## Regra de ouro

**Não deduza a base.** Se o trecho diz "40% dos gastos", a base é "gastos" — está escrita. Se diz "cresceu
40%", a base não existe — não invente "gastos totais". Base inferida é base falsa, mesmo quando parece
óbvia.

E não confunda: a mesma unidade pode ter vários números. Você decide **sobre o percentual**, dizendo qual
é o valor percentual (`valor`) e o que ele mede (`variavel`). Os outros números da unidade não são sua
tarefa.

## Saída

JSONL, uma linha por unidade:

```json
{"unidade_id":"<slug>:u0123","pagina":45,"tipo":"PERCENTUAL","valor":"18","variavel":"pessoas em idade ativa desempregadas",
 "unidade_de_medida":"%","denominador":"população economicamente ativa",
 "denominador_literal":"<frase exata copiada do trecho>","decisao":"ACEITA","motivo":""}
```

Para `GRANDEZA`: `"tipo":"GRANDEZA"`, `"denominador":null`, `"unidade_de_medida":"%"`.
Para exclusão: `"tipo":"EXCLUIDA"`, `"motivo":"<por quê>"`.
