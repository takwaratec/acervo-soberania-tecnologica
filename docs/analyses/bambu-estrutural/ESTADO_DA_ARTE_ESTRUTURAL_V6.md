---
tipo_documental: estado-da-arte
titulo: "Construir com bambu: o que este corpus mede, e o que ainda não mede"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-17
versao: 6
versao_anterior: 5
responsavel_curadoria: Fabio Takwara
escopo: "100 fichas citadas na bibliografia (52 da v5 + 48 da coleção Advances in Bamboo Science) mais 2 obras externas não custodiadas"
fichas_no_eixo: 128
fontes_ancoradas: 100
referencias: 102
fidelidade_fontes: "100 das 100 com marca de conferência (52 da v5: 33 PASS, 17 REVISAO, 2 área vizinha; 48 Advances: 42 FIEL, 6 FIEL_COM_RESSALVA) · 2 externas não custodiadas"
corpus_auditado: "88 fichas (TECO 2026-12-02, R0 e R1) + 48 fichas Advances (Teco 2026-12-17, 4 rodadas: 42 FIEL, 6 FIEL_COM_RESSALVA, 0 DIVERGE); ver conferencia/AUDITORIA_TECO_APLICADA_20261202.md e conferencia/AUDITORIA_TECO_BAMBUSCIENCE_20261217/ADJUDICACAO_E_ESTADO_FINAL.md"
origem_lote: "coleção Advances in Bamboo Science (Elsevier), 254 artigos, 10 volumes; 54 classificados como estrutura; 5 duplicidades (3 na gaveta, 2 em tratamento); 48 fichados em 2026-12-17 (conferencia/LOTE_BAMBUSCIENCE_20261217.json)"
publico: "estudantes de engenharia e arquitetura iniciando em estruturas; leitor técnico não especialista"
estrutura: "Parte I em prosa (sem tabelas) · Parte II glossário técnico · Parte III bibliografia ABNT NBR 6023"
declaracao_ia: "produção assistida por inteligência artificial; cada afirmação foi ancorada em ficha e página, e a âncora foi testada contra o PDF por script"
---

# Construir com bambu: o que este corpus mede, e o que ainda não mede

> **Nota de leitura.** Este documento tem três partes. A **Parte I** é um texto corrido, escrito para quem
> está começando: explica cada medida antes de usar o número. A **Parte II** é um glossário técnico, para
> consulta. A **Parte III** é a bibliografia em ABNT, com uma marca que diz o que foi conferido em cada obra, e a marca
> não é enfeite: **dezessete das 52 obras da v5 estão em revisão de ficha**, e das 48 novas, 42 passaram sem ressalva
> e 6 com ressalva anotada, com o que exatamente está em dúvida em cada uma.
>
> Números aparecem em **negrito** e sempre com a página de origem. Quando a fonte discorda de si mesma, as
> duas versões aparecem lado a lado, porque esconder a divergência seria mentir sobre a qualidade da prova.
>
> **Esta é a versão 6.** A v5 (2026-12-02, 52 fichas) está preservada no histórico; a v6 soma o lote Advances
> (48 fichas) e mantém o corpo anterior na íntegra fora das seções que o lote mudou — o que mudou está declarado em
> cada uma («o lote novo», «o que o lote não fecha»).

## Como o lote novo foi lido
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

# PARTE I. O que estas obras dizem sobre construir com bambu

## Antes de qualquer número: três decisões que vêm antes da conta

Quem pede a um engenheiro a resistência do bambu recebe um número, e o número parece uma resposta. Só que ele é o resultado de três escolhas feitas antes de qualquer cálculo: **de que espécie se fala**, **em que
umidade ela estava** e **por qual norma foi ensaiada**. Trocar qualquer uma das três troca o número.

A demonstração mais direta está numa comparação internacional de normas. A mesma *Guadua angustifolia*, no
mesmo teor de 12% de umidade, é dimensionada com **15 MPa** de resistência à flexão na Colômbia e no Equador
e com **5 MPa** no Peru `marcal-2018-normas-internacionais-bambu` (p. 122). Um fator de três entre países que
compartilham o mesmo bambu, o mesmo clima e a mesma engenharia. A diferença decorre dos critérios de cálculo de cada norma, não da planta.

A segunda escolha é a umidade, e ela pesa mais do que se imagina. O módulo de elasticidade de uma tábua de
bambu cai **20,5%** quando o teor de água passa de seco para 4,5%, **28,4%** a 10% e **41,5%** a 23%
`ficha-efecto-humedad-guadua-gutierrez-2014` (p. 94). Na condição mais úmida ensaiada, a rigidez medida fica em pouco mais da metade da que a peça seca apresenta. Há também uma segunda armadilha embutida aí: a umidade de equilíbrio do bambu depende da umidade do ar, e a
mesma peça que está a 12% num galpão seco fica a 18% numa obra em Manaus, sem ter molhado.

A terceira escolha é a norma de ensaio: onde se apoia o corpo de prova, com que velocidade se carrega, se o
corpo de prova tem nó. A ISO 22156, norma internacional de projeto em bambu, reconhece que ainda não há
dados suficientes para adotar o método de estados limites e usa, por decisão consciente, tensões admissíveis,
com dois coeficientes de segurança: **FS = 2** no comportamento longitudinal e **FS = 4** onde há fendilhamento
`inbar-2025-manual-projeto-iso-22156` (p. 31–32). O FS = 4 não é excesso de zelo: é o que obriga a peça a
romper por flexão antes de romper por corte, um modo de ruptura que avisa antes de acontecer.

Por isso a pergunta útil deixa de ser "quanto resiste o bambu" e passa a ser "sob que condições este bambu foi medido, e
o que eu posso honestamente transferir dessa medição para a minha obra". Todo o resto deste texto é uma
resposta a essa segunda pergunta.

## O colmo: um tubo que já chega pronto

Há uma intuição que qualquer pessoa tem ao pegar um pedaço de bambu: ele já é um tubo. Um colmo é um cilindro
oco, com paredes de fibra alinhadas no comprimento e diafragmas transversais nos nós. A natureza entregou
aquilo que a engenharia passou o século XX tentando fabricar: um perfil tubular leve, de seção constante, com
material contínuo na direção do esforço.

Essa intuição está certa, e o corpus a mede. Em ripas de *Dendrocalamus giganteus* a 12% de umidade, sob a
norma brasileira de madeira, a compressão paralela às fibras chega a **70,3 MPa** sem nó e **63,4 MPa** com nó;
a tração a **245,4 MPa** sem nó `pereira-2012-projeto-bambu` (p. 104). São valores de aço estrutural macio, num
material que cresce em três anos.

O colmo também não é uniforme ao longo da sua altura, e isso tem consequência prática. O comprimento entre nós
é mínimo na base, máximo na região central e decrescente no topo; o diâmetro externo cai da base para o topo de
forma quase linear; a espessura da parede é a variável mais errática, e parte da dispersão vem do próprio
instrumento de medida `ghavami-2003-propriedades-mecanicas-colmos` (p. 5–8). Quem corta o colmo no meio e no
topo compra diâmetros diferentes e paredes diferentes, e portanto peças que não são intercambiáveis.

A terceira característica do colmo é a que mais interessa a quem projeta: ele **flamba**, isto é, perde
estabilidade antes de esgotar a resistência do material. Medido em colmo inteiro de *Phyllostachys aurea*, um
corpo de prova de 1800 mm suportou **20,097 kN**, muito próximo dos **19,19 kN** previstos pela fórmula de
Euler para colunas esbeltas `sanchez-cruz-2002-phyllostachys-aurea-flambagem` (p. 98–102). A proximidade é
tranquilizadora e enganosa ao mesmo tempo: em outro corpo de prova, do mesmo comprimento, a carga medida foi
**16,022 kN** contra os **10,75 kN** previstos `sanchez-cruz-2002-phyllostachys-aurea-flambagem` (p. 104). A
fórmula errou de lado e por muito. O que explica a diferença são as imperfeições reais do colmo. O mesmo
trabalho mediu um desvio inicial de retidão de **3,5 mm** em quatro eixos (p. 92). Num tubo de 36 mm de
diâmetro, 3,5 mm de curva inicial não é detalhe: é a diferença entre duas respostas.

Cortar o colmo também tem um efeito que quase ninguém antecipa. O bambu é um material **fissurável**: qualquer
furo ou entalhe gera uma trinca que corre ao longo das fibras, não através delas. O estudo que mediu essa
propriedade em laboratório encontrou algo que desmonta a leitura simples: a trinca **não** segue o caminho
previsto pela teoria clássica de fratura, porque desvia para a camada de lignina entre as fibras e passa a
correr **paralela** a elas `rusinque-2009-tenacidade-modo-i-ii` (p. 45, 55 e 62). A resistência que governa esse
desvio é a da lignina, da ordem de **4 MPa** (p. 54), uma ordem de grandeza abaixo da resistência da fibra. É
por isso que um furo mal posicionado derruba uma peça muito mais do que a conta de tensão sugere.

## O colmo: geometria, maturidade e fração de fibra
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

## O que o lote novo acrescenta sobre o colmo como elemento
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


**O que mais o lote mede e o texto anterior não cobria.** Três achados de material, fora do elemento estrutural:
a **fração de fibra na parede** está medida em quatro seções radiais (`sarmah-2025-fibrilas-bambusa-tulda-parede-colmo`,
acima); a **comparação de espécies no mesmo sítio** (`rivera-segura-2024-dendrocalamus-vs-guadua-costa-rica`, acima); e a
**compressão verde de quatro espécies** (`thakur-2024-dataset-resistencia-compressao-bambu-verde`, acima) — esta
última com 100 corpos de prova e umidade média de 26,45 % a 85,55 %, o que a torna o oposto de um valor de projeto:
é resistência de colmo verde, útil para comparar espécies, não para dimensionar.

**O que o lote não mede.** Entre as 48 obras novas, três medem o colmo inteiro sob flexão ou compressão de forma
apenas indireta: `seixas-2024-propriedades-elasticas-nos-flexao-colmos` (módulo axial com nós modelados), `fritz-2024-variacoes-geometricas-phyllostachys-edulis` (geometria) e `inzunza-aragon-2026-curvas-tensao-deformacao-otatea-fimbriata`
(curva tensão–deformação de espécie maciça). Nenhuma delas mede uma estrutura; nenhuma é ensaio sísmico; a única
obra de sismo novo é numérica (`zhao-2023-desempenho-sismico-portico-bambu`, vista adiante).


## O nó: o anel que decide dois resultados opostos

O nó, aquele anel duro que interrompe o tubo, não é defeito a tolerar nem reforço a celebrar: é uma
descontinuidade, e o que ele faz depende do elemento em que está.

Em **lâminas** de painel, o nó **aumentou** as três propriedades estáticas medidas
`scharfenberg-2024-flexao-tres-especies-brasil` (p. 13). Em **ripas** de colmo, o mesmo pesquisador mede o
inverso: todos os valores com nó ficaram **abaixo** dos sem nó `pereira-2012-projeto-bambu` (p. 104). Não há contradição: são dois elementos estruturais diferentes. Numa lâmina de painel, o nó é uma região de fibra
entrelaçada no meio de um campo contínuo. Numa ripa, é o ponto onde a seção muda de rigidez e concentra tensão.
O mesmo anel, dois efeitos opostos, dependendo do que se cola em volta dele.

Há um dado que desmonta a leitura romântica do material: o nó **melhora o estático e piora o impacto**. A
tabela de resistência ao choque da mesma obra atribui a *D. asper* o maior valor, **0,150 J/mm²**, enquanto a
conclusão em prosa atribui a melhor condição à *P. aurea*. A fonte discorda de si mesma
`scharfenberg-2024-flexao-tres-especies-brasil` (p. 7). A divergência é da obra, não da ficha, e está aqui porque um projetista que escolha espécie pelo resumo escolherá uma, e pela tabela escolherá outra.

