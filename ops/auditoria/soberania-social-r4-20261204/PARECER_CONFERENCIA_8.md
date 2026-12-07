```text
(A) AS_3_CORRECOES = NÃO CONFEREM | a forma 13 15/16 está correta, mas falta [sic] na ocorrência narrativa da linha 1100; na linha 1113, a marca aparece.
(B) AINDA_HA_FALSO_ACEITE = SIM (a citação “cap. l. 7408–8529” evita o limite de 60 linhas e é processada como uma única faixa; além disso, a busca por substring permite, por exemplo, aceitar 45 dentro de 145)
(C) AMOSTRA_INDEPENDENTE = 10 de 10; divergências: 0
VEREDITO_CONFERENCIA_8 = PARTIAL
```

**Evidências.** As correções da faixa e do `332%` conferem: a ficha usa `6534–6536`, e o extrato afirma nas linhas 5499–5501 que aplicar 3% ao meio século resulta em crescimento de 332%. A fração `13 15/16` também corresponde à leitura de `1315/l6`, mas a ocorrência narrativa não traz o `[sic]` que consta no bloco numérico. Além disso, a ficha normaliza `87/32` para `8 7/32` sem `[sic]` e não declara essa divergência no front matter.

Na amostra, conferi diretamente no extrato `25`, `30`, `33`, `60`, `14` e `8` nas linhas 7386–7391; e `1934`, `50`, `1929` e `10` nas linhas 7415–7419. Os quatro últimos pertencem ao bloco numérico associado à citação de capítulo.

O instrumento não reporta as citações de capítulo como classe separada no código examinado: `cf. cap. l. 7408–8529` passa pelo processamento normal, sem aviso de faixa longa. Assim, um número encontrado em qualquer ponto do capítulo pode passar como se estivesse sustentado pela cláusula. Também há uma brecha de limite numérico: `_variantes("45")` contém `"45"`, e a verificação por substring aceita essa forma dentro de `"145"`.

`python3 conferir_pacote.py` retornou `rc=0`; `conferir_numeros.py` retornou `rc=0`, com 932 números e seis avisos de vírgula perdida marcada com `[sic]`. Os arquivos de governança obrigatórios indicados no `AGENTS.md` fornecido não foram encontrados nesta árvore; portanto, não pude conferir esses documentos.