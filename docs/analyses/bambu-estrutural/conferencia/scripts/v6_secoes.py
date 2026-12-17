# -*- coding: utf-8 -*-
"""Fragmentos de prosa nova da v6 (seções das 48 fichas da coleção Advances).
Só texto; a montagem é feita por monta_v6.py."""

SECOES = {}

SECOES["## Como o lote novo foi lido"] = """

Quarenta e oito obras novas entraram no corpus em 17 de dezembro de 2026, todas da coleção _Advances in Bamboo
Science_ (Elsevier). Das 254 obras da coleção, 54 linhas de triagem foram classificadas como estruturas — que são
**53 obras distintas**, porque o artigo de Fabiani 2023 aparece duas vezes na lista. Cinco dessas 53 já tinham ficha:
três na gaveta (ISO 22156, sobre a ligação; Rincón 2025; Fabiani 2023, este último retratado) e duas em
bambu-tratamento. As 48 restantes são as que entraram agora. Das 48, 42 passaram na conferência entre ficha e fonte sem
ressalva e 6 com ressalva anotada; nenhuma foi reprovada.

As 48 obras não pesam igual neste texto. **Vinte medem o elemento estrutural** (colmo inteiro, viga, coluna,
fundamento, ligação, painel reconstituído); **dezesseis tratam do material ou do produto** sem chegar ao elemento
(lâmina colada, fibra única, revisão, norma) e **doze só tocam o tema pela borda** (solo reforçado com fibra,
bioengenharia de encosta, secagem de colmo, viveiro). As doze de borda entram nas contas do corpus e não sustentam
frase de resultado; as dezesseis intermediárias sustentam só o que é do material, e a frase ao lado diz isso.

O que a conferência mede é o vínculo entre a ficha e a página da fonte — ficha e página existem, o número da
ficha está na página citada. O que ela **não** mede: se a página citada é a melhor prova do achado, se o método
do autor é bom, e se a média de três corpos de prova vale como projeto. Cada obra segue com a ressalva do próprio
autor quando existe.
"""

