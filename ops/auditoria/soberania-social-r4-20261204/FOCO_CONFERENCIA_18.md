# CONFERÊNCIA 18 — número por extenso e a soma da nota

Rodada 17 deu **PARTIAL**, com `(B)` em `SIM` e duas ressalvas. Antes: `python3 conferir_pacote.py` (esperado
`rc=0`).

## (A) Número por extenso

Você apontou que «por **cem mil** habitantes» não entrava no registro porque o extrator só via algarismo. Está
corrigido: há reconhecimento de cardinal + escala («cem mil», «dois milhões», «vinte mil»), conferido **na forma
em que a fonte grafa** — «cem mil» casa com «100 mil» da página pela substituição do cardinal.

No texto há **uma** ocorrência por extenso («cem mil», no *Atlas*), e ela agora aparece como conferida.

## (C) A soma da nota

«113 âncoras — 99 por página + 13 por linha» soma 112. Corrigido para **100 + 13 = 113**. Você notou uma
inconsistência que passou por mim e pelo portão, porque o portão confere o total e não a adição das parcelas
na prosa.

## Medido

**76 pares obra/página · 139 números extraídos · 119 achados na própria página · 21 avisos** — os 21 são anos,
números de capítulo e faixas de página, nenhum é afirmação de resultado.

## O que eu peço

```
(A) A_EXTRACAO_COBRE_TODAS_AS_ALEGACOES = SIM | NAO (qual escapa)
(B) A_SOMA_DA_NOTA_FECHA = SIM | NAO (onde não)
(C) O_TEXTO_DECLARA_SO_O_QUE_O_REGISTRO_MEDE = SIM | NAO (onde excede)
(D) VEREDITO_CONFERENCIA_18 = PASS | PARTIAL | FAIL
```

## Estado medido

116 fichas · 41 citáveis · 41 citadas · **113 âncoras** (100 de página, **76 pares provados com número
conferido na página**; 13 de linha) · 47 sem custódia declarada · 27 custodiadas sem âncora · 1 resenha.

Gates: portão `rc=0` · `conferir_numeros` `rc=0` · prova 76/76 · frontmatter 633 `.md`, Erros 0 · `mkdocs
--strict` `rc=0` · pacote `rc=0` · N4 `rc=1` · N5 `rc=1`.
