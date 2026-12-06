---
tipo_documental: material-didatico-institucional
estado_documental: em-revisao-documental
titulo: "Bambu estrutural: entre o laboratório e a obra"
gaveta: bambu-estrutural
colecao: bambu-estrutural
base_editorial: ESTADO_DA_ARTE_ESTRUTURAL_V5.md
versao: "10"
versao_anterior: 9.2
data_redacao: 2026-12-05
responsavel_curadoria: Fabio Takwara
papel_editorial: artigo-didatico
publico: "quem vai decidir usar bambu numa estrutura: arquiteto, engenheiro, técnico, cooperativa, autoconstrutor informado"
estrutura: "origem da investigação · régua e finalidade pedagógica · norma brasileira · três decisões · o que o colmo entrega · onde o material tem limite · o colmo vira tábua · ripas e adesivo · a conexão · a indústria · a obra construída · o que o material não faz · o que ainda não sabemos · o que a evidência permite concluir · nota metodológica e de autoria · perspectivas · referências ABNT · glossário"
referencias: 50
palavras: 15574
fichas_citadas: 43
declaracao_ia: "redação assistida por inteligência artificial, sob direção do autor, com revisão em rodadas sucessivas; a escolha do que afirmar, a conferência das fontes e a responsabilidade pelo texto são humanas; a homologação também"
nota_de_versao: "v10: passagem editorial que separa o documento de leitura dos bastidores de produção. Saem do corpo o histórico de versões, as contagens de fichas e de conferências, as referências a commits e manifestos, o relato de aquisição de documentos, as explicações recorrentes sobre o mecanismo de conferência e as construções metalinguísticas que falavam sobre o próprio texto. Ficam os resultados, as divergências entre pesquisas, as limitações que mudam a interpretação dos números, as hipóteses e as perguntas abertas. A citação deixa de usar a chave interna da ficha e passa a usar autor e ano, apontando para a entrada da bibliografia; o mapa entre as duas formas fica em CORRESPONDENCIA_CITACOES.json, que é documento de produção. Cinco obras citadas no corpo não tinham entrada na lista e entraram. A proveniência vira nota curta ao final, e os registros completos seguem nos instrumentos do Acervo"
---

# Bambu estrutural: entre o laboratório e a obra

**Evidências, limites e caminhos para a construção com bambu no Brasil**

## A origem da investigação

Quem pretende construir com bambu chega rápido a uma pergunta simples. Quanto esse material aguenta? A resposta que circula varia de **5** a **220 MPa** para o mesmo material, e essa diferença, por si só, já ensina alguma coisa. Ela não é ruído de medição ruim, tampouco sinal de que o material seja imprevisível. É o resultado de escolhas feitas antes de qualquer cálculo, e que quase nunca aparecem na conversa.

Minha investigação sobre o bambu nasceu da prática construtiva, e não da bibliografia. Comecei a trabalhar com o material em **2010**, em fase autoral; a partir de **2018** a trajetória passou a ter registro institucional, com o curso de capacitação em manuseio do bambu na Faculdade UnB Planaltina, o laboratório LaPeCFaS e o projeto de extensão PEAC 60224, a unidade de tratamento autotérmico montada no IFB Campus Planaltina e os mutirões comunitários. O que essas atividades produziram está documentado, e o que elas **não** produziram também está. Nenhuma delas mediu desempenho estrutural sob protocolo comparativo, e é por isso que nenhuma delas aparece aqui como prova de resistência.

As perguntas que organizei nasceram dessa distância. A prática levanta problemas que a prática não resolve, e resolvê-los exigia confrontar a experiência com a literatura científica acumulada, que é vasta, dispersa e, com frequência, contraditória entre si.

Escrevo para duas pessoas. A primeira é quem vai decidir usar bambu numa estrutura, seja arquiteto, engenheiro, técnico, cooperativa ou autoconstrutor informado. A segunda é quem está começando, em engenharia, arquitetura, agroecologia ou ciência dos materiais, e quer usar esse conhecimento para transformar o lugar onde vive.

Para a segunda, o texto não entrega só conclusões. Ele mostra de onde cada número veio, o que foi medido, em que unidade, com que geometria de corpo de prova, sob que condições, e a partir de que ponto o resultado deixa de valer. Quem aprende a fazer essa leitura não depende de mim para interpretar a próxima pesquisa que encontrar.

A pergunta que organiza tudo, então, não é "quanto resiste o bambu". É "sob que condições este bambu foi medido, e o que dá para transferir dessa medição para a obra que está na minha frente". Cada número que aparece aqui vem com a página de onde saiu.

## A régua, antes de qualquer número

Quatro palavras serão confundidas entre si se não forem separadas agora, e a confusão custa caro em obra.

**Tensão** é força dividida por área, e a unidade é o pascal, ou o seu múltiplo megapascal, escrito MPa. Um MPa é um newton por milímetro quadrado, o que equivale a **10,2 kgf/cm²**; por isso **60 MPa** corresponde a cerca de **612 kgf** em cada centímetro quadrado de seção. Força e tensão não são a mesma coisa, e a diferença decide projeto. A mesma carga de **2.000 N**, pouco mais de 200 kgf, apoiada em **2 cm²**, produz **10 MPa**; distribuída em **4 cm²**, produz **5 MPa**; em **8 cm²**, **2,5 MPa**. A força não mudou, a área mudou, e a tensão mudou com ela. É por isso que a espessura de parede de um colmo pesa tanto quanto a carga que ele recebe.

**Resistência** é a tensão correspondente a um limite, a tensão em que a peça rompe, escoa ou atinge a deformação que se convencionou aceitar. A resistência é sempre uma tensão, mas nem toda tensão é resistência, porque a peça pode estar trabalhando a **20 MPa** de tensão enquanto sua resistência é **60 MPa**.

**O módulo de elasticidade** é a razão entre tensão e deformação específica dentro da faixa elástica, e a unidade é também o pascal, porque deformação específica não tem unidade. É uma propriedade do material, medida no ensaio.

**A rigidez** é a resposta da peça, não apenas do material, e depende do módulo, da geometria da seção, do comprimento e das condições de apoio e do ponto onde a carga é aplicada. A rigidez de uma viga tem unidade de força por deslocamento, como kN/mm, e não se confunde com a do material.

O MPa e o GPa, portanto, não pertencem exclusivamente a ninguém: megapascal é unidade de tensão, de resistência e de módulo; gigapascal é a mesma unidade mil vezes maior.

Os quatro termos acima não são vocabulário de especialista. São as chaves para ler qualquer pesquisa sobre materiais. Quem distingue tensão de resistência, e resistência de rigidez, consegue fazer três perguntas a todo número que encontrar pela frente. Em que unidade ele está. Em que corpo de prova foi medido. E qual era a idade e a umidade da peça no dia. Faço essas três perguntas a cada fonte que cito, e a resposta fica visível na citação, para que o leitor possa repetir o procedimento em outro material, outro autor, outro país.

Uma última convenção, que vale para tudo o que vem depois. Os valores são de corpo de prova, pedaços cortados e ensaiados em laboratório, e não de peça de obra. Quando o texto diz que uma ripa de *Dendrocalamus giganteus* suporta **70,3 MPa** de compressão paralela às fibras (PEREIRA, 2012, Tabela 26, PDF p. 147, sem fólio impresso no exemplar), isso descreve aquele ensaio naquelas condições. Levar o número para uma viga de oito metros exige mais três decisões, que vêm a seguir.

## A norma brasileira que existe, e o que ela não resolve

Antes de seguir, uma delimitação que impede uma leitura errada. O Brasil tem norma para estrutura de bambu. A **ABNT NBR 16828** trata do projeto de estruturas de bambu, e é dela que sai o procedimento brasileiro para dimensionar uma peça, com suas verificações e seus coeficientes. O que discuto aqui é outra camada, a caracterização do material, isto é, de onde vêm os valores de propriedade que alimentam essa conta.

As duas coisas não se substituem. Que falte um valor característico com coeficiente calibrado para o bambu brasileiro não significa que não exista procedimento normativo de projeto no país; significa que o insumo numérico desse procedimento é justamente o que falta medir com a sistemática que uma norma de projeto exige. Nada aqui dispensa projeto com responsabilidade técnica, nem propõe que se dimensione por média de ensaio.

## As três decisões que vêm antes da conta

**Espécie, umidade e norma de ensaio.** Trocar qualquer uma das três troca o resultado, e a primeira demonstração disso é uma comparação internacional de normas. A mesma *Guadua angustifolia*, no mesmo teor de 12% de umidade, é dimensionada com **15 MPa** de resistência à flexão na Colômbia e no Equador e com **5 MPa** no Peru (MARÇAL, 2018, p. 116, Tabela 4; p. 122, Tabela 10; p. 123, Tabela 12). O mesmo bambu, o mesmo clima, o mesmo tipo de engenharia, e um fator de três entre os números. A diferença vem dos critérios de cálculo de cada norma.

A umidade pesa, e o efeito não é monotônico. O que se mediu, em 478 corpos de prova de *Guadua angustifolia* de três departamentos colombianos, é que entre 12% e 19% de umidade a resistência à tração paralela às fibras praticamente não varia, e que a variação aparece fora desse intervalo, abaixo do teor de equilíbrio e acima do ponto de saturação das fibras (GUTIÉRREZ-GONZÁLEZ; TAKEUCHI-TAM, 2014, artigo original, p. 249; PDF p. 6). O resultado é mais útil do que parece, porque contraria a norma. A NSR-10 colombiana prevê queda de até 20% na resistência à tração justamente nessa faixa de 12% a 19%, e o ensaio não reproduziu essa queda (p. 249; PDF p. 6). A armadilha, portanto, está no extremo, não na variação normal de obra. E o extremo chega sem ninguém molhar nada, porque a umidade de equilíbrio acompanha o ar. O teor de equilíbrio das principais cidades colombianas vai de 12% a 18,5% (p. 249; PDF p. 6), e uma peça estabilizada em Bogotá não está estabilizada em Manaus.

A terceira decisão é a norma de ensaio, ou seja, onde se apoia o corpo de prova, com que velocidade se carrega, se ele tem nó. A ISO 22156, norma internacional de projeto em bambu, reconhece que ainda faltam dados para adotar o método de estados limites e usa, por decisão consciente, tensões admissíveis, com dois coeficientes de segurança, 2 no comportamento longitudinal e 4 onde há fendilhamento (TRUJILLO et al., 2025, p. 30). O coeficiente 4 não é excesso de zelo. É o que obriga a peça a romper por flexão antes de romper por corte, um modo de ruptura que avisa antes de acontecer.

## O que o colmo entrega

Um colmo é um cilindro oco, com fibras alinhadas no comprimento e diafragmas transversais nos nós. Essa forma entrega de graça o que a engenharia do século XX passou décadas tentando fabricar. Um perfil tubular leve, de seção constante e com material contínuo na direção do esforço.

A medição confirma a intuição. Em ripas de *Dendrocalamus giganteus* a 12% de umidade, ensaiadas sob a norma brasileira de madeira, a compressão paralela às fibras chega a **70,3 MPa** sem nó e **63,4 MPa** com nó, e a tração chega a **245,4 MPa** sem nó (PEREIRA, 2012, Tabela 26 no PDF p. 147 e Tabela 33 no PDF p. 161, sem fólio impresso no exemplar). São valores de aço estrutural macio, num material que cresce em três anos.

O colmo também não é uniforme ao longo da altura, e isso tem consequência prática para quem compra. O comprimento entre nós é mínimo na base, máximo na região central e decrescente no topo; o diâmetro externo cai da base para o topo de forma quase linear; a espessura da parede é a variável mais errática, e parte da dispersão vem do próprio instrumento de medida (GHAVAMI; MARINHO, 2003, PDF p. 5 a 8; no impresso, p. 419 a 422). Quem corta no meio e no topo compra diâmetros diferentes e paredes diferentes, portanto compra peças que não são intercambiáveis.

Há ainda uma característica que decide projeto e quase nunca aparece na conversa de obra. O colmo flamba, isto é, perde estabilidade antes de esgotar a resistência do material. Num corpo de prova de 1800 mm de *Phyllostachys aurea*, a carga medida foi **20,097 kN**, muito próximo dos **19,19 kN** previstos pela fórmula de Euler (SÁNCHEZ CRUZ, 2002, p. 98-102). A proximidade tranquiliza e engana ao mesmo tempo. Em outro corpo de prova do mesmo comprimento, a carga medida foi **16,022 kN** contra os **10,75 kN** previstos (SÁNCHEZ CRUZ, 2002, p. 98). A fórmula errou de lado e errou muito. O que explica a diferença são as imperfeições reais do colmo, e o mesmo trabalho mediu um desvio inicial de retidão de **3,5 mm** em quatro eixos (p. 92). Num tubo de **36 mm** de diâmetro, **3,5 mm** de curva inicial são a diferença entre duas respostas.

