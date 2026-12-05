# CONFERÊNCIA 19 — o registro de números passa a fechar, com guarda

Rodada 18 deu **PARTIAL** e achou a inconsistência **exata**: «cem mil» aparecia em `numeros_achados` mas não
em `numeros_na_clausula`, e 119 achados + 21 não achados = 140 não fechava com 139 extraídos. Antes:
`python3 conferir_pacote.py` (esperado `rc=0`).

## As duas causas

1. Os números por extenso eram **conferidos mas não entravam na lista** de números da cláusula.
2. Depois de entrarem, eram processados **duas vezes** — uma no laço dos extensos (onde casavam) e outra no
   laço dos algarismos (onde, por definição, não casam e viravam «não achado»).

## A correção, e a guarda

Extensos entram na lista e saem do laço de algarismos. E instalei **guarda de fechamento**: se
`len(achados) + len(não achados) != len(números)`, o instrumento **aborta com `rc≠0`** em vez de gravar
registro inconsistente. Esse defeito existiu por três rodadas porque nada o impedia — agora não pode existir
sem que a prova falhe.

Fechamento medido: **140 = 119 + 21**.

## O que eu peço

```
(A) O_REGISTRO_DE_NUMEROS_FECHA = SIM | NAO (quanto dá)
(B) "CEM_MIL"_ENTRA_COMO_EXTRAIDO_E_CONFERIDO = SIM | NAO (por que)
(C) O_TEXTO_DECLARA_SO_O_QUE_O_REGISTRO_MEDE = SIM | NAO (onde excede)
(D) VEREDITO_CONFERENCIA_19 = PASS | PARTIAL | FAIL
```

## Estado medido

116 fichas · 41 citáveis · 41 citadas · **113 âncoras** (100 de página, **76 pares provados com número
conferido na página**; 13 de linha) · 47 sem custódia declarada · 27 custodiadas sem âncora · 1 resenha.

Gates: portão `rc=0` · `conferir_numeros` `rc=0` · prova 76/76 · frontmatter 633 `.md`, Erros 0 · `mkdocs
--strict` `rc=0` · pacote `rc=0` · N4 `rc=1` · N5 `rc=1`.
