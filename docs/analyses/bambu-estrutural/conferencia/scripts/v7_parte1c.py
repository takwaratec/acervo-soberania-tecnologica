# -*- coding: utf-8 -*-
"""Prosa da PARTE I — blocos 3 (conexão, sismo, indústria, obra construída, compósitos, revisões, fechamento)."""

P1C = r'''
## O gargalo: a conexão

Se há um assunto em que a literatura é unânime, é este, e é desconfortável. Uma revisão de conexões conclui que **nenhuma solução de ligação reúne ao mesmo tempo capacidade, rigidez, durabilidade, facilidade construtiva e baixo custo** `china-bamboo-connections-review-2019` (p. 720). Uma segunda revisão, mais recente, confirma e acrescenta o motivo: a geometria do colmo, cilíndrico, oco, de parede fina e variável, é o que impede a padronização industrial das conexões `lao-2021-conexoes-estruturas-bambu` (p. 1 e seguintes).

Há números que mostram o quanto se ganha ao investir nesse ponto: braçadeiras de aço elevam a rigidez em pelo menos **29%** e a resistência em pelo menos **250%** frente às ligações tradicionais e às injetadas com argamassa `lao-2021-conexoes-estruturas-bambu` (p. 5 e seguintes) `china-bamboo-connections-review-2019` (p. 719). É um ganho enorme, obtido num componente que **não é bambu**.

O tema tem uma medição direta, e ela é o padrão de referência do corpus. Um nó de bambu laminado contraplacado, ensaiado em oito direções, sustentou cerca de **10 kN de tração** com variação estreita, e a ruptura foi **frágil**, por cisalhamento entre as lâminas `krause-2009-elementos-bambu-trelicas-espaciais` (p. 110–112). Ruptura frágil quer dizer que o material avisa pouco antes de romper, e a mesma obra mostra o que acontece quando a conexão é projetada por componentes pré-fabricados: a ponteira de compósito **falhou nos três corpos de prova**, sem ruptura, por erro geométrico de detalhamento: a inclinação interna era de 3° quando a máxima admissível era 6° (p. 107). "O que denota falha de detalhamento", diz o autor.

Sob norma, a determinação de capacidade de ligação tem margem conhecida. Ensaiando 40 corpos de prova de uma ligação de pino, a capacidade última média foi de **1428 N** com coeficiente de variação de 0,29, e o **valor característico** derivado pela ISO 12122-5 caiu para **693 N**, 48,5% da média `iso-22156-2022-capacidade-ligacoes` (p. 8, Tabela 3; p. 9, Tabela 4). No **escoamento** — o ponto em que a ligação começa a deformar de forma permanente — o colapso estatístico foi mais severo: 115 N característicos contra 831 N medidos, razão de 0,14. Quem projeta com a média está projetando com o dobro do que a norma permite.

**Conexões: o que a literatura de manuais recomenda.** Os manuais de construção com bambu, anteriores à pesquisa experimental, catalogam ligações por amarração, cunha, entalhe e pino, com fichas de detalhe e dimensões `hidalgo-lopez-1981-construccion-bambu` (p. 7–8). São receituários, não medições: entram como fonte do repertório construtivo, não como prova de capacidade.

**A conexão ensaiada sozinha, no Brasil, em 2025.** Um ensaio de **push-out** — o ensaio de arrancamento, que a literatura cita pelo nome inglês *push-out* — comparou duas configurações de ligação entre bambu laminado colado e bioconcreto de bambu, com o **mesmo parafuso** nas duas, de 5,5 mm e 7,6 cm de comprimento, mudando apenas o detalhe: parafuso reto contra **entalhe de 2 cm por 1 cm com o parafuso no centro** `siqueira-2025-vigas-blc-bioconcreto` (tese 141–142; PDF 168–169).

O conjunto em cada corpo de prova é um par de blocos de bioconcreto com uma ripa de bambu laminado colado entre eles, ligada por um único parafuso vertical atravessando a ripa; o ensaio puxa a ripa para fora do concreto e mede quanto a ligação suporta antes de o deslizamento avançar. O que muda entre as duas configurações é só o recorte: na segunda, o concreto recebe um entalhe onde a ripa se apoia, de modo que a carga passa a ser transmitida por apoio direto e não só pelo corte do parafuso.

| | Simplesmente parafusada | Entalhe + parafuso |
|---|---|---|
| Carga última | 24,20 kN | **32,03 kN** (+32%) |
| Rigidez a 0,4Fmáx | 10,64 kN/mm | **61,25 kN/mm** (5,8×) |
| Deslizamento em Fmáx | 9,91 mm | **5,05 mm** |
| Ductilidade | 4,07 | **27,46** |

(Tabela 6-2, tese 161; PDF 188)

O achado é limpo e é o tipo de resultado que muda prática: **o ganho não vem do conector, vem do mecanismo.** O entalhe faz a carga passar por apoio direto e o parafuso deixa de trabalhar sozinho. A rigidez sextuplica, a ductilidade septuplica, e a dispersão da rigidez cai de 43,9% para 24,5%: mais rígido e mais previsível.

Mas há um número que precisa ser dito junto, porque é o que separa entusiasmo de projeto: **o deslizamento do entalhe tem coeficiente de variação de 51,5%**. A configuração que vence na média é a que menos se repete, e a tese publica média e CV, não valor característico. Quem projetar com ela precisa de minoração que o trabalho não fornece.

**Consolidação de coluna de scrimber e de laminado.** A revisão de colunas curtas de scrimber (`goonewardena-2024-colunas-scrimber-compressao`) é a única obra do corpus que reúne efeito de tamanho, esbeltez e modo de falha por cisalhamento numa tabela; a dedução da capacidade de coluna de laminado sob carga excêntrica (`manggapis-2026-esbeltez-excentricidade-colunas-lbl`) é a única equação empírica de coluna no corpus. As duas são previsão, não ensaio: 18 colunas e 35 séries revisadas — dimensão muito abaixo do que uma norma exige para coeficiente de minoração.

## O que o compósito promete e não entrega

A promessa é sedutora: transformar o resíduo, isto é, a parte que a indústria descarta, em material nobre. A promessa é testada em duas frentes, e a resposta é a mesma.

A primeira substitui parte do cimento Portland por **cinza de bambu**. E aqui há uma precisão que muda tudo: o estudo mede **argamassa**, não concreto `mendonca-2018-substituicao-cimento-cinzas-bambu` (p. vi–vii). Argamassa é cimento, areia e água, sem agregado graúdo; concreto é outra coisa, outra trabalhabilidade, outro comportamento. A distinção parece acadêmica até o momento em que se tenta aplicar o resultado numa viga.

A segunda incorpora **partículas finas de bambu** a um bioconcreto com 55% de cimentos suplementares. A compressão aos 28 dias fica entre **9,04 e 10,42 MPa** `rmat-2024-bioconcreto-particulas-bambu` (p. 13). É um décimo da resistência de um laminado. Os próprios autores condicionam o uso à carga requerida, o que, em linguagem de obra, significa: serve para o que não precisa ser estrutural.

Há ainda uma terceira rota, que parte da polpa desfibrada em vez do colmo: a fibra de bambu tratada entra numa matriz cimentícia. O trabalho mede o efeito com precisão incômoda: a polpa **aumenta** a porosidade do compósito em **75,4%** `rodrigues-2004-cinza-casca-arroz-polpa-bambu` (p. 94). Polpa não é bambu estrutural, e misturar os dois é o erro de citação mais comum nesta área.

A lição não é que o compósito de bambu fracassou. É que ele ainda não é **estrutural**, e chamá-lo assim no título de um artigo é uma escolha editorial que o dado não sustenta.

## A indústria que existe e a que se anuncia

Entre o laboratório e a obra há uma camada de que o meio acadêmico fala pouco: quem fabrica. O corpus tem uma medição rara desse mundo. No levantamento global do bambu engenheirado, **20 empresas** produzem o material no mundo, e **13 delas estão na China** `alves-2025-bambu-engenheirado-clb` (p. 170). O Brasil, que tem a maior diversidade de bambu do planeta, não aparece nessa lista.

O mesmo trabalho mede o que o produto faz quando bem feito: o bambu laminado cruzado, feito de 3 a 8 camadas, supera a madeira laminada cruzada em flexão e compressão (p. 381), o material que a construção civil brasileira começou a adotar como solução de painel tem um concorrente vegetal direto.

A rota artesanal de industrialização também está documentada, e tem o dado que nenhuma narrativa de sustentabilidade gosta de citar. Sete etapas vão da espécie à colagem, com aproveitamento de cerca de **30% do colmo** em ripas `martins-2021-industrializacao-bambu-laminado` (p. 47 e 101). Aproveitar 30% significa descartar 70%. Um manual argentino de industrialização dá os parâmetros de processo do começo ao fim: idade de corte de 4 a 6 anos, imersão em boro a 60 °C, secagem em câmara a 80–100 °C até abaixo de 15% de umidade, prensagem a 1,5–2 MPa a 100–110 °C, consumo de adesivo de 150 g/m². E conta que de um colmo saem 5 a 10 lâminas de 3 cm `botero-2006-manual-industrializacao-bambu` (pp. 30–60).

O que existe de tecnologia patenteada aponta no mesmo sentido do gargalo: uma patente brasileira protege um **colmo protendido** por cabos externos — protensão é o recurso de comprimir a peça antes de carregar, como se faz com concreto para reduzir a abertura de fissuras — com 6 m de vão, espaçadores a cada 2 m e deslocamento lateral de 122 mm sob 10,73 kN `moreira-silva-2022-bambu-protendido` (s/p.). A protensão é uma solução de engenharia de concreto, aplicada ao colmo, e o fato de ela ser patenteada, e não normatizada, diz muito sobre o estágio da cadeia.

**Graduação estrutural de espécie africana.** 506 corpos de prova de *Oldeania alpina* dão compressão média de **62,79 MPa** (CoV 16,94 %; 40,37–105,34 MPa), carga última média de 79,33 kN, e a massa linear a 12 % de umidade é o melhor indicador simples da capacidade (r = 0,744; R² = 0,553); a posição no colmo pesa mais que o nó — o nó não reduz a carga última (p = 0,507), o fundo suporta 80,76 kN contra 55,10 kN do topo, e a graduação por capacidade em 8 classes funciona; a por resistência, não (R² = 12,2 %) `shikur-2026-graduacao-estrutural-oldeania-alpina` (p. 1, 7, 13, 16, 18–20). É o trabalho que produz algo parecido com classificação estrutural para uma espécie africana.

**Predição de resistência por aprendizado de máquina.** Quarenta e cinco colmos de *Dendrocalamus sericeus* dão médias de **55,6 MPa** (compressão), **155,8 MPa** (tração) e **2,1 MPa** (cisalhamento), com R² de teste de 0,89, 0,71 e 0,68 em modelos linearmente regularizados; o trabalho não mede módulo nem flexão e deixa os dados "on request" `tangphadungrat-2026-pca-ml-resistencia-dendrocalamus-sericeus` (p. 4–6, 10).

**Monitoramento de uma cobertura construída.** Uma cobertura espacial de Glubam e aço (12 m × 3,6 m) erigida em 2017 na Zhejiang University foi levantada com drone: 459 fotos, 2,5 GB, 30 minutos, 3 milhões de pontos de **nuvem de pontos** e malha com 952.634 pontos e 1.867.241 triângulos; um detector YOLOv5s6 de parafusos deteriorados foi integrado a um aplicativo de realidade aumentada `barrile-2024-monitoramento-saude-estrutural-bambu` (p. 4–7). O trabalho não mede nenhuma propriedade mecânica do bambu — os 12 MPa de cisalhamento citados são literatura (p. 2) — e não publica mAP, precisão nem recall do detector.

## O que a obra construída revela que o laboratório não revela

Há um privilégio raro em pesquisa de material: obras que foram construídas, ficaram de pé e foram examinadas depois. É nelas que a diferença entre "resiste no ensaio" e "resiste na chuva" aparece.

Um levantamento paulista cobre **16 obras entre 2003 e 2023**, das quais 6 em campo `bussinger-2024-bambu-sistemas-estruturais` (p. 28). O detalhe que salta é uma ausência: cinco espécies dominam: as do INBAR, a rede internacional do bambu, e a *Guadua angustifolia*, referência mundial de bambu estrutural, **não aparece na amostra** (p. 30). O país constrói com o que tem, não com o que a literatura consagra.

A outra ponta da mesma questão está no Acre. Um quiosque público examinado após **onze anos**, com o colmo tratado por imersão em preservante a 5% e **sem manutenção programada**, apresentava **patologia** em **55 de 55** peças de cobertura; fissuras em **100%** delas e fissuras longas em 98% `contecc-2025-patologias-quiosque-coco-rio-branco` (p. 4). O tratamento foi feito; o que faltou foi o programa de manutenção, e é isso que onze anos revelaram.

Há uma contradição produtiva entre outras duas obras, que vale mais do que qualquer uma delas isolada: uma ligação em "boca de peixe" está abandonada em São Paulo desde 2003 por problemas de desempenho `bussinger-2024-bambu-sistemas-estruturais` (p. 122), e a mesma ligação segue em uso numa obra goiana de 2022 `santos-2024-poetica-narrativa-tectonica-bambu` (p. 146). Não é que uma esteja errada. É que a prática construtiva do país não é uniforme, e a norma, quando existe, não a uniformiza.

Um antecedente que a literatura recente raramente cita: em **1990**, uma dissertação da Politécnica da USP já ensaiava casas de painel bambu-argamassa para habitação de baixa renda, com 16 vigas de 3 × 20 × 120 cm de *Bambusa gigantea* e três tratamentos. O frio asfalto deu a menor absorção de água em 24 h, **2,3%** `cordero-1990-casa-paineis-bambu-argamassa` (p. 70), e a conclusão recomendava o sistema para habitação de baixa renda (p. 112). Trinta e cinco anos depois, o Brasil ainda discute se o bambu serve para habitação de baixa renda, o que sugere que o gargalo nunca foi a técnica.

## O desempenho sísmico: o teste final, ensaiado uma vez

Terremoto é o teste final de qualquer sistema construtivo em país tropical de risco. O corpus tem um único ensaio: um modelo misto de bambu e concreto armado. O trabalho mede **deslocamento relativo de nível**, não **distorção de pavimento** — a deriva entre dois andares dividida pela altura do pavimento — e transforma um no outro por cálculo. A deriva resultante, **7,6 por mil**, é admissível para uma estrutura de bambu ou madeira, cujo limite é de **10 por mil**, mas excede o limite de **7 por mil** para concreto armado — na régua da norma peruana que o autor adota `ficha-desempenho-sismico-bambu-concreto-puma-2014` (p. 110; PDF p. 12). A estrutura que serve de referência para o sistema misto já nasce fora do limite do concreto armado, não do bambu.

O manual internacional acrescenta um dado que explica por que esse assunto avança devagar: o fator de comportamento sísmico é limitado a **2,5** pela ISO 22156, e o próprio manual recomenda, na prática, usar **1,5**, por falta de dados de redução de força `inbar-2025-manual-projeto-iso-22156` (p. 33). Um sistema que só pode contar com 1,5 de redução sísmica precisa de muito mais material do que o concreto, que conta com fatores maiores.

Uma ressalva de método, e ela vale mais que o número. Esse ensaio foi feito em **mesa vibratória de escala reduzida**, e a aceleração foi medida com o **acelerômetro de um telefone celular**, porque o laboratório não tinha acelerômetros. O autor declara o expediente no resumo, e isso não desqualifica o trabalho: é o que a restrição de meios permitiu. Mas significa que o resultado mede uma tendência de escala, não uma resposta de protótipo.

O continente tem plataformas de ensaio sísmico, ao contrário do que se costuma supor. A Universidade de los Andes, em Bogotá, opera dois simuladores unidirecionais, um deles com **4,5 × 4,5 m e capacidade de 50 toneladas**; a Universidad del Valle, em Cali, tem mesa uniaxial para modelos de até uma tonelada. O que falta, dentro do corpus, não é equipamento: é **modelo de bambu em escala real para pôr em cima dele** — e, pelo resumo de obra externa consultada ao lado (VENGALA; RAO, 2020), ao menos um sistema em escala real já foi ensaiado fora do corpus, ainda sem leitura integral da fonte.

**E o mundo ensaiou mais do que este corpus registra**, o que é diferente de "ninguém ensaiou". Há três casos fora do acervo: um pórtico de bambu engenheirado a **1/3 de escala e dois pavimentos**, na China (ZHU; LV, 2012), com deriva relativa entre pavimentos medida; um sistema de habitação em **escala real** na Índia, em shock table (VENGALA; RAO, 2020); um modelo de **meia escala** no Paquistão (LARI et al., 2021), que resistiu a 250% da intensidade do sismo de Kobe e só flambou a 670%. Este último é conhecido por reportagem, sem artigo indexado que tenha sido localizado. **Nenhum deles está custodiado neste acervo, e nenhum é de bambu laminado colado**: os ensaios existentes são de bambu em colmo. É aí que a lacuna é real e grande.

**Modelo numérico de pórtico de bambu laminado.** Um pórtico de 3 andares e 3 vãos, com ligação viga–coluna de chapa de aço em T e amortecedores rotacionais, modelado em OpenSEES, com 20 acelerogramas em três intensidades: o deslocamento relativo entre andares máximo foi de **0,74 % a 0,07 g** e **2,57 % a 0,4 g**, abaixo dos limites de 1 %, 2 % e 3 % adotados (IO, LS, CP); o período fundamental é 0,67 s e a razão de amortecimento 3 % `zhao-2023-desempenho-sismico-portico-bambu` (p. 3–4). O trabalho não realiza nenhum ensaio; as propriedades do laminado são tabeladas de terceiros e a calibração da ligação vem de ensaio de outro grupo (p. 3).

O ensaio de mesa vibratória do corpus continua sendo um só: o modelo misto de bambu e concreto armado (PUMA, 2014), que nasce com a deriva de 7,6 por mil, acima do limite de 7 por mil do concreto armado na norma que ele adota e abaixo do de 10 por mil do bambu. O modelo numérico de Zhao não muda esse quadro: é previsão. A rigidez do colmo sob flexão dinâmica continua medida por uma obra só (Rosa 2005).

## Revisões e trabalhos de borda: o que não sustenta número de elemento

Nem tudo o que se publica sobre bambu mede algo. Revisão organiza o que outros mediram e não mede nada; trabalho de borda toca o tema por outro objeto. As 18 obras deste tipo entram nas 102 do corpus e não sustentam frase de resultado — entram para o leitor saber que existem e ver o tamanho do que sobra fora do elemento estrutural.

As revisões — seis no total — dividem-se em dois grupos. **As sistemáticas**, que declaram protocolo de busca: `liu-2025-gestao-conhecimento-construcao-bambu` varre o Scopus de 2013 a 2024, seleciona 59 artigos e chega a 17 fatores em cinco dimensões e a um quadro sem validação empírica (p. 1, 5–10). **As narrativas ou analíticas**, que não declaram busca: a de compósitos estruturais `kelkar-2023-revisao-compositos-estruturais-bambu` (p. 6, 12), a de processamento `khajouei-nezhad-2023-processamento-bambu-engenheirado` (p. 1, 5), a de colunas de scrimber `goonewardena-2024-colunas-scrimber-compressao` (p. 3, 9–11), a narrativa geral `davor-2026-revisao-bambu-material-construcao`, com 13 entradas consolidadas e sem medição própria (p. 2, 6), e a decisão multicritério sobre 12 compósitos `fuqaha-2025-mcdm-selecao-compositos-bambu`, que ordena alternativas com dados de terceiros e notas de três especialistas (p. 4–8).

Os doze restantes medem outra coisa, ou não medem: ensino de construção com bambu `franck-2024-ensino-construcao-sustentavel-bambu` (relato de disciplinas e ensaios exploratórios), solo reforçado com fibra `boruah-2025-cisalhamento-solo-bacillus-fibra-bambu`, viveiro de estacas de colmo `kalanzi-2023-brotacao-colmo-regulador-uganda`, secagem de colmo `awotwe-mensah-2023-secagem-bambusa-vulgaris-ghana` e `kumar-2024-secagem-vacuo-microondas-tulda`, fibra de outra palmeira `nisha-2025-fibras-ochlandra-wightii-idade-altura`, compósito de matriz metálica com folha de bambu `chukwuneke-2025-biocomposito-aluminio-particulas-folha`, fibras modificadas `jiyas-2023-fibras-pseudoxytenanthera-modificadas`, bioengenharia de encosta `panmei-2025-restauracao-bioengenharia-himalaia` e `maddalwar-2024-bioengenharia-deslizamentos-bambu`, inquérito sobre uso do bambu após terremoto no Nepal `ghimire-2024-bambu-recuperacao-terremoto-nepal` e clínica de fibra `reddy-2025-caracterizacao-bambusa-tulda`. Nenhum deles mede colmo, lâmina, ligação ou elemento.

'''
