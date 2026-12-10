---
schema: ACERVO_ACATAMENTO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Acatamento do parecer externo Sol — BAMBU-TRATAMENTO v6: oito corrigendas materiais e a norma que faltava"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
auditor: "Sol (auditoria externa)"
objeto_auditado: "estado-da-arte-tratamento-bambu.md v6"
commit_auditado: "425c61c10099cd363388565771cd3e17622986a9"
veredito_do_auditor: "NAO_APTO — correções materiais localizadas"
achados: 8
data: 2026-12-10
---

# Acatamento do parecer externo — Sol sobre a v6

## O que o parecer disse, e o que ele encontrou de mais grave

`INTEGRIDADE=PASS`. Os hashes do manuscrito e da prévia conferiram nos três commits — `92d2f87d`, `8903a284`, `425c61c1` —, contra os valores que o selo declarava. O objeto é o objeto. Isso fecha a linha de custódia.

`CONTEUDO=NAO_APTO_LOCALIZADO`, com oito achados materiais. O mais grave não estava em nenhum dos pontos que eu pedi para atacar: **existe norma brasileira de tratamento de bambu desde 2023**, e o documento afirmava que não existia.

## F02 — a norma que a revisão do corpus não tinha

**Acatado integralmente, e é o achado que muda o grau da peça.** A **ABNT NBR 17043:2023**, *Varas de bambu para uso estrutural — Colheita, tratamento preservativo e classificação pelo diâmetro*, está **vigente**, é de março de 2023, tem 10 páginas, e o objetivo declarado é estabelecer requisitos de colheita, tratamento preservativo e classificação por diâmetro de varas estruturais. Remete às partes 1 e 2 da NBR 16828. Também existe a indiana **IS 9096:2006**.

**Como verifico antes de acatar:** baixei o registro público do catálogo (custodiado com sha256), que imprime status *Vigente*, edição 03/2023, 10 páginas, comitê de Construção Civil, objetivo e referências normativas. Baixei o PDF da IS 9096 (1.071.378 bytes, custodiado). Não adquiri o texto integral de nenhuma das duas — aquisição monetária segue suspensa, e **não atribuo a elas nenhum requisito de retenção**, porque descrever conteúdo de norma não lida seria o erro espelhado.

**O que mudou no texto:** a negativa universal saiu dos três lugares onde estava — seção 5.2, item do que se pode afirmar (6.1) e lacuna (6.3) —, e no lugar dela ficou a frase que a evidência sustenta: *a lacuna não é "não existe norma", é que nenhuma obra do conjunto mede conformidade com a NBR 17043*. Duas fichas novas, duas entradas de bibliografia.

**Por que isso é o achado mais importante da auditoria inteira, e não só desta rodada:** a revisão de Adier lista 25 normas e nenhuma de tratamento, e eu tratei esse resultado como enunciado sobre o mundo. Era enunciado sobre o corpus dela. *Ausência dentro de uma revisão sistemática não é ausência no universo* — e é a diferença entre uma negativa verdadeira e uma negativa que só mede o que se leu.

## F01 — a piscina: a fração estava certa e a conclusão estava invertida

**Acatado.** O texto dizia "cerca de 1/21 dela" e, na frase seguinte, "um volume de água vinte vezes maior que o de uma piscina". As duas coisas não podem ser verdade: 118.900 litros são 1/21 de 2.500.000, logo **a piscina é vinte e uma vezes maior que o volume exigido**, e não o contrário.

Corrigido: a direção da comparação está explícita, e a frase final diz que a fração é pequena em relação à piscina e enorme em relação ao balde, e que é a razão entre os dois que mede o problema.

**Segunda parte do achado, também acatada:** o fluoreto tratava 18 vezes como água acrescentada quando é volume final — a mesma distinção que a v4 aplicou ao cobre e não propagou. Agora arsênio, cromo e fluoreto trazem as duas grandezas separadas: volume final e água limpa acrescentada.

