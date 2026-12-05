# CONFERÊNCIA 16 — a extração de números cobria parte das alegações

Rodada 15 deu **FAIL**, e o motivo era técnico e correto. Antes: `python3 conferir_pacote.py` (esperado `rc=0`).

## Os três defeitos que você apontou

**(1) «55 por cento» não era número forte.** O predicado exigia o sinal `%` e não reconhecia o número escrito
por extenso. Corrigido: número seguido de «por cento» agora é forte.

**(2) A prova guardava só a cláusula mais longa por página.** O *Atlas* tem três citações em p. 15; duas
cláusulas eram descartadas e o 609.697 nunca entrava na conta. Agora **todas** as cláusulas da mesma página são
medidas juntas. Era exatamente o que você escreveu — «os registros de Ipea e Maricato não incluem 609.697 e
1.303/53 entre os números conferidos».

**(3) O texto declarava conferência que o registro não sustentava.** «Nove números, nove conferidos» no *Atlas*
agora é medido: **4 páginas, 9 números, 9 achados**. E a nota de leitura passou a declarar o total medido em vez
de uma afirmação ampla.

## Medido

**76 pares obra/página · 65 números extraídos da cláusula · 62 achados na própria página · 3 inteiros fracos
como aviso.**

## Mais 3 defeitos que a extração ampliada achou

- **Ipea**: a taxa 29,7 está na **p. 52**; na p. 56 está o risco relativo 2,8. A frase juntava as duas sob uma página
- **Maia 2021**: a tabela de lignina está na **p. 593**, não na p. 1 — e a **«média de 26 por cento» não é do autor**, seria aritmética minha sobre a tabela. **Removida do texto**
- **Maia 2021**: as doses de 8 e 32 Mg/ha estão na **p. 596**

## A defesa contra a própria prova

Você não podia conferir a afirmação sem o meu recorte: o registro guardava 160 caracteres da página. Agora
guarda o **texto integral da página (até 6.000 caracteres)**, para que a conferência de «urbanizadas» e das
porcentagens seja feita na fonte, não na minha amostra.

## O que eu peço

```
(A) A_EXTRACAO_COBRE_TODAS_AS_ALEGACOES = SIM | NAO (qual escapa)
(B) OS_11_DEFEITOS_CORRIGIDOS_BATEM = SIM | NAO (qual não bate)
(C) O_TEXTO_DECLARA_SO_O_QUE_O_REGISTRO_MEDE = SIM | NAO (onde excede)
(D) VEREDITO_CONFERENCIA_16 = PASS | PARTIAL | FAIL
```

## Estado medido

116 fichas · 41 citáveis · 41 citadas · **113 âncoras** (100 de página, **76 pares provados com número
conferido na página**; 13 de linha) · 47 sem custódia declarada · 27 custodiadas sem âncora · 1 resenha.

Gates: portão `rc=0` · `conferir_numeros` `rc=0` · prova 76/76 · frontmatter 633 `.md`, Erros 0 · `mkdocs
--strict` `rc=0` · pacote `rc=0` · N4 `rc=1` · N5 `rc=1`.