SECOES["## O colmo: geometria, maturidade e fração de fibra"] = """

O colmo, que o texto anterior tratava como um tubo de seção praticamente uniforme, agora tem medição de campo e de
anatomia.

Em 90 colmos italianos de _Phyllostachys edulis_, os diâmetros caíram de **5,88–9,50 cm** na base para
**3,92–6,43 cm** no topo, a 7,6 %/m no eixo y e 7,35 %/m no eixo z; a espessura de parede cai de forma não linear, de
41 %/m na base a 8 %/m no topo `fritz-2024-variacoes-geometricas-phyllostachys-edulis` (p. 6 e 12). A ovalidade
média caiu de 3,884 % (externa, base) para 3,509 % (externa, topo), e 66 dos 90 colmos têm pré-deflexão de uma
onda (p. 8–9). A obra não mede propriedade mecânica nenhuma; é a geometria que faltava para as normas de
classificação e projeto que trabalham com o colmo afunilado.

A anatomia responde uma pergunta prática que a idade de corte dos manuais não resolve: como saber se o colmo que
chegou à fábrica é maduro. Em 10 lamelas de _Dendrocalamus asper_ de dois lotes, **60 %** eram de colmos imaturos
pelo critério histológico — células junto aos feixes vasculares ainda com espaço vazio visível
`cerron-oyague-2025-anatomia-colmo-dendrocalamus-madurez` (p. 5). A obra não mede resistência nem densidade;
o critério é anatômico e o resultado é sobre o lote examinado.

A parede do colmo também tem gradiente de fibra medido em quatro seções radiais: a densidade de
_Bambusa tulda_ cai de **1,47 g/cm³** (seção externa, sem nó) para **0,652 g/cm³** (seção interna, sem nó), e a
resistência à tração de fibrila vai de **11,3 MPa** (externa, com nó) a **3,89 MPa** (interna, sem nó)
`sarmah-2025-fibrilas-bambusa-tulda-parede-colmo` (p. 4–5). A mesma obra mostra o que o nó faz na fibra isolada:
as seções com nó superaram as sem nó em tração nas quatro posições (p. 4–5) — o inverso do que o nó faz na ripa
de colmo inteiro, e o texto anterior já registrava essa diferença por elemento.

**O módulo do colmo inteiro medido com nós modelados.** Doze colmos de _Phyllostachys aurea_ ensaiados à flexão de
quatro pontos dão módulo axial de **16,6 GPa** (sem tratamento) e **18,0 GPa** (tratamento a fogo) pelo modelo de
viga de Euler-Bernoulli — e **26,9 GPa** e **28,3 GPa** quando os nós entram como molas rotacionais
`seixas-2024-propriedades-elasticas-nos-flexao-colmos` (p. 10). O nó faz a diferença entre dois números que
descrevem o mesmo colmo; a resistência aparente foi de 91,4 MPa (sem tratamento) e 116,6 MPa (com tratamento, p. 10).
O módulo de cisalhamento local tem coeficiente de variação de 57,9 % e 108,4 % (p. 10): não há valor de projeto
nesta obra.

**Curva tensão–deformação de espécie nativa quase maciça.** Em _Otatea fimbriata_ (México, seção Øe/t ≈ 3,5),
108 corpos de prova sob a ISO 22157:2019 dão compressão última de **53,5 MPa** (CV 6 %) e flexão última de
**115,9 MPa** (CV 6,4 %); o módulo de compressão pela equação da norma é 1.474,4 MPa contra 1.162,7 MPa pela
inclinação da curva, e o de flexão 25,82 GPa contra 20,56 GPa
`inzunza-aragon-2026-curvas-tensao-deformacao-otatea-fimbriata` (p. 6–7). As fórmulas da norma superestimam a
rigidez em 27 % e 26 % nesta espécie de seção compacta — o que não decide o caso do colmo oco, mas é o primeiro
ponto do corpus em que a fórmula de norma é confrontada com a curva medida na mesma obra.
"""

