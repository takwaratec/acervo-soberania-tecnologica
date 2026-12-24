---
schema: ACERVO_PARECER_AUDITORIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Parecer Teco — auditoria adversarial do corpus TRATAMENTOS-NATURAIS, rodada 2"
frente: TRATAMENTOS-NATURAIS
gaveta: tratamentos-naturais
auditor: Teco (codex gpt-6-luna, read-only)
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
data: 2026-12-20
---

VEREDITO: FAIL

ACHADOS:

1. **A1/A2/A5 — contagem e atualização ainda se contradizem.** O índice, em `MATERIAL/gaveta/index.md`, tem o título **“Fichas — 18”**, embora o mesmo parágrafo diga “estado atual **19 fichas**” e a lista inclua a ficha da IN 103. Na conferência, `MATERIAL/gaveta/CONFERENCIA_FONTES_ADICIONAIS_20261220.md`, os itens 2b e 3 registram corretamente a atualização posterior, mas o item 6 ainda diz que a IN “continua não custodiada” e que “as 18 fichas estão em `em-revisao-documental`”. O total atual e a custódia da IN, portanto, não estão descritos de forma consistente em todos os trechos.

2. **A3 — limite temporal da IN explícito, com uma ressalva editorial.** A ficha `MATERIAL/gaveta/anvisa-2021-in103-relacao-ingredientes-ativos-preservativos-madeira.md` declara que alterações posteriores — listadas até a IN 459/2026 — não foram incorporadas, e distingue a reprodução de terceiro do PDF certificado do DOU. Isso explica o escopo temporal com clareza suficiente. A síntese e o título, porém, destacam a lista de ativos como aprovada sem repetir ali a data de referência; o limite está na ficha, mas a conferência deve conservar essa distinção ao citar a lista.

3. **A4 — acatado.** A ficha de Valentim atribui a interpretação aos autores, identifica o estudo como observacional e diz que não prova causalidade. A formulação corrigida resolve a tensão apontada na rodada anterior.

4. **A7/A9 — lacunas declaradas, mas uma frase da leitura ultrapassa o que o corpus demonstra.** Índice e conferência nomeiam ramos sem ficha, incluindo Imperveg/catalisador, poliol 100% vegetal, caule de banana como preservante, pirolenhoso nesta gaveta e aditivo no vapor saturado. Porém `MATERIAL/gaveta/LEITURA_estado-da-arte-tratamentos-naturais.md`, Parte 5, afirma: **“É um estudo que a literatura não tem”**. Isso contradiz o próprio texto, que depois limita o resultado às fontes consultadas e diz que não autoriza afirmar ineditismo. A frase precisa ser lida como conclusão não demonstrada; o material não sustenta esse superlativo.

5. **Q2 — links do índice.** O link ao HTML da leitura, corrigido desde R1, tem arquivo correspondente. Os links internos às fichas e documentos listados também têm alvos na gaveta. Os dois links para `../bambu-tratamento/README.md` e `../bambu-tratamento-sustentavel/README.md` apontam para gavetas externas ao material fornecido; não dá para verificar seus alvos nesta entrega. Não os classifico como quebrados sem o checkout que as contenha.

NAO_PROVA: A reauditoria não prova que as lacunas nomeadas correspondam a inexistência de estudos ou produtos, nem que o método de vapor saturado com aditivo seja inédito. Não autentica a IN 103 perante o PDF certificado do DOU, não determina a vigência consolidada de sua tabela nem valida a extensão da norma ao bambu. Também não transforma as fontes em homologação: as fichas permanecem em revisão documental, e a extração automática — incluindo o OCR ruim de Priadi — limita o que se pode confirmar independentemente.