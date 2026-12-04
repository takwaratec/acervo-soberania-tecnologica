```text
(A) FRASE_DE_METODO = AFIRMA_MAIS — “as divergências de digitalização estão marcadas com [sic] no ponto”
(B) VEREDITO_CONFERENCIA_10 = PARTIAL
```

A contagem **783 conferidos, 0 fora das linhas citadas** e a classe separada de **4 números sem âncora** aparecem na saída. O limite de escopo também é sustentado pelo script: ele verifica a presença de números nas linhas da citação, não a interpretação do parágrafo. A ficha declara os 10 casos de citação de capítulo; a saída, por si só, informa os 4 números, não a contagem de citações. ([SAIDA_NUMEROS.txt](/Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/SAIDA_NUMEROS.txt:1), [conferir_numeros.py](/Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/conferir_numeros.py:5), [ficha de Furtado](/Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/PUBLICADO_furtado-1959-formacao-economica-do-brasil.md:11))

A ressalva é a afirmação sobre `[sic]`: a própria ficha lista casos de vírgula decimal representada por ponto — como `12.1` por `12,1` —, mas esses pontos do corpo não trazem marca `[sic]`. O script aceita variações de ponto e vírgula como equivalentes, sem gerar aviso para elas. Portanto, a contagem e os limites estão sustentados, mas a frase de que **as divergências estão marcadas no ponto** afirma mais do que o registro mostra. ([ficha de Furtado](/Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/PUBLICADO_furtado-1959-formacao-economica-do-brasil.md:23), [script](/Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/conferir_numeros.py:65))

`python3 conferir_pacote.py` retornou `rc=0`: o pacote confere. Este parecer é sobre o registro; não decide merge nem homologa o conteúdo.

Nota de escopo: os arquivos de governança central listados nas instruções não estão neste checkout; usei as regras fornecidas na solicitação e os artefatos disponíveis no pacote.