SECOES["## O que o lote novo acrescenta sobre o colmo como elemento"] = """

Três obras novas medem o colmo inteiro como elemento e não só como corpo de prova de material.

**Flambagem de colunas de compósito.** Dezoito colunas de bambu laminado de _Bambusa spinosa_ (seções de 25 × 25
e 50 × 50 mm, alturas de 300 a 600 mm, esbeltez λ de 20,78 a 83,14) sob compressão excêntrica caem de **35,04 kN**
(50 × 50 × 300) a **4,06 kN** (25 × 25 × 600); a equação empírica de dois expoentes proposta pela obra tem
R² = 0,95 e erro médio absoluto de 1,35 kN `manggapis-2026-esbeltez-excentricidade-colunas-lbl` (p. 10–13). O
material foi caracterizado nas três direções (ρ = 743,33 kg/m³; σ11 = 63,70 MPa; σ22 = 24,74 MPa; σ33 = 21,93 MPa nas tabelas (21,92 MPa no texto, divergência da própria fonte, p. 7);
E1 = 4.793,87 MPa, p. 6–7), o que é raro no corpus: a mesma obra dá a tensão, o módulo e a capacidade da coluna.
Não há fadiga, fluência, fogo nem ligação; os corpos têm no máximo 600 mm e 50 mm de seção.

**Colunas curtas de scrimber: o modo de falha é o cisalhamento.** A revisão analítica de 20 estudos (35 séries)
encontra compressão de 58,3 a 129,3 MPa, cisalhamento como modo dominante, efeito de tamanho — a resistência cai
de 91,7 MPa em corpo de 20 × 20 mm para 67,4 MPa em 140 × 140 mm, −26 % — e calibra três métodos de previsão
`goonewardena-2024-colunas-scrimber-compressao` (p. 3, 9–11). A obra não mede nada: todos os valores são de
terceiros, com densidades de 783 a 1.260 kg/m³.

**Frequências modais: a geometria afunilada mexe no resultado da norma.** O colmo afunilado substituído pelo
colmo uniforme equivalente da ISO 22156:2021 erra 55,30 % no 1º modo de uma haste engastada na base e livre no topo,
e fica abaixo de 10 % nas vigas e de 5,45 % em viga engastada nas duas pontas; o modelo equivalente serve para vigas,
e para pórticos só quando o afunilamento interno acompanha o externo
`fabiani-2026-geometria-afunilada-frequencias-modais` (Tabela 4, p. 6; p. 10). Estudo analítico e numérico sem
ensaio: não mede nada, e o não medir é declarado.

**O nó decide a flexão perpendicular.** Seiscentos e quarenta anéis de _Bambusa spinosa_ (Tre Gai) ensaiados à
flexão perpendicular à fibra mostram o nó cerca de **2,6 vezes mais resistente** que o entrenó (razão média
2,64:1, p. 6): tração média de 32,7 MPa no nó contra 12,1 MPa no entrenó, compressão de −25,2 MPa contra −9,24 MPa
`hindman-2024-flexao-perpendicular-fibra-tre-gai` (p. 6). A resistência transversal varia pouco com a posição no
colmo (R² ≤ 0,3645, p. 6). A obra não mede módulo nem propriedade paralela à fibra (p. 2).

**Compressão verde de quatro espécies.** Cem corpos de prova de quatro espécies de Arunachal Pradesh dão
resistência à compressão de 48,80 N/mm² (_Thyrsostachys oliveri_), 46,06 (_Bambusa cacharensis_), 34,45
(_Bambusa vulgaris_) e 31,41 (_Melocanna baccifera_), com umidade média de 26,45 % a 85,55 %
`thakur-2024-dataset-resistencia-compressao-bambu-verde` (p. 5, 8–10). A obra não mede módulo nem separa nó de
entrenó; os dados por corpo de prova estão nas tabelas 5–8.

**Comparação de espécies no mesmo sítio.** Nove colmos de _Dendrocalamus asper_ e de duas variedades de _Guadua
angustifolia_ na mesma plantação de 718 ha da Costa Rica dão, na base, MOE e MOR de **10.023,0 MPa e 71,10 MPa**
para _D. asper_, contra 4.024,8 e 41,16 MPa da variedade Caribe e 5.488,2 e 40,96 MPa da South; o máximo de todo o
quadro é o MOE de **31.173,3 MPa** da variedade South ao topo
`rivera-segura-2024-dendrocalamus-vs-guadua-costa-rica` (p. 6). No mesmo sítio, as duas variedades de guadua não
diferem estatisticamente (p. 8) — o que enfraquece a leitura de que a variedade manda mais que o ambiente. A obra
não mede compressão nem cisalhamento e não informa valor característico.
"""

