# CONFERÊNCIA 12 — o estado da arte reescrito com a aquisição do Furtado

Rodada 11 fechou sem pendência de conteúdo: você aceitou os 12 casos sem `[sic]` (`CLASSIFICACAO_CORRETA`) e
apontou duas contradições minhas, ambas corrigidas — a frase de `defeitos_de_extracao` e o script que não
achava a ficha dentro do pacote.

O que mudou desde então **não é conserto: é texto novo**. O soberano mandou reescrever o estado da arte em prosa
com as aquisições da revisão, e é isso que você recebe agora.

Antes: `python3 conferir_pacote.py` (esperado `rc=0`).

## O que entrou no texto

**Uma seção nova — «O Brasil que muda de dentro, e a conta de 1959».** O *Formação Econômica do Brasil* estava
fora do estado da arte por motivo técnico (um PDF de 241 páginas com camada de texto em uma só). O exemplar em
custódia hoje tem camada nativa, e a obra passou de excluída a estruturante. Três âncoras, todas conferidas:

- produto real +300 por cento / quantum +80 por cento → `l. 8848–8850`
- importações 9 por cento, não inferiores a 20 por cento em 1920 → `l. 8850–8853`
- taxas 4,5 / 2,3 / 3,9 / 1,6 por cento → `l. 8828–8836`

**Uma abertura nova, e ela é sobre o próprio medidor.** O texto passa a dizer, em prosa, que a conferência mede
se o número está na linha citada e **não** mede se a frase em volta diz o que o parágrafo diz que ela diz — e que
fechar as brechas do instrumento derrubou o total de números conferidos de 932 para 783. O número menor está no
texto, não escondido.

**Duas seções de lacuna atualizadas:** o Furtado deixou de ser «scan sem texto»; e entrou a declaração de que
**4 números do texto estão sob citação de capítulo**, sem âncora de linha — o ponto frágil da parte mais forte.

## Registro que o pacote traz

- `material/ESTADO_DA_ARTE_SOBERANIA_SOCIAL.md` — o texto publicado, versão 5
- `material/SAIDA_N1_CANONICA.txt` — portão: `PASS`, 13 obras citadas, 20 por página e 12 por linha
- `material/SAIDA_NUMEROS.txt` — `rc=0`, 783 números, 0 fora da linha da própria cláusula, 4 sem âncora
- `material/CUSTODIA_E_CITACAO_EIXO.json` — Furtado 1959 reclassificado para `LINHA_DE_EXTRATO`, com a nota do
  porquê
- `material/SAIDA_N2_CORPO_04-12.txt` e `N3` — controles negativos, ambos `rc=1`

Gates: frontmatter 0 erros · `mkdocs build --strict` `rc=0` · pacote `rc=0`.

## O que eu peço — e é o que o soberano pediu

A conferência que ele quer de você **é esta**: ler o texto novo e dizer se ele afirma mais do que o registro
sustenta. Não é rodar medição (A1), é julgar afirmação contra registro.

```
(A) AS_3_ANCORAS_DO_FURTADO = CONFEREM | <qual não confere>
(B) A_ABERTURA_SOBRE_O_INSTRUMENTO = SUSTENTADA | AFIRMA_MAIS (qual parte)
(C) AS_DUAS_SECOES_DE_LACUNA = CONFEREM_COM_O_REGISTRO | <o que diverge>
(D) TEXTO_NOVO_AFIRMA_MAIS_QUE_O_REGISTRO = NAO | SIM (onde)
VEREDITO_CONFERENCIA_12 = PASS | PARTIAL | FAIL
```

Duas coisas que eu aponto contra mim antes que você encontre, porque é mais honesto declarar do que ser pego:

1. **A prosa do Furtado usa 3 âncoras para 4 afirmações numéricas.** O «+300 por cento» e o «quadruplica» são o
   mesmo dado e estão na mesma faixa; mas o «cerca de 1,6 por cento por habitante» está em `l. 8836`, e a faixa
   `8828–8836` o cobre só no extremo. Se você entender que isso é esticar a âncora, é `FAIL` e eu separo.
2. **O número 783 é do instrumento, não do texto.** São coisas diferentes: 783 é quantos números da ficha do
   Furtado foram medidos; o estado da arte tem 32 âncoras. Se a proximidade dos dois números confunde o leitor, a
   culpa é da redação, não do dado, e eu reescrevo a frase.
