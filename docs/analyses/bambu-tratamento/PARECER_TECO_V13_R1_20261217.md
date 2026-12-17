---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Parecer Teco — versão 13 do estado da arte do tratamento do bambu (rodada 1, esforço high) — REPROVADO"
estado_documental: em-revisao-documental
gaveta: bambu-tratamento
auditor: "Teco (codex exec, gpt-6-luna, esforço high)"
data_auditoria: 2026-12-17
responsavel_curadoria: Fabio F. Resck
fonte_primaria: "estado-da-arte-tratamento-bambu.md — versão 13 (sha256 e5f8e06d22598cdfdcb857b615b6e9f0a73ab4c4d59797d61d3567734fea9d51, 130574 bytes)"
---

# PARECER TECO — v13 do estado da arte do tratamento do bambu
AUDITORIA: estado-da-arte-tratamento-bambu.md, versão 13  
MODELO: gpt-6-luna (esforço high)  
DATA: 2026-12-17

A peça é um estado da arte de leitura para público não especialista; não deve ser julgada como artigo científico, parecer técnico, laudo, minuta normativa, revisão sistemática, recomendação de produto ou anúncio. Julgo se suas afirmações, números e citações fecham com as fichas, se o texto explica seus termos e se restaram elementos de bastidor.

## Veredito

VEREDITO: REPROVADO

Há divergências de autoria, ano, página e norma, além de um valor de arsênio incompatível com a ficha; esses erros atingem a rastreabilidade e uma comparação ambiental central.

## Achados

### E01 — Ano e fonte não fecham em citações do corpo

- Gravidade: bloqueante
- Tipo: CITACAO
- Onde: Parte 6, § 6.1, linha 276; Parte 7, § 7.3, linha 414; Parte 8, § 8.3, linha 556.
- O texto diz: “(Matsuoka & Beraldo, 2023, p. 7)”; “(Ferreira, 2023, p. 1)”; e usa “(Hossain et al., 2024, art. 1º)” para o Decreto nº 4.262/2002.
- A ficha diz: a bibliografia identifica Matsuoka & Beraldo como obra de **2014** e Ferreira como TCC da UFES de **2010**. Hossain et al. é um artigo sobre composição de *Bambusa bambos*, não o decreto. A bibliografia contém entrada própria para o Decreto nº 4.262/2002.
- Por que é defeito: as citações não apontam para a obra e o ano que sustentam as afirmações; a referência jurídica atribui o decreto a uma fonte sem relação com ele.
- Correção proposta: ajustar os anos de Matsuoka e Ferreira aos das respectivas referências; citar Brasil, 2002 para o decreto e conferir o ano da entrada da Polícia Federal na citação e na bibliografia.

### E02 — Limite agrícola de arsênio aparece como 30 mg/kg

- Gravidade: bloqueante
- Tipo: VALOR
- Onde: Parte 8, § 8.2, linha 530.
- O texto diz: “46,3 mg/kg [...] contra 30 mg/kg do valor de investigação agrícola”; “54% acima do limite”.
- A ficha diz: o valor de investigação agrícola é **35 mg/kg**; 46,3 mg/kg fica **32,3% acima** dele (ficha CONAMA 420, Anexo II, p. 14; ficha Eloy, Tabela 1, p. 12, e comparação, p. 13).
- Por que é defeito: o limite e o percentual estão errados; a própria peça apresenta 35 mg/kg e 32,3% em outras passagens.
- Correção proposta: usar 35 mg/kg e 32,3%, mantendo 46,3 mg/kg como medição no solo.

### E03 — Valores de lançamento misturam a CONAMA 357 com a 430

- Gravidade: maior
- Tipo: CITACAO
- Onde: Parte 5, § 5.4, linhas 256–258.
- O texto diz: “A CONAMA 357 fixa [...] boro total em 0,5 mg/L e cobre dissolvido em 0,009 mg/L (Conama, 2005, p. 1)” e, logo depois, “a mesma resolução admite 5,0 mg/L de boro e 1,0 mg/L de cobre no lançamento”.
- A ficha diz: os valores de classe 1 estão na p. 7, não na p. 1. Na Resolução 357, o padrão de lançamento citado na ficha é 5,0 mg/L de boro e **0,005 mg/L de cobre** (pp. 13–14); o valor de **1,0 mg/L** de cobre vem da Resolução 430/2011.
- Por que é defeito: a passagem atribui à mesma resolução valores de atos distintos e cita página errada para os valores de classe 1.
- Correção proposta: separar os valores por resolução, citar as páginas correspondentes e deixar explícito qual padrão de lançamento está sendo comparado.