SECOES["## Laminado, silfato e scrimber: o que o lote novo mede"] = """

Seis obras novas medem produtos engenheirados; três delas medem o **laminado colado** (GLB) e uma mede o painel
reconstituído.

**Vigas de GLB de _Bambusa spinosa_.** Dois tamanhos de seção (50 × 100 mm e 50 × 125 mm), três corpos por seção,
flexão em quatro pontos: **146,78 MPa** de resistência à flexão na seção menor e **130,66 MPa** na maior, densidade
média de 695,27 kg/m³ e adesão ao cisalhamento de 15,45 MPa; o modelo em ABAQUS reproduz carga máxima e flecha
com erro de −0,027 % e −0,056 %
`kumar-2025-flexao-vigas-glulam-bambusa-spinosa` (p. 5–8). A obra não informa o vão entre apoios nem o módulo de
elasticidade, e usa a resistência à flexão como resistência de cálculo à compressão e à tração (p. 6) — o que
diminui o valor do número para quem vai dimensionar com ele.

**A variabilidade da linha de cola é o ponto cego do produto.** Harries (2023) reanalisa três produtos de Moso:
densidade de 644 a 686 kg/m³, MOR de viga de 66,7 a 83 MPa e E de flexão de 10,3 a 11,8 GPa; a compressão em corpo
pequeno (55 a 77 MPa, produtos A e B) não é comparável à do corpo grande (39,5 MPa, produto C)
`harries-2023-caracterizacao-material-glulam-bambu` (p. 2). O achado central é negativo: em **30 de 38 vigas** do
produto C e nas **20 de 20** do produto B a orientação das tiras **não é aleatória** (p. 3), e o autor recomenda
randomização em cada etapa da montagem (p. 5). O trabalho é "revisão curta baseada na experiência do autor", não
revisão sistemática nem ensaio próprio (p. 1).

**O custo da resina decide a classe do produto.** Khajouei-Nezhad (2023) estima área específica dos feixes fissurados
de scrimber em **1.708 m²/m³** — 4 a 5 vezes a das ripas sem trinca (421 m²/m³) — e **6 a 10 vezes** mais resina que
o LBL (p. 1, 5). No LBL, o MOE sobe com a densidade e o MOR fica plano por falha prematura na cola (p. 11); os
produtos densificados revisados alcançam MOR de 119 a 398 MPa e MOE de 13 a 32,3 GPa (p. 12). Revisão narrativa sem
busca sistemática nem dados primários.

**O scrimber de _Bambusa nutans_.** Quatro pressões de prensagem (21,0 a 31,5 kg/cm²) com adesivo fenol-formaldeído
levam a densidade de **0,78 para 1,00 g/cm³** e o MOR de **49,19 para 113,15 N/mm²** entre as pressões extremas; o
painel de 31,5 kg/cm² é classificado como superior na escala que a obra usa
`dhyani-2025-paineis-reconstituidos-scrimbers` (p. 4–5). A obra não informa dimensões do corpo de prova, teor de
resina nem espessura do painel, e não mede durabilidade, fogo ou elemento estrutural.

**Colagem depois do tratamento térmico em óleo.** Quatro adesivos comerciais (PVAc, PUR, UF, PF) sobre lamelas de
_Dendrocalamus asper_ tratadas a 175 °C e 200 °C em óleo usado de cozinha: todos passam a seco no critério de 1 MPa
da PNS 2099:2015; a úmido, só o PVAc falha, com falha coesiva no bambu abaixo de 10 %
`jimenez-2025-colagem-bambu-oleo-quente-adesivos` (p. 7). O PUR tem a maior resistência nos dois estados; o PF é
recomendado para uso úmido (p. 12). A obra não publica nenhum valor numérico de resistência da linha de cola — só
diagramas de caixa — e não mede densidade, MOE nem MOR do laminado.

**A revisão de compósitos estruturais.** Kelkar (2023) percorre sete etapas de fabricação e consolida densidade,
MOR, MOE, compressão, tração e cisalhamento de LBL e SBL em duas tabelas (p. 6), com densidade de 700 a 1.200 kg/m³
para os compósitos contra 0,4 a 0,8 g/cm³ do bambu in natura (p. 2, 8). Não é revisão sistemática e não informa
bases, string, período nem critérios (p. 12).

**O efeito da pele externa na densificação.** Três condições de _D. asper_ (não densificado, densificado sem pele,
densificado com pele na face comprimida): a melhor combinação dá **MOR de 348,9 MPa** e **MOE de 28,4 GPa**, cerca
de 40 % e 86 % acima do densificado sem pele em MOR, e 17 % e 30 % em MOE
`sa-2023-pele-externa-densificado-dendrocalamus` (p. 1, 5). A pele aumenta a condutividade térmica para
0,229 W/m·K (p. 1). A obra não mede retração, absorção de água nem durabilidade; a umidade dos ensaios é de 8 a 11 %
(p. 3).
"""