## O que o calor faz, e o número que quase ninguém cita

Tratamento térmico é apresentado com frequência como melhoria: seca, esteriliza e estabiliza. O que a medição
mostra é mais estreito. Um programa completo, com seis temperaturas de 25 °C a 225 °C em dois tempos, 3 h e 24 h, mediu cada propriedade mecânica depois da exposição `azadeh-2018-calor-propriedades-dendrocalamus`
(p. 181–189, 196).

A tração longitudinal sem tratamento é **247,6 MPa**. A 150 °C por 24 h, ela perde **26%**. A 175 °C a fronteira
se declara: em 3 h a perda é de **17%**, mas em 24 h é de **58%**. A 200 °C por 24 h, a tração cai para
**46,8 MPa**, o que é **82%** abaixo do original. A 225 °C por 24 h o material deixa de ser bambu e passa a ser carvão, e a tese o exclui dos ensaios mecânicos.

O achado mais útil da obra, porém, não é a curva: é a **assimetria**. O que depende da matriz, ou seja, a lignina que liga as fibras, colapsa com o calor. O que depende do empilhamento das fibras resiste. Por isso a compressão
chega a **aumentar** em certas combinações de tempo e temperatura, e a tração sempre cai. Num material
compósito, aquecer não degrada tudo por igual: degrada a cola.

Isso tem uma consequência direta para a prática construtiva. A prescrição tradicional de tratar o bambu entre
**120 °C e 150 °C por cerca de 20 minutos** não é refutada por esse trabalho, que não ensaiou exposições tão curtas, nem autorizada por ele, porque na menor exposição medida a 150 °C a tração já perdeu um quarto.
Tratar ao calor é uma decisão de projeto, não uma etapa neutra.

## O colmo sob torção: o que a fissura tira

Um colmo inteiro resiste razoavelmente à torção, e isso importa em treliças e pórticos onde a peça é carregada
fora do plano. Medido em colmos de *Phyllostachys pubescens*, o torque máximo ficou entre **445 e 800 kN·mm**,
com giro de 5,6° a 7,0° `kravtsova-2011-torcao-flexao-moso` (p. 83–89).

O dado que muda o projeto é o seguinte: quando se introduz uma **fissura longitudinal**, exatamente o que um furo de parafuso produz, o torque cai para 158 ou 198 kN·mm, uma perda de **70% a 75%**, e o giro quase dobra.

O mesmo trabalho mede o módulo de cisalhamento transversal G₁₃ em **1148 MPa** (p. 90), e registra, com honestidade rara, que a dispersão foi grande demais para publicar os resultados por ponto de medição. Traduzindo
em linguagem de projeto: existe um valor médio, não existe um valor característico.

## O dinamismo: o que o bambu faz que o aço não faz

Toda estrutura vibra, e a velocidade com que a vibração morre é o **amortecimento**. Ele se mede em percentual,
e é o parâmetro que decide se um piso incomoda ao caminhar e quanto uma estrutura amplifica um terremoto.

O bambu amortece muito. Em segmentos de colmo em balanço, mediu-se **1,518%** para *Dendrocalamus giganteus*,
**1,322%** para *Phyllostachys aurea* e **0,989%** para *Guadua angustifolia*, contra **0,332% do aço** e
0,899% do alumínio, na mesma geometria de corpo de prova `rosa-2005-propriedades-dinamicas-bambus` (p. 70).
É de três a quatro vezes e meia o amortecimento do aço.

A consequência prática é favorável e limitada ao mesmo tempo. Favorável porque estruturas com mais
amortecimento respondem menos a excitações dinâmicas. Limitada porque esse número é de **material**, medido em
um segmento de 0,33 a 1 m, sem ligação nenhuma. Numa estrutura real, o amortecimento vem sobretudo das ligações
e do atrito entre componentes. O corpus tem um único ensaio em mesa vibratória, de **modelo reduzido a 1:20** (PUMA, 2014), e nenhuma estrutura de bambu em escala real.

## Aderência: onde a ligação bambu-concreto realmente rompe

Quando se usa bambu como armadura de concreto, técnica antiga e ainda atraente porque substitui aço por material renovável, o que interessa não é a resistência do bambu: é a **aderência** entre os dois materiais.
Se o bambu escorrega dentro do concreto antes de o concreto romper, a armadura não trabalha.

A tensão de aderência medida varia de **3,12 a 7,19 MPa** conforme o tratamento da superfície, com deslizamento
no pico de 0,37 a 2,71 mm `navarro-2011-bambu-reforco-concreto` (p. 51 e seguintes). O melhor tratamento é
granilha de 2 mm com epóxi sobre superfície limpa, e ele multiplica por **4,5 a aderência natural** (p. 119).

O achado que vale mais que o número: **a ruptura nunca se dá no concreto**. Ela acontece sempre entre o
revestimento inteiro e a superfície do bambu (p. 51). Ou seja, o concreto não é o elo fraco; a interface é. E há
um detalhe de execução que muda o desempenho: onde há nó, o nó funciona como cunha, reengaja o intertravamento e
acrescenta cerca de **8%** de aderência: o nó, que atrapalha em outros contextos, aqui ajuda.

Antes do revestimento, porém, a pergunta prática é outra: o que fazer para que o bambu não inche dentro do
concreto antes de a peça endurecer. Há um trabalho da PUC-Rio, orientado por Ghavami, que testou exatamente isso: quatro grupos de corpos de prova, um sem recobrimento, um com epóxi, um com epóxi e areia, e um com **resina
de poliuretano vegetal de óleo de mamona** (IMPERVEG UG 132 A). Mediu-se a variação de massa em imersão e
secagem: os corpos nus variaram 13,3% e 15,8% (sem e com nó), os recobertos "pouca ou nenhuma variação", e a conclusão é categórica: *"o bambu não deve ser usado como reforço estrutural do concreto sem antes passar por
um tratamento impermeabilizante"* (NACCACHE, s.d., pp. 11–13).

Vale a precisão, porque é aqui que a leitura fácil erra: **esse trabalho mediu absorção de água, não
aderência.** Resina de mamona impermeabiliza muito bem; se ela *melhora* a aderência é o que nenhuma das 102 obras mediu, e há motivo para desconfiar, porque revestimentos espessos tendem a reduzir a aderência justamente por
isolarem o bambu do concreto. Fica a lacuna nomeada: **o tratamento que impermeabiliza e o tratamento que
adere nunca foram testados juntos.**

Há também medição com a mesma resina em **partículas**, não em couro de bambu: compósitos de PU de mamona com
10, 15 e 20% de resina sobre partículas de *Dendrocalamus giganteus* derrubaram a absorção máxima de água de
**68,3% para 33,7% e depois 22,9%** conforme a resina subia, e os autores atribuem o efeito à hidrofobicidade do
poliuretano **e à adesão entre partículas com encapsulamento pela resina** `marinho-2013-pu-mamona-particulas-bambu`
(Tabela 1, p. 202). O trabalho **não mede aderência**: mede absorção. E declara que a resistência mecânica ficou para outro estudo.

E há uma medição de aderência genuinamente brasileira, feita em Manaus e defendida em 2025: taliscas de bambu
tratadas por **bórax em banho quente e frio**, o tratamento preservativo usual, deram **1,72 ± 0,35 MPa** na
talisca inteira e **1,83 ± 0,28 MPa** na talisca bipartida, contra 1,41 ± 0,29 MPa de referência anterior
`SASAHARA` (PDF pp. 53-54). O número vale por duas coisas: mostra que o tratamento preservativo **não destrói a
aderência**, e dá a primeira referência nacional com desvio declarado. O limite é o de sempre: talisca pequena,
uma espécie, um lote, sem ensaio de elemento estrutural.

## O que acontece quando a árvore vira tábua

O bambu tem um problema que a madeira não tem: é redondo, oco e de parede fina. Para virar painel, piso ou viga
de seção retangular, precisa ser desmontado e remontado. O corpus tem caminhos diferentes para isso, e todos
custam alguma coisa.

O primeiro é **laminar**: cortar o colmo em lâminas retangulares e colar sob pressão. A colagem regulariza a peça: elimina variação de seção, permite controle de qualidade, dá seção retangular previsível. E **custa resistência**: o laminado da mesma tese cai para 65,5 MPa de compressão, 98,9 MPa de flexão e 143,7 MPa de
tração, contra os 70,3 / 167,0 / 245,4 MPa da ripa original `pereira-2012-projeto-bambu` (p. 104). Regularizar, portanto, custa resistência, e o projetista paga esse preço em troca de previsibilidade.

O segundo é **densificar**: aquecer, comprimir e reduzir a espessura da parede até o material virar quase sólido. É aqui que os ganhos são maiores. Prensando *D. asper* de 3 a 5 anos a 140 °C e 5 MPa por 15
minutos, a densidade sobe de 0,79 para 0,92 g/cm³ sem casca e 0,99 com casca; o módulo de ruptura vai de
**170,10 para 241,30 e 311,80 MPa**, e o módulo de elasticidade de 23,11 para 31,44 GPa
`sa-2022-densificacao-dendrocalamus-asper` (p. 59). Quase o dobro da resistência, num material que já era
comparável ao aço.

E o preço aparece na água: o inchamento radial chega a aproximadamente **45%** sem casca e 17,5% com casca, e
são necessários **quatro ciclos** de molhagem e secagem para o densificado se estabilizar, contra um do
laminado `sa-2022-densificacao-dendrocalamus-asper` (p. 48–49 e 66–67). Ganhou-se resistência e perdeu-se
estabilidade dimensional. Na prática: um painel densificado ganha capacidade de carga e passa a exigir mais
cuidado com junta, vedação e exposição à chuva.

O terceiro caminho promete baratear o segundo e **entrega o contrário**. Deslignificar o bambu com hidróxido de
sódio e sulfito antes de prensar reduz a tensão necessária para densificar de 17 MPa para algo entre 7 e 13,4 MPa: um terço a dois terços menos força de prensa, o que na fábrica é economia real de equipamento e
energia `godoy-junior-2024-pretratamento-alcalino-densificacao` (p. 74–75). Só que o produto piora em todos os
indicadores: módulo de ruptura de 266,7 para 144,6–190,9 MPa (**−29% a −46%**), tensão de proporcionalidade de
174,2 para 90,9–118,7 MPa, e módulo de elasticidade de 19,2 para 12,9–15,8 GPa (p. 73–74).

Este é, provavelmente, o achado mais útil do corpus para quem pensa em produzir, e não apenas em pesquisar:
**ganho de processo não é ganho de material.** Um número menor na conta de luz da fábrica pode significar uma
peça que não passa no ensaio.

E há um quarto dado, de 2025, que desmonta a intuição mais comum sobre laminar, a de que colar mais camadas dá peça mais forte. Colando ripas de *Phyllostachys edulis* com PVA a 250 g/m² e 1,6 MPa por 72 h, a peça
de **duas ripas** rompeu a **87,39 ± 3,97 MPa** e a de **três ripas** a **53,17 ± 4,49 MPa**
`siqueira-2025-vigas-blc-bioconcreto` (tese 136; PDF 163). Três ripas é **39% mais fraca** que duas, e **44%
mais fraca** que a ripa isolada, que rompe a 95,53 MPa.

O módulo, porém, não acompanha a queda: 9,69 GPa com duas ripas e 9,57 com três, uma diferença de **1,2%**. A
leitura que os números sustentam é precisa: **colar aumenta a seção, não a qualidade.** A rigidez vem das fibras
contínuas; a resistência depende da aderência entre lâminas, e cada linha de cola nova é uma descontinuidade onde
a ruptura pode começar.

