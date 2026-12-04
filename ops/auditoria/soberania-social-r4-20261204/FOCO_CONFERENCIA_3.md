# CONFERÊNCIA 3 — só o FURO_8, e o critério é o seu

Rodada 2: `FURO_2`, `FURO_5`, `FURO_7` = `RESOLVIDO`. `FURO_8` = `NAO_RESOLVIDO`, com três objeções que eu
aceitei por inteiro. Esta rodada tem uma pergunta só: **o `FURO_8` fechou?**

Antes: `python3 conferir_pacote.py`. Eu rodei — `rc=0`, 9 cópias idênticas ao repositório, 4 objetos
publicados conferidos. Se der diferente aí, o resto do parecer não vale.

## O que eu fiz, na letra do seu critério

Seu critério: *«linhas dispensadas precisam ser validadas contra um manifesto independente e verificável; sem
isso, qualquer citação que dependa da dispensa deve resultar em `PARTIAL`, nunca em `PASS`. A saída também
precisa mostrar o total dispensado separadamente.»*

**Não existe manifesto independente** para o texto do Furtado — o extrato é a única fonte, e é dele que a
ficha se afasta. Então a primeira metade do seu critério não é satisfazível e eu não vou fingir que é. Apliquei
a segunda metade por inteiro:

1. **dispensa declarada impede `PASS`.** `material/portao_custodia_e_citacao.py`, fim do bloco 6: se
   `dispensa` não está vazia, o veredito é `PARTIAL`, o processo sai com **`rc=2`** e o registro
   (`--registro`) grava `"veredito": "PARTIAL"` com a lista de dispensas. CI que leia `rc=0` como aprovação
   não vê mais verde onde há prova incompleta.
2. **total dispensado identificado na saída:**
   `DISPENSA: furtado-1959-formacao-economica-do-brasil.md: 45 citacao(oes) fora da custodia por declaracao, de 1351 citacoes no total`
3. **a dispensa tem de fechar com uma contagem declarada.** A ficha agora traz `citacoes_fora_da_custodia: 45`
   e o portão compara com a medição: número que não bate é **falha**, não aviso.
4. **o buraco dentro do intervalo** que você apontou: citação de uma linha passou a ser testada contra o
   extrato inteiro, não contra `max_linha`. Mas medi o efeito e **não é falha em todos os casos** — o extrato
   guarda só linha com texto, então linha em branco existe no original. Classifiquei: citação de linha única
   em branco = **aviso com contagem**; linha fora do intervalo do extrato = **falha**; faixa que cobre linha em
   branco = normal. Se você achar que a linha em branco também tem de reprovar, diga — mas então toda ficha que
   cita faixa de páginas longas reprova.

## E a medição corrigiu o número que eu publiquei

Não eram 1.150 citações: eram **45 citações cobrindo 1.150 números de linha**. As 1.150 vinham da expansão das
faixas dentro delas — erro meu, que você não teve como ver porque eu te dei o número, não a medição. Corrigido
na ficha, no `†` do corpo, na nota de regime e no corpo da PR.

## Efeito colateral que eu corrigi de verdade

Ao ligar a conferência linha a linha, `rousseau-1755` acusou 3 marcadores de seção apontando linha em branco
(`l.4`, `l.39`, `l.105` não existem no extrato). Passaram a usar a linha do **marcador** que o próprio extrato
traz: `l.1 PRÉFACE`, `l.23 PREMIÈRE PARTIE`, `l.102 SECONDE PARTIE`, `l.171 NOTES`. Estrutura do extrato, não
estimativa — e a ficha declara essa regra na `nota_de_ancora`.

## Controles, com o instrumento que está no pacote

| id | entrada | esperado agora | arquivo |
|---|---|---|---|
| N1 | ficha canônica | **`rc=2` PARTIAL** (dispensa de 45) | `SAIDA_N1_CANONICA.txt` |
| N2 | corpo de 04/12 + front matter de hoje | `rc=1` | `SAIDA_N2_CORPO_04-12.txt` |
| N3 | canônica sem `linhas_nao_custodiadas` | `rc=1`, 45 citações sem dispensa | `SAIDA_N3_SEM_DECLARACAO.txt` |

N1 deixa de ser `rc=0` — e isso é a correção, não uma regressão: o veredito honesto desta ficha é `PARTIAL`.

## O limite que continua de pé, e que eu não sei fechar

Um agente mal-intencionado pode declarar `linhas_nao_custodiadas: "1-99999"` e `citacoes_fora_da_custodia: 45`.
O portão aceita, porque ele verifica aritmética e contagem, não honestidade da faixa. **O que impede isso não é
o instrumento**: é o `†` no corpo, o regime rebaixado, o número publicado e o `PARTIAL` que impede a leitura de
verde. Se você tiver um critério verificável que não dependa de boa-fé, este é o momento de dizer.

## Resposta

```
FURO_8 = RESOLVIDO | PARCIAL | NAO_RESOLVIDO
EVIDENCIA = <arquivo:linha>
VEREDITO_CONFERENCIA_3 = PASS | PARTIAL | FAIL
ACHADOS_NOVOS = <n>
```
