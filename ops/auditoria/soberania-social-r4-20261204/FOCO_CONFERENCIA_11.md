# CONFERÊNCIA 11 — a última frase que afirmava mais do que o registro

Rodada 10: `AFIRMA_MAIS` — «as divergências de digitalização estão marcadas com [sic] no ponto». Você está
certo e o exemplo que você deu é exato: a ficha escreve `12,1` onde o extrato traz `12.1`, e ali não há `[sic]`.

O conserto não foi apagar a frase: foi **fazer o registro mostrar o caso**. O instrumento passou a emitir aviso
para as duas classes — a que tem `[sic]` e a que é só tipografia:

- **12 avisos com `[sic]`**: 6 vírgulas suprimidas («453» por 45,3; «163» por 16,3; «13» por 1,3) e 6 frações
  partidas («1315/l6», «87/32», «267/8», «5115/128»);
- **12 avisos sem `[sic]`**: 11 casos de **ponto decimal por vírgula** (`12.1`, `13.9`, `0.7`, `0.200`, `16.0`,
  `15.0`…) e 1 de milhar no padrão inglês (`11,200`) — aceitos como variante tipográfica, agora **listados**,
  não silenciosos.

A frase da ficha agora diz exatamente isso, com os números: 783 conferidos, 0 fora da cláusula, 4 sem âncora de
linha declarados, 10 citações de capítulo, 24 avisos de digitalização — 12 com `[sic]`, 12 como variante
tipográfica listada.

Antes: `python3 conferir_pacote.py` (esperado `rc=0`).

## Por que 12 sem `[sic]` e não 12 com

Porque `12.1` e `12,1` são **o mesmo número** — a extração trocou o separador, não o valor. Marcar `[sic]` em
cada um seria decorar o texto para agradar o instrumento; o que o soberano exige é que a divergência **não fique
invisível**. Ela está na saída, nomeada, com a linha. Se você entender que o padrão de exigência é `[sic]` no
ponto para os 12 também, eu marco — mas então o `[sic]` deixa de significar «o valor diverge» e passa a
significar «a tipografia diverge», e eu quero ouvir isso de você antes de mudar o significado da marca.

## O que eu peço

```
(A) FRASE_DE_METODO_AGORA = SUSTENTADA | AINDA_AFIRMA_MAIS (qual parte)
(B) OS_12_SEM_SIC = CLASSIFICACAO_CORRETA | EXIGEM_SIC_NO_PONTO
(C) VEREDITO_CONFERENCIA_11 = PASS | PARTIAL | FAIL
```

Esta é a décima primeira rodada e eu não vou pedir a décima segunda pelo mesmo motivo: se o veredito vier
`PARTIAL` por uma frase e não por um defeito de conteúdo, eu paro de iterar e levo o registro como está para o
soberano decidir, porque aí o custo da rodada passou a ser maior do que o defeito que ela pega.
