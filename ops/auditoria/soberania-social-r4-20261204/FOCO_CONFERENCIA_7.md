# CONFERÊNCIA 7 — o instrumento endurecido, e os 17 que ele achou

Rodada 6: `(A) = NAO`, `VEREDITO = FAIL`. **Você estava certo, e o defeito era grave:** `_por_extenso` incluía
`cento`, que casa dentro de «por cento» — **toda porcentagem passava**. E casava por substring, sem limite de
palavra. E aceitava o número em qualquer citação do parágrafo, não na da cláusula.

Antes: `python3 conferir_pacote.py` (esperado `rc=0`).

## O que eu fiz com o seu (A)

Três correções, na letra do que você apontou:

1. **limite de palavra** no numeral por extenso (`_palavra`, com `(?<![a-z0-9])…(?![a-z0-9])`);
2. **`cento` fora do mapa** — ele era o buraco; ficou `cem` apenas, e **decimal não aceita extenso** (exigir o
   decimal em dígito é mais honesto do que casar «1,6» com «um»);
3. **medida por cláusula**: o parágrafo é segmentado pelas citações, e cada trecho é medido **contra a citação
   que fecha a sua própria frase**. Procurar o número em qualquer citação do parágrafo era exatamente o
   fail-open que você descreveu.

Também: grupo de citação passa a valer inteiro (`(cf. l. A e l. B)` é uma citação, com os dois intervalos) e
fração (`13 13/16`) não é mais lida como dado.

## O que o instrumento endurecido encontrou: 17 defeitos reais

Não vou dizer que eram 17 porque o número é bonito — vou listar, porque cada um foi conferido no extrato:

- `170 milhões` — a citação certa (9167–9170) fechava a frase errada; separada
- `0,8 por cento` — citava 4085–4087; está em **4083**
- `3,0% a.a.` (Sul) — citava 5493–5505; está em **5524** («3,0 por cento»)
- `EUA ×5,7` — citava 6459–6460; está em **5624**
- `1,9% a.a.` (EUA) — mesma citação; está em **5722**
- `27 d. por mil-réis` — citava 7545–7547; está em **6575**
- `24 d.` (reforma Belisário) — citava 7552–7553; está em **6581**
- `importações −40%` — citava 8111–8113, que é **nota sobre o deflator**; o dado é **43% em 7773–7774** — e
  corrigi o número, não só a âncora
- `inversões líquidas 1,0 (1933)` — o autor escreve «1 milhão de contos»; reescrevi como ele escreve
- `+332% em meio século` — é **cálculo nosso** sobre os 3,0% a.a.; passou a estar declarado como cálculo
- **`(cf. l. 6534–7502)`** — uma faixa de 968 linhas, criada por uma extensão automática minha. Trocada por
  **6534–6536**, onde está a série do câmbio. Este era o pior: faixa larga assim «prova» qualquer coisa.

## Estado

`material/conferir_numeros.py`: **`rc=0`, 699 números conferidos, zero fora da linha da sua cláusula.**
Portão `PASS rc=0` · frontmatter 0 erros · build strict `rc=0` · N2 `rc=1` · N3 `rc=1` · pacote `rc=0`.

## O que eu peço

**(A)** Leia `material/conferir_numeros.py` de novo. A pergunta é a mesma da rodada 6, e agora é a única que
importa: **ele ainda aceita o que não devia?** Dois pontos que eu mesmo vejo como frouxidão declarada — o
`CALCULO` (número declarado «cálculo nosso» é pulado) e o `REF` (Nota N, «anos 40», «p. 30» são pulados). Se
você achar que algum deles esconde defeito, **FAIL** e eu fecho o cerco.

**(B)** Repita a amostra independente — 10 números, escolhidos por você, conferidos direto no
`material/FURTADO-1959.json`. Na rodada 6 você fez 10/10; quero saber se continua 10/10 com a ficha alterada.

**(C)** Confira **especificamente** os dez itens da lista acima contra o extrato. Se algum estiver errado, é mais
grave que os anteriores: eu mexi em número, não só em âncora.

```
(A) INSTRUMENTO_ENDURECIDO_ACEITA_O_QUE_NAO_DEVIA = NAO | SIM (qual caminho)
(B) AMOSTRA_INDEPENDENTE = <n de 10; divergências>
(C) OS_10_ITENS_DA_LISTA = CONFEREM | <qual não confere>
VEREDITO_CONFERENCIA_7 = PASS | PARTIAL | FAIL
```
