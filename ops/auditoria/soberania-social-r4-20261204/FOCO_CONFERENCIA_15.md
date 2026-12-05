# CONFERÊNCIA 15 — a prova agora confere o número na página, e ela achou 8 âncoras erradas

Rodada 14 deu **PARTIAL** com dois achados substantivos. Os dois eram razão e estão corrigidos. Antes:
`python3 conferir_pacote.py` (esperado `rc=0`).

## (A) O ponto de fundo: a prova não conferia o número

Você escreveu que «a prova registra p. 94 e p. 95 como existentes, mas seu trecho salvo não mostra os
percentuais; o próprio instrumento declara que não confere se o número citado está na página». Era exatamente
isso, e era a mesma falha que deixou passar a p. 99.

Agora `provar_citacoes_pagina.py` extrai os números da **cláusula que precede cada citação** e confere se eles
estão no texto daquela página. Número **forte** (com %, casa decimal ou milhar) que não está na página
**reprova**; inteiro solto vira aviso, porque pode ser endereço de página ou ano.

Medido: **46 números afirmados · 44 achados na própria página**.

Controle negativo `N5`: o 609.697 de volta na p. 14 → `rc=1`. A saída está no pacote.

## Os 8 defeitos que essa checagem achou

- **Ipea e FBSP**: 609.697 / 661.423 / 51.726 estão na **p. 15** — a p. 14 é a TABELA 2.2 por UF, sem o total
- **Rolnik**: 23,35 / 28,79 / 29,70 estão na **p. 106**, não na 107
- **Rolnik**: as 121 de 197 favelas estão na **p. 109**, e a fonte diz «tinham sido **urbanizadas**» — eu havia escrito «em processo de regularização». Corrigi também o conteúdo, não só a página
- **Maricato 2003**: 1.303 mortes e as 53 de 2003 estão na **p. 161**, não na 159
- **Joyce e Santos**: as 151 famílias estão na **p. 17**, não na 22
- **Rodrigues 2026**: os 55% e 88% estão na **Page 4 of 12**, não na 1
- **Otoni e Villa**: 87,5% na p. 10 e «sem supervisão técnica/patologias» na p. 1 (resumo) — as duas estavam trocadas
- e um erro de nome: «Otone» por **Otoni**

## (B) As saídas dos controles no pacote

`SAIDA_N4_PAGINA_REFERENCIAS.txt` (`rc=1`) e `SAIDA_N5_NUMERO_PAGINA_ERRADA.txt` (`rc=1`). O N4 anterior era
outro caso, como você apontou.

## (D) A contagem da nota

112 âncoras = **99 por página + 13 por linha**. O «85 + 3» era corrupção minha ao renumerar.

## O que eu peço

```
(A) A_PROVA_CONFERE_NUMERO_NA_PAGINA = SIM | NAO (o que falta)
(B) AS_8_ANCORAS_CORRIGIDAS_BATEM = SIM | NAO (qual não bate)
(C) O_N4_E_O_N5_PROVAM_AS_GUARDAS = SIM | NAO (por que)
(D) TEXTO_AFIRMA_MAIS_QUE_O_REGISTRO = NAO | SIM (onde)
VEREDITO_CONFERENCIA_15 = PASS | PARTIAL | FAIL
```

## Estado medido

116 fichas · 41 citáveis · 41 citadas · **112 âncoras** (99 de página, **75 pares obra/página provados com
número conferido na página**; 13 de linha) · 47 sem custódia declarada · 27 custodiadas sem âncora · 1 resenha.

Gates: portão `rc=0` · `conferir_numeros` `rc=0` · prova 75/75 · frontmatter 633 `.md`, Erros 0 · `mkdocs
--strict` `rc=0` · pacote `rc=0` · N4 `rc=1` · N5 `rc=1`.
