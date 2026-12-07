```
(A) INSTRUMENTO_ENDURECIDO_ACEITA_O_QUE_NAO_DEVIA = SIM
(B) AMOSTRA_INDEPENDENTE = 10 de 10; divergências: nenhuma
(C) OS_10_ITENS_DA_LISTA = NÃO CONFEREM integralmente
VEREDITO_CONFERENCIA_7 = FAIL
```

**(A) Sim.** Há caminhos concretos de falso aceite em [conferir_numeros.py](/Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/conferir_numeros.py:35):

- `NUM` não procura inteiros de um algarismo; por exemplo, `5` não é conferido. A comparação também remove vírgulas e pontos: `45,3` vira `453` e passa se a linha citada contiver `453`.
- A exceção `CALCULO` olha até 80 caracteres adiante. No bullet do Sul, ela dispensa tanto o `332%` declarado como cálculo quanto o **`127%`**, que Furtado afirma na linha 5497. A checagem reproduziu esse aceite indevido.
- O verificador expande intervalos sem limite; `6534–7502` vira 969 linhas. E frações são explicitamente ignoradas por `_referencia`, embora a ficha contenha uma fração possivelmente divergente.
- O resultado `rc=0` e os 699 números reportados não eliminam essas brechas: `127%` foi dispensado, não conferido.

**(B) Amostra independente:** conferi os valores diretamente no JSON: `0,8` (l. 4083), `1,3` (4084), `24` (4093), `40` (4112), `127` (5497), `3` (5498), `5,7` (5624), `1,9` (5722), `43` (7774) e `170 milhões` (9169). Todos aparecem nas linhas consultadas.

**(C) Divergências na ficha atual:**

- A afirmação de que `+332%` é “cálculo nosso” não confere com o extrato: Furtado aplica a taxa de 3% ao meio século e registra o resultado de 332% nas linhas 5500–5501. O número bate; a atribuição não.
- A faixa que a lista diz ter corrigido **continua** como `cf. l. 6534–7502` na ficha, linha 1111.
- Nessa mesma série, a ficha diz `13 13/16`, enquanto o JSON traz `1315/l6` na linha 6534 — aparentemente `13 15/16`. A diferença precisa ser resolvida; o verificador ignora a fração.

As demais correções numéricas citadas na lista conferem com as linhas indicadas no extrato, incluindo `43%` em 7773–7774, não `40%`. A faixa ainda presente, a divergência de atribuição e a fração sem conferência impedem PASS.