### E04 — Página citada para fluoreto não corresponde à ficha

- Gravidade: maior
- Tipo: PAGINA
- Onde: Partes 5 e 8, linhas 242, 478 e 524.
- O texto diz: “24 e 27 mg/L” de fluoreto e a referência de 1,5 mg/L, com “(Ferrarini et al., 2012, p. 2)”.
- A ficha diz: os valores vêm da Tabela 7, **PDF p. 5, fólio 1771**. A ficha registra que 24 e 27 mg/L equivalem a 16 e 18 vezes 1,5 mg/L, respectivamente.
- Por que é defeito: a página indicada não fecha com a localização da medição na ficha; a citação não permite encontrar a tabela que sustenta o número.
- Correção proposta: citar a página da tabela conforme o sistema de paginação declarado na referência e na ficha.

### E05 — Metadados e referências expõem bastidor

- Gravidade: menor
- Tipo: BASTIDOR
- Onde: front matter, linhas 5–18; referências, por exemplo linhas 610, 634, 636, 640 e 666; nota final, linha 720.
- O texto diz: “estado_documental: em-revisao-documental”, “homologacao_automatica: false”, “versao: 13”, “gaveta: bambu-tratamento”; também menciona repetidamente material “custodiado” e “pedido de homologação”.
- A ficha diz: esses campos descrevem fluxo interno e localização de acervo, não o tema do tratamento. A contagem de fontes no front matter é um campo explícito do documento, mas não torna os demais campos de gestão parte do argumento.
- Por que é defeito: a peça se apresenta como documento de leitura, mas conserva status de revisão, homologação e organização interna.
- Correção proposta: remover ou substituir os campos e menções de fluxo interno; manter somente os metadados editoriais necessários ao leitor.

### E06 — Parágrafo de diluição duplicado

- Gravidade: menor
- Tipo: ESTILO
- Onde: Parte 8, § 8.2, linhas 532–534.
- O texto diz: o parágrafo iniciado por “E há uma razão normativa, além da física...” aparece duas vezes seguidas.
- A ficha diz: não se aplica; é duplicação visível na peça.
- Por que é defeito: a repetição interrompe a leitura e não acrescenta evidência.
- Correção proposta: manter uma ocorrência.

### E07 — “Maior parte” do tratamento no Brasil não tem base brasileira citada

- Gravidade: maior
- Tipo: SUJEITO
- Onde: Parte 1, “Por que o tema importa”, linha 44.
- O texto diz: “a maior parte do tratamento no Brasil acontece em unidades rurais e artesanais”.
- A ficha diz: Liese descreve o tratamento de bambu sobretudo em área rural, com instalações simples e trabalhadores sem qualificação técnica específica (p. 5); essa afirmação não é uma medição da distribuição das práticas no Brasil.
- Por que é defeito: uma descrição geral é apresentada como prevalência nacional sem dado brasileiro que a quantifique.
- Correção proposta: atribuir a observação a Liese e delimitar seu alcance, ou retirar “a maior parte” e a especificação “no Brasil”.

### E08 — Termos técnicos aparecem antes de serem explicados

- Gravidade: menor
- Tipo: DIDATICA
- Onde: Parte 3, § 3.4, linha 154; Parte 5, § 5.4, linha 256; glossário, Parte 8.
- O texto diz: “ciclo full-cell”; “NOAEL” e “fator de incerteza”.
- A ficha diz: o glossário define ACV, NOAEL e TDI, mas não encontrei definição de *full-cell*; NOAEL aparece antes de ser explicado, e a definição não explica “fator de incerteza”.
- Por que é defeito: o leitor não especialista encontra termos técnicos sem explicação no ponto de uso.
- Correção proposta: explicar *full-cell* na primeira ocorrência e definir NOAEL e fator de incerteza antes ou junto da primeira menção.

### E09 — Hierarquia de seção 6.4 pula o título pai