SECOES["## Concreto armado com bambu: o que o lote novo mede"] = """

Três obras novas ensaiam o bambu como armadura de concreto, e as três concordam numa coisa: o bambu rompe de
forma frágil e a ductilidade é o ponto fraco.

**Vigas de concreto com tiras de bambu.** Dez vigas de 200 × 200 × 800 mm, duas por série (aço, bambu sem
tratamento, bambu com fita de fibra de vidro, bambu em salmoura, bambu em salmoura com melaço): as com bambu
suportaram **12 a 14,5 t** e as com aço **14 a 15 t**; o fator de ductilidade das com bambu ficou em 1,29 a 1,92,
contra 1,84 a 2,42 do aço, todos abaixo do piso de 3 que a obra cita
`widayanto-2025-flexao-concreto-reforcado-bambu-salgado` (p. 1, 14–15). O modelo em ABAQUS subestimou a carga em
média 30 % (bambu) e 20 % (aço) (p. 15). A obra não mede aderência bambu–concreto, não reporta módulo do bambu e
não mede o colmo inteiro.

**Colunas de concreto reforçado com bambu sob carga cíclica lateral.** Seis colunas de concreto armado com bambu
(_D. asper_, ρb = 6 %) mais dois controles, sob carga axial de 54,85 kN: a carga lateral máxima foi de **13,85 kN
a 15,16 kN**, contra 9,00 kN do controle de concreto e 10,36 kN do controle com aço; a deriva média das seis
reforçadas foi de **5,09 %** e a máxima de 6,24 %
`muhtar-2025-ciclico-lateral-colunas-concreto-bambu` (p. 6–9). O coeficiente de dissipação de 1,012 (barras de
6 mm) e 1,013 (barras de 8 mm) fica perto do controle de 0,96 (p. 11). A obra não mede aderência, densidade nem
umidade do bambu, não ensaia a ligação viga–coluna, e os controles vêm de trabalho anterior do mesmo grupo.

**Placas de fundação de concreto com bambu.** Quatro placas de 700 × 700 × 150 mm: a reforçada com malha de bambu
a 100 mm teve colapso de **96,30 kN**, contra **93,35 kN** da placa com aço a 130 mm — 3,16 % acima; as outras
duas configurações de bambu ficaram em 71,25 e 70,25 kN
`muhtar-2024-fundacao-concreto-reforcado-bambu` (p. 3, 5). A ductilidade foi 1,89 com bambu contra 1,82 com aço
(p. 4). A obra não informa umidade nem densidade do bambu e não mede aderência.

**O que o corpus ainda não mede em concreto armado com bambu:** aderência medida junto com a viga, comportamento
de ligação, escala real, e o efeito do tratamento preservativo sobre a adesão — que é o que a obra de Manaus
(`sasahara-2025-aderencia-bambu-concreto`) começa a medir em talisca.
"""

SECOES["## Sísmico e dinâmico: o que o lote novo abre"] = """

O lote novo traz duas obras de número, nenhuma de ensaio sísmico de estrutura de bambu em escala real.

**Modelo numérico de pórtico de bambu laminado.** Um pórtico de 3 andares e 3 vãos, com ligação viga–coluna de
chapa de aço em T e amortecedores rotacionais, modelado em OpenSEES, com 20 acelerogramas em três intensidades:
o deslocamento relativo entre andares máximo foi de **0,74 % a 0,07 g** e **2,57 % a 0,4 g**, abaixo dos limites
de 1 %, 2 % e 3 % adotados (IO, LS, CP); o período fundamental é 0,67 s e a razão de amortecimento 3 %
`zhao-2023-desempenho-sismico-portico-bambu` (p. 3–4). A obra não realiza nenhum ensaio; as propriedades do
laminado são tabeladas de terceiros e a calibração da ligação vem de ensaio de outro grupo (p. 3).

**O ensaio de mesa vibratória do corpus continua sendo um só.** O modelo misto de bambu e concreto armado (PUMA,
2014) continua a ser a única obra do corpus com ensaio sísmico, e nasce com a deriva de 7,6 por mil contra o limite
de 7 por mil que ela mesma adota (visto acima). As duas obras novas não mudam esse quadro: uma é numérica, a outra
mede só coluna reforçada com bambu sob carga lateral cíclica.

**Dinâmica de colmo.** A rigidez do colmo sob flexão dinâmica continua medida por uma obra só (Rosa 2005); o lote
novo não traz ensaio dinâmico de colmo, e traz a frequência fundamental do pórtico modelado (0,67 s).
"""

