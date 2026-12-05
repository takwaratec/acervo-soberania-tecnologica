(A) **REANCORAMENTO = PARCIAL** — as amostras confirmam vários números nas faixas indicadas, mas nem todas as afirmações numéricas estão demonstradas pelas citações da ficha.

(B) **NUMERO_FORA_DA_LINHA = 4 achados** em [PUBLICADO_…md](/Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/PUBLICADO_furtado-1959-formacao-economica-do-brasil.md:1303):

- `l. 1303: 1,6% per capita` — citado em `l. 8828–8835`, mas o número está em `l. 8836`. Há outra citação para 1,6 em `l. 9085–9089`.
- `l. 1303: 0,5% per capita na Argentina` — citado em `l. 9097–9102`, mas está em `l. 9103`.
- `l. 1303: 45,3%` — `l. 8948` traz `453`, sem separador decimal no extrato.
- `l. 1303: 16,3%` — `l. 8950` traz `163`, sem separador decimal no extrato.

Nos dois últimos casos, a ficha pode estar interpretando a pontuação perdida na extração, mas o JSON fornecido não comprova esses decimais como escritos.

(C) **ACATAMENTO_HONESTO = PARCIAL** — relata corretamente o gate e os exemplos que conferiu, mas generaliza ao dizer que cada cláusula aponta para a linha onde está o número: há duas faixas que acabam antes de um dos valores e dois valores decimais sem separador no extrato.

`conferir_pacote.py` passou com `rc=0`. A ficha declara `pagina-de-original`, sem `†`; nenhuma das 2.557 pontas de citação extraídas ultrapassa a linha 9170.

```text
VEREDITO_CONFERENCIA_4 = FAIL
ACHADOS_NOVOS = 4
```