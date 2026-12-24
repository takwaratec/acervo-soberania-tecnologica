---
schema: ACERVO_PARECER_AUDITORIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Parecer Teco — auditoria adversarial do corpus TRATAMENTOS-NATURAIS, rodada 1"
frente: TRATAMENTOS-NATURAIS
gaveta: tratamentos-naturais
auditor: Teco (codex gpt-6-luna, read-only)
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
data: 2026-12-20
---

VEREDITO: FAIL

ACHADOS:

1. **`MATERIAL/gaveta/index.md` — link quebrado.** O índice aponta para `LEITURA_estado-da-arte-tratamentos-naturais.html`, mas esse arquivo não está entre os 27 arquivos da gaveta fornecidos. É inconsistência de índice/arquivos.

2. **`MATERIAL/gaveta/index.md` e `MATERIAL/gaveta/CONFERENCIA_FONTES_ADICIONAIS_20261220.md` — contagem da IN 103 desatualizada.** A conferência diz que a captura da norma “não virou ficha” e que ela “segue não custodiada”; isso descreve a captura antiga, que era uma página vazia do portal. A gaveta agora contém `anvisa-2021-in103-relacao-ingredientes-ativos-preservativos-madeira.md` e `CUSTODIA_IN103_20261220.md`, registrando nova captura de PDF. O índice explica essa captura como nova, mas não atualiza a contagem principal de “18” nem a seção que diz que uma das 19 capturas não virou ficha. Há, portanto, **18 fichas da leva original e uma ficha posterior da IN**, ou 19 fichas no estado atual. A conferência não registra essa atualização pós-conferência.

3. **`MATERIAL/gaveta/anvisa-2021-in103-relacao-ingredientes-ativos-preservativos-madeira.md` — escopo da fonte não equivale a validade atual da tabela.** A ficha relata corretamente que a reprodução menciona os códigos A16, A16.1, A16.2, A58 e T59, e declara que não é o PDF certificado do DOU. Mas o próprio registro de custódia diz que a tabela recebeu alterações posteriores até a IN 459/2026, não incorporadas. A ficha chama os itens de ingredientes “aprovados” sem destacar junto ao achado que a reprodução é uma tabela de 2021 com atualizações posteriores pendentes. É uma limitação de estado documental e de escopo temporal; não é uma divergência demonstrada com o texto extraído.

4. **`MATERIAL/gaveta/valentim-2025-agrotoxicos-mulheres-cancer-mama.md`, linhas de síntese e achados — formulação causal mais forte que os dados resumidos.** A ficha chama as alterações de “comprometimento imune induzido pela exposição”. O texto-fonte também usa formulação de “pesticide-induced immune compromise”, mas descreve grupos observacionais; a própria ficha limita a conclusão dizendo que o estudo não prova causalidade. Não há erro de transcrição demonstrado, mas a síntese e o limite ficam em tensão: a formulação causal deve ser atribuída explicitamente à interpretação dos autores, sem apresentá-la como conclusão causal estabelecida.

5. **`MATERIAL/gaveta/index.md` — nomes e tipos das fichas.** A contagem e os três tipos 10/3/5 descritos na conferência correspondem às 18 fichas originais. A ficha da IN usa `tipo_documental: documento-institucional`, mas não aparece na tabela de tipos da conferência — coerente com ter sido criada depois, embora o índice atual não diga claramente que o total de fichas subiu para 19. Os campos `tipo_documental`, `estado_documental` e `responsavel_curadoria` estão presentes nas 19 fichas e seus valores são consistentes com a classificação declarada; não encontrei ficha sem esses campos.

6. **Fidelidade numérica e de atribuição — não confirmei falha nas alegações principais confrontadas.** O caso conhecido está corrigido: `hapsari2012-undip` é atribuído na ficha a Nurkertamanda, Andreina e Widiani (2012), e o texto extraído traz esses autores e os dados de 200 g/L/30 min e 300 g/L. Os números centrais das fichas de Colli, Gauss, Kaur, Khandoker, Valentim, Silva, Zhang, IEMA e IN 103 aparecem nos textos correspondentes. Para `priadi2010-ipb.txt`, o OCR é muito degradado; a ficha declara a ausência de folha de título legível e atribui autor/ano ao D1, de modo que esses dados não são confirmados independentemente pelo texto extraído. O limite está declarado, portanto não conto isso como falha demonstrada.

7. **Suficiência — há ramos da frente sem ficha custodiada correspondente.** As fichas cobrem revisão e tratamentos indianos, neem, misturas de tanino e boro, vapor como tratamento térmico, Freemite/Freemite segundo fontes secundárias, tanino do caule de banana para couro, contexto legal e PU de mamona com HDI. Não há ficha custodiada sobre **catalisador Imperveg**, **adesivo de poliol 100% vegetal**, **caule de banana como preservante de bambu ou madeira**, **pirolenhoso nesta gaveta**, nem **aditivo levado pelo vapor saturado**. São lacunas de busca/documentação, não resultados negativos provados.

8. **Lacunas declaradas inconclusivas — `APROFUNDAMENTO_D1_20261216.md` e `LEITURA_estado-da-arte-tratamentos-naturais.md`.** A própria documentação reconhece que a busca não estabelece o ineditismo do vapor saturado com aditivo; que não foi localizada aplicação de tanino ou pirolenhoso carregado pelo vapor; e que o tanino do caule de banana foi estudado para curtimento, não como preservante de bambu. Também declara que o vapor de pirolenhoso não foi pesquisado nessa rodada. Essas formulações preservam a distinção entre “não localizado” e “não existe”; devem permanecer como inconclusivas, não ser promovidas a achados de ausência.

9. **Pontos ainda sem cobertura suficiente para a frente:** não há ficha de **barbatimão**; os dados de acácia negra aparecem em estudos de mistura, não como avaliação isolada do tanino. A ficha da Khandoker documenta xarope do caule de banana em couro, sem teste de preservação. O material apresentado não permite afirmar que todos os ramos declarados estejam cobertos por fichas; há evidência de pesquisa e lacunas nomeadas, mas cobertura incompleta.

NAO_PROVA: Esta rodada não prova que os tratamentos ausentes não existam, nem que o vapor saturado com aditivo seja inédito. Não comprova a autenticidade da IN 103 perante o DOU certificado, a vigência consolidada de sua tabela, a composição ou eficácia de Freemite, nem a ausência de isocianato no catalisador Imperveg. A revisão das fontes foi feita com extrações automáticas, incluindo OCR ruim em Priadi; a auditoria não valida arquivos privados ou links externos fora do material fornecido.