## Onde o material tem limite que a prática não antecipa

**O nó.** Aquele anel duro que interrompe o tubo não é defeito a tolerar nem reforço a celebrar. É uma descontinuidade, e o que ele faz depende do elemento em que está. Em lâminas de painel, o nó aumentou as três propriedades estáticas medidas (SCHARFENBERG et al., 2024, p. 7, itens do resumo e da discussão de nós). Em ripas de colmo, o mesmo pesquisador mediu o inverso, e todos os valores com nó ficaram abaixo dos sem nó (PEREIRA, 2012, Tabela 26, PDF p. 147, sem fólio impresso). Não há contradição. Numa lâmina, o nó é uma região de fibra entrelaçada no meio de um campo contínuo; numa ripa, é o ponto onde a seção muda de rigidez e concentra tensão.

**O calor.** Tratamento térmico é apresentado com frequência como melhoria, porque seca, esteriliza e estabiliza. A medição mostra algo mais estreito. Um programa completo, com seis temperaturas de **25 °C** a **225 °C** em dois tempos de exposição, mediu cada propriedade mecânica depois do tratamento (AZADEH, 2018, p. 181-189, 196). A tração longitudinal sem tratamento é **247,6 MPa**. A **150 °C** por **24 h**, cai para **190,6 MPa**, perda de 23%. A **175 °C** a fronteira se declara. Em **3 h** a perda é de 20% (**198,0 MPa**), mas em **24 h** é de 57% (**106,5 MPa**). A **200 °C** por **24 h**, a tração cai para **46,8 MPa**, o que é 81% abaixo do original. A **225 °C** por **24 h** o material deixa de ser bambu e passa a ser carvão, e a tese o exclui dos ensaios mecânicos.

O achado mais útil dessa obra está na assimetria, mais que na curva. O que depende da matriz, isto é, a lignina que liga as fibras, colapsa com o calor; o que depende do empilhamento das fibras resiste. Por isso a compressão chega a aumentar em certas combinações de tempo e temperatura, enquanto a tração sempre cai. Num compósito, degradar tudo por igual. Degrada a cola. A consequência prática é que a prescrição tradicional de tratar entre **120 °C** e **150 °C** por cerca de 20 minutos não é refutada por esse trabalho, que não ensaiou exposições tão curtas, nem autorizada por ele, porque a **150 °C** a exposição curta de **3 h** já custa **7,3%** de tração, de **247,6** para **229,6 MPa**, e a longa de **24 h** custa 23%. Tratar ao calor é decisão de projeto, não etapa neutra.

**A unidade de tratamento que eu ajudei a montar.** Entre 2018 e 2020, no âmbito do edital PROGRUPOS 41/RIFB/2018, participei do projeto e da montagem, no IFB Campus Planaltina, de uma unidade comunitária de tratamento autotérmico de colmos, com forno Rocket Stove, e de doze oficinas de formação prática que passaram por ela, entre 15 estudantes do curso de Tecnologia em Agroecologia e 15 moradores do Assentamento Pequeno William. O que essa experiência documenta é a fabricação do equipamento, a operação observada e a formação de quem passou por ele. O que ela **não** documenta é eficácia preservativa, balanço energético da autotermia ou estabilidade do processo, porque essas três coisas exigem protocolo e medição que não foram feitos. A distância entre operar um forno e provar que ele preserva é grande, e é exatamente o assunto desta seção. Por isso o calor aqui é discutido pela literatura de ensaio, e não pela minha oficina.

**O segundo projeto do IFB, e o que ele deixou.** Publicar uma proposição e testá-la são coisas diferentes, e há um caso que mostra a diferença. O mesmo projeto da unidade de tratamento abrigou uma segunda linha, de **impermeabilização de colmo** com resina vegetal. Em julho de 2018, o plano de ação da extensão já descrevia a aplicação de uma resina impermeabilizante de mamona, formadora de membrana, e de uma resina expansível de alta resistência (UNIVERSIDADE DE BRASÍLIA, 2018). O acompanhamento foi interrompido pela pandemia e não retomou. Essas resinas têm ficha técnica publicada, e a da impermeabilizante declara **2 MPa** de tensão de ruptura à tração e **10 MPa** de módulo de deformação, com aderência em concreto, argamassa, madeira e papelão (IMPERVEG, s.d.); o que não existe é a medição dessas mesmas propriedades **no nosso colmo, na nossa aplicação**. A distância entre a ficha do fabricante e o nosso ensaio é exatamente o que este capítulo pede que se meça, e ninguém mediu.

**A fissura.** O bambu é fissurável. Qualquer furo ou entalhe gera uma trinca que corre ao longo das fibras, não através delas. O estudo que mediu essa propriedade encontrou algo que desmonta a leitura simples, porque a trinca não segue o caminho previsto pela teoria clássica de fratura, desvia para a camada de lignina entre as fibras e passa a correr paralela a elas (RUSINQUE GUATIBONZA, 2009, p. 45, 55 e 62). A resistência que governa esse desvio é a da lignina, da ordem de **4 MPa** (p. 54), uma ordem de grandeza abaixo da resistência da fibra. É por isso que um furo mal posicionado derruba uma peça muito mais do que a conta de tensão sugere. Na torção, o efeito é medido. Um colmo inteiro de *Phyllostachys pubescens* resiste entre 445 e **800 kN**·mm, e quando se introduz uma fissura longitudinal, exatamente o que um furo de parafuso produz, o torque cai para 158 ou **198 kN**·mm, uma perda de 61% a 75% nos três colmos ensaiados, faixa que se calcula das tabelas do capítulo e não vem escrita assim na fonte (KRAVTSOVA, 2011, p. 83, 86 e 89).

## O que acontece quando o colmo vira tábua

O bambu tem um problema que a madeira não tem: é redondo, oco e de parede fina. Para virar painel, piso ou viga retangular, precisa ser desmontado e remontado, e cada caminho custa alguma coisa.

Laminar regulariza a peça, porque elimina variação de seção, permite controle de qualidade e dá seção retangular previsível. E custa resistência. O laminado da mesma tese cai para **65,5 MPa** de compressão, **98,9 MPa** de flexão e **143,7 MPa** de tração, contra os 70,3, 167,0 e **245,4 MPa** da ripa original (PEREIRA, 2012, laminado nas Tabelas 35 a 39, com a Tabela 35 no PDF p. 169, a 37 no 175 e a 39 no 179; ripa na Tabela 26, PDF p. 147, e na Tabela 29, PDF p. 152). Regularizar, portanto, custa resistência, e o projetista paga esse preço em troca de previsibilidade.

Densificar faz o contrário. Prensando *D. asper* de 3 a 5 anos a **140 °C** e **5 MPa** por 15 minutos, a densidade sobe de 0,79 para 0,92 g/cm³ sem casca e 0,99 com casca, o módulo de ruptura vai de 170,10 para 241,30 e **311,80 MPa**, e o módulo de elasticidade de 23,11 para **31,44 GPa** (SÁ, 2022, processo na p. 43; densidade na Tabela 5.1, p. 56; ruptura e elasticidade na Tabela 5.4, p. 69). O preço aparece na água. O inchamento radial chega a aproximadamente 45% sem casca e 17,5% com casca, e são necessários quatro ciclos de molhagem e secagem para o densificado se estabilizar, contra um do laminado (p. 48-49 e 66-67). Ganhou-se resistência e perdeu-se estabilidade dimensional, o que na prática significa mais cuidado com junta, vedação e exposição à chuva.

Há um terceiro caminho que promete baratear o segundo e entrega o contrário. Deslignificar o bambu com hidróxido de sódio e sulfito antes de prensar reduz a tensão necessária para densificar de **17 MPa** para algo entre 7 e **13,4 MPa**, um terço a dois terços menos força de prensa, o que na fábrica é economia real de equipamento e energia (GODOY JÚNIOR, 2024, p. 74-75). Só que o produto piora em todos os indicadores. O módulo de ruptura de 266,7 para 144,6 a **190,9 MPa**, queda de 29% a 46%; tensão de proporcionalidade de 174,2 para 90,9 a **118,7 MPa**; e módulo de elasticidade de 19,2 para 12,9 a **15,8 GPa** (p. 73-74). O achado vale para quem pensa em produzir e não apenas em pesquisar. Ganho de processo não é ganho de material.

## Duas decisões que pesam mais que a espécie: a direção das ripas e o adesivo

Se há resultados que reordenam as prioridades de quem vai especificar um painel, são estes dois, e cada um foi medido de um jeito diferente. O primeiro é a direção das ripas. Colando bambu achatado-densificado de *D. asper* com poliuretano vegetal de óleo de mamona a **170 °C** e 200 bar, resina que a fonte descreve como derivada do óleo de rícino e que no Brasil se conhece como PU de mamona, compararam-se orientações de lâmina. Com as lâminas paralelas e as faces internas coladas, o módulo de ruptura chega a **239,24 MPa** e o módulo de elasticidade a **25.032 MPa**. Girado para perpendicular, os mesmos painéis dão 107,31 a **131,97 MPa** de ruptura e 2.237 a **3.373 MPa** de módulo, ou 2,24 a **3,37 GPa** (TARVERDI, 2024, Tabela 10, p. 88). A razão entre os dois é de sete a onze vezes na rigidez.

Nenhuma diferença entre espécies medida nos estudos que reuni chega perto disso. Quem escolhe painel de bambu costuma passar meses discutindo qual espécie usar e minutos decidindo a orientação das lâminas, e está discutindo a variável menor.

O segundo é o adesivo, e aqui a leitura exige cuidado porque o que está medido responde menos do que a pergunta pede. O que foi comparado de forma direta, na mesma bancada e com o mesmo esquema, foram duas resinas **PVA**, Cascorez Normal e Cascorez Extra, a **250 g/m²** por ripa, prensadas a frio a **1,6 MPa** por **72 h** (SIQUEIRA, 2025, tese 127-129; PDF 154-156). Em flexão de três pontos, com peça de três ripas, a Normal deu **150,54 MPa** e a Extra **157,30 MPa** (CV 0,48% e 3,52%), e a conclusão da tese é literal. Não houve diferença significativa entre o desempenho das resinas avaliadas (tese 133-134; PDF 160-161). A escolha entre elas foi por critério de prática, não de resistência.

Comparar PVA com poliuretano de mamona exigiria as duas resinas ensaiadas lado a lado, e esse ensaio não existe. O que existe são peças diferentes, com esquemas diferentes, e a comparação entre elas não sustenta afirmar que uma cola é melhor que a outra. O poliuretano de mamona aparece em duas outras medições. Nas placas de bambu laminado colado de *Dendrocalamus giganteus*, a **440 g/m²**, com **74,67 MPa** de compressão paralela e **7,81 MPa** de cisalhamento na linha de cola (REGHIN FILHO, 2018). A mesma dissertação imprime **63,11 MPa** para essa compressão numa tabela de síntese, sem explicar a diferença, e os dois valores ficam declarados. Qualquer uso de projeto precisa tratá-los como não resolvidos; e nos painéis achatado-densificados de *D. asper* a **170 °C** e 200 bar, com **239,24 MPa** de módulo de ruptura na orientação paralela (TARVERDI, 2024, Tabela 10, p. 88). Nenhum desses dois grupos tem controle colado com PVA, e é isso que transforma a comparação de adesivos numa lacuna, não num resultado.

A comparação possível é esta, e ela é fraca de um jeito específico. Colocando lado a lado o que cada resina produziu em três obras diferentes. PVA em ripas de *Phyllostachys edulis*, peça de três ripas, **157,30 MPa** em flexão de três pontos (Cascorez Extra) e **150,54 MPa** (Normal) (SIQUEIRA, 2025, Tabela 5-3, tese 134; PDF 161); poliuretano de mamona em placas de bambu laminado colado de *Dendrocalamus giganteus*, com o **74,67 MPa** de compressão e o **7,81 MPa** de cisalhamento já citados, e a divergência de **63,11 MPa** junto; e poliuretano de mamona em painel achatado-densificado de *Dendrocalamus asper* a **170 °C** e 200 bar, com **239,24 MPa** de módulo de ruptura na orientação paralela (TARVERDI, 2024, Tabela 10, p. 88).

