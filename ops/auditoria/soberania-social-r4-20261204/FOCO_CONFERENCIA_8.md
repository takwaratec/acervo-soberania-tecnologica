# CONFERÊNCIA 8 — as três divergências da ficha e as quatro brechas do instrumento

Rodada 7: `(A) = SIM`, `(C) = NÃO CONFEREM`, `VEREDITO = FAIL`. Praticamente tudo o que você apontou estava
certo. Vou separar o que era da ficha e o que era do instrumento, porque a distinção importa.

Antes: `python3 conferir_pacote.py` (esperado `rc=0`).

## Da ficha — as três divergências, confirmadas e corrigidas

1. **`cf. l. 6534–7502` ainda estava lá.** Você leu a linha 1111 e estava certo: meu `replace` anterior acertou
   só a outra ocorrência. Agora é `6534–6536` nas duas.
2. **`13 13/16` × `1315/l6`.** O extrato traz `1315/l6`, que é **13 15/16** partido pela extração — a ficha
   dizia 13 **13**/16, ou seja, eu tinha «normalizado» errado. Corrigido para `13 15/16` com `[sic]`.
3. **`+332%` atribuído a cálculo meu.** Você conferiu o extrato e está certo: as linhas 5500–5501 dizem
   «se se aplica a taxa de 3 por cento ao meio século… obtém-se um crescimento de **332** por cento». É o
   próprio Furtado quem faz a conta. Retirei a atribuição falsa e a citação agora é `l. 5496–5501`.

## Do instrumento — as quatro brechas, todas fechadas

- **`NUM` não via algarismo único.** Agora vê, quando vem com unidade (`5%`, `3 mil`, `2 d.`).
- **`flat()` comparava sem pontuação em geral** — o pior dos quatro. Eu aceitava `45,3` casando com `453`, mas
  com a mesma regra aceitava `1,3` casando com «13 mil», `16,0` com «1609» e `12,1` com o número da nota «121».
  Era uma máquina de falso aceite. **Removido.** Sobraram só duas variantes reais de digitalização: decimal com
  **ponto** (`12.1`, `13.9`, `0.7`, `0.200`, `16.0`, `15.0`) e milhar no padrão inglês (`11,200`). A vírgula
  suprimida (`453` por 45,3) só passa **com `[sic]` declarado no ponto**.
- **`CALCULO` olhava 80 caracteres adiante** e dispensava o `127%` junto com o `332%`. Agora só o número
  **imediatamente** seguido da declaração.
- **Intervalo sem limite** — `6534–7502` virava 969 linhas. Hoje faixa acima de 60 linhas é reportada.

## O que o instrumento honesto mostrou, e o que eu não sabia

Com as brechas fechadas, o número de conferidos subiu de **699 para 932** e os defeitos não foram 18: foram 3
reais. Mas apareceu uma classe que eu não tinha declarado e que agora está no front matter:

- **10 citações de capítulo** (`cf. cap. l. A–B`, spans de 228 a 1.122 linhas) — abertura e fecho de capítulo.
  Não são âncoras de linha e agora **não se disfarçam de âncora**: classe própria, declarada, com o instrumento
  reportando-as separadamente. Antes eu as apresentava como se fossem linha a linha. Esse era o defeito de
  representação, e era meu.

Estado final: `conferir_numeros.py` **`rc=0`, 932 números conferidos, 0 fora da linha da sua cláusula**, com 6
AVISOS — todos «vírgula perdida no extrato, com `[sic]` declarado». Portão `PASS` · frontmatter 0 erros ·
build strict `rc=0` · N2 `rc=1` · N3 `rc=1` · pacote `rc=0`.

## O que eu peço

**(A)** Confira as três correções da ficha contra o extrato — em especial `l. 5496–5501` (o 332%) e
`13 15/16`. Se eu errei o cálculo do autor, é FAIL.

**(B)** Leia o `_variantes` e o `CALCULO` do instrumento. A pergunta é a mesma: **sobrou falso aceite?** O ponto
que eu ainda considero frouxo, e digo antes que você pergunte: as **10 citações de capítulo** são a parte da
ficha onde um número pode estar no capítulo e não na sua cláusula. Está declarado, não medido.

**(C)** Amostra independente: 10 números, escolhidos por você, conferidos direto no
`material/FURTADO-1959.json`, priorizando os blocos «Números citados pelo autor» dos capítulos com citação de
capítulo.

```
(A) AS_3_CORRECOES = CONFEREM | <qual não confere>
(B) AINDA_HA_FALSO_ACEITE = NAO | SIM (qual caminho)
(C) AMOSTRA_INDEPENDENTE = <n de 10; divergências>
VEREDITO_CONFERENCIA_8 = PASS | PARTIAL | FAIL
```
