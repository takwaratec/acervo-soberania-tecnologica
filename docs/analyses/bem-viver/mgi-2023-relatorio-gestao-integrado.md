---
tipo_documental: documento-institucional
estado_documental: em-revisao-documental
gaveta: bem-viver
frente: BEM-VIVER
forma: B
forma_motivo: "relatório de 149 páginas com dados espalhados por seção; volta a ser consultado para custo predial, compartilhamento de serviços e pessoal"
titulo: "Relatório de Gestão Integrado 2023 do Ministério da Gestão e da Inovação em Serviços Públicos"
autoria: "Ministério da Gestão e da Inovação em Serviços Públicos"
ano: 2024
veiculo: "Prestação de contas anual ao TCU, exercício 2023, 149 páginas"
identificador: "RGI 2023 MGI"
arquivo_caminho: "/Users/fabiotakwara/Documents/GitHub/acervo-soberania-tecnologica/_privado/fontes-documentais/bem-viver-2026-12-06/mgi-rgi-2023.pdf"
arquivo_sha256: "7083958fbfc9ba02575112480749c3dd1bf3b81e82f7285ec386f0b2922799f4"
arquivo_paginas: 149
ancoragem: "pdf_bloco"
natureza_da_evidencia: "prestacao de contas do orgao que centraliza a politica de pessoal e de transformacao digital do Executivo Federal"
regime_de_custodia: "documento publico; copia em custodia privada do eixo, 17,2 MB"
data_revisao: 2026-12-06
responsavel_curadoria: Fabio Takwara
nota_de_arquivo: "o primeiro download veio truncado em 3,67 MB de 17,2 MB e o PDF nao abria; refeito e conferido por contagem de paginas antes da custodia"
---
# O próprio MGI declara 3,3 bilhões de economia digital e nunca menciona inteligência artificial

> **Síntese:** o relatório de gestão de 2023 do ministério que centraliza pessoal e transformação digital
> registra 909 serviços integrados e 3,30 bilhões de reais de economia acumulada atribuída à integração de
> sistemas, e no mesmo documento registra recomposição da força de trabalho, com 20.871 autorizações de ingresso
> em 2023 e 6.640 vagas no CPNU. As duas coisas convivem em 149 páginas sem que o relatório as relacione, e a
> expressão «inteligência artificial» não aparece uma única vez.

## 1. O que o documento é

Prestação de contas anual do MGI ao TCU, exercício 2023. É o órgão que responde pela política de pessoal do
Executivo Federal, pela transformação digital e pela Infraestrutura Nacional de Dados. Por isso é a fonte mais
direta para a pergunta do eixo, que é se o avanço tecnológico aparece nos documentos oficiais como causa de
redução de estrutura.

## 2. As afirmações materiais

**Claims com localizador.**

- **c1** — A Infraestrutura Nacional de Dados totaliza mais de 909 serviços integrados, com 3,30 bilhões de reais
  de economia acumulada, 4 milhões de transações na plataforma de interoperabilidade e 72 interfaces de
  programação de aplicação no catálogo (p. 11 do relatório; índice 88 do PDF).
- **c2** — O programa Conecta Gov.br gerou economia acumulada no período do PPA de 3,3 bilhões de reais (seção
  de transformação digital).
- **c3** — O Processo Eletrônico Nacional alcança 126 instituições do governo federal e 14 estados (p. 9 do relatório; índice 8 do PDF).
- **c4** — O relatório declara 90 por cento de todos os serviços digitalizáveis já digitalizados (seção de
  transformação digital).
- **c5** — A expressão «inteligência artificial» não ocorre nenhuma vez no documento. Contagem por busca literal
  no texto extraído das 149 páginas, que tem 267.634 caracteres (registro de busca reproduzível: `fitz`, extração
  de `get_text()` por página, `re.findall` case-insensitive; zero resultados).
- **c6** — O relatório não apresenta a metodologia de cálculo da economia de 3,30 bilhões. Busca por
  «metodologia» restrita às páginas que também contêm «economia» devolve conjunto vazio (mesmo método de extração;
  zero páginas). A expressão «metodologia» aparece 14 vezes no documento, nenhuma delas na mesma página que
  «economia».
- **c7** — As expressões «custo de pessoal», «despesa de pessoal» e «servidores ativos» têm zero ocorrências cada
  uma no texto extraído (mesmo método de busca; zero resultados para as três).
- **c8** — Em 2023 o MGI registra 20.871 autorizações para ingresso de pessoas, entre cargos permanentes e
  contratações temporárias, assim distribuídas: 9.116 em novos concursos públicos, 9.009 em novas contratações
  temporárias, 1.737 em concursos já realizados e 1.009 de aumento de vagas em concursos (p. 58 do relatório;
  índice 56 do PDF).