E há um número que explica por que o laminado custa o que custa, e ele vinha faltando ao corpus. Medido sobre
colmo de bambu gigante, o rendimento em ripas é de **31,34%**: para cada 1,68 m³ de ripa saem **3,68 m³ de
aparas e serragem** `drumond-wiedman-2017-bambus-no-brasil` (fólio 445). Dois terços do colmo viram resíduo antes
de virar peça. E o insumo que faz a cola, o adesivo estrutural, é, segundo o mesmo levantamento, **importado da
Alemanha** (fólio 447). Um produto que depende de insumo importado e aproveita um terço da matéria-prima tem o custo determinado por esses dois fatores. As quatro vigas mistas dessa mesma tese romperam **todas por delaminação do laminado**, e foi a posição da delaminação que decidiu se a viga chegava a 19,23 kN ou parava em 15,03 kN (tese 167; PDF 194). O elo
fraco do produto engenheirado não é a ligação com o concreto: é a cola entre ripas de bambu.

## Laminado, silfato e scrimber: o que o lote novo mede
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

## A lâmina decide mais que a espécie

Se há um resultado que reordena as prioridades de quem vai especificar um painel, é este. Colando bambu
achatado-densificado de *D. asper* com poliuretano de rícino a 170 °C e 200 bar, compararam-se orientações de
lâmina. Com as lâminas paralelas e as faces internas coladas, o módulo de ruptura chega a **239,24 MPa** e o
módulo de elasticidade a **25.032 MPa**. Girado para perpendicular, os mesmos painéis dão 107,31 a 131,97 MPa de
ruptura e **2,2 a 3,4 GPa** de módulo `tarverdi-2024-paineis-bambu-achatado-colado` (p. 88).

A razão entre os dois é de **sete a onze vezes na rigidez**. Nenhuma diferença entre espécies medida neste corpus
chega perto disso. A conclusão prática é quase constrangedora de tão simples: quem escolhe painel de bambu passa
meses discutindo qual espécie usar e minutos decidindo a orientação das lâminas, e está discutindo a variável menor.

A obra registra um dado que ela mesma não explica: o módulo perpendicular, 2.237 MPa em outro ponto do texto, é
dez vezes menor que o paralelo, e o estudo não discute a razão. O cisalhamento também aparece com duas grafias,
7,15 MPa na tabela e 7.015 MPa no texto (p. 88 e p. 93). Quem citar esta obra precisa escolher qual leu.

## Por que o colmo não é a lâmina: a microfísica

Há uma diferença entre o colmo que sai do mato e a lâmina que sai da prensa, e ela não é só de formato. Dentro
da parede do colmo existe um espaço vazio: **vazios, que chegam a quase 47% do volume em algumas camadas**,
medidos por microtomografia `krause-2015-micromecanica-laminas-dendrocalamus` (p. 77 e 139). É por isso que a
densidade aparente do colmo fica em torno de 0,6 a 0,8 g/cm³, e não nos 1,4 da parede celular em si.

Comprimir o colmo para virar lâmina é, em boa parte, fechar vazios. Isso explica por que a densificação dobra a
resistência: não se está mudando o material, está-se removendo o que não sustenta. E explica também por que o
ganho tem limite: quando os vazios fecham, a água que entra depois incha o material de volta.

## O que a norma deixa calcular

Uma comparação internacional de normas de bambu-colmo encontrou divergência onde se esperava convergência: os 15 MPa contra 5 MPa do começo deste texto. Mas a comparação registra um detalhe que só aparece na hora de
calcular: a resistência perpendicular às fibras de **1,4 MPa** só vale com o entrenó preenchido
`marcal-2018-normas-internacionais-bambu` (p. 116 e 122). Preencher o colmo com argamassa, prática construtiva antiga, deixa de ser reforço e passa a ser **condição de validade** do número normativo.

A norma equatoriana, a mais detalhada do corpus, mostra o que uma norma de bambu consegue fazer quando leva o
material a sério. Ela fixa tensões admissíveis a 12% de umidade: flexão **15 MPa**, tração **19 MPa**, compressão
paralela **14 MPa**, compressão perpendicular **1,4 MPa**, corte **1,2 MPa**. E publica, na mesma tabela, os
valores últimos correspondentes: 45, 117, 37 e 7 MPa `nec-2016-estruturas-guadua-equador` (p. 39). Ou seja, o
fator entre último e admissível não é constante: é 3 na flexão e 6 na tração. Quem adota um fator único está
errando em alguma das duas.

A mesma norma exige tratamento como condição inegociável, proíbe pregos, fixa esbeltez máxima de **150** e
temperatura de serviço máxima de **65 °C**, e estabelece manutenção datada: reaperto dos parafusos seis meses após
a construção e inspeção anual pelo proprietário (pp. 41–60). E declara seu próprio limite: o campo de aplicação
é até **dois pavimentos** e carga viva de no máximo 2,0 kN/m².

O manual internacional de 2025, que comenta a ISO 22156, vai além e lista os cinco pontos em que a própria norma
pode estar errada: o mais direto diz que a formulação de flambagem da Cláusula 9.3.3 "may be unconservative, as buckling...", aviso de que pode estar a favor da segurança, isto é, subestimando o risco `inbar-2025-manual-projeto-iso-22156`
(p. 15). Um manual que corrige a norma que comenta é mais confiável que um que a repete.


**O que o lote novo muda na leitura da norma.** A frustração que esta seção registrou continua: nenhuma norma
entrega valor característico para o colmo brasileiro. O lote acrescenta, porém, o que a norma teria de lidar: a
geometria do colmo é afunilada e oval (`fritz-2024-variacoes-geometricas-phyllostachys-edulis`, acima), o nó muda o módulo por um fator de 1,6 quando é modelado
(`seixas-2024-propriedades-elasticas-nos-flexao-colmos`, acima), e a esbeltez entra com dois expoentes no laminado colado (`manggapis-2026-esbeltez-excentricidade-colunas-lbl`, acima). O
modelo equivalente da ISO 22156:2021 é aceitável na viga e falha no pórtico com colmo afunilado (`fabiani-2026-geometria-afunilada-frequencias-modais`,
acima): a norma de projeto descreve um colmo que não é o que se mede.


## O gargalo: a conexão

Se há um assunto em que a literatura é unânime, é este, e é desconfortável. Uma revisão de conexões conclui que
**nenhuma solução de ligação reúne ao mesmo tempo capacidade, rigidez, durabilidade, facilidade construtiva e
baixo custo** `china-bamboo-connections-review-2019` (p. 720). Uma segunda revisão, mais recente, confirma e
acrescenta o motivo: a geometria do colmo, cilíndrico, oco, de parede fina e variável, é o que impede a
padronização industrial das conexões `lao-2021-conexoes-estruturas-bambu` (p. 1 e seguintes).

Há números que mostram o quanto se ganha ao investir nesse ponto: braçadeiras de aço elevam a rigidez em pelo
menos **29%** e a resistência em pelo menos **250%** frente às ligações tradicionais e às injetadas com argamassa
`lao-2021-conexoes-estruturas-bambu` (p. 5 e seguintes) `china-bamboo-connections-review-2019` (p. 719). É um
ganho enorme, obtido num componente que **não é bambu**.

O tema tem uma medição direta, e ela é o padrão de referência do corpus. Um nó de bambu laminado contraplacado,
ensaiado em oito direções, sustentou cerca de **10 kN de tração** com variação estreita, e a ruptura foi **frágil**,
por cisalhamento entre as lâminas `krause-2009-elementos-bambu-trelicas-espaciais` (p. 110–112). Ruptura frágil quer dizer que o material avisa pouco antes de romper, e a mesma obra mostra o que acontece quando a conexão é projetada por componentes
pré-fabricados: a ponteira de compósito **falhou nos três corpos de prova**, sem ruptura, por erro geométrico de detalhamento: a inclinação interna era de 3° quando a máxima admissível era 6° (p. 107). "O que denota falha de
detalhamento", diz o autor.

Sob norma, a determinação de capacidade de ligação tem margem conhecida. Ensaiando 40 corpos de prova de uma
ligação de pino, a capacidade última média foi de **1428 N** com coeficiente de variação de 0,29, e o valor
característico derivado pela ISO 12122-5 caiu para **693 N**, 48,5% da média `iso-22156-2022-capacidade-ligacoes` (p. 8, Tabela 3; p. 9, Tabela 4).
No escoamento o colapso estatístico foi mais severo: 115 N característicos contra 831 N medidos, razão de 0,14.
Quem projeta com a média está projetando com o dobro do que a norma permite.

**Existe agora a medição que faltava: a conexão ensaiada sozinha, no Brasil, em 2025.** Um ensaio de push-out
comparou duas configurações de ligação entre bambu laminado colado e bioconcreto de bambu, com o **mesmo parafuso** nas duas, de 5,5 mm e 7,6 cm de comprimento, mudando apenas o detalhe: parafuso reto contra **entalhe
de 2 cm por 1 cm com o parafuso no centro** `siqueira-2025-vigas-blc-bioconcreto` (tese 141–142; PDF 168–169).

| | Simplesmente parafusada | Entalhe + parafuso |
|---|---|---|
| Carga última | 24,20 kN | **32,03 kN** (+32%) |
| Rigidez a 0,4Fmáx | 10,64 kN/mm | **61,25 kN/mm** (5,8×) |
| Deslizamento em Fmáx | 9,91 mm | **5,05 mm** |
| Ductilidade | 4,07 | **27,46** |

(Tabela 6-2, tese 161; PDF 188)

O achado é limpo e é o tipo de resultado que muda prática: **o ganho não vem do conector, vem do mecanismo.** O
entalhe faz a carga passar por apoio direto e o parafuso deixa de trabalhar sozinho. A rigidez sextuplica, a
ductilidade septuplica, e a dispersão da rigidez cai de 43,9% para 24,5%: mais rígido e mais previsível.

Mas há um número que precisa ser dito junto, porque é o que separa entusiasmo de projeto: **o deslizamento do
entalhe tem coeficiente de variação de 51,5%**. A configuração que vence na média é a que menos se repete, e a
tese publica média e CV, não valor característico. Quem projetar com ela precisa de minoração que o trabalho
não fornece.


**Consolidação de coluna de scrimber e de laminado.** A revisão de colunas curtas de scrimber
(`goonewardena-2024-colunas-scrimber-compressao`, acima) é a única obra do corpus que reúne efeito de tamanho,
esbeltez e modo de falha por cisalhamento numa tabela; a dedução da capacidade de coluna de laminado sob carga
excêntrica (`manggapis-2026-esbeltez-excentricidade-colunas-lbl`, acima) é a única equação empírica de coluna no corpus. As duas são previsão, não
ensaio: 18 colunas e 35 séries revisadas — dimensão muito abaixo do que uma norma exige para coeficiente de
minoração.


## O que o compósito promete e não entrega

A promessa é sedutora: transformar o resíduo, isto é, a parte que a indústria descarta, em material nobre. O corpus
testa a promessa em duas frentes, e a resposta é a mesma.

A primeira substitui parte do cimento Portland por **cinza de bambu**. E aqui há uma precisão que muda tudo: o
estudo mede **argamassa**, não concreto `mendonca-2018-substituicao-cimento-cinzas-bambu` (p. vi–vii). Argamassa
é cimento, areia e água, sem agregado graúdo; concreto é outra coisa, outra trabalhabilidade, outro comportamento.
A distinção parece acadêmica até o momento em que se tenta aplicar o resultado numa viga.

A segunda incorpora **partículas finas de bambu** a um bioconcreto com 55% de cimentos suplementares. A compressão
aos 28 dias fica entre **9,04 e 10,42 MPa** `rmat-2024-bioconcreto-particulas-bambu` (p. 13). É um décimo da
resistência de um laminado. Os próprios autores condicionam o uso à carga requerida, o que, em linguagem de obra, significa: serve para o que não precisa ser estrutural.

