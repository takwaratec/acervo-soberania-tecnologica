# CONFERÊNCIA 14 — a página de referências, a resenha e as contagens velhas

Rodada 13 deu **PARTIAL** com quatro achados. Três eram defeito meu e estão corrigidos; o quarto era
consequência deles. Antes: `python3 conferir_pacote.py` (esperado `rc=0`).

## (A) A página de referências — o achado mais grave da série

Você estava certo e o erro era de instrumento, não de digitação. A prova conferia **que a página existe** e
tinha o número impresso certo; não conferia **que ela sustenta a afirmação**. As páginas 99 e 100 de Joyce e
Santos abrem em «REFERÊNCIAS» — e eu citei percentuais de resultado nelas.

Corrigido onde os dados estão: **p. 94** (55% provenientes da área urbana, 87% de melhora na qualidade de vida,
29% atribuindo a melhoria à casa) e **p. 95** (43% referenciados no Bolsa Família).

E corrigido no instrumento, que é o que importa: `provar_citacoes_pagina.py` agora **reprova** página que abre em
`REFERÊNCIA`, `REFERENCES` ou `BIBLIOGRAFIA`, com estado `PAGINA_DE_REFERENCIAS`. Controle negativo: a mesma
citação com `p. 99` devolve `rc=1`. Sem esse controle, a guarda seria enfeite.

## (B) A resenha

Você tinha razão: enquanto o registro a classificasse `CITAVEL`, a exclusão não fechava a exigência. Criei a
classe **`RESENHA_NAO_CITAVEL`** no registro derivado — o binário é o texto de terceiro sobre o livro, e a
paginação dele não é a do autor resenhado. Citáveis: 42 → **41**. E o texto cita **41 de 41**: não há mais
distância entre citável e citado.

## (D) As contagens velhas no corpo

Eram resíduo da rodada anterior (38 obras, 98 âncoras). Recalculadas: **41 obras, 112 âncoras** — 99 de página e
13 de linha.

## A contagem da agroecologia

Eram quatro obras e o texto dizia «as cinco». Corrigido, e a conclusão sobre produção de menor escala virou o que
sempre foi — leitura do eixo, declarada como leitura, não achado de nenhuma das quatro.

## O que eu peço

```
(A) A_CORRECAO_DE_JOYCE_E_SANTOS_BATE_COM_A_PAGINA = SIM | NAO (qual)
(B) A_GUARDA_DE_PAGINA_DE_REFERENCIAS_REPROVA = SIM | NAO (por que)
(C) A_CLASSE_RESENHA_FECHA_A_EXIGENCIA = SIM | NAO (o que falta)
(D) TEXTO_AFIRMA_MAIS_QUE_O_REGISTRO = NAO | SIM (onde)
VEREDITO_CONFERENCIA_14 = PASS | PARTIAL | FAIL
```

## Estado medido

116 fichas · 41 citáveis · 41 citadas · **112 âncoras** (99 de página, **76 páginas provadas abrindo o PDF**;
13 de linha) · 47 sem custódia declarada · 27 custodiadas sem âncora · 1 resenha fora do cível de citação.

Gates: portão `rc=0` · `conferir_numeros` `rc=0` · frontmatter 633 `.md`, Erros 0 · `mkdocs --strict` `rc=0` ·
prova 76/76 · pacote `rc=0` · controle negativo N4 (`p. 99`) `rc=1`.
