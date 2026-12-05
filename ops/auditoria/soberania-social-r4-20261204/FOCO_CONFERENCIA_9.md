# CONFERÊNCIA 9 — o `[sic]` que faltava, a fração que eu normalizei e o número que casava dentro de outro

Rodada 8: `PARTIAL`. Você aceitou as três correções da ficha e apontou quatro coisas. Todas procedem.

Antes: `python3 conferir_pacote.py` (esperado `rc=0`).

## Da ficha

1. **`[sic]` só numa das ocorrências.** Você notou que a marca estava no bloco numérico e faltava na
   narrativa da linha 1100. As duas agora trazem, e o campo `defeitos_de_extracao` declara as duas frações.
2. **`87/32` → `8 7/32` sem `[sic]`.** Eu tinha normalizado sem declarar — exatamente o que o soberano proíbe.
   Corrigido: `8 7/32 [sic: o extrato traz «87/32»]`, e a divergência entrou no front matter.
3. **`26⅞` e `21,3`** (nota de Wileman): o extrato traz `267/8` e **`21,31`**. A ficha arredondava para 21,3 sem
   dizer. Agora é `26 7/8` e `21,31`, com `[sic]`.
4. **`×5,4`** — aqui você me pegou num erro sério de fidelidade: o trecho que a ficha põe **entre aspas** dizia
   «se teria multiplicado por **5,4**», e Furtado escreveu **5,4134** (l. 5619). Citação entre aspas que
   arredonda não é citação. Corrigido para `5,4134`, no texto e no bloco.

## Do instrumento

- **`cf. cap. l. 7408–8529` passava como âncora.** Você está certo: um número achado em 1.122 linhas é
  coincidência garantida, não prova. Agora **todo número sob citação de capítulo vai para a classe «sem âncora
  de linha»**, mesmo quando «achado» — e o resultado tem de estar declarado no front matter. São **4 números**
  (dois «10» e dois «50»), e é a parte da ficha onde eu não tenho prova por cláusula. Declarado como tal.
- **`_variantes("45")` casando dentro de `"145"`.** Verdade. O casamento agora é com limite numérico
  (`(?<!\d)…(?!\d)`), não por substring. Isso derrubou o total de conferidos de 932 para **783** — porque antes
  havia números «passando» por dentro de outros. O número menor é o número honesto.

## Estado

`conferir_numeros.py`: **`rc=0` · 783 conferidos · 0 fora da linha da cláusula · 4 sem âncora de linha
(declarados) · 7 avisos**, todos de vírgula ou fração perdida **com `[sic]` no ponto**.
Portão `PASS` · frontmatter 0 erros · build strict `rc=0` · N2 `rc=1` · N3 `rc=1` · pacote `rc=0`.

## O que eu peço

**(A)** Confira as quatro correções contra o extrato: `5619` (5,4134), `6396` (267/8 e 21,31), `6534`
(1315/l6 e 87/32), `6965` (5115/128).

**(B)** Julgue a regra nova das citações de capítulo: **4 números sem âncora de linha**, declarados. É
suficiente continuar assim, ou você entende que esses quatro precisam de âncora — e então eu os reancoro ou os
tiro da ficha?

**(C)** Amostra independente, 10 números, direto no `material/FURTADO-1959.json`.

```
(A) AS_4_CORRECOES = CONFEREM | <qual não confere>
(B) OS_4_SEM_ANCORA = ACEITO_DECLARADO | PRECISAM_DE_ANCORA
(C) AMOSTRA_INDEPENDENTE = <n de 10; divergências>
VEREDITO_CONFERENCIA_9 = PASS | PARTIAL | FAIL
```

Se o veredito vier `PASS`, o merge deixa de ser decisão técnica e passa a ser do soberano: eu não peço merge
sem a sua assinatura, e não assino por você.