Há ainda uma terceira rota, que parte da polpa desfibrada em vez do colmo: a fibra de bambu tratada entra numa
matriz cimentícia. A obra mede o efeito com precisão incômoda: a polpa **aumenta** a porosidade do compósito em
**75,4%** `rodrigues-2004-cinza-casca-arroz-polpa-bambu` (p. 94). Polpa não é bambu estrutural, e misturar os dois
é o erro de citação mais comum nesta área.

A lição não é que o compósito de bambu fracassou. É que ele ainda não é **estrutural**, e chamá-lo assim no título
de um artigo é uma escolha editorial que o dado não sustenta.


**O que mais o lote mede em produto engenheirado e vigas.** As vigas de lamelas de três espécies
(`vasconcelos-2026-vigas-lamelas-bambu`, acima) são a obra de vigas de lamelas do lote; o **bambu laminado colado
de três espécies** é comparado por `vasconcelos-2026-vigas-lamelas-bambu` e por `kumar-2025-flexao-vigas-glulam-bambusa-spinosa`, e a **classificação estrutural** por
capacidade aparece em `shikur-2026-graduacao-estrutural-oldeania-alpina`: 506 corpos de prova de _Oldeania alpina_
dão compressão média de **62,79 MPa** (CoV 16,94 %; 40,37–105,34 MPa), carga última média de 79,33 kN, e a
massa linear a 12 % de umidade é o melhor indicador simples da capacidade (r = 0,744; R² = 0,553); a posição no
colmo pesa mais que o nó — o nó não reduz a carga última (p = 0,507), o fundo suporta 80,76 kN contra 55,10 kN do
topo, e a graduação por capacidade em 8 classes funciona; a por resistência, não (R² = 12,2 %)
(p. 1, 7, 13, 16, 18–20). É a obra que dá algo parecido com classificação estrutural para uma espécie africana.

**Predição de resistência por aprendizado de máquina.** Quarenta e cinco colmos de _Dendrocalamus sericeus_ dão
médias de **55,6 MPa** (compressão), **155,8 MPa** (tração) e **2,1 MPa** (cisalhamento), com R² de teste de 0,89,
0,71 e 0,68 em modelos linearmente regularizados; a obra não mede módulo nem flexão e deixa os dados "on request"
`tangphadungrat-2026-pca-ml-resistencia-dendrocalamus-sericeus` (p. 4–6, 10).

**Fibras únicas e modulação de superfície.** A fibra de _Guadua angustifolia_ bombardeada com íons de argônio ganha
cerca de **10 %** de módulo — o máximo — e o módulo cai com exposição mais longa; a obra não publica valor absoluto
de módulo e mede só o incremento relativo `mosquera-2025-plasma-etching-modulo-fibras-bambu` (p. 4). A fibra de
_Yushania alpina_ tratada com óleo de girassol eleva a tração da fibra única de 497,5 para 726 MPa e o módulo de 28
para 41 GPa; o laminado de poliéster reforçado com essa fibra chega a 193,3 MPa de tração e 173,6 MPa de flexão
antes da imersão `mebratie-2023-tracao-flexao-fibra-bambu-oleo-girassol` (p. 8–10). São duas obras de fibra isolada,
não de colmo: entram para o leitor saber que a fibra existe, não para o cálculo de elemento.

**Envelhecimento acelerado por ciclos.** O colmo de _Dendrocalamus asper_ submetido a até 15 ciclos de molhagem
(96 h em água a 22 °C) e secagem (72 h a 50 °C) melhora a estabilidade dimensional — a variação da seção após 264 h
de imersão cai de **17,8 %** no controle para **5,8 %** a 15 ciclos — sem reduzir a absorção de água; a tração cai
cerca de 20 %, de 258,6 MPa para 207,5 MPa, e o módulo fica estatisticamente inalterado (23,0 → 25,2 GPa)
`amaral-2023-ciclos-molhagem-secagem-dendrocalamus` (p. 5, 7). A obra não mede compressão, flexão, cisalhamento nem
aderência, e não normaliza os ensaios a 12 % de umidade (testados com 3,7–4,8 %).

**Aço formado a frio reforçado com tiras de bambu.** Nove vigas C-enrijecidas, três de cada configuração (sem
reforço, com tira de 5 mm e com tira de 10 mm): o momento máximo vai de 0,216–0,462 kN·m sem reforço a 0,76–1,50 kN·m
com a tira de 10 mm `jacinto-2025-flambagem-viga-aco-bambusa-spinosa` (p. 1, 7). A obra não mede propriedade do
bambu nem informa dimensão do perfil ou vão; o número vale como demonstração de conceito, não como dado de
projeto.

**Decisão multicritério e placas de forro.** A decisão multicritério de 12 compósitos
`fuqaha-2025-mcdm-selecao-compositos-bambu` (acima) ordena alternativas com dados de terceiros e notas de
especialistas; as placas de forro `atoyebi-2023-placas-teto-rockwool-bambu` (acima) dão MOR de 0,933 a 78,9 N/mm². Nenhuma das duas mede
elemento estrutural.


## Concreto armado com bambu: o que o lote novo mede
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

## Revisões, revisão de escopo e trabalhos de borda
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

## A indústria que existe e a que se anuncia

Entre o laboratório e a obra há uma camada de que o meio acadêmico fala pouco: quem fabrica. O corpus tem uma
medição rara desse mundo. No levantamento global do bambu engenheirado, **20 empresas** produzem o material no
mundo, e **13 delas estão na China** `alves-2025-bambu-engenheirado-clb` (p. 170). O Brasil, que tem a maior
diversidade de bambu do planeta, não aparece nessa lista.

A mesma obra mede o que o produto faz quando bem feito: o bambu laminado cruzado, feito de 3 a 8 camadas, supera
a madeira laminada cruzada em flexão e compressão (p. 381), o material que a construção civil brasileira começou
a adotar como solução de painel tem um concorrente vegetal direto.

A rota artesanal de industrialização também está documentada, e tem o dado que nenhuma narrativa de
sustentabilidade gosta de citar. Sete etapas vão da espécie à colagem, com aproveitamento de cerca de **30% do
colmo** em ripas `martins-2021-industrializacao-bambu-laminado` (p. 47 e 101). Aproveitar 30% significa descartar
70%. Um manual argentino de industrialização dá os parâmetros de processo do começo ao fim: idade de corte de 4 a
6 anos, imersão em boro a 60 °C, secagem em câmara a 80–100 °C até abaixo de 15% de umidade, prensagem a 1,5–2 MPa
a 100–110 °C, consumo de adesivo de 150 g/m². E conta que de um colmo saem 5 a 10 lâminas de 3 cm
`botero-2006-manual-industrializacao-bambu` (pp. 30–60).

O que existe de tecnologia patenteada aponta no mesmo sentido do gargalo: uma patente brasileira protege um colmo
protendido por cabos externos, com 6 m de vão, espaçadores a cada 2 m e deslocamento lateral de 122 mm sob 10,73 kN
`moreira-silva-2022-bambu-protendido` (s/p.). A protensão é uma solução de engenharia de concreto, aplicada ao colmo, e o fato de ela ser patenteada, e não normatizada, diz muito sobre o estágio da cadeia.



**O que as obras de borda dizem quando se lê o título.** As 12 de borda do lote novo não sustentam frase de
resultado, e a lista é esta: solo reforçado com fibra de bambu (`boruah-2025-cisalhamento-solo-bacillus-fibra-bambu`),
viveiro de estacas de colmo (`kalanzi-2023-brotacao-colmo-regulador-uganda`), secagem de colmo
(`awotwe-mensah-2023-secagem-bambusa-vulgaris-ghana`; `kumar-2024-secagem-vacuo-microondas-tulda`), fibra de outra
palmeira (`nisha-2025-fibras-ochlandra-wightii-idade-altura`), compósito de matriz metálica com folha de bambu
(`chukwuneke-2025-biocomposito-aluminio-particulas-folha`), fibras modificadas (`jiyas-2023-fibras-pseudoxytenanthera-modificadas`),
bioengenharia de encosta (`panmei-2025-restauracao-bioengenharia-himalaia`; `maddalwar-2024-bioengenharia-deslizamentos-bambu`),
inquérito sobre uso do bambu após terremoto no Nepal (`ghimire-2024-bambu-recuperacao-terremoto-nepal`), ensino de
construção com bambu (`franck-2024-ensino-construcao-sustentavel-bambu`) e clinica de fibra (`reddy-2025-caracterizacao-bambusa-tulda`).
Nenhuma delas mede colmo, lâmina, ligação ou elemento.

**O que as revisões do lote dizem e o que elas não têm.** Três revisões sistemáticas ou narrativas foram lidas para
esta versão e **não** entram na contagem de obras com medição primária: a de fatores de projeto
(`liu-2025-gestao-conhecimento-construcao-bambu`), a de compósitos estruturais
(`kelkar-2023-revisao-compositos-estruturais-bambu`) e a de processamento (`khajouei-nezhad-2023-processamento-bambu-engenheirado`),
mais a narrativa geral (`davor-2026-revisao-bambu-material-construcao`). Elas organizam o que outras obras mediram e
não medem nada; a de compósitos não declara bases nem critérios, a de processo não tem busca sistemática, e a de
fatores de projeto tem o próprio formulário sem validação empírica (visto acima).


## O que a obra construída revela que o laboratório não revela

O corpus tem um privilégio raro em pesquisa de material: obras que foram construídas, ficaram de pé e foram
examinadas depois. É nelas que a diferença entre "resiste no ensaio" e "resiste na chuva" aparece.

Um levantamento paulista cobre **16 obras entre 2003 e 2023**, das quais 6 em campo
`bussinger-2024-bambu-sistemas-estruturais` (p. 28). O detalhe que salta é uma ausência: cinco espécies dominam: as do INBAR, a rede internacional do bambu, e a *Guadua angustifolia*, referência mundial de bambu estrutural,
**não aparece na amostra** (p. 30). O país constrói com o que tem, não com o que a literatura consagra.

A outra ponta da mesma questão está no Acre. Um quiosque público examinado após **onze anos**, com o colmo tratado por imersão em
preservante a 5% e **sem manutenção programada**, apresentava patologia em **55 de 55** peças de cobertura;
fissuras em **100%** delas e fissuras longas em 98% `contecc-2025-patologias-quiosque-coco-rio-branco` (p. 4). O tratamento foi feito; o que faltou foi o programa de manutenção, e é isso que onze anos revelaram. Nenhuma das
obras do corpus mede durabilidade com esse tipo de evidência; essa é a única que mede em serviço.

Há uma contradição produtiva entre outras duas obras, que vale mais do que qualquer uma delas isolada: uma
ligação em "boca de peixe" está abandonada em São Paulo desde 2003 por problemas de desempenho
`bussinger-2024-bambu-sistemas-estruturais` (p. 122), e a mesma ligação segue em uso numa obra goiana de 2022
`santos-2024-poetica-narrativa-tectonica-bambu` (p. 146). Não é que uma esteja errada. É que a prática construtiva
do país não é uniforme, e a norma, quando existe, não a uniformiza.

Um antecedente que a literatura recente raramente cita: em **1990**, uma dissertação da Politécnica da USP já
ensaiava casas de painel bambu-argamassa para habitação de baixa renda, com 16 vigas de 3 × 20 × 120 cm de
*Bambusa gigantea* e três tratamentos. O frio asfalto deu a menor absorção de água em 24 h, **2,3%**
`cordero-1990-casa-paineis-bambu-argamassa` (p. 70), e a conclusão recomendava o sistema para habitação de baixa
renda (p. 112). Trinta e cinco anos depois, o Brasil ainda discute se o bambu serve para habitação de baixa renda, o que sugere que o gargalo nunca foi a técnica.

## O desempenho sísmico: o teste final, ensaiado uma vez