SECOES["## Indústria, processo e obra construída: o que o lote novo mede"] = """

**Monitoramento de uma cobertura construída.** Uma cobertura espacial de Glubam e aço (12 m × 3,6 m) erigida em
2017 na Zhejiang University foi levantada com drone: 459 fotos, 2,5 GB, 30 minutos, 3 milhões de pontos de nuvem e
malha com 952.634 pontos e 1.867.241 triângulos; um detector YOLOv5s6 de parafusos deteriorados foi integrado a um
aplicativo de realidade aumentada
`barrile-2024-monitoramento-saude-estrutural-bambu` (p. 4–7). A obra não mede nenhuma propriedade mecânica do
bambu — os 12 MPa de cisalhamento citados são literatura (p. 2) — e não publica mAP, precisão nem recall do
detector.

**Painéis e produtos de menor alcance.** Placas de forro de _Bambusa vulgaris_ com lã de rocha e ureia-formaldeído
têm MOR de 0,933 a 78,9 N/mm² e MOE de 15,4 a 1.052 N/mm²; a absorção de água vai de 41,9 % a 97,564 %
`atoyebi-2023-placas-teto-rockwool-bambu` (p. 4–6) — produto de forro, sem resistência ao fogo medida. Painéis de
partículas cimento-bambu com traços de 2,0:1,0 a 3,0:1,0 atingem MOR a seco de 5,40 a 9,17 N/mm² e MOE de 3.204 a
4.884 N/mm², e só os dois traços mais ricos cumprem a IS 14276
`ranjan-2024-painel-particulas-cimento-bambu` (p. 4–6). Painéis-sanduíche de anéis de _Bambusa tuldoides_ com
chapas de alumínio e poliuretano de mamona foram envelhecidos em câmara a 100 % de umidade relativa. Nos **anéis**
sob compressão, a referência do ensaio em câmara a 100 % de umidade é 12,6 GPa / 132,7 MPa, e depois de 30 dias os
anéis não tratados caem para **2,8 GPa / 29,1 MPa** — redução de até 78 % (Tabela 5, p. 6; a mesma tabela traz uma
referência em temperatura ambiente, 5,7 GPa / 76,0 MPa); nos **painéis**, a carga máxima do núcleo compactado caiu de **2.228 N** (8 dias) para **1.112 N**
(30 dias) e o módulo de flexão de 3,5 para 2,7 GPa (Tabela 7, p. 8), e a própria obra adverte que a queda dos anéis
não equivale à queda do painel (p. 10)
`napolitano-2024-paineis-sanduiche-envelhecimento-umidade` (p. 4–8). A obra não mede tração nem cisalhamento do
bambu e não informa a umidade dos anéis.

**Durabilidade como lacuna que o lote deixa aberta.** O painel-sanduíche mostra o tamanho do efeito da umidade sobre
o produto montado, mas é ensaio acelerado de 30 dias. O trabalho de durabilidade em série longa que o texto anterior
descreveu como ausente continua ausente entre as 48 obras novas: nenhuma mede vida útil em serviço, e as que
envelhecem o fazem com anéis ou painéis, não com o colmo em obra.
"""