Esses números não foram obtidos em ensaio comparativo. São de três estudos, com três espécies, dois esquemas de prensagem e três geometrias de corpo de prova, e a diferença entre eles não pode ser atribuída à resina. O que dá para dizer é que o poliuretano de mamona aparece em dois dos resultados mais altos que reuni, em compressão e em flexão, e que não existe medição capaz de comparar as duas resinas. É promissor, e nada aqui autoriza chamar de superior. Fechar essa pergunta exige um ensaio que não existe. Mesma espécie, mesma geometria, mesmo esquema de prensagem, PVA contra poliuretano de mamona lado a lado. É uma pauta de ensaio de execução simples e de resultado decisivo para quem fabrica no Brasil, porque é o único dos dois que se faz a partir de óleo vegetal nacional, e não de derivado importado.

**A pergunta sobre PU vegetal é anterior a esta literatura, e tem data.** Em agosto de 2021 publiquei um texto sobre o poliuretano vegetal em que declaro pesquisar o produto na impermeabilização e na colagem do bambu havia oito anos, o que põe esse trabalho por volta de 2013 (TAKWARA, 2021). A combinação entre bambu e poliuretano derivado de óleo de mamona está no centro da arquitetura de pesquisa que venho formulando, e não nasceu da leitura das fontes citadas acima. Nasceu da possibilidade de usar um insumo produzido no Brasil, a partir de mamona, onde hoje entra adesivo importado. Aquele texto de 2021 é peça de divulgação, e não artigo científico, e algumas afirmações dele não se sustentam hoje. Dizer que o material é biodegradável em até 30 anos, atóxico e sustentável é generalização que a evidência disponível não permite, e não a repito aqui. O contato documentado mais próximo é o painel sanduíche de colmos com PU de mamona que apoiei tecnicamente no PIBITI do UniCEUB, entre 2020 e 2021, e cujo ensaio acústico foi executado no âmbito do relatório acadêmico do bolsista, não como medição minha. A formulação completa, que organizei como colmo condicionado, protegido e, quando funcionalmente necessário, preenchido, é **arquitetura de pesquisa**. Nenhum estudo avaliou a sequência inteira, e não existe ensaio que a valide. O que a literatura recente faz aqui é outra coisa, e é mais útil. Mede pedaços do problema, e o que ela mede tanto pode apoiar a proposição quanto contrariá-la. Quando a fonte contraria o que se repete no setor, registro, como nos dois parágrafos anteriores.

O que se pode afirmar sobre adesivo sem essa comparação tem outra forma. O levantamento da industrialização brasileira descreve as três famílias de adesivo usadas no BaLC, a termoplástica com o PVA e as termofixas com a resina melamina-ureia-formaldeído e o resorcinol-formaldeído (MARTINS, 2021, p. 55), e registra que o adesivo estrutural é importado (MARTINS, 2021, p. 101 e p. 17). A revisão do bambu engenheirado global lista PUR, RF, PRF e MUF nos painéis laminados cruzados (ALVES, 2025). A compilação de sete estudos de BLC traz sete adesivos distintos e mostra a variação que isso produz. O módulo de ruptura vai de 39 a **145 MPa** (REGHIN FILHO, 2018, Tabela 4, p. 47). Essa faixa de quase quatro vezes mistura espécie, adesivo e processo, e por isso não serve para isolar o adesivo. Serve para mostrar que ele é uma das variáveis de projeto, ao lado da direção das ripas, e não um detalhe de fabricação.

Duas fontes da coletânea brasileira de 2017 medem o adesivo com o processo declarado, e o que elas dão é a primeira coisa que faltava, que é **nome de produto, gramatura e pressão**. Na esquadria de bambu laminado colado de *Dendrocalamus giganteus*, o adesivo é o **SikaBond T54 FC** a pincel, **350 g/m²**, prensado e mantido 24 horas até a cura, com lâminas estabilizadas perto de 12% de umidade; o cisalhamento na linha de cola deu **9,15 MPa** (desvio 1,00) e a flexão **103 MPa** (desvio 10) em 12 corpos de prova (AZAMBUJA et al., 2017, Tabela 2, fólio 521; processo no fólio 518). No reforço de madeira e de painel com lâmina de bambu, os adesivos são **EPI 1911** com catalisador a 15%, para MDF, e **PVA**, para MDP, EGP e *Pinus*, a **10 kgf/cm²** e cerca de **200 g/m²** (CORTEZ-BARBOSA et al., 2017, fólio 544). A fonte grafa essa pressão como "**10kgf/cm²** (**10 MPa**)", e a conversão está errada, porque **10 kgf/cm²** equivale a **0,98 MPa**. A conversão é do autor da fonte e repete o erro, **10 kgf/cm²** equivale a **0,98 MPa**. Quem usar o dado precisa trabalhar com a unidade original.

O que essas duas fontes **não** fazem é comparar resinas entre si. A de esquadria é explícita ao dizer que não encontrou estudo semelhante para comparar a resistência do conjunto (AZAMBUJA et al., 2017, fólio 524), e a de reforço usa EPI e PVA em materiais de base diferentes, o que impede atribuir a diferença ao adesivo. Elas mudam a natureza da pergunta. Passa a existir BaLC brasileiro colado com resina de catálogo, medido, e continua não existindo PVA contra poliuretano de mamona na mesma bancada.

Duas medições de 2025 com PVA completam o quadro do laminado, e as duas desmentem uma intuição comum. A primeira é que colar mais camadas não dá peça mais forte. Colando ripas de *Phyllostachys edulis* com PVA a **250 g/m²** e **1,6 MPa** por **72 h**, a peça de duas ripas rompeu a 87,39 ± **3,97 MPa** e a de três ripas a 53,17 ± **4,49 MPa**, enquanto a ripa isolada rompe a **95,53 MPa** (SIQUEIRA, 2025, tese 136; PDF 163). Três ripas foram 39% mais fracas que duas, e o módulo praticamente não mudou, **9,69 GPa** com duas e 9,57 com três, diferença de 1,2%. Colar aumenta a seção, não a qualidade.

A segunda é que o elo fraco do produto engenheirado está na cola entre ripas, e não na ligação com o concreto. As quatro vigas mistas dessa mesma tese romperam todas por delaminação do laminado, e foi a posição da delaminação que decidiu se a viga chegava a **19,23 kN** ou parava em **15,03 kN** (tese 167; PDF 194).

## O gargalo é a conexão

Se há um assunto em que a literatura é unânime, é este. Uma revisão de conexões conclui que nenhuma solução de ligação reúne ao mesmo tempo capacidade, rigidez, durabilidade e eficiência construtiva, em graus diferentes, e que falta desenvolver juntas seguras e fáceis de operar (HONG et al., 2019, p. 725; a comparação de custo e industrialização está na p. 727). Uma segunda revisão confirma e acrescenta o motivo. A geometria do colmo, cilíndrico, oco, de parede fina e variável, é o que impede a fabricação padronizada dos conectores (LAO, 2021, p. 7; o argumento sobre a geometria vem desde a p. 1).

O que se ganha ao investir nesse ponto é medido. Braçadeiras de aço aparecem, numa revisão de 2021, com ganho de rigidez, resistência e ductilidade de pelo menos 29%, e de até 250%, em relação às ligações convencionais, como a parafusada (LAO, 2021, p. 5). Esse percentual tem estatuto fraco, e é preciso dizer qual. A revisão é narrativa e tipológica, não ensaiou nada, e os números que publica são de segunda mão, transplantados dos estudos que cita sem reproduzir as condições de ensaio; o próprio trabalho registra que o único valor de capacidade da obra, 2830 N, aparece sem número de corpos de prova e sem modo de ruptura. O ganho existe e é grande, mas é relato de terceiro, não medição da revisão, e as configurações ensaiadas são as do estudo original, não ligações em geral. O ganho vem de um componente que não é bambu.

Há um preço nesse ganho que o ensaio não cobra e a obra cobra. A braçadeira de aço parafusada aperta um colmo que muda de diâmetro com a umidade. Incha na estação úmida e retrai na seca, e o torque aplicado em janeiro não é o mesmo aperto em julho. O efeito é conhecido na literatura de conexões há mais de duas décadas, e a causa está no material, não no parafuso. A ligação afrouxa porque o colmo incha e retrai com a umidade do ar (LAO, 2021, p. 2). Numa ligação amarrada, o mesmo fenômeno aparece descrito como afrouxamento por higroscopicidade, e a amarração tradicional resolve o problema pelo lado oposto, usando tira de bambu verde, que encurta ao secar e aperta sozinha (REDE BAMBUS, 2002, PDF p. 3 e 6, a p. 6 impressa do guia).

Isso abre duas saídas, e nenhuma das duas está resolvida. A primeira é reduzir a variação na origem, secando a peça até uma faixa em que a mudança de dimensão fique menor que a folga que a ligação tolera. Não existe teor em que a parede deixe de responder ao ar. O bambu é higroscópico em qualquer teor, e o que a referência de **12%** faz é definir uma classe de serviço, não um ponto de estabilidade. O manual internacional classifica o ambiente por umidade de equilíbrio e chama de classe de serviço 1 a condição com umidade de equilíbrio até 12% (TRUJILLO et al., 2025, Tabela A3.7, p. 42; fólio 31); a norma brasileira de madeira adota 12% como referência de equilíbrio, e o BLC ali ensaiado ficou em 13,38% (REGHIN FILHO, 2018, p. 73). Há indício, em obra, de que manter a peça seca dentro dessa faixa reduz a amplitude do ciclo de incha e retrai o bastante para a ligação não afrouxar. É hipótese testada por quem constrói, e não existe medição que a sustente nem que a refute. Fica registrada como hipótese, com essa marca.

A segunda saída é trocar o componente que aperta. No lugar da braçadeira de prateleira, a própria amarração feita na confecção da conexão. Cabo de aço ou fio sintético enrolado nas pontas do colmo ou junto ao nó, com as voltas se prendendo e formando um nó por baixo. Não é invenção recente nem exótica. A classificação de conexões de 2002 já trata a amarração por atrito como uma das quatro famílias, com tira de bambu, cipó, rattan, arame zincado e fita plástica entre os materiais citados (REDE BAMBUS, 2002, p. 3 e 6-9), e a revisão de 2021 registra a amarração como técnica própria, e mostra fios, corda geotêxtil e ataduras biocompósitas entre os materiais usados (LAO, 2021, p. 2 e 3). A vantagem sobre a braçadeira rígida é que a amarração acompanha a variação do diâmetro em vez de resistir a ela, e não introduz um componente que enferruja dentro da peça. A desvantagem é a que a mesma literatura registra. A rigidez da amarração é justamente o eixo em que ela é mais fraca, e a força depende de habilidade de execução, não de torque controlado.

O achado de ofício é outro, e vale para a conexão de bambu em geral. A amarração do shakuhachi não tem nó aparente. O nó existe, e o procedimento o esconde sob as próprias voltas. O que sustenta a peça é a tensão do fio, e o adesivo de cianoacrilato entra no fim para manter essa tensão e impedir que a amarração escorregue; a fonte americana registra que ele ainda aumenta o aperto do fio. É a resposta de execução ao mesmo problema que a braçadeira de aço resolve por torque. Trocar o cianoacrilato por resina de mamona, produzida aqui e não importada, é hipótese de adaptação. A documentação de ofício descreve a fixação do fio, e não mede quanto aperto ela devolve num colmo que retrai.

**A amarração que se fecha por baixo tem nome genérico, e o procedimento, não o nó, é o que a define.** A busca externa de 2026-12-03 não encontrou um nome próprio japonês para a amarração do shakuhachi. As oficinas japonesas chamam o serviço de ito-maki (糸巻き, enrolar o fio) ou, quando a tira é de rattan, de take-maki (籐巻き), e descrevem o fecho como a ponta sendo puxada para dentro das voltas já dadas, sem batizar o nó.

O procedimento está documentado passo a passo, e é o mesmo que eu descrevi, de memória, quando encomendei esta pesquisa. Numa oficina japonesa, enrolam-se de cinco a seis voltas, deixa-se uma alça (a "orelha") sob as voltas seguintes, e no fim a ponta é passada pela alça e puxada, de modo que o nó inteiro deslize para baixo da amarração e desapareça; o fio é então cortado rente e fixado com adesivo de cianoacrilato (YONEZAWA, s.d., 手順 3 a 19). Uma técnica americana de referência para flautas de bambu descreve o mesmo fecho com a mesma exigência. O nó fica embaixo da amarração e aparece como um ressalto na superfície, por isso deve ser posicionado nas costas do instrumento (GOSS, 2026, seção *Finishing*).

