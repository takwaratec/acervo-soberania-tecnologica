---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Parecer Teco — v13 do estado da arte Soberania Social, rodada R13"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-20
---

VEREDITO: CORRIGIR_ANTES

V1 = OK — A abertura declara a destinação ao Almanakê Aquara e à regulamentação da Lei nº 12.484/2011, inclusive a ausência do decreto, e diz que o texto é porta de entrada para o corpus ([v13.md](/tmp/teco-v13/repo-cong13/docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md:27)). Darcy: a cronologia citada registra o planejamento em 1959 e a reitoria em 1961; as fichas da UnB o chamam de fundador e registram a posse em 1962 ([v13.md](/tmp/teco-v13/repo-cong13/docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md:43), [ficha UnB Notícias](/tmp/teco-v13/repo-cong13/docs/analyses/soberania-social/ficha-unb-darcy-ribeiro-noticia.md:25)). Morin, os sete saberes e a morte em 29/05/2026 aparecem na linha 53; o texto o declara inspirador, não fonte de dados.

V2 = PROBLEMA — A linha 53 apresenta os sete saberes como vindos da obra de Morin. Mas a fonte indicada, o caderno 07, diz que os termos “dialogam” com a obra e que não são equivalência formulada por Morin ([caderno 07](/tmp/teco-v13/repo-cong13/docs/analyses/visao-do-autor/caderno-07-ciclo-fechado-crise-planetaria.md:203)). Essa formulação ainda atribui à obra uma correspondência que a fonte citada limita expressamente. A bibliografia permanece com 53 entradas, idêntica à v12, mas isso não sana a atribuição.

V3 = OK — O HTML reproduz o Markdown: gerei a saída com o script indicado e comparei os arquivos, que são idênticos. O SHA-256 do HTML é `1a71fd53918e4603db30b976f467ad0554d3aef359c212323be1bc0ccbaaf4e3`; não há recursos externos carregados. O índice aponta v13 como corrente e v12 como anterior ([index.md](/tmp/teco-v13/repo-cong13/docs/analyses/soberania-social/index.md:21)). O ZIP tem SHA-256 `d75cb91e298c5b30d40514ac6b8b1adf3cb32388180d698129bc5fdb091e54ba`.

V4 = OK — A bibliografia tem 53 entradas e é idêntica à da v12; a v12 continua presente. A abertura e a seção “O corpus e a regulamentação da Lei do Bambu” estão no texto ([v13.md](/tmp/teco-v13/repo-cong13/docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md:247)).

V5 = OK — Nas passagens acrescentadas não encontrei travessão; os dois-pontos estão usados para introduzir explicações e enumerações. Darcy e Morin aparecem com qualificação autoral, e o texto identifica o autor e o leitor leigo na linha 33.

**ACHADOS NOVOS**

- [v13.md](/tmp/teco-v13/repo-cong13/docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md:53): “de onde vêm os sete saberes” atribui diretamente à obra a lista apresentada. O caderno citado na própria linha limita a relação a diálogo e nega que a correspondência seja formulação de Morin. Ajustar a redação para deixar explícito que a lista é uma leitura do autor.

**NAO_CONSEGUI_CONFERIR**

- Não conferi o histórico Git nem a relação com a main de 20/12/2026: esta cópia não tem `.git` nem remoto, conforme o escopo informado.
- Não recontei a custódia no Drive, conforme solicitado.

**LIMITE_ACEITO_POR_CORTESIA**

- Aceitei sem confirmação independente a custódia externa das capturas e os hashes privados, como pedido no brief.
- Aceitei como reproduzível o resultado do gerador observado nesta cópia; a comparação direta confirmou que o HTML publicado corresponde à saída gerada.