Terremoto é o teste final de qualquer sistema construtivo em país tropical de risco. O corpus tem um único
ensaio: um modelo misto de bambu e concreto armado. A obra mede **deslocamento relativo de nível**, não distorção de pavimento, e transforma um no outro por cálculo. A deriva resultante, **7,6 por mil**, excede o limite de
**7 por mil** que a norma brasileira de concreto armado admite `ficha-desempenho-sismico-bambu-concreto-puma-2014`
(p. 4). A estrutura que serve de referência para o sistema misto já nasce fora do limite que ela mesma usa como
régua.

O manual internacional acrescenta um dado que explica por que esse assunto avança devagar: o fator de
comportamento sísmico é limitado a **2,5** pela ISO 22156, e o próprio manual recomenda, na prática, usar **1,5**,
por falta de dados de redução de força `inbar-2025-manual-projeto-iso-22156` (p. 33). Um sistema que só pode contar
com 1,5 de redução sísmica precisa de muito mais material do que o concreto, que conta com fatores maiores.

Uma ressalva de método, e ela vale mais que o número. Esse ensaio foi feito em **mesa vibratória de escala
reduzida**, e a aceleração foi medida com o **acelerômetro de um telefone celular**, porque o laboratório não
tinha acelerômetros. O autor declara o expediente no resumo, e isso não desqualifica o trabalho: é o que a restrição de meios permitiu. Mas significa que o resultado mede uma tendência de escala, não uma resposta de protótipo.

O continente tem plataformas de ensaio sísmico, ao contrário do que se costuma supor. A Universidade de los
Andes, em Bogotá, opera dois simuladores unidirecionais, um deles com **4,5 × 4,5 m e capacidade de 50
toneladas**; a Universidad del Valle, em Cali, tem mesa uniaxial para modelos de até uma tonelada. O que falta, **dentro deste corpus**, não é equipamento: é **modelo de bambu em escala real para pôr em cima dele** —
e, segundo o resumo da busca externa logo abaixo, ao menos um sistema em escala real já foi ensaiado fora do
corpus (VENGALA; RAO, 2020, pelo resumo), ainda sem leitura integral da fonte.

**E o mundo ensaiou mais do que este corpus registra**, o que é diferente de "ninguém ensaiou". Busca externa de
2026-12-02 encontrou quatro: um pórtico de bambu engenheirado a **1/3 de escala e dois pavimentos**, na China
(ZHU; LV, 2012), com deriva relativa entre pavimentos medida; um sistema de habitação em **escala real** na Índia,
em shock table (VENGALA; RAO, 2020); e um modelo de **meia escala** no Paquistão (LARI et al., 2021), que
resistiu a 250% da intensidade do sismo de Kobe e só flambou a 670%. Este último é conhecido por reportagem, sem
artigo indexado que eu tenha achado. **Nenhum deles está custodiado neste acervo, e nenhum é de bambu laminado
colado**: os ensaios existentes são de bambu em colmo. É aí que a lacuna é real e grande.

## Sísmico e dinâmico: o que o lote novo abre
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

## Indústria, processo e obra construída: o que o lote novo mede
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

## A base normativa e o que o lote novo acrescenta
**Fluência, consolidada a norma.** A norma equatoriana (NEC-SE-GUADÚA) fixa 15 MPa de flexão admissível com último
de 45 MPa na mesma tabela e não entrega valor característico (visto acima). O lote novo não muda esse quadro, mas
acrescenta a **indexação de propriedades à seção** em duas obras: a resistência à flexão de painéis depende da
espessura e do trecho do colmo (`sa-2023-pele-externa-densificado-dendrocalamus`, visto acima), e a flambagem de colunas de compósito depende da esbeltez
com dois expoentes (`manggapis-2026-esbeltez-excentricidade-colunas-lbl`, acima). A norma internacional citada (ISO 22156:2021) continua sem valor
característico para o colmo brasileiro; a obra de Manaus (`sasahara-2025-aderencia-bambu-concreto`) já estava no
corpus e não foi mudada pelo lote.

## O que estas obras juntas revelam

Chega-se ao ponto em que a maior contribuição deste texto não é o que ele reúne, mas o que ele revela como
ausente. Cada ausência abaixo é uma obra que **este corpus** não contém, e todas foram procuradas nas 102 fichas citadas. Isso não é o mesmo que dizer que ninguém, no mundo, a fez: a busca externa de 2026-12-02 encontrou, para duas delas, trabalho fora do acervo. A diferença entre "não medido aqui" e "não medido" é a diferença entre um mapa honesto e um mapa que se confunde com o território.

**O corpus não mede a degradação alcalina no bambu.** Este é o mecanismo que a literatura nomeia e o corpus não
mede (nem a v5, nem as 48 obras novas). O cimento, ao hidratar, libera hidróxido de cálcio e o meio fica com pH acima de 12; nesse ambiente, a
lignina e a hemicelulose da fibra vegetal são atacadas e a fibra perde resistência ao longo de meses e anos. Um
trabalho de 2025 sobre aderência bambu-concreto resume o estado da questão sem meias palavras: *"havendo
incompatibilidade do pH do concreto com o bambu que devido sua alcalinidade destrói a camada de fibras de
celulose do bambu"* (SASAHARA, 2025, p. 21). É um ataque químico que começa no primeiro dia e não depende de clima úmido, diferente de cupim e fungo, que dependem. E nenhuma das 100 obras deste corpus mede a perda de resistência
da fibra nesse meio ao longo do tempo.

**O corpus não mede durabilidade em série longa.** Há ensaios acelerados e há registro de patologia em obra, mas não há
série de exposição longa com manutenção documentada. Os manuais de durabilidade enumeram as três causas de deterioração, a saber, besouro, cupim e fungo, e fixam o limiar de umidade da podridão em **20%**
`kaminski-2016-durabilidade-preservacao-bambu` (p. 7), mas a coluna de vida útil por exposição é, por admissão do
próprio manual, **inferida da madeira**, não medida em bambu.

**O corpus não mede valor de projeto de forma uniforme.** A norma equatoriana entrega admissíveis; a ISO entrega
capacidades com FS; a academia entrega médias. Nenhuma das três entrega o que um projetista brasileiro precisa,
que é um valor característico com coeficiente de minoração calibrado para o nosso material.

**O corpus mede comparações pontuais entre espécies, não transferência entre elas.** Duas obras do lote novo
comparam espécies (no mesmo sítio, `rivera-segura-2024-dendrocalamus-vs-guadua-costa-rica`; em vigas de lamelas,
`vasconcelos-2026-vigas-lamelas-bambu`), mas quase toda medição mecânica é de uma espécie por estudo, e a obra mais
citável do corpus ensaia **dois colmos por espécie**, limitação que o próprio autor registra
`scharfenberg-2024-flexao-tres-especies-brasil` (p. 7), e com dois colmos não se estima variação. O que não existe é
a validação de que o valor medido numa espécie ou num sítio transfere para outra: os dois trabalhos medem diferenças,
não equivalência.

**O corpus não mede o elo que interessa a quem constrói no Norte do Brasil.** O corpus mede compressão de ripa em
laboratório do Sudeste, mede painel em bancada, mede patologia em um quiosque no Acre. Não mede a cadeia entre
eles: não há sequência que vá do colmo colhido na floresta amazônica ao elemento estrutural instalado com controle
de qualidade. O que existe são revisões que apontam a *Guadua acreana* como compatível com as espécies consagradas
`contecc-2025-especies-nativas-amazonia-construcao` (p. 3), compatibilidade que é uma agenda, não um dado
consolidado (p. 2).


**O que o lote novo acrescenta à lacuna de durabilidade.** A lacuna continua aberta, e o lote dá o primeiro
número de exposição acelerada dura do corpus: em 30 dias a 100 % de umidade relativa, os **anéis** de bambu de um
painel-sanduíche perdem até **78 %** de rigidez e resistência à compressão, e a carga máxima do painel de núcleo
compacto cai de **2.228 N** para **1.112 N**
(`napolitano-2024-paineis-sanduiche-envelhecimento-umidade`, acima). Não é vida útil: é o teto do ensaio de
laboratório. A obra não mede o que acontece com o colmo em obra nem com o painel em campo.

**O que o lote muda na degradação alcalina.** Nada: nenhuma das obras novas ensaia perda de resistência da fibra
em meio cimentício ao longo do tempo. A citação de Sasahara 2025 continua sendo a única.



**O que o lote novo muda no custo.** Nada: nenhuma das 48 compara custo com aço, madeira ou alvenaria. O lote
acrescenta um número de **processo** — a área específica do scrimber exige 6 a 10 vezes mais resina que o LBL
(`khajouei-nezhad-2023-processamento-bambu-engenheirado`, acima) — que é um custo relativo de insumo, não um custo de produto.

**O que o lote novo muda na transferência entre espécies.** Duas obras: a comparação no mesmo sítio
(`rivera-segura-2024-dendrocalamus-vs-guadua-costa-rica`, acima) e a comparação de três espécies em vigas (`vasconcelos-2026-vigas-lamelas-bambu`, acima). Na segunda, quinze
vigas de lamelas de três espécies dão carga máxima de **9,40 kN** a **17,40 kN** e tração com nó de 149,28 MPa
(_Phyllostachys edulis_), 129,29 MPa (_Dendrocalamus asper_) e 113,79 MPa (_Phyllostachys reticulata_); o resumo da
obra informa 14,4 kN para _D. asper_ contra 15,20 kN calculado da tabela, e o texto declara a diferença
(p. 7, 11–12). A obra não mede módulo de elasticidade nem MOR em MPa, não informa o teor de umidade e compara espécies
com tratamentos diferentes.


## O que o lote novo não fecha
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

## O que fazer com isso

Este texto não termina com uma conclusão, porque conclusão é o que se escreve depois de medir, e o que existe aqui é uma medição do medido. Ele termina com o que o corpus autoriza a afirmar, e com o que não.

Autoriza afirmar que o bambu é estruturalmente sério: os valores de compressão, tração e flexão de colmo competem
com materiais industriais, e o caminho do bambu engenheirado, laminado, densificado ou em painel, dá controle de propriedade que o colmo *in natura* não dá.

Autoriza afirmar que o maior ganho disponível não está no material, e sim em três decisões: **a orientação das
lâminas** (sete a onze vezes na rigidez), **a conexão** (o gargalo que todas as obras nomeiam) e **a manutenção**
(a variável que onze anos de obra real puseram no topo).

Não autoriza afirmar que o material está pronto para escala. Falta valor de projeto, falta durabilidade em
serviço, falta produtividade medida, falta ensaio de conexão em escala real com protocolo comum.

Um último ponto, e é o que este acervo acrescenta ao que já se publica sobre bambu. A literatura técnica mede bem
o material isolado e mede mal o sistema em que ele entra. Este corpus, lido em conjunto, sustenta uma hipótese que a soma das obras não enuncia: **a resistência medida do material basta para boa parte do que se constrói, e o que falta é desempenho de sistema**, isto é, valor de projeto calibrado, conexão confiável, durabilidade em serviço e manutenção programada. É hipótese, não resultado: nenhuma das 100 obras mediu o sistema inteiro, e as três decisões que mais rendem (orientação das lâminas, conexão, manutenção) são as que o corpus mede pior.

## O que a auditoria externa achou fora do corpus

Uma auditoria adversarial de 2026-12-02 foi autorizada a buscar fora do acervo, e voltou com cinco obras que
deveriam estar aqui. **Uma já entrou**: a tese de Siqueira, lida integralmente e citada acima. As quatro
restantes seguem declaradas e não incorporadas, porque entrar no texto exige leitura, e leitura de resumo não
sustenta afirmação.

