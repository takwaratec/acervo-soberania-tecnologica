```text
(A) A_EXTRACAO_COBRE_TODAS_AS_ALEGACOES = NAO
(B) OS_12_DEFEITOS_CORRIGIDOS_BATEM = SIM
(C) O_TEXTO_DECLARA_SO_O_QUE_O_REGISTRO_MEDE = NAO
(D) VEREDITO_CONFERENCIA_17 = PARTIAL
```

**(A) Não, se “todas as alegações” inclui números escritos por extenso.** O extrator reconhece algarismos (`NUM = re.compile(r"\d[\d.,]*\d|\d")`), mas não converte palavras em números. Por exemplo, na p. 13 do Atlas, a cláusula inclui “por **cem mil** habitantes”, mas o registro só traz `28,9` e `21,7`. Os três casos novos, porém, aparecem no JSON: Maia p. 593 (`20,2`, `31,7`), Maia p. 596 (`8`, `32`) e Maricato p. 161 (`60`, `75`, `1.303`, `53`). [Extrator](</Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/provar_citacoes_pagina.py:35>) · [Registro](</Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/PROVA_CITACOES.json>)

**(B) Sim.** Os três casos novos e a âncora corrigida de Rolnik batem com os trechos de página registrados: a p. 101 contém o método de 1997–98 e os 20 mil habitantes. Assim, a correção nova se soma às 11 da rodada anterior. Isso confirma as localizações e números listados, não a fidelidade interpretativa de cada frase. [Prova das páginas](</Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/PROVA_CITACOES.json>)

**(C) Não.** A nota de leitura diz “113 âncoras — 99 por página [...] e 13 por linha”; essas parcelas somam 112 e contradizem a contagem de 100 âncoras por página no estado informado. O total 139/118/21 confere com os campos do JSON, mas a nota ainda precisa corrigir essa divergência. [Nota de leitura](</Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/ESTADO_DA_ARTE_SOBERANIA_SOCIAL.md:466>) · [Registro numérico](</Users/fabiotakwara/.hermes/cache/scratch/soberania-social-r4/ops/auditoria/soberania-social-r4-20261204/material/PROVA_CITACOES.json>)

**Veredito: PARTIAL.** Conferi os arquivos e as contagens do registro em modo somente leitura; não reexecutei os gates.