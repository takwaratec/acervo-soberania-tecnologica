# Brief — anotação de unidades numéricas (leitura delegada do Acervo HIS/ATHIS)

Você recebe **uma obra** para anotar. O texto já está extraído e recortado; não há PDF nem internet
neste trabalho.

## Entrada

Um ou mais arquivos `.md`. Cada seção começa com:

```
## <unidade_id> · p.<página>
achados: <o que o motor reprovou>
```
seguida do **texto literal** do parágrafo entre cercas ```.

Leia o arquivo **inteiro** (`read_file` com `offset`/`limit` para arquivos grandes). Processe **todas**
as seções, na ordem. Não amostre, não pule, não resuma.

## O que você decide, unidade por unidade

O motor reprovou a unidade porque encontrou número sem dizer o que ele mede. Sua tarefa é tirar isso
do próprio texto — nada além do texto.

Uma linha JSON por unidade:

```json
{"unidade_id": "<exatamente o id do cabeçalho, com o prefixo da obra se ele estiver lá>",
 "pagina": <número inteiro>,
 "eh_medida": true,
 "variavel": "famílias atendidas",
 "unidade_de_medida": "famílias",
 "denominador": null,
 "papel_semantico": "RESULTADO_OBSERVADO",
 "decisao": "ACEITA",
 "motivo": ""}
```

- `eh_medida` — `false` quando o número **não é medida**: ano, número de lei/decreto/artigo, página,
  número de figura/tabela/quadro, nota de rodapé, referência bibliográfica, telefone, CEP, CNPJ,
  número de processo, identificador de zona/área, faixa de renda, escala de mapa.
- `variavel` — o que está sendo contado ou medido, em 2 a 6 palavras. `null` se não é medida ou se o
  texto não permite saber.
- `unidade_de_medida` — `famílias`, `unidades`, `domicílios`, `%`, `R$`, `m²`, `anos`, `meses`,
  `hectares`… `null` se não se aplica.
- `denominador` — para percentual ou contagem, o universo que o texto declara (ex.: "total de 1.200
  domicílios do município"). `null` quando o texto não declara.
- `papel_semantico` — um destes, sem inventar outro:
  `RESULTADO_OBSERVADO` (a obra mediu/levantou), `HIPOTESE`, `EXPECTATIVA`, `CITACAO_DE_TERCEIRO`
  (número atribuído a IBGE, FJP, outro autor, entrevistado), `INFERENCIA_DOS_AUTORES` (cálculo
  próprio a partir de outros números), `LIMITE`, `CONTEXTO`, `UNKNOWN`.
- `decisao` — `ACEITA` (a unidade afirma algo com o número), `EXCLUIDA` (o número não é medida),
  `UNKNOWN` (o texto não permite decidir).
- `motivo` — obrigatório quando `decisao` não é `ACEITA`. Uma frase curta.

## Regras duras

1. **Não invente.** Se o texto diz "394" e não diz o que são 394, use `variavel: null` e
   `UNKNOWN`. Chutar variável é o erro que este trabalho existe para impedir.
2. **Não deduza denominador de outro parágrafo.** Percentual sem universo no próprio trecho fica com
   `denominador: null`.
3. **Número que só referencia lei, ano, artigo ou página nunca é medida.**
4. Se a unidade traz vários números, anote a medida principal e registre os outros no `motivo`.
5. Uma linha por unidade, na ordem do arquivo, sem repetir id.
6. Nada de prosa no arquivo de saída: só JSONL, uma linha por unidade.

## Saída

Grave em **JSONL** no caminho absoluto que o despacho indicar, criando o diretório se faltar.
Ao terminar, responda com: unidades no arquivo de entrada, linhas gravadas, bytes do arquivo de saída.
Se os números não baterem, diga exatamente qual seção faltou.
