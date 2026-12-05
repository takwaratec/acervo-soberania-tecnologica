```text
(A) A_EXTRACAO_COBRE_TODAS_AS_ALEGACOES = NAO
(B) OS_11_DEFEITOS_CORRIGIDOS_BATEM = SIM
(C) O_TEXTO_DECLARA_SO_O_QUE_O_REGISTRO_MEDE = SIM
(D) VEREDITO_CONFERENCIA_16 = PARTIAL
```

**(A) Não.** A extração ainda deixa alegações de fora: os **20,2% e 31,7%** da lignina de Maia não entram na cláusula registrada da p. 593; **8 e 32 Mg/ha** não são classificados como números fortes na p. 596; e **53** de Maricato não é extraído como número conferido. No código, a cláusula é limitada aos 260 caracteres anteriores à citação e números fortes são filtrados por formato, o que explica essas lacunas ([instrumento](</Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/provar_citacoes_pagina.py:73>), [registro](</Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/PROVA_CITACOES.json>)).

**(B) Sim.** As correções de localização e conteúdo citadas batem com o texto das páginas registradas: inclusive os números do Atlas nas pp. 15, 52 e 56; Rolnik nas pp. 106 e 109; Maricato na p. 161; Joyce e Santos nas pp. 17, 94 e 95; Rodrigues na p. 4; Otoni e Villa nas pp. 1 e 10; e Maia nas pp. 593 e 596. Isso confirma as correções nas páginas, embora não torne completa a extração de alegações numéricas ([registro de páginas](</Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/PROVA_CITACOES.json>), [texto](</Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/ESTADO_DA_ARTE_SOBERANIA_SOCIAL.md:52>)).

**(C) Sim, nas declarações explícitas verificadas.** A afirmação de “nove números, nove conferidos” do Atlas corresponde aos nove números fortes registrados nas páginas citadas. A nota também distingue conferência numérica de sustentação interpretativa. A ressalva é que isso não prova cobertura completa de todas as alegações do texto.

**(D) PARTIAL.** A correção substantiva das páginas está alinhada, e `python3 conferir_pacote.py` retornou `rc=0`. Mas a prova **76/76** significa que os 76 pares de obra/página foram resolvidos; por si só, não demonstra que todos os números dessas alegações foram extraídos e conferidos. Não reexecutei os demais gates mencionados no foco. Os documentos de governança listados nas instruções não estão neste pacote de auditoria, então não pude consultá-los.