Em inglês, o nome genérico é tie-off sob as voltas. Em vocabulário de nós, o mecanismo é o de um nó que se trava por constrição. O constritor e suas variantes são os que a literatura de flauta recomenda quando se quer segurança e reajustabilidade (GOSS, 2026). O nome japonês próprio, se existir num manual de oficina não indexado, não foi localizado, e não será inventado aqui.

Quem for usar amarração em conexão estrutural precisa de duas coisas que ninguém produziu ainda, que são ensaio de capacidade da amarração e protocolo de execução que fixe número de voltas, diâmetro do fio, pré-tensão e critério de aceitação. Sem esses dois, a amarração é prática de campo com resultado empírico, não ligação estrutural calculável. O mesmo vale para a hipótese oposta, a de impermeabilizar a peça até que ela pare de responder à umidade. Se ela se confirmar em ensaio, a braçadeira rígida deixa de ter o defeito que hoje tem, e a amarração deixa de ser necessária por esse motivo. As duas saídas apontam para o mesmo experimento que falta, medir o diâmetro do colmo ao longo de um ciclo anual, em condição tratada e não tratada.

O padrão de referência é um nó de bambu laminado contraplacado, ensaiado em oito direções, que sustentou cerca de **10 kN** de tração com variação estreita, e cuja ruptura foi frágil, por cisalhamento entre as lâminas (KRAUSE, 2009, p. 112). Ruptura frágil quer dizer que o material avisa pouco antes de romper. A mesma obra mostra o que acontece quando a conexão é projetada com componentes pré-fabricados. A ponteira de compósito falhou nos três corpos de prova, sem ruptura, por erro geométrico de detalhamento, porque a inclinação interna era de 3° quando a máxima admissível era 6° (p. 107).

Sob norma, a determinação de capacidade de ligação tem margem conhecida, e há três grandezas que não podem ser confundidas. Ensaiando ligações boca de peixe parafusadas em *Guadua angustifolia*, os autores mediram a capacidade última média de 1428 N, com coeficiente de variação de 0,29, e derivaram o valor característico de 693 N, que corresponde a 48,5% da média, razão calculada e não escrita na fonte (HARRIES; ROGERS; BRANCACCIO, 2022, p. 8, Tabela 3; p. 9, Tabela 4). Os dois números vêm de operações distintas. A média é o que saiu do ensaio; o característico é o 5º percentil, com 75% de confiança e k igual a 1,834. E o característico **não é** ainda a resistência de cálculo, porque a ele se aplica depois o coeficiente de minoração da norma de projeto. No escoamento o colapso estatístico foi mais severo, 115 N característicos contra 831 N medidos, razão de 0,14.

A unidade amostral também precisa ser lida com cuidado. Foram 20 ligações, cada uma ensaiada nos dois sentidos, o que produziu 40 envoltórias carga-deslocamento. O k igual a 1,834 corresponde a n igual a 40 no procedimento adotado pelos autores. Tratar as 40 envoltórias como 40 corpos de prova independentes é erro de leitura. São dois registros por peça ensaiada, e o próprio número de peças, 20, é o que limita o que se pode inferir sobre variabilidade. Quem projeta com a média está projetando com o dobro do que a norma entrega depois da minoração.

Há agora a medição que faltava, feita no Brasil em 2025. Antes dos números, vale montar a peça com as mãos, porque a diferença entre as duas configurações é de desenho e não aparece na tabela.

**A peça.** Um bloco central de bambu laminado colado, com **200 mm** de altura, **80 mm** de largura e **40 mm** de espessura, fica prensado entre duas seções de bioconcreto de bambu das mesmas dimensões, uma de cada lado. Cada corpo de prova leva quatro conexões, duas por face, espaçadas **5 cm** entre si. A força é aplicada de modo a empurrar o bloco de bambu para fora do sanduíche de concreto. É o ensaio de arrancamento, que a literatura cita pelo nome inglês *push-out*, e ele mede a ligação, não a viga (tese 142; PDF 169).

**Configuração 1, simplesmente parafusada.** Um parafuso de aço carbono, **5,5 mm** de diâmetro e **7,6 cm** de comprimento (**7,0 cm** rosqueados), entra a 90 graus atravessando a face de concreto, **4,4 cm**, e mordendo **3,2 cm** no laminado de bambu. Toda a força de cisalhamento entre os dois materiais passa por esse parafuso, e passa por dentro da madeira, apoiada na parede do furo (tese 141-142; PDF 168-169).

**Configuração 2, entalhe com parafuso.** O mesmo parafuso, na mesma posição, mas antes se usina no laminado de bambu um entalhe de **2 cm** de comprimento por **1 cm** de profundidade, com a largura total do bloco, e a seção de concreto entra nesse entalhe como língua e sulco. O parafuso fica no centro do entalhe. A carga deixa de passar pela parede do furo e passa, em boa parte, pelo encosto direto de concreto contra bambu na face do entalhe. O parafuso deixa de trabalhar sozinho. Ele impede a separação, não carrega a força toda (tese 141-142; PDF 168-169).

Com a peça montada, os números ficam legíveis. A carga última foi de **24,20 kN** na ligação simplesmente parafusada e **32,03 kN** na ligação com entalhe, 32% a mais. A rigidez a 0,4 da carga máxima subiu de 10,64 para **61,25 kN**/mm, 5,8 vezes. O deslizamento na carga máxima caiu de 9,91 para **5,05 mm**. A ductilidade passou de 4,07 para 27,46 (Tabela 6-2, tese 161; PDF 188).

O ganho vem do mecanismo de transmissão. Com o entalhe, a carga passa por apoio direto e o conector deixa de trabalhar sozinho. Há um número que separa entusiasmo de projeto, e ele é mais estreito do que parece. A carga repete bem (CV de 6,45%) e a rigidez também (24,47%), mas o **deslizamento no pico** tem coeficiente de variação de **51,53%**. O que varia muito é o quanto a ligação escorrega antes de chegar à carga máxima, não a carga que ela suporta. A tese não deriva valor característico para nenhum dos dois, e é isso que falta para projetar.

**O que eu levo dessa literatura para a minha própria linha de trabalho.** A formulação que venho desenvolvendo trata a ligação como parte do colmo, e não como peça pregada nele. O colmo condicionado recebe inserto ou conexão, e o preenchimento interno com espuma rígida entra quando a geometria pede apoio de parede, porque tubo de parede fina amassa antes de transmitir carga. A essa linha pertencem também os domos e os elementos flexíveis de ligação, que a memória do autor registra e que eu **não** consigo documentar. Não há memorial, desenho datado, fotografia com proveniência ou registro de montagem de domo nenhum. Ficam nomeados como antecedente declarado, e não como experiência documentada. Nenhum desses elementos foi ensaiado sob protocolo, e a distinção importa. O que existe é projeto, protótipo em algumas peças, memória de montagem e observação, não resultado de push-out, de rigidez de ligação ou de comportamento sob ciclagem de umidade. Os mecanismos que a literatura mede são exatamente os que a proposição precisa medir, confinamento do fio ou da braçadeira, aderência na interface, cisalhamento na linha de cola, transferência de esforço no entalhe, rigidez e variação dimensional. O desenho de ensaio que fecharia a pergunta está escrito mais adiante; o que não existe é o ensaio.

**O que a peça ainda tem de estranho, e o que dá para trocar.** O entalhe resolveu o mecanismo e deixou intacto o material do conector. Um pino de aço de **5,5 mm** dentro de bambu. Esse pino é o corpo estranho da ligação. Ele não tem a mesma rigidez do bambu, não acompanha a variação de diâmetro da peça, concentra tensão na parede do furo num material em que a própria revisão registra maior potencial de fendilhamento e trinca depois da furação (LAO, 2021, p. 5), e cria a interface em que a corrosão aparece escondida. A pergunta que a tese não fez é se o conector podia ser do mesmo material do resto da peça.

A resposta tem precedente, e é antiga. As cavilhas de bambu aparecem na própria revisão, e por um motivo que interessa. Cavilha e colmo têm a mesma taxa de inchamento e retração, o que atenua a falha que a variação de umidade provoca (LAO, 2021, p. 4) e nas 14 pranchas de união do manual colombiano de 1981, ao lado de entalhe, ancoragem e amarração (HIDALGO LÓPEZ, 1981, §C, pranchas 12-24). O que **não** existe é a resistência ao cisalhamento de uma cavilha de bambu, e muito menos de um feixe de ripas amarrado. Não há um único ensaio.

A proposta de substituir o aço por um feixe de ripas finas de bambu amarradas entre si e coladas com poliuretano de mamona é coerente em três pontos e tem uma dificuldade que precisa ser enfrentada antes de qualquer promessa.

**Coerência.** O feixe é do mesmo material do laminado, então dilata e retrai junto com ele e deixa de introduzir uma interface de rigidez diferente; a parede do furo trabalha contra fibra de bambu, não contra aço; e o conjunto pode ser produzido na própria oficina, sem componente importado. Para a função que o parafuso cumpre no entalhe, que na configuração 2 é impedir a separação e não carregar a força principal, um pino de bambu é candidato razoável.

A dificuldade é a orientação da fibra. O feixe trabalha em cisalhamento transversal, e é exatamente a direção em que o bambu é mais fraco. A revisão de conexões cita a baixa resistência à tração perpendicular às fibras como uma das razões pelas quais a geometria do colmo dificulta a ligação (LAO, 2021, PDF p. 1). Um pino de aço é isotrópico e não tem esse problema. Um feixe de ripas amarradas tem, e a colagem com poliuretano de mamona trabalha a favor, porque solidariza as ripas e impede que elas se afastem, mas não muda a direção da fibra de cada uma.

Para o feixe valer o mesmo que o eixo de aço, o dimensionamento tem de ser feito por área de seção transversal equivalente, e o diâmetro só entra depois. O parafuso da tese tem **5,5 mm** de diâmetro, o que dá cerca de 24 mm² de seção de aço. Um feixe de três ripas que ocupe o mesmo furo precisaria ter a mesma área e, para compensar a resistência menor do bambu, uma área várias vezes maior. Como ordem de grandeza, se a resistência ao cisalhamento transversal do bambu ficasse entre um vigésimo e um décimo da do aço, a seção do feixe teria de ser de dez a vinte vezes a do parafuso. Isso deixa de ser um pino e passa a ser um trecho de amarração, e a geometria do entalhe muda com ele.

**A terceira via é a mais barata de testar.** No lugar do parafuso, cabo de aço. Ele acompanha a acomodação da peça em vez de resistir a ela, tem resistência conhecida e certificada, não depende de aderência ao bambu, e é justamente o tipo de componente que já se usa para abraçar colmo, ao lado das braçadeiras rígidas, na prática de amarração registrada na literatura (LAO, 2021, p. 2 e 3; braçadeira de aço na p. 5). Perde em relação ao feixe em rusticidade e em dispensa de insumo importado, e ganha em previsibilidade. A carga de um cabo é tabelada, a de um feixe colado não é.

As três alternativas ficam como problema de ensaio, não de texto, e o ensaio é o mesmo nas três, o push-out com a mesma geometria da tese, trocando apenas o conector. É a única forma de dizer alguma coisa sobre capacidade, e nenhuma das três tem esse número hoje.

## A indústria que existe e a que se anuncia

Entre o laboratório e a obra há uma camada de que o meio acadêmico fala pouco, que é quem fabrica. No levantamento global do bambu engenheirado, foram identificadas e selecionadas 20 empresas fabricantes do material, 13 delas na China (ALVES, 2025, as 20 selecionadas na p. 166, as 13 da China na p. 167). O procedimento partiu de mais de 635 sítios empresariais avaliados em inglês e em chinês, com critério declarado de seleção. É uma amostra construída por busca, não um censo. O que a obra sustenta é que estas 20 empresas fabricam o material e são encontráveis naqueles dois idiomas.

O Brasil, que tem a maior diversidade de bambu do planeta, não aparece nessa lista, e isso também tem limite de leitura. Ausência numa amostra selecionada por busca não prova ausência de produção brasileira. Prova que nenhuma empresa brasileira foi localizada pelos critérios daquele levantamento, e isso é uma afirmação sobre o alcance da busca, não sobre a indústria do país.