**Terceira parte, e é a que mais importa para o uso do documento:** o parecer lembra que **diluir não é procedimento de desclassificação de resíduo**, e que o art. 9º da CONAMA 430/2011 veda a diluição de efluente com água de melhor qualidade antes do lançamento. A peça dizia isso de forma frouxa no fecho da seção. Agora diz com norma: as contas são **instrumento pedagógico de compreensão de concentração**, não procedimento autorizado, e quem lê 420 litros como receita de descarte leu o contrário do que a seção diz.

## F04 — a negativa que sobreviveu no resumo executivo

**Acatado, e é reincidência declarada.** Eu corrigi a negativa na seção 5.2 na rodada anterior e deixei "nenhuma delas mede durabilidade em campo de bambu tratado" na abertura. O parecer chama isso pelo nome: corrigir o capítulo e deixar a versão anterior na introdução.

Corrigido, e a regra fica escrita: **depois de uma correção que muda a tese, o texto inteiro se relê** — abertura, desenvolvimento, conclusão e glossário. O check que faria isso sozinho não existe, e o parecer está certo em dizer que não é caso de criar gate.

## F03 — Rusch: o que a fonte mede, e o que eu atribuí a ela

**Acatado.** O parecer conferiu a Tabela 2 do artigo: 100% no controle por imersão total, 80% no controle por imersão parcial, 40% no CCB a 1% e 0% no CCB a 3%, como **índice visual de deterioração**, e não perda de massa ou de resistência.

E apontou o excesso: a peça dizia que Rusch mede "retenção, lixiviação e durabilidade na mesma peça". A retenção que a obra declara é **expectativa de projeto**, não determinação inicial medida; as análises de cobre e cromo são **finais**; e os próprios autores registram que os metais do solo não são atribuíveis conclusivamente ao tratamento, porque havia concentração preexistente.

Corrigido nos dois lugares (5.2 e 5.3): a obra mede **deterioração por índice visual** e **concentração final de metais**, não fecha balanço de massa, e não faz a ponte entre durabilidade e destino. O que ela sustenta — CCB a 3% levando a deterioração a zero em cinco anos contra 80% a 100% no controle — continua de pé, porque é o que está medido.

## F05 — Araujo: denominadores, e três erros de leitura

**Acatado, ponto por ponto.**

- **93% e 91%** referem-se ambos ao **impacto total estimado** do sistema; os 91% não são fração dos 93%. O texto já dizia "do impacto total" no primeiro e "desse impacto" no segundo — leitura que o parecer corrigiu com razão, e a redação foi refeita para não permitir a leitura de fração de fração.
- **500 varas por hectare e 1.500 varas em 3 hectares são o mesmo número.** A peça os apresentava como divergência de escala. Não é divergência; é total e taxa. Corrigido, e o erro fica nomeado no texto.
- **"Duas ordens de grandeza"** era falso: 7,42×10⁻² contra 4,21×10⁻³ é cerca de **dezessete vezes**, isto é, mais de uma ordem e menos de duas. Corrigido nos dois lugares.
- **13% das varas**: o inventário informa **0,13 kg de vara descartada por kg de produto tratado**, unidade funcional, e não percentual da produção. Somar 25% de perda de matéria-prima com 13% de descarte é somar bases diferentes. Corrigido, com a razão da correção escrita.

**Comunicação à frente vizinha:** o parecer pede que a correção de denominador seja comunicada ao BAMBU-SCIENCE, que tem o mesmo problema no artigo estrutural. **Registrado como pendência de outra frente, e não executado aqui** — tocar arquivo de frente alheia sem ordem é o que o protocolo proíbe.

## F06 — Khatun: ano, grandeza e mistura de espécies

**Acatado.** O artigo é de **2025**, e o texto dizia 2023 na seção 2.4. A retenção é medida **contra a meta declarada de 8 kg/m³**, não como fração do produto que entrou — e o texto dizia "menos de um quarto do produto permaneceu nela", que é mais do que a fonte mede. Corrigido, com a distinção entre penetração e retenção escrita no lugar.

E a seção 3.1 cruzava o **92,9% de penetração de uma espécie** com o **19,3% de retenção de outra**. Corrigido para faixas com a espécie correspondente: penetração entre 91,0% e 93,9%, retenção entre 19,3% e 22,4% da meta.