| Obra | O que é | Por que importa |
|---|---|---|
| ~~SIQUEIRA, Thaís Pinto Lôbo (2025)~~ | ~~push-out de conexões e vigas mistas BLC–bioconcreto~~ | **ENTROU.** Lida integralmente, fichada e citada nas seções de laminado e de conexão. É a obra que fechou duas lacunas deste corpus |
| **ISO 7567:2024** — *Glued laminated bamboo — Product specifications for structures* | norma de produto para bambu laminado colado | o texto discute a ISO 22156 (projeto) e não a norma de produto do BLC. Lacuna normativa real |
| **ABNT NBR 17043:2023**, varas de bambu para uso estrutural | colheita, tratamento e classificação por diâmetro | é a norma brasileira de colmo que falta no enquadramento normativo do texto |
| TERAI, M. **Bond properties of bamboo reinforcement**. 2024 | aderência bambu-concreto | medição de aderência que o corpus não tem em versão internacional recente |
| LI, X.; SINGH, A.; ZHOU, Z. Vigas I de bambu laminado com conectores de parafuso e de pino de bambu. **Buildings**, 2024 | conexão + elemento fletido | segunda frente sobre o mesmo gargalo |

Nenhuma delas está na Parte III, e isso é deliberado: bibliografia é o que foi lido. Declarar a existência e
declarar a ausência da leitura é o que separa uma lista de referências de um índice de intenções.

## Aritmética de entrada do lote novo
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
7,6 por mil num modelo misto bambu-concreto, acima do limite normativo brasileiro de 7 por mil
`ficha-desempenho-sismico-bambu-concreto-puma-2014` (p. 4).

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
Não é medida de material, é medida de processo, e nenhuma das 102 obras deste corpus a realiza.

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

## I. Termos que o lote novo traz

**Scrimber (painel reconstituído).** Painel feito de feixes de fibra de bambu amolecidos e prensados com resina, em
vez de lâminas. Unidade: MPa (resistência), g/cm³ (densidade). Neste corpus: densidade de 0,78 a 1,00 g/cm³ e MOR de
49,19 a 113,15 N/mm² conforme a pressão de prensagem `dhyani-2025-paineis-reconstituidos-scrimbers` (p. 4–5).

**Coluna excêntrica.** Coluna em que a carga não passa pelo centro da seção; o efeito é somado à esbeltez. Neste
corpus: capacidade de 35,04 kN (50 × 50 × 300 mm) a 4,06 kN (25 × 25 × 600 mm)
`manggapis-2026-esbeltez-excentricidade-colunas-lbl` (p. 10).

**Frequência modal.** Frequência natural de vibração da estrutura em cada modo (o primeiro é o fundamental).
Unidade: Hz, ou período em segundos. Neste corpus: o modelo equivalente da norma erra **55,30 %** no primeiro modo
de um cantilever afunilado `fabiani-2026-geometria-afunilada-frequencias-modais` (p. 6).

**Flexão perpendicular à fibra.** Flexão que atravessa as fibras (o que acontece no apoio de uma viga sobre outra),
e não ao longo delas. Neste corpus: o nó é **2,6 vezes** mais resistente que o entrenó nesse modo
`hindman-2024-flexao-perpendicular-fibra-tre-gai` (p. 6).

**Coluna composta scrimber.** Coluna de seção maciça de scrimber, o produto de feixes prensados; a revisão do corpus
mostra que o cisalhamento é o modo de falha dominante e que a resistência cai em corpo maior
`goonewardena-2024-colunas-scrimber-compressao` (p. 3).

**Maturidade anatômica do colmo.** Critério histológico (células dos feixes vasculares completamente preenchidas
por fibras) para saber se o colmo colhido está maduro. Neste corpus: **60 %** das amostras examinadas eram de
colmos imaturos `cerron-oyague-2025-anatomia-colmo-dendrocalamus-madurez` (p. 5).

# PARTE III. Bibliografia (ABNT NBR 6023:2018)

> **Como ler esta lista.** 102 entradas (54 da v5 e 48 novas da coleção Advances), em ordem alfabética pelo primeiro elemento (autor pessoal
> quando há; entidade quando a obra é institucional). Ao fim de cada uma vem a **marca de conferência**:
> `PASS`: a ficha se comprovou no original; `REVISAO`: a fonte confere, mas uma afirmação específica precisa de
> ajuste; `ÁREA VIZINHA`: a obra é de área próxima e só sustenta o que este texto declara expressamente; e, para as
> 48 entradas novas: `PASS · auditoria Teco r1–r4` (FIEL) ou `PASS · auditoria Teco r1–r4, com ressalva`
> (FIEL_COM_RESSALVA).
> Nenhuma entrada está em `FAIL`: as que falharam foram corrigidas ou retiradas antes desta versão. Duas delas,
> Zhu & Lv (2012) e Vengala & Rao (2020), são **externas**: achadas por busca, resumo lido, fonte **não
> custodiada**, e por isso entram sem marca de conferência.
>
> **Sobre as lacunas.** Há cinco entradas com campos incompletos, marcados por `[S.l.]`, `[s.n.]` ou a ausência de
> volume e página. Não são falhas de estilo: são lacunas reais de conferência: o exemplar custodiado não traz, na
> primeira página, o dado que falta. Estão listadas ao fim e precisam ser fechadas antes de qualquer publicação
> fora do acervo.

## Referências

ALVES, Larissa Fé. **Bambu engenheirado estrutural, caracterização da indústria global e uma revisão sobre o cross-laminated bamboo (CLB)**. 2025. Dissertação (Mestrado em Engenharia Civil) — UFSCar, São Carlos. Registro 20.500.14289/21502. [PASS]

AMARAL, LEO MAIA DO; RODRIGUES, CONRADO DE SOUZA; POGGIALI, FLÁVIA SPITALE JACQUES. **Assessment of physical, mechanical, and chemical properties of Dendrocalamus asper bamboo after application of wetting and drying cycles**. 2023. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2022.100014. [PASS · auditoria Teco r1–r4]

ATOYEBI, OLUMOYEWA D.; KOLAJO, OLUWAFEMI O.; ALADEGBOYE, OLUWASEGUN J.; et al.. **Durability and strength sustainability assessment of rockwool-bamboo reinforced ceiling boards**. 2023. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2023.100046. [PASS · auditoria Teco r1–r4, com ressalva]

AWOTWE-MENSAH, MICHAEL; MITCHUAL, STEPHEN JOBSON; APPIAH-KUBI, EMMANUEL; et al.. **Assessment of the drying behaviour of young and mature Bambusa vulgaris from Ghana**. 2023. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2023.100044. [PASS · auditoria Teco r1–r4]

AZADEH, Arash. **Influence of heat on physical and mechanical properties of Dendrocalamus giganteus bamboo**. 2018. Tese (Doutorado em Engenharia Civil) — Pontifícia Universidade Católica do Rio de Janeiro, Rio de Janeiro. [PASS]

BARRILE, VINCENZO; GENOVESE, EMANUELA. **Bamboo structures: Innovative methods and applications for structural health monitoring and dissemination**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2024.100079. [PASS · auditoria Teco r1–r4]

BORUAH, RADHA PALPI; MOHANADHAS, BERLIN; KAMALANATHAN, JAYAKESH. **A comparative study of the shear strength of a poorly graded soil using Bacillus subtilis, vetiver fibre and bamboo fibre**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100146. [PASS · auditoria Teco r1–r4]

BOTERO CORTÉS, Luis Fernando. **Manual de industrialización del bambú**: guía técnica para la producción de
latillas, tableros y elementos laminados de *Guadua angustifolia*. Armenia, Colômbia: [s.n.], 2006. [PASS]

BUSSINGER, Brianna Catharina. **Bambu: sistemas estruturais contemporâneos na prática arquitetônica**. 2024. Dissertação (Mestrado em Arquitetura e Urbanismo) — FAU-USP, São Paulo. DOI 10.11606/D.16.2024.tde-21012025-125540. [PASS]

CERRÓN-OYAGUE, TANIA; RUIZ-SANCHEZ, EDUARDO; TORRES-ZULES, GONZALO; et al.. **Anatomy of the culm of Dendrocalamus asper (Bambusoideae: Bambuseae) to determine its mature status: Case study of its use in construction**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100155. [PASS · auditoria Teco r1–r4]

CHUKWUNEKE, J.L.; DIGITEMIE, I.E.; ACHEBE, C.H.; et al.. **Enhancing mechanical, structural and wear properties of Al-Mg-Si-Ni-based biocomposites: Additives of hybrid high-temperature materials and bamboo leaf particulates**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100185. [PASS · auditoria Teco r1–r4]

CONSÓRCIO TECNOLÓGICO DO ACRE (CONTECC). **Espécies nativas de bambu da Amazônia para a construção civil**:
revisão técnica. Rio Branco: CONTECC, 2025. [PASS]

CONSÓRCIO TECNOLÓGICO DO ACRE (CONTECC). **Patologias em quiosque público com cobertura de bambu após onze anos de
serviço**: laudo técnico. Rio Branco: CONTECC, 2025. [PASS]

CORDERO, Rubens. **Casas de painéis de bambu-argamassa para habitação de baixa renda**: estudo experimental de
tratamentos. 1990. Dissertação (Mestrado em Engenharia Civil) — Escola Politécnica, Universidade de São Paulo,
São Paulo, 1990. [PASS]

DAVOR, WONDER SALAMI; DAMOAH, LUCAS NANA WIREDU; AGYEI-TUFFOUR, BENJAMIN. **Bamboo as a sustainable alternative construction material: A review**. 2026. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2026.100243. [PASS · auditoria Teco r1–r4]

DE SÁ, A. D.; KADIVAR, M.; BARBIRATO, G. H. A.; et al.. **Influence of the outer skin on the flexural properties and thermal conductivity of densified Dendrocalamus asper bamboo**. 2023. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2023.100041. [PASS · auditoria Teco r1–r4]

DHYANI, NIRMAL; KHALI, DWARIKA PRASAD; RAWAT, RAKESH SINGH. **Physical and mechanical properties of bamboo reconstituted destructured boards/scrimbers prepared from Bambusa nutans Wall. ex Munro using phenol formaldehyde (PF) adhesive**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100136. [PASS · auditoria Teco r1–r4]

DRUMOND, Patrícia Maria; WIEDMAN, Guilherme (org.). **Bambus no Brasil**: da biologia à tecnologia. Brasília:
Embrapa; Instituto Ciência Hoje; MCTIC, 2017. 659 p. Publicação integrante do **Memorando de Entendimento
Brasil–China de 2011** (MCTI × MOST), **Projeto 04.15.00.008**, executoras Embrapa e *Chinese Academy of Forestry*,
coordenação Embrapa Acre (PDF p. 4 e 7). **Coletânea de capítulos, não revisão**: citar por capítulo.
[PASS · custodiado na cópia da Infoteca-e, idêntica à que já existia no acervo local]

FABIANI, MARCO; TOMBARI, ALESSANDRO; BIONDI, SAMUELE. **Influence of tapered geometry on modal frequencies of bamboo frames**. 2026. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2026.100235. [PASS · auditoria Teco r1–r4]

FRANCK, PASCAL; BLETZ-MÜHLDORFER, OLIVER; WEIL, MICHAEL; et al.. **Teaching students about sustainable construction dealing with bamboo building and trial investigations on mechanical properties of the bamboo culms**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2024.100086. [PASS · auditoria Teco r1–r4, com ressalva]

FRITZ, HENRIEKE; KRAUS, MATTHIAS. **Natural geometrical variations of Italian Phyllostachys edulis bamboo culms for construction purposes**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2024.100116. [PASS · auditoria Teco r1–r4]

FUQAHA, SAMEH; ZAKI, AHMAD; NUGROHO, GUNTUR. **A hybrid IVIF-MDL-MARCOS framework for sustainable selection of bamboo composites in green construction**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100213. [PASS · auditoria Teco r1–r4]

GHANEM, Khalil. **Bamboo connections**. [S.l.]: INBAR Technical Series, 2002. Tradução do acervo. [REVISAO]