O que existe no país, medido e publicado, é a produção de pesquisa e de pequena escala, e ela é mais estreita do que a palavra indústria sugere. Todo o BaLC que examinei foi produzido em laboratório ou em oficina, na UnB, na Unesp, na USP, na UEM, na UFLA. A produção de painel de bambu com parâmetros completos e norma de comercialização ao lado também aparece, e aparece como protótipo de bancada. MDP de *Bambusa vulgaris var. Vittata* com densidade nominal de **700 kg/m³**, ureia-formaldeído a 11% nas faces e 8% no miolo, prensado a **3,92 MPa** por oito minutos a **160 °C**, com propriedades estatisticamente iguais às do painel comercial de pinus e de eucalipto (MENDES et al., 2017, parâmetros no fólio 567, resultado na Tabela 4 do fólio 576). A conclusão do capítulo recomenda a produção em escala industrial, e o que ele entrega é a prova de que o painel de bancada passa nas normas. Entre esses dois pontos, existe uma etapa que ninguém documentou, a fábrica.

A rota artesanal de industrialização também está documentada, e traz o dado que costuma ficar fora das apresentações do setor. São sete etapas da espécie à colagem (MARTINS, 2021, p. 48). O aproveitamento de 31,34% do colmo em ripas, com o resto virando aparas e serragem, aparece em (MARTINS, 2021, p. 17), que cita Almeida (2017); a medição original é do capítulo do pesquisador da UnB, lido páginas atrás. Aproveitar 30% significa descartar 70%. Um manual argentino de industrialização dá os parâmetros de processo do começo ao fim. Idade de corte de 4 a 6 anos, imersão em boro a **60 °C**, secagem em câmara a 80 a **100 °C** até abaixo de 15% de umidade, prensagem a 1,5 a **2 MPa** a 100 a **110 °C**, consumo de adesivo de **150 g/m²**, e de um colmo saem de 5 a 10 lâminas de **3 cm** (BOTERO CORTÉS, 2006, pp. 30-60).

E há a medição brasileira que trata do rendimento pelo lado do material, feita sobre colmo de bambu gigante por um pesquisador do CPAB da UnB. De 272 peças compradas no Distrito Federal, com 4,95 m de comprimento médio e 1.346,45 m no total, saíram 780 peças de 1,245 m e 7.723 ripas. Em volume, **5,36 m³** de peças produziram **1,68 m³** de ripa e **3,68 m³** de aparas e serragem, isto é, **31,34% de aproveitamento em volume** (ALMEIDA, 2017, lote no fólio 450; Tabela 1c no fólio 450 e o percentual repetido em prosa no fólio 451; a Tabela 1a traz as médias de diâmetro e parede). O autor classifica a relação como desigual e escreve que "há muito a ser feito nesse quesito" (fólio 451).

Duas leituras do mesmo dado costumam ser confundidas, e a distinção importa. Em **volume**, o aproveitamento é 31,34%. O outro número é o aproveitamento do **comprimento adquirido**. Dos 1.346,45 m comprados em 272 colmos, **971,22 m** saíram como 780 peças de 1,245 m, e **375,23 m**, ou 28%, foram descartados por espessura de parede insuficiente, entrenós muito próximos, trincas e outros defeitos acidentais (fólio 450-451). A fonte chama esse percentual de "72% das peças", mas o mede em metros, e é assim que ele deve ser lido. Um terço do volume vira ripa, e três quartos do comprimento comprado viram peça. A frase "70% de desperdício" só diz alguma coisa quando declara de qual das duas medidas está falando.

**A dependência não está só no adesivo. Está no intermediário químico.** O mesmo texto de 2021 registra que o gargalo do PU vegetal brasileiro não é a mamona, que o país produz, e sim o **MDI**, isocianato importado, cuja única fabricante global havia encerrado a operação no Brasil (TAKWARA, 2021). É a mesma estrutura de dependência que aparece no laminado colado, onde o adesivo estrutural vem da Alemanha, e ela sobrevive à troca de resina. Plantar a matéria-prima e dominar a formulação não bastam se o intermediário químico continua vindo de fora. A afirmação é do texto autoral de 2021, e não a conferi contra dados industriais atualizados. Fica como problema a verificar, não como fato consumado.

**O que sobra do colmo é problema de custo e pode ser matéria-prima de outra cadeia.** Se um terço do volume vira ripa, dois terços viram aparas, serragem e descarte por defeito, e o destino dessa fração decide se a conta fecha. O mesmo levantamento sugere destinar o descarte a artesanato, carvão, palito e varetas (fólio 451), e lista os destinos sem medir o que cada um exige em preparo, secagem ou contaminação. Aqui há um número que muda a conversa, e ele vem de uma avaliação de ciclo de vida. Um estudo de 2025 mediu, do berço ao portão, a produção artesanal de 1 kg de colmo tratado de *Guadua angustifolia* numa unidade de Rio Branco, no Acre. Na normalização adotada, a **toxicidade carcinogênica humana** respondeu por cerca de **93%** do impacto potencial estimado, e **91%** desse impacto veio dos **resíduos contaminados**, isto é, aparas, cortes e colmos descartados que carregam o preservativo (ARAUJO et al., 2025, p. 7). O mesmo trabalho mede que **25%** da matéria-prima encaminhada ao tratamento químico se perde no processo e que **10%** da água usada na etapa química é descartada direto no solo (pp. 7-8).

Três leituras desse resultado precisam ser separadas. A primeira é que é modelo de uma unidade, não taxa de câncer em trabalhador. A segunda é que o impacto está no destino do resíduo, e não no colmo que virou produto. A terceira é a que interessa a este capítulo, e ela é desconfortável para o discurso do aproveitamento integral. **Se o resíduo carrega preservativo, ele não é matéria-prima neutra.** Apara tratada com boro não deve ir para queima, para decomposição ao ar livre nem para manipulação sem controle, porque o composto que a torna durável é o mesmo que a torna problema no fim da linha. A frase "resíduo é recurso" só vale depois que se respondeu com o quê o resíduo foi contaminado.

E há uma saída que estabiliza em vez de dispersar. Incorporar a serragem e as aparas a um aglomerante que as encapsule transforma um resíduo problemático em bloco. **Tijolos e painéis de biomassa prensada com poliuretano vegetal** são uma proposição que venho formulando, e a lógica é fechar o contaminante dentro da matriz curada em vez de espalhá-lo (TAKWARA, 2026). Ela vale para painel, bloco e revestimento, e não vale para nada que exija queima ou contato com solo e água sem ensaio de lixiviação, que aliás não existe. Do outro lado está o caminho que o próprio estudo sugere, e ele é melhor do ponto de vista da cadeia, usar carga preservativa que não inviabilize a conversão térmica, porque aí a apara com boro deixa de ser passivo e volta a ser insumo para carvão e carvão ativado. A purificação de água por adsorvente de bambu é justamente onde esse caminho desembocaria, e é assunto de saneamento, com literatura própria e com um estudo em andamento. Registro a bifurcação, e não a resolvo.

O gargalo financeiro que o mesmo autor enumera é outro. O custo final do laminado vem principalmente do **preço do adesivo estrutural, que é importado da Alemanha** (ALMEIDA, 2017, fólio 449). Os outros dois gargalos declarados são o rendimento do colmo e a falta de plantações comerciais sistemáticas. Um produto que depende de insumo importado e aproveita um terço do volume da matéria-prima tem o custo determinado por esses dois fatores.

## O que a obra construída revela e o ensaio não

Ensaiar é uma coisa, ficar de pé por onze anos é outra. Poucas obras foram examinadas depois de prontas, e elas dizem coisas que nenhum laboratório diz.

**As obras que eu acompanhei não entram nesta lista, e é importante dizer por quê.** Entre 2018 e 2019 participei de construções comunitárias em escala real, o Mutirão do Bem Viver, no território Xukuru do Ororubá, em Sobradinho, com colmo roliço, hiperadobe e fechamento em terra, e as oficinas e mutirões que se seguiram no LaPeCFaS e no IFB Planaltina. Essas obras ficaram de pé, e isso documenta capacidade de construir, aplicação de técnica e mobilização comunitária. O que elas não documentam é desempenho estrutural, atendimento normativo, durabilidade ou segurança de uso. Ninguém mediu flecha, ninguém instrumentou ligação, ninguém fez inspeção periódica com protocolo. Obra que permanece de pé é observação, e observação não é ensaio. A lista abaixo é de obras examinadas por pesquisadores com método, e é delas que tiro conclusão.

Há também o caso intermediário, que é o mais instrutivo e o menos publicado, a obra examinada **durante** a execução, antes de existir como objeto acabado. Um protótipo de habitação de interesse social no Vale do Ribeira foi projetado por duas pesquisadoras da FAU da USP com as duas espécies mais abundantes do local, *Dendrocalamus giganteus* na estrutura com cerca de **15 cm** de diâmetro e *Bambusa tuldoides* nos painéis, sobre radier, com encaixes em boca de pescado adaptada para corte reto e painéis de 2,25 por 0,75 m (NOIA; YOSHIOKA, 2017, fólios 355 e 363). O capítulo não traz um único resultado mecânico quantitativo, e não é falha. O que ele mediu foi outra coisa. A conclusão é que a mão de obra é o gargalo, porque grande parte das etapas exigia no mínimo duas pessoas, e que a técnica não é evidente para quem não foi formado nela, ao ponto de o texto afirmar que a introdução dessas práticas "necessita que haja formação mínima da mão de obra" (fólio 366). A decisão de projeto que sustenta isso é uma escolha de linguagem. As autoras organizaram a sequência construtiva para que o material tivesse "uma simples leitura" pela população local, e só depois pudesse ser reelaborado em configurações mais complexas (fólio 365).

Isso completa a frase com que esta seção abre, e com um dado que nenhuma outra fonte trazia. A patologia do quiosque acreano e o abandono da ligação paulista mostram obra que **falhou**; o protótipo do Vale do Ribeira mostra obra que **se fez**, e nomeia o custo que não aparece em nenhum memorial. Quem constrói precisa saber construir. O capítulo também relata o que apareceu de material no caminho, fissuras no reboco e rachaduras na secagem, sem tratá-las como falha do sistema.

Um levantamento paulista cobre 16 obras erguidas entre 2003 e 2023, das quais 6 estudadas em campo (BUSSINGER, 2024, p. 28). O detalhe que salta é uma ausência. Cinco espécies dominam, as do INBAR e a *Guadua angustifolia*, e a *Guadua angustifolia*, referência mundial de bambu estrutural, não aparece na amostra (p. 30). O país constrói com o que tem, não com o que a literatura consagra.

A outra ponta da mesma questão está no Acre. Um quiosque público examinado após onze anos, com o colmo tratado por imersão em preservante a 5% e sem manutenção programada, apresentava patologia em 55 de 55 peças de cobertura, com fissuras em 100% delas e fissuras longas em 98% (AFONSO, 2025, PDF p. 4). O tratamento foi feito; o que faltou foi o programa de manutenção.

Há ainda uma contradição produtiva entre duas obras, e ela vale mais que qualquer uma delas isolada. Uma ligação em boca de peixe está abandonada em São Paulo desde 2003 por problemas de desempenho (BUSSINGER, 2024, p. 122), e a mesma ligação segue em uso numa obra goiana de 2022 (SANTOS, 2024, p. 146). A prática construtiva do país não é uniforme, e a norma, quando existe, não a uniformiza.

Um antecedente que a literatura recente raramente cita fecha essa parte. Em 1990, uma dissertação da Politécnica da USP já ensaiava casas de painel bambu-argamassa para habitação de baixa renda, com 16 vigas de 3 por 20 por **120 cm** de *Bambusa gigantea* e três tratamentos; o frio asfalto deu a menor absorção de água em **24 h**, 2,3% (CORDERO, 1990, p. 51), e a conclusão recomendava o sistema para habitação de baixa renda (p. 112). Trinta e cinco anos depois, o Brasil ainda discute se o bambu serve para habitação de baixa renda.

## Duas coisas que o material não faz, embora se diga que faz