- Gravidade: menor
- Tipo: ESTILO
- Onde: Parte 6, linhas 304–385.
- O texto diz: subseções “6.4.1” a “6.4.4”, sem título “6.4”.
- A ficha diz: não se aplica; é a sequência estrutural da peça.
- Por que é defeito: a numeração cria uma seção-pai que não aparece, embora as quatro subseções formem um bloco temático.
- Correção proposta: inserir o título 6.4 ou renumerar as subseções como itens diretos da Parte 6.

## Amostra numérica

| Parte/Seção | Conferidas | Fecharam | Não fecharam |
|---|---:|---:|---:|
| Partes 1–3: abertura, ACV, retenção e penetração | 12 | 12 | 0 |
| Parte 4: exposição, umidade, broca e uso | 6 | 6 | 0 |
| Parte 5: arsênio, cinzas e fluoreto | 5 | 4 | 1 |
| Partes 6–7: alternativas e síntese | 4 | 4 | 0 |
| Parte 8: normas, limites e contas de diluição | 7 | 5 | 2 |
| **Total da amostra** | **34** | **31** | **3** |

Os três grupos que não fecharam são o limite de arsênio no solo, a atribuição dos valores de lançamento à CONAMA 357 e a página indicada para Ferrarini. A amostra confirma, entre outros pontos, os 93%/91% da ACV, os valores de penetração e retenção de Khatun, 59,45/54,28 mg/L nas cinzas, 24–27 mg/L de fluoreto, 16 semanas no ensaio EN 113 e os valores de uso de CCA/CCB/creosoto. A aritmética da diluição para arsênio e cromo fecha com as concentrações e limites usados; isso não corrige os problemas de página e atribuição normativa acima.

## Citações e bibliografia

| Item | Ocorrências | OK | Divergentes |
|---|---:|---:|---:|
| Bibliografia: entradas contadas | 57 | 57 entradas presentes | — |
| Matsuoka & Beraldo, 2023 | 2 | 0 | Ano diverge da referência, 2014 |
| Ferreira, 2023 | 2 | 0 | Ano diverge da referência, 2010 |
| Hossain et al., 2024 usado para o Decreto 4.262/2002 | 1 | 0 | Fonte sem relação com o ato |
| Brasil, Decreto 4.262/2002 | 0 | 0 | Entrada bibliográfica sem citação própria no corpo |
| Polícia Federal, 2022 | 1 | 0 | A entrada nomeia Anexo I e IN de 2026; a ficha distingue lista sem data e IN 338/2026 |
| CONAMA 357, p. 1 — valores de classe 1 | 2 | 0 | Ficha aponta p. 7 |
| Ferrarini et al., 2012, p. 2 — fluoreto 24–27 mg/L | 3 | 0 | Ficha aponta PDF p. 5 / fólio 1771 |
| Liese, s. d. | 7 | 7 | Nenhuma data 1986 atribuída ao texto |

A bibliografia tem 57 entradas, compatível com a contagem declarada. As letras a/b de Câmara, ABNT e Ibama casam com os documentos nomeados nas ocorrências verificadas. Liese aparece como s. d.; 1986 é referido como a data da Academy Lecture distinta, não como a data de *Preservation of Bamboo in Service*.

## Contagem por tipo

CITACAO 2 · VALOR 1 · PAGINA 1 · SUJEITO 1 · BASTIDOR 1 · ESTILO 2 · DIDATICA 1

## O QUE NÃO CONSEGUI MEDIR

- Não conferi todas as 176 citações no corpo individualmente contra a ficha; a auditoria de páginas e atribuições foi direcionada às ocorrências prioritárias e à amostra numérica.
- Não validei os relatos autobiográficos da Parte 2 por fichas independentes; sua evidência é a narrativa autoral.
- Não reconstituí a ordem alfabética de cada entrada segundo cada caso de desempate da NBR 6023.

## O_QUE_ESTA_RODADA_NAO_PROVA

- Não prova que os resultados de madeira se reproduzem em bambu; o texto declara essa limitação.
- Não prova que tratamentos térmicos ou com boro assegurem determinada vida útil em serviço.
- Não reavalia a vigência das normas além do que as fichas locais registram.

## PAGINAS_LIDAS da peça

37 de 37 seções de segundo nível: Partes 2.1–2.7; 3.1–3.6; 4.1–4.4; 5.1–5.4; 6.1–6.3 e 6.4.1–6.4.4; 7.1–7.3; 8.1–8.5.