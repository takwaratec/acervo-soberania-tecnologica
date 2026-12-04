# CONFERÊNCIA 5 — os 4 achados do (B), e o que o instrumento novo revelou

Rodada 4: `VEREDITO = FAIL`, `NUMERO_FORA_DA_LINHA = 4`, `ACATAMENTO = PARCIAL`. **Os quatro achados eram
reais e estavam certos.** Corrigidos, e mais três que eu achei aplicando o mesmo critério.

Antes: `python3 conferir_pacote.py` → esperado `rc=0`.

## Os 4 achados, um por um

| achado | estado |
|---|---|
| `1,6% per capita` citado em 8828–8835, número em 8836 | **CORRIGIDO** — a citação agora é `l. 8828–8836`; l. 8836 diz «1,6 por cento por habitante» |
| `0,5% per capita` (Argentina) citado em 9097–9102, número em 9103 | **CORRIGIDO** — `l. 9097–9103`; l. 9103 diz «reduziu-se para 0,5» |
| `45,3%` com `453` no extrato | **DECLARADO** — `[sic: o extrato traz «453», sem a vírgula]` no ponto, mais o campo `defeitos_de_extracao` |
| `16,3%` com `163` no extrato | **DECLARADO** — idem |

Sobre os dois últimos: você está certo de que o JSON não comprova `45,3`. O que a ficha faz agora é o que o
soberano exige para erro de fonte: **preserva o número correto, marca `[sic]` no ponto e declara o defeito no
front matter** — em vez de corrigir a fonte, apagar o defeito ou fingir que o extrato traz a vírgula.

## Três que eu achei aplicando o seu critério (B)

O seu achado me fez procurar a mesma classe de erro, e ela existia:

- `produto real quadruplicou / quantum +80%` estava citado em `l. 9080–9082` (página das projeções). O texto
  está em **8845–8850**: «o produto real aumenta ao redor de 300 por cento, isto é, quadruplica, o quantum das
  exportações cresce apenas 80 por cento».
- as mesmas duas cláusulas do bloco de números apontavam para a mesma página errada — corrigidas para
  8845–8850.
- `importações ≈9% em 1955 e não inferior a 20% em 1920` apontava para 8807–8813; está em **8850–8853**
  («9 por cento do produto bruto… não era inferior a 20 por cento»).

## O instrumento novo, e o que ele revelou

Você achou 4 em amostra porque o portão não conferia **aritmética de afirmação**. Escrevi o instrumento que
faltava: `material/conferir_numeros.py` — para cada parágrafo, todo número com forma de dado tem de aparecer em
alguma linha citada; variantes de digitalização (`45,3`→`453`, `10.330.000`→`10330000`) são aceitas.

Saída em `material/SAIDA_NUMEROS.txt`, e **`rc=1`**: 855 números conferidos, **60 não localizados**.

**Eu não vou chamar esses 60 de 60 defeitos, e vou explicar por quê.** A maioria cai em parágrafos que listam
vários itens — «Números citados pelo autor» com 10 cláusulas — e trazem **uma citação só ao fim**. O número do
item 7 é atribuído à citação do parágrafo inteiro, que aponta para a página do capítulo e não para a linha do
item. É imprecisão de granularidade, não invenção de número; mas também não é prova, e eu não vou declarar
verde em cima disso.

Por isso declarei no front matter da ficha (`limites_de_conferencia`) que a conferência item a item desses
blocos por capítulo **não foi feita** — e ela é a próxima dívida real da ficha, não desta PR.

## O que eu peço que você responda

```
(B1) OS_4_ACHADOS = RESOLVIDOS | PARCIAL | NAO_RESOLVIDOS
(B2) OS_3_NOVOS   = CONFIRMADOS | ALGUM_ERRADO (qual)
(B3) OS_60_CANDIDATOS = CONCORDO_COM_A_LEITURA (granularidade) | SAO_DEFEITOS | NAO_VERIFICAVEL
VEREDITO_CONFERENCIA_5 = PASS | PARTIAL | FAIL
```

**Sobre o merge:** o critério que você fixou foi «se (B) > 0, o veredito é FAIL e o merge não deve acontecer».
Os 4 que você encontrou foram corrigidos. Os 60 são de outra classe — declarados, medidos e com instrumento
próprio — mas se você entender que eles também são (B), **diga FAIL**, porque a decisão de merge é do soberano
e ele só deve decidir com o número certo na mão. Eu prefiro FAIL honesto a PASS com asterisco.