**Amortecer uma estrutura.** O bambu amortece muito como material. Em segmentos de colmo em balanço, mediu-se 1,518% para *Dendrocalamus giganteus*, 1,322% para *Phyllostachys aurea* e 0,989% para *Guadua angustifolia*, contra 0,332% do aço na mesma geometria de corpo de prova (ROSA; GHAVAMI, 2005, p. 70). É de três a quatro vezes e meia o amortecimento do aço. O limite aparece no mesmo parágrafo. Esse número é de material, medido num segmento de 0,33 a 1 m, sem ligação nenhuma. Numa estrutura real, o amortecimento vem sobretudo das ligações e do atrito entre componentes, e existe um único ensaio em mesa vibratória, de modelo reduzido na escala de 1 para 20 (PUMA, 2014).

**Sismo.** Terremoto é o teste final de qualquer sistema construtivo em país tropical de risco, e há um único ensaio, um modelo misto de bambu e concreto armado. A obra mede deslocamento relativo de nível, não distorção de pavimento, e transforma um no outro por cálculo. A deriva resultante, 7,6 por mil, passa o limite de 7 por mil que a norma peruana de concreto armado admite, e fica dentro dos 10 por mil que a mesma fonte aceita para bambu e madeira (ALVAREZ, 2014, p. 110). A estrutura que serve de referência para o sistema misto já nasce fora do limite que ela mesma usa como régua. O manual internacional acrescenta um dado que explica por que esse assunto avança devagar. Sistemas projetados pela ISO 22156 ficam limitados a um fator de modificação sísmica de 1,5, e o manual registra que códigos do Equador e da Colômbia permitem 2 (TRUJILLO et al., 2025, fator 1,5 na p. 109, o 2 dos códigos do Equador e da Colômbia na p. 117).

Uma ressalva de método vale mais que o número. Esse ensaio foi feito em mesa vibratória de escala reduzida, e a aceleração foi medida com o acelerômetro de um telefone celular, porque o laboratório não tinha acelerômetros. O autor declara o expediente no resumo, e isso não desqualifica o trabalho. É o que a restrição de meios permitiu. Mas significa que o resultado mede uma tendência de escala, não uma resposta de protótipo.

## O que ainda não sabemos, e o que isso muda

Toda revisão séria termina com uma lista de perguntas, e não com um quadro completo. As que vêm abaixo são as que a leitura das fontes deixou abertas, e cada uma tem consequência direta para quem constrói.

**A degradação alcalina da fibra dentro do cimento.** O mecanismo é conhecido. Ao hidratar, o cimento libera hidróxido de cálcio e o meio passa de pH 12; nesse ambiente a lignina e a hemicelulose da fibra vegetal são atacadas, e a fibra perde resistência ao longo de meses e anos. Um trabalho de 2025 sobre aderência bambu-concreto resume o estado da questão sem meias palavras, ao dizer que a incompatibilidade do pH do concreto destrói a camada de fibras de celulose do bambu (SASAHARA, 2025, PDF p. 25, fólio 23). É ataque químico que começa no primeiro dia e não depende de clima úmido, ao contrário de cupim e fungo.

O que existe de medição brasileira é o compósito, não a fibra. Doze formulações de argamassa de cimento e areia com partículas de bambu a **5%** e **8%**, com três tratamentos de partícula (água quente, cal hidratada, soda cáustica) e dois cimentos, medidas em compressão simples de **11,83 a 15,59 MPa** e diametral de **2,01 a 2,71 MPa**, com diferença estatística entre tratamentos (BERALDO, 2017, Tabela 4, fólio 467; tratamentos na Tabela 1, fólio 459). O melhor arranjo declarado pelo autor combina partícula tratada em cal, teor de 5% e cimento CP V-ARI. E há um dado de exposição que nenhuma outra fonte trazia. Telhas de compósito similar, produzidas em 1999, expostas por mais de dezessete anos sem mancha na face superior, com partículas aparentemente íntegras sob microscopia eletrônica (fólio 469).

Essa fonte mostra que o compósito resiste e que a telha se mantém; não mostra a curva de degradação da fibra. A pergunta continua, e agora tem fronteira. Existe testemunho de exposição longa, não existe série temporal de resistência. Quem quiser fechá-la precisa medir resistência ao longo do tempo, e não inferi-la da microscopia de uma amostra antiga.

**A série longa de durabilidade.** Existem ensaios acelerados e existe registro de patologia em obra, mas não existe série de exposição longa com manutenção documentada. Os manuais enumeram as três causas de deterioração, besouro, cupim e fungo, e fixam o limiar de umidade da podridão em **20%** (KAMINSKI et al., 2016, as três causas na PDF p. 2; os 20% na PDF p. 4), mas a coluna de vida útil por exposição é, por admissão do próprio manual, inferida da madeira e não medida em bambu.

**O valor de projeto.** Não existe valor característico com coeficiente de minoração calibrado para o bambu brasileiro. A norma equatoriana entrega tensões admissíveis, a ISO entrega capacidades com coeficiente de segurança, a academia entrega médias, e nenhuma das três entrega o insumo que um projetista daqui precisa. Não é ausência de procedimento normativo. É ausência do número que alimenta esse procedimento, medido com a sistemática que uma norma de projeto exige.

**A transferência entre espécies.** Quase toda medição mecânica é de uma espécie por estudo, e o trabalho mais citável ensaia dois colmos por espécie, limitação que o próprio autor registra (SCHARFENBERG et al., 2024, p. 7). Com dois colmos não se estima variação, e o que vale para uma espécie não se transfere por analogia.

**A cadeia amazônica.** O que se mede é compressão de ripa em laboratório do Sudeste, painel em bancada, patologia em um quiosque no Acre. Não se mede a sequência que vai do colmo colhido na floresta ao elemento instalado com controle de qualidade. Existe uma revisão que compara *Guadua weberbaueri* com *G. angustifolia* e *D. giganteus* e encontra semelhanças em tração, compressão e flexibilidade (COREIA et al., 2025, PDF p. 4), mas compatibilidade apontada é agenda de pesquisa, não dado consolidado.

Nenhuma dessas lacunas é lamento: cada uma é pergunta com desenho possível, e nenhuma exige equipamento de fronteira. Exige protocolo, amostra e registro, que é justamente o que falta para o bambu brasileiro.

- Qual é a curva de degradação alcalina da fibra de bambu em matriz cimentícia, medida em série temporal de resistência, e não inferida de uma amostra antiga?
- Qual é o coeficiente de variação da capacidade de ligação por entalhe em amostra maior, e existe valor característico, e não apenas média?
- Quanto o adesivo de PU de mamona recupera de pré-tensão numa amarração de colmo que retrai com a secagem?
- Qual é o balanço de massa e de energia de uma unidade de tratamento autotérmico comunitária, medido, e não observado?
- O que acontece com as aparas com adesivo curado quando entram na cadeia de pirólise, e qual é o limite de contaminação?

Uma ressalva de alcance, que vale para todas as cinco: não encontrar um estudo não prova que ele não exista. Ausência de fonte localizada é ausência de fonte, e não veredito sobre o mundo.

## O que a evidência permite concluir

O que a medição já sustenta pode ser usado sem pedir mais nada. O que vem depois disso é hipótese de trabalho, com desenho de ensaio declarado, e lê-la como recomendação técnica seria erro de leitura.

### O que a medição já sustenta

Número de bancada não é valor de projeto, e isso vale antes de qualquer outra coisa. Um módulo de ruptura de **311,80 MPa** (SÁ, 2022, p. 69, Tabela 5.4) é resultado de prensa a **140 °C** e **5 MPa**, não de peça instalada em obra. Entre a média medida e o número que se usa na conta há duas etapas distintas. O valor característico, que é um tratamento estatístico do que foi medido, e a resistência de cálculo, que aplica a esse característico o coeficiente de minoração previsto na norma de projeto. No caso da ligação ensaiada sob a ISO 22156, o característico ficou em 48,5% da média, na razão entre 693 N e 1428 N (HARRIES; ROGERS; BRANCACCIO, 2022, p. 8-9), e o coeficiente de projeto ainda vem depois disso. Para o bambu brasileiro, esse coeficiente calibrado não existe.

A conexão é o gargalo, e é onde a média engana mais. Projetar a ligação antes de fechar a forma da peça é o que a literatura sustenta com mais consistência.

A umidade precisa estar controlada antes de a peça ser fechada. Entre 12% e 19% a resistência à tração paralela medida varia pouco, e é fora dessa faixa que a queda aparece (GUTIÉRREZ-GONZÁLEZ; TAKEUCHI-TAM, 2014, artigo original, p. 249; PDF p. 6). Mas a umidade de equilíbrio acompanha o clima, e uma peça estabilizada num galpão seco não está estabilizada numa obra úmida.

**Adesivo de uso exterior tem nome e tem contraindicação, e a contraindicação é medida.** O PVAc é termoplástico e não resiste à água, e há um caso extremo medido. Painéis compensados de *Guadua weberbaueri* colados com PVAc a **180 g/m²**, prensados a frio a cerca de **8 kgf/cm²** por seis horas, foram submetidos à saturação de 24 horas e **se desfizeram**, ao ponto de não ser possível medir absorção nem inchamento (LIMA et al., 2017, fólio 592). O mesmo capítulo mede o que acontece quando o painel fica seco. Ganha o dobro da resistência da sumaúma na flexão paralela às fibras, 51,47 contra **25,94 MPa** (Tabela 6, fólio 594), e perde para um terço na perpendicular, 12,84 contra **44,56 MPa** (Tabela 7, fólio 596), diferença que o próprio autor atribui à laminação, três lâminas com uma transversal contra sete com três. Para quem especifica, a regra que sai disso não é sobre bambu. É sobre cola. PVAc é de interior, e o ensaio de água não é opcional na especificação, porque é ele que revela o que a média seca esconde.

Presuma fissura. Ela apareceu em 100% das peças de cobertura do quiosque examinado depois de onze anos (AFONSO, 2025, PDF p. 4), e retira de 61% a 75% do torque de uma seção nos três colmos ensaiados (KRAVTSOVA, 2011, p. 83, 86 e 89). O que se controla é a consequência, que se traduz em detalhe, redundância e inspeção.

Trate a durabilidade como sistema, não como produto. Manutenção programada, proteção contra sol e chuva e redundância pesam tanto quanto o preservativo, e a norma equatoriana chega a datar a manutenção, exigindo reaperto dos parafusos seis meses após a construção e inspeção anual (MORÁN UBIDIA, 2016, pp. 41-60).

**O que reivindico, e o que não reivindico.** Não reivindico a descoberta de propriedade nenhuma do bambu. Resistência, módulo, retração e degradação foram medidos por outros, e aqui apenas leio o que eles mediram. O que proponho é uma integração, e ela tem nome, que é disponibilidade da matéria-prima no território, preservação, transformação, conexão, desempenho estrutural, capacidade produtiva local, formação técnica e aproveitamento responsável da fração residual, tratados como um problema só e não como oito assuntos separados. Essa arquitetura integrada é **proposição de pesquisa**, não sistema validado, e a diferença entre as duas coisas atravessa o texto inteiro.

### O que ainda depende de ensaio

Estas são hipóteses do autor, não resultado de medição. Cada uma vem com o desenho de ensaio que a testaria, e nenhuma delas tem número hoje.

*A janela térmica.* O programa de calor mede degradação depois da exposição, e não avaliou eficácia de preservação, resistência a fungo ou a inseto nem durabilidade em serviço. De uma curva de perda não sai receita de tratamento. Receita exige ensaio de eficácia. A hipótese, a ser testada, é que exista uma combinação de tempo e temperatura que estabilize o colmo sem levar a tração abaixo do que a peça precisa; encontrá-la é objeto de ensaio, e ninguém o fez ainda.

*A amarração de ofício como conexão calculável.* A documentação de oficina sustenta que o procedimento existe e descreve como se faz, e não sustenta capacidade estrutural, durabilidade, manutenção da pré-tensão nem equivalência com braçadeira metálica. A hipótese é usar fio impregnado com resina de mamona em lugar de fio com cianoacrilato, e ela depende de duas coisas que faltam, um protocolo de execução que fixe número de voltas, diâmetro do fio, pré-tensão e critério de aceitação, e um ensaio de tração em ciclos de umidade.

*O feixe de ripas no lugar do parafuso.* É o mesmo estatuto, coerente como proposta, sem medição. O feixe é do mesmo material, dilata junto e trabalha contra fibra na parede do furo; o que o condena ou aprova é o cisalhamento transversal, que é a direção fraca do bambu, e isso só se sabe ensaiando. O dimensionamento por área de seção, 240 a 480 mm² contra os 23,8 mm² do parafuso, indica que o feixe deixa de ser pino e passa a ser trecho de amarração, o que muda a geometria do entalhe. Nenhuma das três alternativas tem número hoje, e o programa que as compararia é um só. O mesmo push-out da geometria já ensaiada, trocando apenas o conector.