- **c9** — O relatório declara que «o governo atuou fortemente na recomposição da força de trabalho na
  administração pública federal», e justifica a medida pelo fato de os quadros de pessoal estarem «defasados
  devido aos poucos concursos públicos realizados nos últimos anos» (p. 58 do relatório; índice 56 do PDF).
- **c10** — O Concurso Público Nacional Unificado, concebido em 2023, oferta 6.640 vagas na primeira edição e tem
  entre seus objetivos contribuir para a redução da fragmentação das carreiras (p. 58 do relatório).
- **c11** — A Lei 14.724 de 2023 e a Medida Provisória 1.203 de 2023 transformaram cargos obsoletos em outros
  cargos, e a MP reestruturou quatro carreiras (p. 59 do relatório).

**Denominadores.** Contagens feitas sobre o texto extraído da camada do PDF, que tem 267.634 caracteres. Termo
que não aparece na camada pode existir em imagem, e o documento tem gráficos; por isso «zero ocorrências» vale
para o texto, não para os elementos gráficos.

## 3. O que o documento NÃO autoriza concluir

- Não autoriza dizer que o ministério não usa inteligência artificial. Autoriza dizer que o relatório de 2023 não
  registra uso, o que é fato sobre o documento e não sobre a prática.
- Não autoriza aceitar os 3,30 bilhões como economia comprovada. O valor é declarado sem memória de cálculo, sem
  período fechado e sem fonte do contrafactual, e a expressão «acumulada no período do PPA» não fixa a data de
  início. Sem metodologia, é afirmação do órgão, não medição verificável.
- Não autoriza somar essa economia a gasto evitado com pessoal. O documento não afirma que houve redução de
  postos por causa da digitalização, e essa ligação seria nossa.
- Não autoriza tratar o relatório como prova de que o aparato cresceu ou encolheu em termos líquidos. Ele registra
  20.871 autorizações de ingresso, o que é fluxo de entradas, e não estoque. Estoque vem da base de servidores.
- Não autoriza dizer que a recomposição foi feita para compensar a digitalização, nem que houve intenção de
  reduzir quadros. O relatório não afirma nenhuma das duas coisas.
- Não autoriza somar 20.871 autorizações a 6.640 vagas do CPNU. A primeira é autorização de ingresso de 2023, a
  segunda é oferta de concurso com prova em 2024, e as duas se sobrepõem em parte.
- Não autoriza usar os 90 por cento de digitalização como indicador de eficiência. Digitalizar serviço não é o
  mesmo que reduzir custo, e o documento não mede o custo antes e depois.

## 4. Por que serve ao eixo, e o que ele traz de novo

O documento entrega mais do que se esperava, e entrega nos dois sentidos. O MGI registra **3,3 bilhões de reais
de economia acumulada atribuída à integração de sistemas** (p. 11) e, no mesmo relatório, registra
**recomposição da força de trabalho**: 20.871 autorizações de ingresso em 2023 (p. 58) e 6.640 vagas no CPNU
(p. 58), com a justificativa de que os quadros estavam defasados por falta de concursos.

O que o relatório não faz é ligar uma coisa à outra. Ele mede a economia que atribui à digitalização e, num
capítulo separado, declara política de recomposição da força de trabalho, sem em nenhum ponto dizer que a
ferramenta nova permitiria quadros menores, nem que permitiu. As duas coisas estão no mesmo documento e não se
encontram em nenhuma frase.

Isso muda a formulação que a peça pode fazer, e muda para melhor. A frase defensável não é que o governo mede o
ganho e esconde o custo. É que ele mede o ganho da digitalização em reais, declara no mesmo exercício uma política
de recomposição de pessoal, e não relaciona as duas em lugar nenhum.

Note o que essa frase não diz: as 20.871 autorizações são fluxo de entradas autorizadas em 2023, e não provam
aumento do estoque de servidores, que a série da folha mede em outra ficha. O que se afirma aqui é a ausência de
nexo declarado entre digitalização e dimensionamento de pessoal, e essa ausência é verificável no documento. Se o
estoque subiu ou caiu é pergunta da ficha da série, não desta.

O segundo achado é sobre a qualidade do número. A economia de 3,3 bilhões circula como fato em material de
divulgação, e no documento que a declara não há metodologia, nem período fechado, nem contrafactual. Cobrar a memória de cálculo do próprio órgão é mais
forte que aceitá-la ou negá-la, porque devolve a discussão ao terreno verificável.

## 5. O que fica pendente

O RGI de 2024 não está publicado no caminho do de 2023, que devolve 404. Buscá-lo exige outro caminho, e sem ele
a série fica com um ponto. A memória de cálculo da economia de 3,3 bilhões não está no relatório e exigiria pedido
de acesso à informação ao próprio ministério. Nenhum dos dois impede o uso do que está medido.