SECOES["## A base normativa e o que o lote novo acrescenta"] = """

**Fluência, consolidada a norma.** A norma equatoriana (NEC-SE-GUADÚA) fixa 15 MPa de flexão admissível com último
de 45 MPa na mesma tabela e não entrega valor característico (visto acima). O lote novo não muda esse quadro, mas
acrescenta a **indexação de propriedades à seção** em duas obras: a resistência à flexão de painéis depende da
espessura e do trecho do colmo (`sa-2023-pele-externa-densificado-dendrocalamus`, visto acima), e a flambagem de colunas de compósito depende da esbeltez
com dois expoentes (`manggapis-2026-esbeltez-excentricidade-colunas-lbl`, acima). A norma internacional citada (ISO 22156:2021) continua sem valor
característico para o colmo brasileiro; a obra de Manaus (`sasahara-2025-aderencia-bambu-concreto`) já estava no
corpus e não foi mudada pelo lote.
"""

SECOES["## Revisões, revisão de escopo e trabalhos de borda"] = """

O lote entra com seis revisões e doze trabalhos de borda; estas são as que decidem alguma coisa:

- **Revisão sistemática de fatores de projeto.** Liu (2025) varre o Scopus de 2013 a 2024 e seleciona 59 artigos,
  chegando a 17 fatores em cinco dimensões e a um quadro sem validação empírica (p. 1, 5–10); não mede nada.
- **Revisão de compósitos** (Kelkar 2023, acima) e **de processamento** (Khajouei-Nezhad 2023, acima): narrativas,
  sem busca sistemática.
- **Revisão de colunas de scrimber** (Goonewardena 2024, acima): analítica, redefine a capacidade pela esbeltez e
  pelo tamanho.
- **Revisão narrativa de bambu como material de construção** (Davor 2026): Tabela 2 com 13 entradas consolidadas
  (tração de 84,53 a 340 MPa, compressão de 40 a 132,9 MPa), sem protocolo de busca e sem medição própria (p. 2, 6).
- **Decisão multicritério sobre 12 compósitos** (Fuqaha 2025): dados de quatro artigos e de fichas técnicas, notas
  de sustentabilidade por julgamento de três especialistas; não mede propriedade nem durabilidade (p. 4–8).
- **Ensino de construção com bambu** (Franck 2024): relato de três disciplinas e ensaios exploratórios; não é
  medição. **Bioengenharia de encostas** (Maddalwar 2024, Panmei 2025), **solo reforçado com fibra** (Boruah 2025),
  **brotamento em viveiro** (Kalanzi 2023), **secação de colmo** (Awotwe-Mensah 2023; Kumar 2024),
  **fibra de palmeira** (Nisha 2025), **biocompósito de matriz metálica com folha de bambu** (Chukwuneke 2025),
  **fibras modificadas** (Jiyas 2023), **inquérito sobre uso do bambu após terremoto no Nepal** (Ghimire 2024):
  tocam o tema pela borda ou por outro objeto e não sustentam frase desta síntese.
"""