*A impermeabilização do colmo até que ele pare de responder à umidade.* Hipótese de campo, sem medição. Se se confirmar, a braçadeira rígida perde o defeito que hoje tem, e a amarração deixa de ser necessária por esse motivo. O experimento que a testaria é medir o diâmetro do colmo ao longo de um ciclo anual, em peça tratada e não tratada.

## Nota metodológica e de autoria

Este texto resulta de duas coisas que se juntaram, revisão documental de literatura científica e normativa de acesso aberto, e experiência de campo em construção com bambu. Comecei a trabalhar com o material em **2010**; a partir de **2018** essa trajetória passou a ter registro institucional, com o curso de capacitação em manuseio do bambu na Faculdade UnB Planaltina, o laboratório LaPeCFaS, o projeto de extensão PEAC 60224, a unidade de tratamento autotérmico do IFB Campus Planaltina e os mutirões comunitários.

A página entre parênteses é a do exemplar impresso. Quando o documento não traz numeração impressa, a referência diz "PDF p. N" e aponta a página do arquivo; tabela e figura vêm nomeadas, para que a conferência não dependa do número sozinho. Duas fontes citadas são notas técnicas de ofício, e não estudos. Descrevem procedimento, não desempenho. Duas obras entraram pela leitura do resumo, e estão marcadas como tal na bibliografia.

O trabalho é voluntário, sem vínculo institucional ativo e sem financiamento. Isso define o alcance da pesquisa. Parte da literatura fica atrás de assinatura institucional, parte atrás de paywall, e parte não aparece em buscador aberto. Por isso as lacunas apontadas aqui são perguntas sobre o que existe e está fora de alcance, não prova de que o assunto não tenha sido estudado.

Isto não é manual de cálculo, não é homologação e não substitui projeto com responsabilidade técnica. Um número de ensaio não vira valor de projeto sem coeficiente de minoração calibrado, e é exatamente esse coeficiente que falta para o bambu brasileiro.

**Autoria.** O juízo é meu, Fabio Takwara. O levantamento, o recorte do que entra, a tese que articula o texto, a decisão de custodiar cada fonte e a responsabilidade pelo que está escrito são humanos. A redação foi assistida por inteligência artificial, sob minha direção, com revisão e correção em rodadas sucessivas; a ferramenta não julga o que a fonte vale, não decide o que o texto afirma e não homologa nada. A escolha do que afirmar, e a responsabilidade por afirmar, continuam sendo de quem assina.

As fontes primárias e os registros de conferência ficam disponíveis no Acervo Soberania Tecnológica, para quem quiser conferir página por página o que está escrito aqui.

## Perspectivas

A questão estrutural não se encerra na resistência mecânica, e é isso que o percurso mostrou. Antes de chegar à obra, o bambu é um organismo vivo, dentro de um ecossistema. O que se sabe sobre ele depende de espécie, de manejo, de sanidade e de preservação, e cada uma dessas etapas muda o que o material será depois. Depois de chegar à obra, o que sobra do colmo continua sendo matéria. A fração que não vira ripa pode virar celulose, compósito, carvão, biochar ou energia, e o destino dessa fração decide tanto o custo quanto o balanço ambiental da cadeia.

Este é o primeiro de uma série de estados da arte em prosa, e a série se organiza por **fluxo material**, e não por disciplina, indo de planta e território; colheita; processamento; componente; uso e manutenção; resíduo; conversão; retorno ao ambiente. Cada volume cobre um trecho desse percurso, e a ligação entre eles se faz pelos fluxos, não por capítulos justapostos.

Os dois próximos volumes são os que a prática já indicou. **Tratamentos e preservação**, onde a unidade do IFB Planaltina e a literatura de calor e de produto químico se encontram, com a pergunta sobre exposição humana e destino dos resíduos que aqui só delimito. E **PU vegetal e biocompósitos**, que começa no texto de 2021 citado acima e precisa separar, com rigor, a planta e suas sementes tóxicas, o óleo processado e o polímero formulado.

Depois deles vêm os volumes de ecologia e manejo, biomassa e energia, carbono e biochar, até a questão que organiza todos. Em que condições o conhecimento sobre recursos renováveis se converte em capacidade tecnológica local, regeneração e autonomia, sem deslocar risco ambiental e humano para outro território ou para outra geração. A sequência é prioridade de investigação, não calendário.

Meu interesse nunca foi só saber se é possível construir com bambu. É compreender em que condições se desenvolve, a partir do que existe em cada território, uma capacidade tecnológica que seja ambientalmente responsável, socialmente acessível e cientificamente fundamentada. Se estas páginas servirem para que outras pessoas formulem as próprias perguntas e encontrem caminho para investigá-las, cumpriram o que se propuseram.

## Referências

As entradas seguem a NBR 6023: autor em caixa alta, título em negrito, imprenta e edição quando existem, identificador quando existe. Onde a fonte não declara local ou editora, a entrada não traz esse campo. Três obras entraram pela leitura do resumo e a entrada diz isso; o texto de Takwara (2021) é peça de divulgação, citada como antecedente da pergunta e não como fonte científica.

[1] AFONSO, Dixon Gomes. **Patologias em estruturas de bambu: estudo de caso do Quiosque do Coco, Rio Branco, Acre**. CONTECC 2025 (CONFEA); FUNTAC, 2025.

[2] ALMEIDA, Jaime Gonçalves de. **Bambu como insumo industrial no Brasil: reflexão sobre o papel da pesquisa na produção do bambu laminado colado (BaLC)**. In: DRUMOND, Patrícia Maria; WIEDMAN, Guilherme (org.). **Bambus no Brasil: da biologia à tecnologia**. Brasília: Embrapa; Instituto Ciência Hoje; MCTIC, 2017. p. 439-453.

[3] ALVAREZ, Eduardo Puma. **Evaluación del desempeño dinámico de estructuras mixtas de bambú estructural y concreto armado mediante ensayos a escala con un simulador de aceleraciones sísmicas**. Cátedra Villarreal, v. 2, n. 1, p. 99-112, 2014. ISSN 2310-4767.

[4] ALVES, Larissa Fé. **Bambu engenheirado estrutural: caracterização da indústria global e uma revisão sobre o cross-laminated bamboo (CLB)**. 2025. Dissertação (Mestrado em Engenharia Civil) – Universidade Federal de São Carlos, São Carlos, 2025.

[5] ARAUJO, Letícia Medeiros de; GIANELLI, Bruno Fernando; MANCINI, Sandro Donnini; MEDEIROS, Gerson Araujo de. **Life cycle assessment of the artisanal bamboo pole (Guadua angustifolia) production in the Brazilian Amazon**. *Brazilian Journal of Science*, v. 4, n. 4, p. 13-28, 2025. DOI: 10.14295/bjs.v4i4.719.

[6] AZADEH, Arash. **Influência do calor nas propriedades físicas e mecânicas do bambu Dendrocalamus giganteus**. 2018. Tese (Doutorado em Engenharia Civil) – Pontifícia Universidade Católica do Rio de Janeiro, Rio de Janeiro, 2018. Original em inglês: *Heat influence on physical and mechanical properties of Dendrocalamus giganteus bamboo*.

[7] AZAMBUJA, Maximiliano dos Anjos et al. **Esquadrias de bambu laminado colado**. In: DRUMOND, Patrícia Maria; WIEDMAN, Guilherme (org.). **Bambus no Brasil: da biologia à tecnologia**. Brasília: Embrapa; Instituto Ciência Hoje; MCTIC, 2017. p. 511-525.

[8] BERALDO, Antonio Ludovico. **Uso de compósitos de argamassa de cimento e areia com adição de partículas de bambu na produção de telhas**. In: DRUMOND, Patrícia Maria; WIEDMAN, Guilherme (org.). **Bambus no Brasil: da biologia à tecnologia**. Brasília: Embrapa; Instituto Ciência Hoje; MCTIC, 2017. p. 456-473.

[9] BOTERO CORTÉS, Luis Fernando. **Manual de industrialização do bambu**. Projeto COMPYMEFOR (RITIM; SAGPyA; União Europeia), 2006. Anexo 2 do material didático do curso.

[10] BUSSINGER, Brianna Catharina. **Bambu: sistemas estruturais contemporâneos na prática arquitetônica**. 2024. Dissertação (Mestrado em Arquitetura e Urbanismo) – Faculdade de Arquitetura, Urbanismo e Design, Universidade de São Paulo, São Paulo, 2024. DOI: 10.11606/D.16.2024.tde-21012025-125540.

[11] **Conexões em bambu**. Rede Bambus, 2002. Relatório técnico da seção *reports/connect*, impresso em 27 out. 2002. Original: *Bamboo Connections*, série *Construction with Bamboo*. Sem autoria identificada no documento.

[12] CORDERO, Valentin Mamani. **Casa de painéis de bambu-argamassa**. 1990. Dissertação (Mestrado) – Escola de Engenharia de São Carlos, Universidade de São Paulo, São Carlos, 1990. DOI: 10.11606/D.18.1990.tde-25032026-113412.

[13] COREIA, Cândido Ricardo Tomazoni et al. **Bambu: características e possibilidades de uso de espécies nativas da Amazônia na construção civil**. CONTECC 2025 (CONFEA); UFAC; UnB, 2025.

[14] CORTEZ-BARBOSA, Juliana et al. **Materiais lignocelulósicos reforçados com lâminas de bambu**. In: DRUMOND, Patrícia Maria; WIEDMAN, Guilherme (org.). **Bambus no Brasil: da biologia à tecnologia**. Brasília: Embrapa; Instituto Ciência Hoje; MCTIC, 2017. p. 540-551.

[15] GHAVAMI, Khosrow; MARINHO, Albanise B. **Propriedades geométricas e mecânicas de colmos dos bambus para aplicação em construções**. Engenharia Agrícola, Jaboticabal, v. 23, n. 3, 2003.

[16] GODOY JÚNIOR, André Luiz Pereira de. **Effects of alkali pretreatment and drying methods on densification process of bamboo**. 2024. Dissertação (Mestrado em Ciência dos Materiais) – Faculdade de Zootecnia e Engenharia de Alimentos, Universidade de São Paulo, Pirassununga, 2024. DOI: 10.11606/D.74.2024.tde-29072024-092748.

[17] GOSS, Clint. **Binding a flute to repair or prevent cracking**. Flutopedia, versão 4.25 de 30 mar. 2026. Captura web integral de 3 dez. 2026.

[18] IMPERVEG POLÍMEROS INDÚSTRIA E COMÉRCIO. **UG 132 A: resina impermeabilizante de poliuretano vegetal**. Ficha técnica de produto, s.d. Valores declarados pelo fabricante, sem medição em bambu.

[19] GUTIÉRREZ-GONZÁLEZ, Mateo; TAKEUCHI-TAM, Caori Patricia. **Efecto del contenido de humedad en la resistencia a tensión paralela a la fibra del bambú Guadua angustifolia Kunth**. Scientia et Technica, 2014. ISSN 0122-1701. O DOI atribuído pela revista não resolve em doi.org nem no CrossRef; marcado como sem DOI confirmado.

[20] HARRIES, Kent A.; ROGERS, Chase; BRANCACCIO, Matthew. **Bamboo joint capacity determined by the ISO 22156 full joint test provisions**. Advances in Bamboo Science, v. 1, art. 100003, 2022. DOI: 10.1016/j.bamboo.2022.100003.

[21] HIDALGO LÓPEZ, Oscar. **Manual de construcción con bambú**. Estudios Técnicos Colombianos; Centro de Investigación de Bambú y Madera (CIBAM), 1981.

[22] HONG, Chaokun et al. **Review on connections for original bamboo structures**. Journal of Renewable Materials, v. 7, n. 8, p. 713-730, 2019. DOI: 10.32604/jrm.2019.07647.

[23] KAMINSKI, Sebastian et al. **Uso estrutural do bambu. Parte 2: durabilidade e preservação**. The Structural Engineer, v. 94, n. 10, p. 38-43, 2016.

[24] KRAUSE, João Queiroz. **Desenvolvimento de elementos especiais de bambu para treliças espaciais**. 2009. Dissertação (Mestrado) – Pontifícia Universidade Católica do Rio de Janeiro, Rio de Janeiro, 2009.