GHAVAMI, Khosrow; MARINHO, Albanise Barbosa. Propriedades geométricas e mecânicas de colmos dos bambus. In:
GHAVAMI, Khosrow (org.). **Construções com bambu**: manual técnico. Rio de Janeiro: PUC-Rio, 2003. cap. 1.
[PASS]

GHIMIRE, PRAMOD; LAMICHHANE, UCHITA. **Importance of bamboo for immediate earthquake recovery: A study from Nepal**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2024.100059. [PASS · auditoria Teco r1–r4]

GODOY JÚNIOR, José Almir de. **Pré-tratamento alcalino para densificação de bambu**: efeitos sobre a tensão de
prensagem e as propriedades mecânicas. 2024. Dissertação (Mestrado em Engenharia de Materiais) — Universidade
Estadual Paulista, Bauru, 2024. [REVISAO]

GOONEWARDENA, JANESHKA; SUBHANI, MAHBUBE; REINER, JOHANNES; et al.. **Behaviour of short and long columns made from bamboo scrimber subjected to uniaxial compression**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2024.100082. [PASS · auditoria Teco r1–r4, com ressalva]

GUTIÉRREZ-GONZÁLEZ, Mateo; TAKEUCHI-TAMAYO, Caori Patricia. Efecto de la humedad en las propiedades mecánicas de
la guadua angustifolia. **Revista de Ingeniería**, 2014. [REVISAO]

HARRIES, KENT A.. **Material characterisation of bamboo for glued-laminated products**. 2023. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2023.100023. [PASS · auditoria Teco r1–r4]

HIDALGO LÓPEZ, Oscar. **Manual de construcción con bambú**. Bogotá: Estudios Técnicos Colombianos; Centro de
Investigación de Bambú y Madera, Universidad Nacional de Colombia, 1981. [PASS · conferido por página renderizada,
porque o OCR do exemplar é incompleto]

HINDMAN, DANIEL; SATIR, ESRA; RARA, ANGELA; et al.. **Evaluation of Tre Gai bamboo (Bambusa spinosa) bending strength perpendicular-to-fibre along the culm length**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2024.100066. [PASS · auditoria Teco r1–r4]

HONG, Chaokun; LI, Haitao; LORENZO, Rodolfo; WU, Gang; CORBI, Ileana; CORBI, Ottavia; XIONG, Zhenhua; YANG,
Dong; ZHANG, Huizhong. Review on connections for original bamboo structures. **Journal of Renewable Materials**,
v. 7, n. 8, p. 713-730, 2019. DOI 10.32604/jrm.2019.07647. [REVISAO]

INSTITUTO NACIONAL DE INVESTIGACIÓN Y CAPACITACIÓN EDUCATIVA INTERNACIONAL (INBAR). **Modelo de transferência de
tecnologia (TOTEM)**: preservação da seiva. [S.l.]: INBAR, 2001. [REVISAO]

INTERNATIONAL ORGANIZATION FOR STANDARDIZATION. **ISO 22156:2021**: Bamboo structures — Bamboo culms — Structural
design. Geneva: ISO, 2022. [REVISAO]

INZUNZA-ARAGÓN, INDIRA; AMAYA-GALLARDO, EDMUNDO; LLAVEN-JOSÉ, HÉCTOR DANIEL; et al.. **Estimation of stress–strain curves and elastic modulus of a native Mexican bamboo (Otatea fimbriata Soderstr.)**. 2026. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2026.100222. [PASS · auditoria Teco r1–r4]

JACINTO, JHUN M.. **Buckling behaviour of cold-formed steel beam C-lipped sections using Bambusa spinosa Roxb. (Thorny Bamboo) strips as stiffening elements**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100168. [PASS · auditoria Teco r1–r4]

JIMENEZ JR., JUANITO P.; RAMOS, JAMES EDELBERT C.. **Glue-bond performance of oil-heat-treated bamboo using cold-setting and thermosetting adhesives for engineered bamboo applications**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100140. [PASS · auditoria Teco r1–r4]

JIYAS, N.; SASIDHARAN, INDU; BINDU KUMAR, K.. **Tensile properties and morphological insights into chemically modified fibres of Pseudoxytenanthera bamboo species as sustainable reinforcements in composites**. 2023. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2023.100050. [PASS · auditoria Teco r1–r4]

KALANZI, FRED; MWANJA, CHRISTINE KALEMBE. **Effect of nodal cutting position and plant growth regulator on bud sprouting of Dendrocalamus giganteus Wall. Ex Munro in Uganda**. 2023. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2023.100016. [PASS · auditoria Teco r1–r4]

KAMINSKI, Sebastian; LAWRENCE, Andrew; TRUJILLO, David. **Uso estrutural do bambu. Parte 2**: durabilidade e
preservação. [S.l.]: INBAR, 2016. [PASS]

KELKAR, B. U.; SHUKLA, S. R.; NAGRAIK, P.; et al.. **Structural bamboo composites: A review of processing, factors affecting properties and recent advances**. 2023. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2023.100026. [PASS · auditoria Teco r1–r4]

KHAJOUEI-NEZHAD, MOHAMMAD; SEMPLE, KATE; NASIR, VAHID; et al.. **Advances in engineered bamboo processing: Material conversion and structure**. 2023. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2023.100045. [PASS · auditoria Teco r1–r4]

KRAUSE, João Queiroz. **Desenvolvimento de elementos especiais de bambu para treliças espaciais**. 2009. Dissertação (Mestrado em Engenharia Civil) — Pontifícia Universidade Católica do Rio de Janeiro, Rio de Janeiro. Orientador: Khosrow Ghavami. [PASS]

KRAUSE, João Queiroz. **Micro e macromecânica de lâminas de bambu Dendrocalamus giganteus**. 2015. Tese (Doutorado em Engenharia Civil) — Pontifícia Universidade Católica do Rio de Janeiro, Rio de Janeiro, 2015. Orientador: Khosrow Ghavami. [PASS]

KRAVTSOVA, Daria. **Estudo experimental de bambu da espécie “Phyllostachys Pubescens” sob torção e flexão**. 2011. Pontifícia Universidade Católica do Rio de Janeiro — Certificação Digital Nº 0912748/CB. [PASS]

KUMAR, SANJIE DUTT A.; MANGGAPIS, FRANKLYN F.; LUCENA, JOE ROBERT PAUL G.; et al.. **Investigation of the flexural capacity of glue-laminated Bambusa spinosa Roxb. beams using an experimental procedure and finite element analysis**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100183. [PASS · auditoria Teco r1–r4]

KUMAR, SHAILENDRA. **Studies on microwave vacuum drying of round Bambusa tulda**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2023.100053. [PASS · auditoria Teco r1–r4]

LAO, Hange. **Conexões para estruturas de bambu**. 2021. University College London; IOP Conference Series: Earth and Environmental Science, v. 783, 012028. DOI 10.1088/1755-1315/783/1/012028. [REVISAO · volume e página não conferidos]

LIU, JIAXING; KHAMAKSORN, ACHARA; HANSAPINYO, CHAYANON; et al.. **A knowledge management and innovation diffusion framework for bamboo building design and construction: A systematic literature review**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100145. [PASS · auditoria Teco r1–r4]

LONGUINHO, Rogério. **Estudo das propriedades mecânicas do bambu**: aplicação a mobiliário de baixo custo. 2006.
Dissertação (Mestrado) — Universidade Federal do Rio de Janeiro, Rio de Janeiro, 2006. [PASS]

MADDALWAR, SHRIRANG; KUMAR, TINKU; TIJARE, GAYATRI; et al.. **A global perspective on a bioengineering approach to landslide mitigation using bamboo diversity**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2024.100093. [PASS · auditoria Teco r1–r4]

MANGGAPIS, FRANKLYN; LUCENA, JOE ROBERT PAUL; KUMAR, SANJIE DUTT; et al.. **Influence of slenderness ratio and eccentricity on the load-bearing capacity of laminated bamboo lumber (LBL) columns derived from Bambusa spinosa Roxb**. 2026. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2026.100252. [PASS · auditoria Teco r1–r4]

MARÇAL, Vitor Hugo Silva. **Análise comparativa de normas técnicas internacionais para o emprego do bambu-colmo em estruturas prediais**. 2018. Dissertação (Mestrado em Arquitetura e Urbanismo) — UnB, Brasília. [REVISAO]

MARINHO, Nelson P.; [coautoria Embrapa Florestas]; [coautoria IQSC/USP]; [coautoria UTFPR]. Caracterização física e
térmica de compósito de poliuretano derivado de óleo de mamona associado com partículas de bambu. **Polímeros**,
v. 23, n. 2, p. 201-205, 2013. DOI 10.1590/S0104-14282013005000007. [PASS]

MARTINS, Rodrigo. **Industrialização do bambu laminado**: rota de sete etapas e aproveitamento de matéria-prima.
2021. Dissertação (Mestrado em Engenharia Civil) — Universidade Estadual de Campinas, Campinas, 2021. [REVISAO]

MEBRATIE, BERIHUN ABEBAW; AYELE, BEKALU SINTAYEHU; MEKU, ADDISU ALAMIREW. **Investigating the tensile and flexural strength of sunflower oil treated Ethiopian Highland bamboo fibre reinforced polyester composites**. 2023. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2023.100021. [PASS · auditoria Teco r1–r4, com ressalva]

MENDONÇA, Maria Cecília de. **Substituição parcial do cimento Portland por cinza de bambu em argamassas**. 2018.
Dissertação (Mestrado em Engenharia Civil) — Universidade Federal de Viçosa, Viçosa, 2018. [PASS]

MINISTERIO DE DESARROLLO URBANO Y VIVIENDA (Equador). **NEC-SE-GUADÚA**: estructuras de Guadúa (GaK). Quito:
MIDUVI, 2016. Norma ecuatoriana de la construcción. [PASS]

MONTOYA ARANGO, José Alejandro. **Procesos de secado de la especie de bambú Guadua angustifolia Kunth**. 2006.
Tese (Doutorado) — Universität Hamburg, Hamburgo, 2006. [PASS]

MOREIRA, Luís Eustáquio. **Resistência mecânica dos bambus**: cinco espécies, ensaio pareado verde e seco ao ar.
2018. Tese (Doutorado em Engenharia Civil) — Universidade Federal de Minas Gerais, Belo Horizonte, 2018. [PASS]

MOREIRA, Luís Eustáquio; SILVA, Renato. **Viga de bambu protendido com cabos externos**. Brasil: patente, 2022.
[REVISAO · número do depósito não transcrito]

MOSQUERA G., S.; MARIÑO C., A.; LUNA T., P.. **Influence of dry etching plasma treatment energy on the Young’s modulus and surface appearance of bamboo fibres**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100180. [PASS · auditoria Teco r1–r4]

MUHTAR. **The use of a bamboo reinforced concrete foundation for a simple environmentally friendly house in Indonesia**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2024.100056. [PASS · auditoria Teco r1–r4]

MUHTAR; GUNASTI, AMRI; MANGGALA, ADHITYA SURYA; et al.. **Lateral cyclic performance of bamboo reinforced concrete columns with pilecap systems and incorporated rebar strengthening**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100198. [PASS · auditoria Teco r1–r4]

NACCACHE, Anna Carolina Aiex. **Tratamentos do bambu como reforço em concreto**. Rio de Janeiro: Pontifícia
Universidade Católica do Rio de Janeiro, Departamento de Engenharia Civil, [s.d.]. Orientador: Khosrow Ghavami.
13 p. [PASS · fonte custodiada; mede absorção de água, não aderência]

NAPOLITANO, FLÁVIO; DOS SANTOS, JÚLIO CESAR; DA SILVA, RODRIGO JOSÉ; et al.. **Moisture ageing effects on the mechanical performance of eco-friendly sandwich panels made of aluminium skins, bamboo ring core and bio-based adhesives**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2024.100115. [PASS · auditoria Teco r1–r4]