SECOES["## O que o lote novo não fecha"] = """

Depois de 48 obras novas, a lista de lacunas que o texto anterior declarou continua de pé, com uma mudança — a maior
delas fica mais nítida.

- **Durabilidade em serviço** continua aberta: nenhuma das 48 mede vida útil em exposição real; a queda de até 78 %
  dos anéis de um painel-sanduíche depois de 30 dias a 100 % de umidade
  (`napolitano-2024-paineis-sanduiche-envelhecimento-umidade`, acima) é o ensaio acelerado mais duro que o lote traz.
- **Sismo em escala real** continua aberto: as duas obras novas são numérica ou de coluna reforçada com bambu.
- **Custo e industrialização** continua aberto: nenhuma obra nova compara custo com aço, madeira ou alvenaria.
- **Valor característico** continua aberto: as obras novas dão média e COV, não percentil nem coeficiente de
  minoração calibrado.
- **Degradação alcalina** continua aberta: o lote não traz ensaio de perda de resistência da fibra em meio cimentício.
- **Transferência entre espécies** continua aberta, mas o quadro mudou: uma obra nova compara duas espécies no
  mesmo sítio (`rivera-segura-2024-dendrocalamus-vs-guadua-costa-rica`, acima) e outra compara três espécies em vigas (`vasconcelos-2026-vigas-lamelas-bambu`, acima) —
  o corpus deixa de ser só "uma espécie por estudo".
- **O que o lote novo fecha:** a **flambagem de coluna de compósito** (`manggapis-2026-esbeltez-excentricidade-colunas-lbl`), a **flexão perpendicular
  à fibra com nó** (`hindman-2024-flexao-perpendicular-fibra-tre-gai`), as **frequências modais do colmo afunilado** (`fabiani-2026-geometria-afunilada-frequencias-modais`), a **geometria
  do colmo** (`fritz-2024-variacoes-geometricas-phyllostachys-edulis`), a **maturidade anatômica** (`cerron-oyague-2025-anatomia-colmo-dendrocalamus-madurez`) e a **colagem depois do tratamento
  térmico** (`jimenez-2025-colagem-bambu-oleo-quente-adesivos`).
"""

SECOES["## O que a auditoria Teco mediu e o que ela não mede"] = """

As 48 fichas foram auditadas por leitura independente em quatro rodadas (Teco, Codex, gpt-6-luna, esforço médio):
rodada 1 com 29 FIEL, 9 FIEL COM RESSALVA e 10 DIVERGE; rodada 4 fechou em 42 FIEL, 6 FIEL COM RESSALVA e 0
DIVERGE, com 18 correções aplicadas e um achado rejeitado por conferência na fonte (Thakur 2024: "1 MPa/s consta da
fonte, p. 6"). O veredito por ficha está no JSON da auditoria e o parecer em
`conferencia/AUDITORIA_TECO_BAMBUSCIENCE_20261217/`.

A régua perguntou, por afirmação: sujeito, dose/condição, leitura × inferência, medida × índice, e se a página fecha.
Ela **não** perguntou: se a obra mede o que a ficha diz que ela não mede (conferido em 2 ou 3 itens de cada uma),
se a média de três corpos de prova vale para projeto, se o método do autor é adequado, ou se a obra pertence à
gaveta — a última é decisão de curadoria, e a classificação de aderência (alta, média, baixa) é dela, não do
auditor.

Os pareceres da rodada 1 reportam cobertura parcial (3 a 16 páginas lidas de 4 a 22, por ficha); o que a auditoria
mede é a fidelidade da ficha à fonte nas páginas lidas, não a fonte inteira. O corpus inteiro tem, somado o lote
novo, 48 fichas em revisão e nenhuma homologada desde o lote anterior.
"""

SECOES["## Aritmética de entrada do lote novo"] = """

Quarenta e oito fichas novas dentro de uma gaveta que tinha 128 arquivos que são fichas. A conta, por escrito:

- **254** artigos na coleção _Advances in Bamboo Science_ (Elsevier), em 10 volumes.
- **54** linhas classificadas como estrutura pela triagem — **53 obras distintas**, porque o artigo de Fabiani 2023
  (DOI 10.1016/j.bamboo.2023.100015) aparece duas vezes na lista; **5** já tinham ficha (3 na gaveta: ISO 22156,
  sobre a ligação; Rincón 2025; Fabiani 2023 retratado — e 2 em bambu-tratamento) e foram excluídas como
  duplicidade; **48** fichadas neste lote. A conta fecha: 53 − 5 = 48.
- Corpo citado neste texto: **52 fichas** da versão 5 mais **48** novas = **100** fichas no eixo, mais **2** obras
  externas não custodiadas (Zhu & Lv 2012; Vengala & Rao 2020) que entram na bibliografia com marca própria.
- A bibliografia cresce de 54 para 102 entradas; a marca de conferência das 48 novas vem da conferência entre ficha e fonte
  (42 sem ressalva, 6 com ressalva).
"""