[25] KRAVTSOVA, Daria. **Estudo experimental de bambu da espécie Phyllostachys pubescens sob torção e flexão**. 2011. Dissertação (Mestrado) – Pontifícia Universidade Católica do Rio de Janeiro, Rio de Janeiro, 2011.

[26] LAO, Hange. **Conexões para estruturas de bambu**. IOP Conference Series: Earth and Environmental Science, v. 783, art. 012028, 2021. DOI: 10.1088/1755-1315/783/1/012028.

[27] LIMA, Daniel do Nascimento; AFONSO, Dixon Gomes; PONTES, Suelem Marina de Araújo. **Guadua weberbaueri, nova matéria-prima para painéis compensados**. In: DRUMOND, Patrícia Maria; WIEDMAN, Guilherme (org.). **Bambus no Brasil: da biologia à tecnologia**. Brasília: Embrapa; Instituto Ciência Hoje; MCTIC, 2017. p. 580-600.

[28] MARTINS, Gabriela de Medeiros Lopes. **A industrialização do bambu e a sustentabilidade: análise da potencialidade técnica do laminado colado na produção de componentes da construção civil no Brasil**. 2021. Dissertação (Mestrado) – Universidade de Brasília, Brasília, 2021. Disponível em: https://repositorio.unb.br/handle/10482/42575.

[29] MARÇAL, Vitor Hugo Silva. **Análise comparativa de normas técnicas internacionais para o emprego do bambu-colmo em estruturas prediais**. 2018. Dissertação (Mestrado em Arquitetura e Urbanismo) – Universidade de Brasília, Brasília, 2018.

[30] MENDES, Rafael Farinassi et al. **Painéis aglomerados produzidos com bambu**. In: DRUMOND, Patrícia Maria; WIEDMAN, Guilherme (org.). **Bambus no Brasil: da biologia à tecnologia**. Brasília: Embrapa; Instituto Ciência Hoje; MCTIC, 2017. p. 567-579.

[31] MORÁN UBIDIA, Jorge; MINISTERIO DE DESARROLLO URBANO Y VIVIENDA. **Estructuras de Guadúa (GaK): código NEC-SE-GUADÚA**. [S.l.]: MIDUVI, 2016.

[32] NOIA, Paula Regina da Cruz; YOSHIOKA, Erica Yukiko. **Sistema construtivo em bambu para habitação de interesse social**. In: DRUMOND, Patrícia Maria; WIEDMAN, Guilherme (org.). **Bambus no Brasil: da biologia à tecnologia**. Brasília: Embrapa; Instituto Ciência Hoje; MCTIC, 2017. p. 349-367.

[33] PEREIRA, Marco Antonio dos Reis. **Projeto Bambu: introdução de espécies, manejo, caracterização e aplicações**. 2012. Tese de Livre-Docência em Design e Construção com Bambu – Universidade Estadual Paulista, Bauru, 2012.

[34] REGHIN FILHO, José Ricardo. **Bambu laminado colado: produção, caracterização e aceitação cultural na região Noroeste do Paraná**. 2018. Dissertação (Mestrado em Engenharia Urbana) – Universidade Estadual de Maringá, Maringá, 2018.

[35] ROSA, Carolina Coelho da; GHAVAMI, Khosrow. **Análise experimental das propriedades dinâmicas dos bambus das espécies Guadua, Dendrocalamus e Aurea**. 2005. Dissertação (Mestrado) – Pontifícia Universidade Católica do Rio de Janeiro, Rio de Janeiro, 2005.

[36] RUSINQUE GUATIBONZA, Camilo Andrés. **Determinação experimental da tenacidade do bambu do modo I (KIC) e modo II (KIIC)**. 2009. Dissertação (Mestrado) – Pontifícia Universidade Católica do Rio de Janeiro, Rio de Janeiro, 2009.

[37] SANTOS, João Victor da Silva. **Poética da narrativa tectônica em projetos que utilizam o bambu como elemento estrutural do objeto edificado**. 2024. Dissertação (Mestrado em Arquitetura e Urbanismo) – Universidade Federal da Paraíba, João Pessoa, 2024.

[38] SASAHARA, Antonio Toshiharu. **Estudo da aderência do bambu ao concreto**. 2025. Trabalho de Conclusão de Curso (Bacharelado em Engenharia Civil) – Instituto Federal de Educação, Ciência e Tecnologia do Amazonas, Manaus, 2025.

[39] SCHARFENBERG, Hugo Rocha et al. **The flexural strength of three bamboo species from Brazil: a comparative study of internal and external lamina surfaces using static and dynamic bending properties**. Forests, v. 15, n. 4, art. 580, 2024. DOI: 10.3390/f15040580.

[40] SIQUEIRA, Thaís Pinto Lôbo. **Desenvolvimento de vigas compósitas de bambu laminado colado-bioconcreto de bambu: experimentação e modelagem**. 2025. Tese (Doutorado em Engenharia Civil) – COPPE, Universidade Federal do Rio de Janeiro, Rio de Janeiro, 2025.

[41] SÁ, Adriana Dominique da Costa Rocha de. **Caracterização das propriedades tecnológicas dos elementos de bambu densificado**. 2022. Dissertação (Mestrado em Ciências) – Faculdade de Zootecnia e Engenharia de Alimentos, Universidade de São Paulo, Pirassununga, 2022. DOI: 10.11606/D.74.2022.tde-27012023-145720.

[42] SÁNCHEZ CRUZ, Martha Lissette. **Caracterização física e mecânica de colmos inteiros do bambu da espécie Phyllostachys aurea: comportamento à flambagem**. 2002. Dissertação (Mestrado) – Pontifícia Universidade Católica do Rio de Janeiro, Rio de Janeiro, 2002.

[43] TAKWARA, Fabio. **O poliuretano vegetal**. Medium, 23 ago. 2021. Disponível em: https://medium.com/@fabiotakwara/o-poliuretano-vegetal-7bd807af7a20. Arquivo-mestre no repositório público do autor, sha256 `497b2446`. Texto de divulgação: não é fonte científica, e as afirmações que faz sobre o processo industrial não foram conferidas contra dados atualizados.

[44] TAKWARA, Fabio. **Tijolos ecológicos de biomassa prensada com poliuretano vegetal**. Nota técnica autoral, 2026. Proposição de pesquisa, sem ensaio de lixiviação ou de resistência associado.

[45] TARVERDI, Abasalt. **Investigation of the effect of orientations and different side arrangements of glued flattened-densified bamboo panels on physical and mechanical properties**. 2024. Dissertação (Mestrado) – Faculdade de Zootecnia e Engenharia de Alimentos, Universidade de São Paulo, Pirassununga, 2024. DOI: 10.11606/D.74.2024.tde-26032025-095928.

[46] UNIVERSIDADE DE BRASÍLIA. **Proposta de Ação de Extensão 60224: laboratório de pesquisa em construções e fazeres sustentáveis**. Faculdade UnB Planaltina; Decanato de Extensão, 2018. Plano de ação; registro de intenção, não de resultado.

[47] TRUJILLO, David; HARRIES, Kent A.; KAMINSKI, Sebastian; LOPEZ, Luis-Felipe. **Manual for the design of bamboo structures to ISO 22156:2021**. London: IStructE; INBAR, 2025. Tradução usada: *Manual para o projeto de estruturas de bambu conforme a ISO 22156:2021*.

[48] VENGALA, Jagadish; RAO, Raghunath Seshagiri. **Sustainable bamboo housing for the earthquake prone areas**. IOP Conference Series: Materials Science and Engineering, v. 955, art. 012019, 2020. DOI: 10.1088/1757-899X/955/1/012019. Resumo lido; texto integral sob paywall.

[49] YONEZAWA, Hiroshi. **Shakuhachi kanri kouza: tetsu wo mochiita hibi shuuri no teijun** (Curso de manutenção do shakuhachi: procedimento de reparo de fissuras com linha de náilon). Sítio do próprio autor, s.d. Captura web integral de 3 dez. 2026.

[50] ZHU, Jin; LV, Qingfang. **Shake table test of a bamboo frame structure**. Key Engineering Materials, v. 517, p. 217-221, 2012. DOI: 10.4028/www.scientific.net/KEM.517.217. Resumo lido; texto integral sob paywall.

## Glossário

Os termos abaixo aparecem no texto sem explicação, como se todo leitor já os conhecesse. Não é o caso. Cada verbete diz o que o termo é e, quando importa para o que está afirmado, o que ele não é.

**BaLC, bambu laminado colado.** O colmo é cortado em ripas, as ripas são tratadas, secas e coladas sob pressão, e o resultado é uma peça de seção retangular que se comporta como madeira laminada. É o produto que o texto chama de laminado.

**Bambu engenheirado.** Categoria que reúne os produtos feitos de bambu reconstituído por colagem, e não de colmo inteiro: o laminado colado, o bambu densificado, o painel de ripas justapostas e o CLB. "Engenheirado" descreve o processo, não a qualidade.

**CLB, cross-laminated bamboo.** O equivalente em bambu do CLT da madeira: camadas de bambu laminado cruzadas em ângulo reto e coladas, o que dá rigidez nas duas direções. Existir como categoria não significa estar normalizado no Brasil.

**CLT, cross-laminated timber.** Painel de madeira laminada cruzada. Aparece no texto só como comparação, porque é o produto de madeira que o bambu tenta substituir.

**Colmo.** O caule oco do bambu, com nós e entrenós. É a matéria-prima; a parede do colmo é o que vira ripa.

**Ripa.** Tira retangular de parede de colmo, cortada no sentido do comprimento. É a unidade do laminado, e a qualidade da ripa decide o que o laminado suporta.

**Densificação.** Prensar o bambu a quente até reduzir o volume e fechar os vazios internos. Aumenta a resistência e a massa específica, e o texto registra o custo disso: acima de certa temperatura e tempo, o material deixa de ser bambu.

**Módulo de elasticidade (MOE, E).** Quanto o material se deforma sob carga antes de romper. É o número que governa a flecha de uma viga; vem em GPa. Não é o mesmo que resistência.

**Módulo de ruptura (MOR).** A tensão máxima que o material suporta na flexão antes de romper, em MPa. Um MOR alto não garante rigidez, e o texto não confunde os dois.

**MPa, megapascal.** Um milhão de pascal, ou um newton por milímetro quadrado. Um MPa é cerca de dez vezes a pressão atmosférica.

**GPa, gigapascal.** Mil MPa. O aço tem módulo perto de 210 GPa; o bambu, entre 10 e 20 GPa.

**kg/m³.** Massa específica: quantos quilos por metro cúbico. Serve para comparar o peso do material com o da madeira e do concreto.

**kN, quilonewton.** Cerca de 100 kg de força. É a unidade de carga dos ensaios de conexão.

**fck, resistência característica do concreto.** O valor abaixo do qual, estatisticamente, só 5% dos corpos de prova ficam. É o número que a norma brasileira usa, e não a média.

**Push-out.** Ensaio que empurra uma peça contra a outra para medir quanto a ligação entre elas resiste antes de escorregar. Mede junta, não material.

**Nó e entrenó.** O nó é o anel rígido onde o colmo se divide; o entrenó é o trecho liso entre dois nós. A ripa sem nó é mais resistente, e o texto trata isso em número.

**Tratamento preservativo.** O que se faz com o colmo para que insetos e fungos não o consumam: imersão, calor, produto químico. O objetivo é a durabilidade, e não a resistência, mas o meio empregado mexe nas duas coisas, e o tratamento térmico é a prova: o texto mede perda de tração já a **150 °C**.

**Fólio.** A numeração impressa da própria obra. Quando o texto diz "fólio 450", é essa numeração. Quando diz "PDF p. 147", é a página do arquivo, usada quando o exemplar não tem numeração impressa.

**Norma de projeto.** O documento que diz como calcular, e não como medir. A ISO 22156 e a ABNT NBR 16828 são normas de projeto; a ISO 22157 é de ensaio.

**Fator de modificação sísmica (R).** O número que o código de um país adota para reduzir a força sísmica de cálculo, em troca de admitir dano controlado. O texto registra que o mesmo material recebe 1,5 num documento e 2 em códigos nacionais.

**ISO 22156, ISO 22157, ABNT NBR 16828.** A primeira é o projeto de estruturas de bambu-colmo, revisada em 2021 e derivada do antigo ISO/TR 22157; a segunda é o ensaio; a terceira é a norma brasileira de projeto, de 2020. As três aparecem no texto e não são intercambiáveis.