## F07 — classificação de resíduos: vigência e régua nacional

**Acatado.** A ABNT publicou a revisão em duas partes em **novembro de 2024** — NBR 10004-1, requisitos de classificação, 29 páginas, e NBR 10004-2, SGCR, 746 páginas —, as duas vigentes. Em São Paulo, a CETESB fixou transição: edição de 2004 até 31/12/2026, edição de 2024 a partir de 01/01/2027.

**O que fiz, e o limite:** custodiei os dois registros de catálogo e escrevi a nota de vigência na seção 3.3, separando as três coisas — a norma que os estudos usaram, o regime de transição, e a classificação de novas operações. **A DD 078/2025/I/C não está custodiada**: o sítio da CETESB responde 403 a acesso automatizado e a captura direta falhou; a existência e o efeito foram confirmados por fonte secundária e estão declarados como tal no texto e na ficha. Não invento o número do ato como se tivesse lido o PDF.

Também entrou a **Portaria GM/MS 888/2021** como régua nacional de potabilidade ao lado da OMS, na seção 4.4 — e a ficha dela declara que o Anexo 9 não foi lido, para que ninguém cite valor por intermédio deste documento.

## F08 — a crítica ambiental estava maior que a evidência

**Acatado.** "Deixam passivo que não tem destinação segura" é demais: os estudos sustentam preocupação e mecanismo de risco, não impossibilidade universal. O texto agora diz que a destinação ambientalmente adequada **não está demonstrada** para a escala de uso difuso, e separa explicitamente duas coisas: *não existir solução* e *não haver condição econômica, técnica e institucional de garantir a solução numa operação rural*. A segunda é a que o conjunto documenta — e é a que sustenta a tese de soberania tecnológica, porque trata de viabilidade concreta, não de física.

No creosoto, a frase "um produto que não admite conferência de dose em campo não permite controle de dose em campo" foi corrigida para o que o manual prova: **o manual não oferece método de campo para conferir a dose**. Não prova que medir seja impossível; prova que a prática prescrita não inclui o controle. O parecer está certo: de um manual que não descreve o método não se conclui a impossibilidade de medir.

## Direção editorial — declarada, não executada nesta rodada

O parecer pede que a peça deixe de ser relatório de revisão documental e incorpore a origem empírica das perguntas: a unidade de tratamento do IFB Planaltina, o forno e o ácido pirolenhoso, a impermeabilização com PU vegetal, a inspeção da geodésica em 2017, a cobertura de papelão resinado e o programa de ensino. E que se retirem da edição destinada ao leitor as referências ao aparato operacional de produção, inclusive na nota de autoria.

**Isso não foi feito nesta rodada, e a razão é de método, não de preguiça.** Reorganizar a voz do texto em torno da experiência do autor é decisão autoral e reescreve a peça inteira; executá-la junto com oito correções factuais misturaria dois tipos de mudança no mesmo diff, e nenhum auditor consegue julgar os dois juntos. Fica como a próxima rodada, com escopo próprio, e o autor decide o quanto da experiência entra e em que forma — sem convertê-la em demonstração de eficácia, como o próprio parecer adverte.

## O que continua aberto

- **NBR 17043:2023** — existência, objeto e vigência confirmados; **texto integral não lido**, e nenhum requisito atribuído.
- **IS 9096:2006** — PDF custodiado; leitura requisito por requisito não feita.
- **NBR 10004-1/2:2024** — registros custodiados; texto integral não lido.
- **DD CETESB 078/2025/I/C** — não custodiada; 403 no sítio da companhia.
- **Portaria GM/MS 888/2021** — referência declarada; Anexo 9 não lido.
- **PN Ibama 151/1997** — 403 no oficial, 503 no SNIF.
- **Varredura dos 92 objetos do Drive** — não feita.
- **Correção de denominador do BAMBU-SCIENCE** — comunicada aqui como pendência daquela frente, não executada.
- **Direção editorial e voz autoral** — próxima rodada.
- **Nenhuma ficha homologada.**

## Estado

`em-revisao-documental`, `homologacao_automatica: false`. O parecer externo não homologa e não autoriza publicação, e este acatamento também não.
