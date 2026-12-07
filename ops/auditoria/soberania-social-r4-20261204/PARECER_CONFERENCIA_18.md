(A) A_EXTRACAO_COBRE_TODAS_AS_ALEGACOES = NAO — escapa «cem mil»: o extrator não reconhece cardinal + escala. Na prova de Ipea e FBSP, p. 13, «cem mil» aparece em `numeros_achados`, mas não em `numeros_na_clausula` ([conferir_numeros.py](/Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/conferir_numeros.py:71), [PROVA_CITACOES.json](/Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/PROVA_CITACOES.json)).

(B) A_SOMA_DA_NOTA_FECHA = SIM — 100 + 13 = 113.

(C) O_TEXTO_DECLARA_SO_O_QUE_O_REGISTRO_MEDE = NAO — a nota diz que «cem mil» foi extraído e conferido, mas o registro o contabiliza como achado sem extraí-lo como número da cláusula. Por isso, 139 extraídos + 119 achados + 21 não achados não fecha: há 140 entradas entre achados e não achados.

(D) VEREDITO_CONFERENCIA_18 = PARTIAL — `conferir_pacote.py` e `conferir_numeros.py` retornaram `rc=0`, mas isso não valida a cobertura de «cem mil» nem a contagem declarada.