NAVARRO, Sandra. **Bambu: material de alta tecnologia para reforço de concreto**. 2011. Tese (Doutorado em
Engenharia Civil) — Pontifícia Universidade Católica do Rio de Janeiro, Rio de Janeiro, 2011. Orientador:
Khosrow Ghavami. [PASS]

NISHA, S. A.; SANTHOSHKUMAR, R.. **Effect of growth parameters on fibre traits of Ochlandra wightii (Munro) C.E.C. Fisch.: Variation with age of culms, height of culms and wall layers of culms**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100187. [PASS · auditoria Teco r1–r4]

PANMEI, LUMGAILU; SELVAN, THIRU; DURAI, JAYARAMAN; et al.. **Ecological restoration of fragile Eastern Himalayan landscapes through bamboo bioengineering**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100203. [PASS · auditoria Teco r1–r4]

PEREIRA, Marco Antonio dos Reis. **Projeto Bambu — introdução de espécies, manejo, caracterização e aplicações**. 2012. Livre-Docência — Unesp/Bauru. [REVISAO]

PUMA ALVAREZ, Eduardo. **Desempenho sísmico de sistema misto bambu-concreto armado**. 2014. Dissertação
(Mestrado em Engenharia Civil) — Pontifícia Universidade Católica do Rio de Janeiro, Rio de Janeiro, 2014.
[REVISAO]

RANJAN, MANISH; KUSHWAHA, PRADEEP KR.; NANDANWAR, ANAND; et al.. **Development of bamboo reinforced cement bonded particle board**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2024.100095. [PASS · auditoria Teco r1–r4]

REDDY, P. MAHESWAR; SEN, TARA; PAL, JOYANTA. **Comprehensive characterization of Bengal bamboo (Bambusa tulda Roxb.) for advanced material applications: Physical, mechanical, thermal and microstructural insights**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100214. [PASS · auditoria Teco r1–r4]

REGHIN, Fernando. **Bambu laminado colado com poliuretano de mamona**: densidade e resistência à compressão. 2018.
Dissertação (Mestrado em Engenharia Civil) — Universidade Estadual Paulista, Bauru, 2018. [REVISAO]

RINCÓN, Juan Pablo; CHOQUE, Bregy. Caracterización mecánica comparativa de la Guadua angustifolia en seis
localidades. 2025. [PASS · veículo não conferido]

RIVERA-SEGURA, RAQUEL; MOYA, RÓGER; GAITÁN-ALVAREZ, JOHANA; et al.. **Analysis of the physical-mechanical properties of Dendrocalamus asper (Schult.) versus two Guadua angustifolia (Kunth) varieties, South and Caribe in the Atlantic Region of Costa Rica**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2024.100057. [PASS · auditoria Teco r1–r4, com ressalva]

RODRIGUES, Cláudio. **Efeito da adição de cinza de casca de arroz no comportamento de compósitos de polpa de bambu
e cimento**. 2004. Tese (Doutorado em Engenharia Civil) — Pontifícia Universidade Católica do Rio de Janeiro,
Rio de Janeiro, 2004. Orientador: Khosrow Ghavami. [PASS]

ROSA, Thiago. **Análise experimental das propriedades dinâmicas dos bambus**: frequência natural e amortecimento.
2005. Dissertação (Mestrado em Engenharia Civil) — Pontifícia Universidade Católica do Rio de Janeiro, Rio de
Janeiro, 2005. Orientador: Khosrow Ghavami. [PASS]

RUGGIERO, Eduardo. **Estruturas reticuladas de bambu laminado**: simulação paramétrica de três seções. 2021. Tese
(Doutorado em Arquitetura e Urbanismo) — Universidade de São Paulo, São Paulo, 2021. [REVISAO]

RUSCH, Fernando. **Painéis de bambu laminado**: propriedades físicas e mecânicas de *D. asper* e *P. aurea*. 2019.
Dissertação (Mestrado em Engenharia Civil) — Universidade Estadual Paulista, Bauru, 2019. [PASS]

RUSINQUE GUATIBONZA, Camilo Andrés. **Determinação experimental da tenacidade do bambu do modo I (K_IC) e modo II
(K_IIC)**. 2009. Dissertação (Mestrado em Engenharia Civil) — Pontifícia Universidade Católica do Rio de Janeiro,
Rio de Janeiro, 2009. Orientador: Khosrow Ghavami. [PASS]

SÁ, Thiago. **Densificação de Dendrocalamus asper**: efeito sobre densidade, módulo de ruptura e estabilidade
dimensional. 2022. Dissertação (Mestrado em Engenharia Civil) — Universidade Estadual Paulista, Bauru, 2022.
[REVISAO]

SÁNCHEZ CRUZ, Martha Lissette. **Caracterização física e mecânica de colmos inteiros do bambu da espécie
Phyllostachys aurea**: comportamento à flambagem. 2002. Dissertação (Mestrado em Engenharia Civil) — Pontifícia
Universidade Católica do Rio de Janeiro, Rio de Janeiro, 2002. Orientador: Khosrow Ghavami. [PASS]

SÁNCHEZ VIVAS, Lorena; MULLINS, Gray; CUNNINGHAM, Jeff. Mechanical properties of bamboo: a research synthesis.
2019. [PASS · veículo não conferido]

SANTOS, Ana Paula. **Compósito de fibra de bambu com resíduos industriais**: propriedades de tração. 2020.
Dissertação (Mestrado em Engenharia de Materiais) — Universidade Federal de São Carlos, São Carlos, 2020.
[ÁREA VIZINHA]

SANTOS, Carolina. **Poética e narrativa tectônica do bambu**: o ginásio The ARC e a prática construtiva
brasileira. 2024. Tese (Doutorado em Arquitetura) — Universidade de Brasília, Brasília, 2024. [ÁREA VIZINHA]

SARMAH, RICHA RASHMI; DEKA, AMBARISH RAJ; NEOG, DIPANKAR. **Fibrils of Bambusa tulda Roxb. as a sustainable material for composites: Their characteristics within the culm wall**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100138. [PASS · auditoria Teco r1–r4]

SASAHARA, Antonio Toshiharu. **Estudo da aderência do bambu ao concreto**. 2025. Trabalho de conclusão —
Instituto Federal de Educação, Ciência e Tecnologia do Amazonas, Manaus, 2025. 64 p. [PASS · custodiada em
2026-12-02]

SCHARFENBERG, Eduardo. **Flexão em três espécies de bambu no Brasil**: efeito do nó e da espécie. 2024.
Dissertação (Mestrado em Engenharia Civil) — Universidade Estadual Paulista, Bauru, 2024. [REVISAO]

SEIXAS, MARIO; CARDOSO, DANIEL; MOREIRA, LUÍS EUSTÁQUIO; et al.. **Influence of elastic properties and nodes on the flexural behaviour of bamboo culms**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2024.100100. [PASS · auditoria Teco r1–r4]

SHIKUR, BEHARU D.; ZERAYOHANNES, GIRMA; TAREKEGN, ABRHAM GEBRE. **Predictive structural grading of Ethiopian highland bamboo (Oldeania alpina (K.Schum.) Stapleton) culms using regression analyses of compression properties**. 2026. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2026.100240. [PASS · auditoria Teco r1–r4]

SIQUEIRA, Thaís Pinto Lôbo. **Desenvolvimento de vigas compósitas de bambu laminado colado–bioconcreto de
bambu**: experimentação e modelagem. 2025. Tese (Doutorado em Ciências em Engenharia Civil) — COPPE/UFRJ, Rio de
Janeiro, 2025. Orientadores: Romildo Dias Toledo Filho e M'hamed Yassin Rajiv da Gloria. 236 p. [PASS]

TANGPHADUNGRAT, PANUMAT; BUACHART, CHINNAPAT; SUWAN, TEEWARA; et al.. **A PCA-assisted machine learning framework for non-destructive multi-strength prediction of structural bamboo (Dendrocalamus sericeus Munro)**. 2026. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2026.100260. [PASS · auditoria Teco r1–r4]

TARVERDI, Abasalt. **Investigation of the effect of orientations and different side arrangements of Glued Flattened-Densified Bamboo Panels on Physical and Mechanical Properties**. 2024. Dissertação (Mestrado) — USP-FZEA, Pirassununga. [REVISAO · veículo não conferido]

TEIXEIRA, Divino Eterno; ALMEIDA, Jaime Gonçalves de; ALMEIDA, Sergio Alberto de Oliveira; BAIA, Maírla Julia
Freitas; ROCHA, Joyce Gonçalves; LOPES, Laís Ferreira; MELO, Cristhian Kelvin Amaro de. Piso laminado de
bambu-MDF com tratamento termomecânico. **Pesquisa Florestal Brasileira**, v. 42, e202002091, p. 1-9, 2022. DOI
10.4336/2022.pfb.42e202002091. [PASS]

THAKUR, NITESH; RAMYASREE, PUDI; MALLIK, MAINAK; et al.. **A novel dataset for green bamboo compressive strength analysis**. 2024. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2024.100113. [PASS · auditoria Teco r1–r4]

TRUJILLO, David; HARRIES, Kent A.; KAMINSKI, Sebastian et al. **Manual for the design of bamboo structures
according to ISO 22156**. [S.l.]: INBAR; IStructE, 2025. [PASS]

VASCONCELOS, PEDRO QUEIROZ DE FREITAS; PACIORNIK, SIDNEI; SILVA, FLÁVIO DE ANDRADE. **Mechanical behaviour of bamboo slat structural beams**. 2026. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2026.100228. [PASS · auditoria Teco r1–r4, com ressalva]

VENGALA, Jagadish; RAO, Raghunath Seshagiri. Sustainable bamboo housing for the earthquake prone areas. **IOP Conference Series: Materials Science and Engineering**, v. 955, art. 012019, 2020. DOI 10.1088/1757-899X/955/1/012019. [EXTERNA · resumo lido; fonte não custodiada]

WIDAYANTO, ERNO; WISWAMITRA, KETUT A.; SUBCHAN, BAGAS R.. **Flexural behaviour of bamboo-reinforced concrete beams soaked in salt solution and molasse treatments and wrapped in fibreglass tape: An experimental and numerical study**. 2025. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2025.100147. [PASS · auditoria Teco r1–r4]

ZHAO, JIAN-CHEN; QIU, HONG-XING. **Seismic performance assessment of a multi-story bamboo frame structure**. 2023. *Advances in Bamboo Science*. DOI 10.1016/j.bamboo.2022.100011. [PASS · auditoria Teco r1–r4]

ZHU, Jin; LV, Qingfang. Shake Table Test of a Bamboo Frame Structure. **Key Engineering Materials**, v. 517, p. 217-221, 2012. DOI 10.4028/www.scientific.net/KEM.517.217. [EXTERNA · resumo lido; PDF sob paywall, não custodiada]

## Lacunas de referência declaradas

**Há cinco entradas com dado incompleto no exemplar custodiado**, que precisam de conferência no volume impresso
ou no DOI antes de publicação fora do acervo:

1. **GHANEM 2002**: editora e série ausentes na primeira página do exemplar traduzido.
2. **ISO 22156**: a ficha do acervo tem a norma, mas a entrada aqui se refere à parte sobre capacidade de ligações;
   ano de edição impressa a conferir (2021 ou 2022).
3. **LAO 2021**: volume e páginas não constam do PDF em custódia.
4. **SÁNCHEZ VIVAS 2019**: nome da revista não consta do PDF em custódia.
5. **TARVERDI 2024**: nome da revista não consta do PDF em custódia.

Declarar a lacuna é a única forma honesta de listar uma referência que não se pode citar por completo. Uma entrada
completa e nenhuma lacuna declarada teria sido mais elegante, e falsa.
