# -*- coding: utf-8 -*-
"""Glossário A–H (bloco fixo da Parte II)."""

GLOSS = r"""
# PARTE II. Glossário técnico

> Para quem está começando. Cada verbete traz a definição, a unidade e, quando relevante, o número que este
> corpus mediu, com a ficha. Verbete sem unidade é conceito; com unidade, é grandeza.

## A. Solicitações e propriedades mecânicas

**Aderência (bond stress).** Tensão que se opõe ao escorregamento entre a armadura e o concreto que a envolve.
Unidade: MPa. Se a aderência falha antes do concreto, a armadura não trabalha. Neste corpus: 3,12 a 7,19 MPa em
tiras de bambu `navarro-2011-bambu-reforco-concreto` (p. 51).

**Anisotropia.** Propriedade de um material que tem comportamento diferente conforme a direção em que se mede. A
madeira e o bambu são fortemente anisotrópicos: a resistência ao longo das fibras é dezenas de vezes maior que a
resistência transversal. Consequência: todo número de material anisotrópico precisa declarar a direção.

**Compressão paralela às fibras.** Esforço que aperta a peça no sentido do comprimento das fibras. Unidade: MPa.
No bambu, é tipicamente a propriedade de referência do projeto. Neste corpus: 70,3 MPa sem nó e 63,4 MPa com nó
em ripa de *D. giganteus* `pereira-2012-projeto-bambu` (p. 104).

**Compressão perpendicular.** Esforço que aperta a peça atravessando as fibras, como no caso de uma viga que se apoia sobre outra. Muito menor que a paralela. Neste corpus: 1,4 MPa, e **só com o entrenó preenchido**
`marcal-2018-normas-internacionais-bambu` (p. 116).

**Cisalhamento.** Esforço que faz duas seções paralelas deslizarem uma sobre a outra, como numa tesoura. No bambu,
divide-se em *interlaminar* (entre as camadas de fibra da parede) e *paralelo* (no plano das fibras). Unidade: MPa.

**Ductilidade.** Capacidade de deformar-se muito antes de romper, avisando antes. O oposto é a **ruptura frágil**,
que acontece quase sem aviso. Este corpus mede uma ruptura frágil típica em nó de bambu laminado
`krause-2009-elementos-bambu-trelicas-espaciais` (p. 110–112).

**Flambagem.** Perda de estabilidade de uma peça esbelta sob compressão: ela encurva e colapsa muito antes de o
material atingir a resistência. Unidade de carga: kN. A fórmula de Euler prevê a carga crítica em função de
rigidez e comprimento. Neste corpus, a fórmula errou por −14% e por +33% em dois corpos de prova do mesmo
comprimento `sanchez-cruz-2002-phyllostachys-aurea-flambagem` (p. 98 e 104).

**Fluência.** Deformação lenta ao longo do tempo, sob carga constante. Relevante em estruturas de bambu, sobretudo
sob umidade alta.

**Módulo de elasticidade (MOE, E).** Rigidez do material na fase elástica: quanta tensão é precisa para produzir
uma unidade de deformação. Unidade: GPa (1 GPa = 1.000 MPa). Quanto maior, menos a peça se deforma. Neste corpus:
8,28 a 10,81 GPa no módulo **dinâmico** de três espécies `rosa-2005-propriedades-dinamicas-bambus` (p. 67), e 18,3
a 24,6 GPa no módulo **estático** de *Dendrocalamus* `azadeh-2018-calor-propriedades-dendrocalamus` (p. 127).

**Módulo de ruptura (MOR).** Tensão máxima de flexão que a peça suporta antes de romper. Unidade: MPa. Não é uma
propriedade pura do material: depende da seção e do esquema de ensaio.

**Módulo de cisalhamento (G).** Rigidez ao cisalhamento. Unidade: MPa. Neste corpus: G₁₃ = 1148 MPa em Mosô
`kravtsova-2011-torcao-flexao-moso` (p. 90).

**Resistência à tração.** Tensão máxima de estiramento antes da ruptura. Unidade: MPa. No bambu, é a propriedade
de maior valor absoluto e maior dispersão: 159 MPa de média numa síntese de 52 resultados
`sanchez-vivas-2019-propriedades-mecanicas-bambu-sintese` (p. 4).

**Tensão.** Força por unidade de área. Unidade: MPa (1 MPa = 1 N/mm² ≈ 10 kgf/cm²). Dizer "resiste 70 MPa" é
dizer "suporta 70 newtons em cada milímetro quadrado de seção".

**Tenacidade.** Capacidade de absorver energia antes de romper, incluindo a fase de propagação da trinca. Em
mecânica da fratura, mede-se por **K** (fator de intensidade de tensão, unidade MPa·m^0,5) ou por **G** (energia
liberada, kJ/m²). Neste corpus: K_IIC = 2,12 ± 0,15 MPa·m^0,5 e G_IIC = 0,45 kJ/m² em modo II
`rusinque-2009-tenacidade-modo-i-ii` (p. 60).

**Torção.** Esforço que gira uma seção em relação à outra, como o que um cabo de chave de fenda faz. Unidade de
momento: kN·mm. Neste corpus: 445 a 800 kN·mm em colmo inteiro `kravtsova-2011-torcao-flexao-moso` (p. 83–89).

## B. Estados, modos e teoria de fratura

**Modo I, II e III de fratura.** Três formas clássicas de a trinca se abrir: I = abertura perpendicular ao plano
(a "tração" da trinca); II = deslizamento no plano, no sentido do carregamento; III = rasgamento fora do plano.
**K_IC** é a tenacidade em modo I. Este corpus mostra que, no bambu, o modo I **não se realiza** como previsto: a
trinca desvia e corre paralela às fibras `rusinque-2009-tenacidade-modo-i-ii` (p. 55 e 62).

**Cisalhamento interlaminar.** Deslizamento entre camadas de fibra. É o modo de ruptura típico das ligações em
bambu laminado (tipo 3, "rasgamento"), e o que governa a carga de 10 kN do nó
`krause-2009-elementos-bambu-trelicas-espaciais` (p. 110–112).

**Lignina.** Polímero natural que liga as fibras de celulose e dá rigidez à parede celular. No bambu, é o elo fraco
entre fibras: sua resistência é da ordem de **4 MPa**, contra centenas de MPa da fibra
`rusinque-2009-tenacidade-modo-i-ii` (p. 54). É por isso que o bambu fendilha ao longo.

**Parênquima.** Tecido de células de parede fina que forma a matriz em volta das fibras, funcionando como
"enchimento" e reserva. É matriz, não fibra, e é o que colapsa primeiro com o calor
`azadeh-2018-calor-propriedades-dendrocalamus` (p. 129).

**Fibras (feixes vasculares).** Elementos alongados que dão resistência e rigidez. Sua fração volumétrica cresce do
interior para a casca do colmo, e é o principal preditor de resistência.

## C. Umidade e estabilidade dimensional

**Teor de umidade (TU, ou CH em espanhol).** Massa de água dividida pela massa seca, em percentual. Atenção: é
percentual **sobre a massa seca**, e por isso pode passar de 100%. Neste corpus: 80% a 150% no colmo verde
`montoya-2006-secagem-guadua-tropical` (p. 20).

**Umidade de equilíbrio (UE).** Teor de umidade que o material atinge quando fica em contato com ar a uma dada
umidade relativa, até estabilizar. Neste corpus: 6,27% a 35% UR, 10,87% a 65% UR e 12,15% a 85% UR a 20 °C
`montoya-2006-secagem-guadua-tropical` (p. 31). É por isso que a norma de projeto fixa 12%: é o valor de
referência de um clima temperado.

**Inchamento e retração.** Aumento e redução de dimensão com a entrada e a saída de água. São **anisotrópicos**:
no bambu, menos de 0,5% no sentido longitudinal contra 8% a 12% no radial
`azadeh-2018-calor-propriedades-dendrocalamus` (p. 131).

**Ponto de saturação das fibras (PSF).** Teor de umidade em que as paredes celulares estão saturadas e a água
começa a ocupar os vazios. Acima dele, o material praticamente não incha nem ganha resistência.

## D. Classes de solicitação, projeto e norma

**Tensões admissíveis.** Método de projeto em que se compara a tensão solicitante a uma fração da resistência:
σ_adm = f_último / FS. Mais simples que estados limites e mais conservador. É o método da ISO 22156 e da norma
equatoriana `inbar-2025-manual-projeto-iso-22156` (p. 31) `nec-2016-estruturas-guadua-equador` (p. 39).

**Estados limites.** Método de projeto que separa duas verificações: **último** (ruptura ou instabilidade: a estrutura não cai) e **de serviço** (deformação e vibração: a estrutura não incomoda). Usa coeficientes parciais
de majoração das ações e de minoração da resistência. O manual da ISO declara que o bambu **ainda não tem dados**
para calibrar esses coeficientes (p. 31), e é por isso que continua no método admissível.

**Valor característico (f_k, x_k).** Valor que caracteriza um lote de material, definido por estatística: no caso
de bambu, o **percentil 5**, ou seja, o valor abaixo do qual ficam só 5% dos resultados, com 75% de confiança. Não é a
média, e não é um valor de projeto: para chegar ao valor de cálculo, ainda se divide por um coeficiente.

**Percentil 5.** Numa série de ensaios ordenada, o valor que deixa 5% dos resultados abaixo dele. A norma
equatoriana exige no mínimo **20 ensaios** para estimá-lo `nec-2016-estruturas-guadua-equador` (p. 39); a ISO
recomenda **30 corpos de prova** por ensaio, por classe
`inbar-2025-manual-projeto-iso-22156` (p. 32).

**Coeficiente de variação (COV).** Desvio padrão dividido pela média, em percentual. Mede a dispersão relativa.
No bambu, o COV da tração chega a **90%**, contra 20% a 52% da madeira estrutural
`sanchez-vivas-2019-propriedades-mecanicas-bambu-sintese` (p. 4). Dispersão alta significa que a média diz pouco
sobre a peça que está na sua frente.

**Fator de segurança (FS).** Número pelo qual se divide a resistência para obter a tensão admissível. Quanto mais
variável o material, maior o FS. A ISO usa **FS = 2** no comportamento longitudinal e **FS = 4** onde há
fendilhamento `inbar-2025-manual-projeto-iso-22156` (p. 31–32).

**Esbeltez (λ).** Relação entre o comprimento da peça e a sua menor dimensão transversal (λ = L/i, onde i é o raio
de giração). Quanto maior, mais a peça flamba. A norma equatoriana proíbe λ acima de **150** em colunas
`nec-2016-estruturas-guadua-equador`.

**Serviço (classe de) e classe de uso.** Classificação pelo ambiente em que a peça vai ficar: interior seco,
interior úmido, exterior. Define quais tratamentos são exigíveis e qual vida útil se pode prometer. No manual
internacional, só três classes de uso são permitidas em estrutura permanente
`inbar-2025-manual-projeto-iso-22156` (p. 35).

**Entrenó (internó) e nó.** O nó é o diafragma transversal que interrompe o colmo; o entrenó é o trecho de parede
lisa entre dois nós. As propriedades mudam de um para o outro, e o comprimento do entrenó é máximo na região
central do colmo `ghavami-2003-propriedades-mecanicas-colmos` (p. 5).

## E. Produtos de bambu engenheirado

**Bambu laminado colado (glulam de bambu).** Lâminas retangulares de colmo coladas sob pressão, formando peças de
seção previsível. Ganha regularidade e perde resistência face à ripa original
`pereira-2012-projeto-bambu` (p. 104).

**Bambu laminado cruzado (CLB, *cross-laminated bamboo*).** Camadas de lâminas cruzadas em ângulo reto,
3 a 8 camadas, formando painel com rigidez nos dois sentidos
`alves-2025-bambu-engenheirado-clb` (p. 381).

**Bambu densificado.** Colmo aquecido e prensado até fechar os vazios e reduzir a espessura da parede. Ganha
resistência (MOR de 170 para até 312 MPa) e perde estabilidade dimensional (quatro ciclos de estabilização contra
um) `sa-2022-densificacao-dendrocalamus-asper` (p. 59 e 66).

**Compósito cimentício com bambu.** Mistura de fibra, partícula ou cinza de bambu em matriz de cimento ou
argamassa. Neste corpus, medido em argamassa `mendonca-2018-substituicao-cimento-cinzas-bambu` e em bioconcreto
com partículas `rmat-2024-bioconcreto-particulas-bambu`.

**Argamassa x concreto.** Argamassa = cimento + areia fina + água, sem agregado graúdo. Concreto = com agregado
graúdo (brita). A distinção não é acadêmica: resistências, trabalhabilidade e aplicação são diferentes, e trocar
uma pela outra invalida a transferência de resultados.

## F. Física e dinâmica das estruturas

**Amortecimento (ξ).** Fração da energia de vibração dissipada em cada ciclo. Unidade: percentual. Neste corpus:
1,518% em *D. giganteus*, contra 0,332% do aço na mesma geometria
`rosa-2005-propriedades-dinamicas-bambus` (p. 70). Não confundir amortecimento de **material** com amortecimento
de **estrutura**: numa obra real, ligações e atrito dominam.

**Frequência natural (f).** Frequência em que a estrutura vibra livremente. Unidade: Hz (ciclos por segundo). Cai
quando a estrutura é mais flexível. Neste corpus: 8,28 a 11,25 Hz em segmentos de bambu, contra 20,5 Hz do aço na
mesma geometria `rosa-2005-propriedades-dinamicas-bambus` (p. 67).

**Modo de vibração.** Forma característica de deformação associada a uma frequência. O 1º modo é a forma mais
simples (uma curva só); o 2º tem duas curvas, e assim por diante.

**Módulo dinâmico (E_din).** Módulo de elasticidade obtido por vibração, não por ensaio estático. Costuma ser
maior que o estático, porque a vibração é rápida demais para a fluência atuar. Neste corpus: razão E_din/E_est de
0,91 a 1,15 `rosa-2005-propriedades-dinamicas-bambus` (p. 71).

**Deriva (drift).** Deslocamento horizontal relativo entre dois pavimentos consecutivos, dividido pela altura do
pavimento. Adimensional, expressa em "por mil". É o critério de desempenho sísmico mais usado. Neste corpus:
7,6 por mil num modelo misto bambu-concreto — admissível para bambu ou madeira (limite de 10 por mil), acima do limite de 7 por mil para concreto armado na norma peruana que o autor adota `ficha-desempenho-sismico-bambu-concreto-puma-2014` (p. 110; PDF p. 12).

**Distorção de pavimento.** A deriva propriamente dita. Medir "deslocamento relativo" e converter por cálculo é
diferente de medir distorção diretamente, e a diferença importa quando o resultado fica perto do limite.

**Mesa vibratória.** Equipamento que submete o modelo a acelerações de terremoto, medindo a resposta real. Neste corpus há **um** ensaio em mesa: modelo
**1:20**, misto de bambu e concreto, sob simulador unidirecional (PUMA, 2014). Nenhum em escala real, e
nenhum de bambu laminado colado.

## G. Preservação, durabilidade e ciclo de vida

**Preservativo hidrossolúvel.** Produto aplicado em solução aquosa que penetra o colmo e torna o material
resistente a insetos e fungos. Os sais de boro (ácido bórico + bórax) são os mais usados em bambu
`botero-2006-manual-industrializacao-bambu` (pp. 30–60).

**Retenção (de preservativo).** Massa de preservativo que fica no material por unidade de volume, em kg/m³.
Define a proteção: não basta "tratar", é preciso reter o suficiente.

**Cura na moita.** Método em que o colmo é cortado deitado e deixado na própria touceira, ainda com as folhas,
para que a seiva evapore lentamente. O manual de 1981 recomenda no mínimo **4 semanas** e o declara o melhor
método "por não manchar o colmo" `hidalgo-lopez-1981-construccion-bambu` (p. 8).

**Três causas de deterioração.** Besouro (broca), cupim e fungo, nesta ordem de importância no ambiente tropical
`kaminski-2016-durabilidade-preservacao-bambu` (p. 7).

**Limiar de podridão.** Teor de umidade acima do qual o fungo sobrevive e ataca: **20%**
`kaminski-2016-durabilidade-preservacao-bambu` (p. 7). É o argumento de todo detalhe que mantém o colmo seco.

**Análise de ciclo de vida (ACV).** Contagem dos impactos ambientais de um produto desde a extração até o descarte.
Não é medida de material, é medida de processo, e nenhuma das 100 obras custodiadas deste corpus a realiza.

## H. Manejo e obtenção

**Idade de corte.** Idade em que o colmo tem a maturidade certa para uso estrutural. Abaixo dela, o colmo ainda não
fechou as fibras; acima, começa a ficar quebradiço. Neste corpus: **4 a 6 anos**, com maturidade entre 4 e 5
`botero-2006-manual-industrializacao-bambu` (p. 25). O manual de 1981 exige 3 anos ou mais para estrutura
permanente `hidalgo-lopez-1981-construccion-bambu` (p. 7).

**Produtividade do guadual.** Número de colmos que uma touceira produz por hectare por ano. Neste corpus: 1.200 a
1.350 colmos/ha/ano para *G. angustifolia* `botero-2006-manual-industrializacao-bambu` (p. 25).

**Entresaca.** Corte seletivo de parte dos colmos, preservando a touceira. Neste corpus: no máximo 50% dos colmos
comerciais, a cada 12 a 18 meses `botero-2006-manual-industrializacao-bambu` (p. 25).

**Fissura longitudinal.** Trinca que corre ao longo das fibras do colmo, típica de furos e de secagem rápida. É o defeito que mais compromete ligações: retira 70% a 75% do torque de uma seção
`kravtsova-2011-torcao-flexao-moso` (p. 83–89).

**Conicidade.** Redução gradual do diâmetro do colmo ao longo do comprimento. A norma equatoriana tabela desvio
máximo de conicidade por trecho `nec-2016-estruturas-guadua-equador` (p. 41).

"""
