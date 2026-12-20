---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Parecer Teco — v13 do estado da arte Soberania Social, rodada R10"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-20
---

VEREDITO: CORRIGIR_ANTES

V1 = PROBLEMA — Atende ao enquadramento editorial e inclui os elementos pedidos, mas a apresentação de Darcy mistura duas datas para o início do primeiro reitorado: a cronologia da Fundação Darcy Ribeiro registra “1961: primeiro reitor” e a ficha da UnB Notícias situa o início em 5 de janeiro de 1962; v13, linha 43. A fonte jornalística da UnB também é descrita na ficha como homenagem com voz construída, não documento de nomeação: [ficha-unb-darcy-ribeiro-noticia.md](/private/tmp/teco-v13/repo-cong10/docs/analyses/soberania-social/ficha-unb-darcy-ribeiro-noticia.md:44).

V2 = PROBLEMA — As alegações principais novas têm fontes na cópia, mas a frase “a política pública que trata cada parte isolada produz resultado que contradiz a própria lei” é categórica e não vem demonstrada pela fonte de Morin, que registra a morte e o vínculo com a teoria da complexidade, nem pelo caderno 07, que faz uma correspondência autoral entre os sete saberes e a coleção; v13, linha 29; [ficha-morin-unicamp-obito.md](/private/tmp/teco-v13/repo-cong10/docs/analyses/soberania-social/ficha-morin-unicamp-obito.md:24), [caderno 07](/private/tmp/teco-v13/repo-cong10/docs/analyses/visao-do-autor/caderno-07-ciclo-fechado-crise-planetaria.md:205). A ideia pode permanecer como interpretação autoral, mas precisa estar claramente qualificada como tal.

V3 = PROBLEMA — Markdown e HTML têm os hashes e tamanhos declarados no brief; o ZIP tem 34.769 bytes, mas seu SHA-256 calculado é `dbdb079167a6787a44ca01e570c409320d50c801fc5c069b34709043cc68b339`, diferente do declarado `e6cbb771ebb8837b93bd3a99379a43e33fa01666eed1849dfd4b2037fa5ab6df`. Gere HTML a partir do Markdown: o resultado é byte a byte igual ao HTML versionado, SHA-256 `4b305b0d34001e9adf1cad7eda7bd57bf9a0995921f7b350145d85c79b7137d3`, mas não coincide com o hash de saída indicado no item (`8f473cd9…`). O HTML não declara recurso externo; [index.md](/private/tmp/teco-v13/repo-cong10/docs/analyses/soberania-social/index.md:18) aponta v13 como corrente e v12 como anterior.

V4 = OK — A bibliografia numerada termina em [53], e a v12 continua listada como versão anterior no índice. A abertura identifica a destinação e mantém a tese, a linhagem e a distinção entre síntese curatorial e encerramento autoral; v13, linhas 19–29 e 247–253.

V5 = PROBLEMA — No trecho novo não encontrei travessão. Há, porém, qualificações separadas por ponto e vírgula e uma frase de leitura difícil sobre Darcy: “é o primeiro reitor desde 5 de janeiro de 1962”; v13, linha 43. A abertura também diz que o leitor “não é especialista” como fato, embora não haja evidência na cópia para caracterizar o leitor; v13, linha 33.

**ACHADOS NOVOS**

- `docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md:43` — a cronologia da Fundação Darcy Ribeiro, reproduzida em `biografias-dos-autores-fontes.md:28`, dá 1961 como ano em que Darcy foi primeiro reitor; a ficha da UnB Notícias dá 5 de janeiro de 1962 como início do período de reitoria (`ficha-unb-darcy-ribeiro-noticia.md:39`). A redação de v13 apresenta os dois marcos sem explicar a diferença.
- Artefato `ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.zip` — SHA-256 local diverge do hash fornecido no brief.
- `ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.html` — a reprodução do gerador confere byte a byte com o HTML versionado, mas o hash obtido não coincide com o prefixo de hash indicado no item V3.
- `ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md:29` — a afirmação causal sobre políticas públicas isoladas contradizerem a lei não está sustentada pelas fontes novas citadas; precisa ser assumida explicitamente como interpretação do autor ou delimitada.

**NAO_CONSEGUI_CONFERIR**

- Não conferi o histórico remoto, o Drive nem a cópia de referência da main: esta cópia não tem `.git` nem remoto, conforme limite informado.
- Não confirmei se os 53 itens bibliográficos são idênticos à v12 por comparação integral; limitei a leitura à numeração e à afirmação do índice.
- O valor integral esperado do SHA-256 de saída do gerador não foi fornecido, apenas o prefixo `8f473cd9…`; o hash medido do resultado reproduzível foi `4b305b0d…`.

**LIMITE_ACEITO_POR_CORTESIA**

- Aceitei sem confirmação independente a custódia externa dos HTML originais, a conferência dos hashes no Drive e a declaração de que a v13 entra como PR novo sobre a main de 20/12/2026.
- Aceitei como fonte da situação “sem decreto” o estado da arte da gaveta de regulamentação do bambu, conforme escopo pedido; não auditei o corpus dessa gaveta além do trecho citado.