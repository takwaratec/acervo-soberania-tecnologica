---
schema: ACERVO_FICHA_R1
tipo_documental: ficha-academica
titulo: "Amaral et al. (2023): lixiviação em água por 30 dias em Dendrocalamus asper, com densidade, flexão, cor e ataque de cupins medidos antes e depois"
titulo_original: "Physical, mechanical, chemical, and durability assessment of water leaching treatment of bamboo"
autores: [Leo Maia do Amaral, Marzieh Kadivar, Juarez Benigno Paes, Djeison Cesar Batista, Miquéias de Souza Reis, Abasalt Tarverdi, André Luiz Pereira de Godoy Jr, Holmer Savastano Jr]
ano: 2023
instituicao: "University of São Paulo, Department of Biosystems Engineering, Materials Science and Engineering Graduate Program (Pirassununga, SP); BamBuild; Federal University of Espírito Santo, Department of Forest and Wood Sciences (Jerônimo Monteiro, ES)"
veiculo: "Advances in Bamboo Science 5 (2023) 100040, Elsevier, acesso aberto CC BY, edição especial 'Future uses of bamboo'"
identificador: "10.1016/j.bamboo.2023.100040"
paginas: "10 no PDF"
estado_documental: em-revisao-documental
homologacao_automatica: false
versao: 1
data_revisao: 2026-12-08
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
gaveta: bambu-tratamento
frente: BAMBU-TRATAMENTO
fonte_primaria: "PDF de 10 paginas, com camada de texto nas 10 paginas, sem OCR"
pacote_fonte_privado: "/Users/fabiotakwara/Documents/GitHub/acervo-soberania-tecnologica/_privado/fontes-documentais/advances-bamboo-science-estrutural-20261202/original/Physical--mechanical--chemical--and-durability-assessme_2023_Advances-in-Bam.pdf"
hash_sha256: "bbbcf6b5c60d63cf5d2defe72601698fc4a1690eb9f7e6e97908b838cf3fbaa0"
hash_verificado_em: "2026-12-08"
extracao: "pacotes/BAM-169-lixiviacao-durabilidade/FONTE.md"
extracao_sha256: "a2fd47319510c782d39fd02cb35d180420339ab6b4538bc75b0935a2668db53e"
declaracao_ia: "ficha produzida com assistencia de IA a partir de leitura integral da extracao da obra custodiada; conferencia humana pendente"
---

# Amaral et al. (2023): lixiviação em água de Dendrocalamus asper, medida em bancada

## 1. O que a obra é

Artigo que mede em bancada. Dez páginas em Advances in Bamboo Science 5 (2023) 100040, DOI 10.1016/j.bamboo.2023.100040, recebido em 22 de março de 2023, aceito em 7 de agosto de 2023 e publicado online em 9 de agosto de 2023, em acesso aberto CC BY. Saiu na edição especial Futuras aplicações do bambu, declarada no rodapé da primeira página. Os autores assinam pela Universidade de São Paulo (Departamento de Engenharia de Biossistemas, Pirassununga), pela empresa BamBuild e pela Universidade Federal do Espírito Santo (Departamento de Ciências Florestais e da Madeira, Jerônimo Monteiro).

O desenho é experimental, com controle não lixiviado, corpos de prova pareados e análise estatística declarada (teste t de duas amostras para propriedades físicas, mecânicas e de cor; ANOVA de uma via com Tukey para a perda de massa por cupins; intervalo de confiança de 95%, p < 0.05, em RStudio). Os objetos medidos são: densidade, teor de umidade, inchamento em espessura, flexão em três pontos, fração volumétrica de fibras, cor, espectros de FT-IR e perda de massa por ataque de duas espécies de cupim.

A obra se posiciona explicitamente como avaliação de um tratamento tradicional que a literatura recomendava sem base experimental suficiente:

> "Although water leaching is widely applied, its influence
> on the physical, mechanical, and chemical properties of bamboo and its effect on the durability of bamboo
> against termites has not been fully explored through experimental methods." (PDF p. 1)

## 2. Densidade, umidade, inchamento e flexão: o que a lixiviação mudou

O tratamento é descrito nos métodos com precisão suficiente para ser repetido em escala de campo. Espécie Dendrocalamus asper, colmos colhidos com 3 anos em Botucatu, SP, clima subtropical úmido Cwa pela classificação de Köppen. Os colmos de 3 m foram submersos em tanques com água corrente por 30 dias e depois secos ao ar. Amostras não tratadas e tratadas saíram da região mediana de 5 colmos diferentes, mantendo casca e medula interna:

> "Bamboo culms from Dendrocalamus asper species were cultivated and
> harvested at 3 years old at Botucatu city, Brazil, which has a humid
> subtropical climate (Cwa), according to the K¨oppen classification. To
> obtain water leached (water-treated) samples, 3 m length poles were
> submerged in tanks with running water for 30 days and thereafter, the
> poles were air-dried." (PDF p. 2)

O resumo fala em pelo menos 30 dias e os métodos falam em 30 dias exatos. A obra não declara vazão, intervalo de troca de água nem temperatura da água, apenas que a água era corrente. Isso importa para quem for replicar: o parâmetro que a literatura brasileira costuma variar, a troca de água, aqui não está fixado.

O motivo declarado do tratamento é retirar amido e açúcares solúveis, por ação bacteriana. A afirmação vem da literatura citada, não de medição própria:

> "It promotes a reduction in the starch and water-
> soluble content by bacterial action (Liese and Tang, 2015)." (PDF p. 2)

A consequência física medida é queda de densidade e abertura de vazios. A densidade cai de 0.738 para 0.566 g.cm−3:

> "Values of 0.738 ( ± 0.021) g.cm−3 and 0.566
> ( ± 0.012) g.cm−3 were found for untreated (17.8% moisture content)
> and water-treated samples (18.0% moisture content), respectively." (PDF p. 4)

Com o material mais poroso, a absorção de água sobe. Antes do ensaio de secagem, o lixiviado já carregava quase o dobro de água do controle: 162.3% contra 78.4% de teor de umidade (PDF p. 4). Na imersão, a diferença aparece em 1 h (18.6% no não tratado e 29.8% no tratado, PDF p. 4) e cresce até 1440 h, chegando a 54.8% a 101.7% no não tratado e 111.5% a 183.8% no tratado (PDF p. 5).

O inchamento em espessura acompanha a mesma lógica, com o dobro da variação no material lixiviado já nas primeiras 24 h:

> "For TS, water-treated samples had a variation of 16% in their
> thickness, while untreated bamboo had an increase of 7.6% after 24 h of
> immersion." (PDF p. 5)

Nas 1440 h o controle fica em 8.8% e o tratado em 19.9% (PDF p. 5). A explicação dada é a remoção do amido de dentro das células do parênquima, o que aumenta a interação entre água e parênquima e, com ela, o inchamento (PDF p. 5).

Na flexão em três pontos, contra o senso comum de que lavar o colmo enfraquece o material, a resistência subiu. Ensaio em máquina universal EMIC com célula de 5 kN, taxa de 2.5 mm/min, vão de 160 mm, razão vão/espessura 16:1, baseado na ASTM D7264:15, cinco corpos de prova por grupo, curvatura natural e casca mantidas, face interna tracionada:

> "The MOR and LOP showed increases of approximately 15% and
> 10%, respectively. For the MOE, water-treated samples had a mean
> value 20% higher than untreated ones (Table 2)." (PDF p. 5)

O aumento de MOR é estatisticamente significante e o de LOP não é (PDF p. 5). A hipótese levantada, mais ligações de hidrogênio e maior teor de celulose-lignina, não se sustentou no FT-IR, e a obra registra isso:

> "However, the mechanism behind this improvement could
> not be identified through fibre volume fraction comparison or FT-IR
> analysis." (PDF p. 9)

A fração volumétrica de fibras ficou praticamente igual, 47.1% no não tratado e 45.7% no tratado (PDF p. 6), o que descarta mudança de arranjo fibroso como causa.

## 3. Cupins, cor e química: o que o ensaio de durabilidade mediu

A durabilidade foi testada com cupins, não com fungos. Duas espécies: Cryptotermes brevis, cupim de madeira seca, pelo procedimento IPT/DIMAD D-2 de 1980, com escala visual de 0 (sem dano) a 4 (dano profundo); e Nasutitermes corniger, cupim subterrâneo, em ensaio sem escolha conforme AWPA E1, com escala de 10 (som, mordidas superficiais permitidas) a 0 (falha). Para cada condição havia dois grupos, um com a face interna exposta e outro com a casca exposta, e cinco avaliadores deram nota ao dano visual (PDF p. 3 e p. 8).

O resultado vai na direção contrária ao que o tratamento promete. O lixiviado perdeu mais massa que o controle nas duas espécies, e a camada interna foi mais atacada que a casca, sem significância estatística nessa segunda comparação (PDF p. 7). A explicação é a fonte de alimento do cupim:

> "The main food source of termites is cellulose (Liese and Tang, 2015);
> hence the removal of the starch content did not improved durability." (PDF p. 7)

O erro de concordância em did not improved está impresso assim na extração e fica registrado como está. O raciocínio é que retirar amido não resolve nada para um inseto que come celulose, e o vazio deixado no colmo ainda encurta o caminho até essa celulose, o que a obra associa a degradação mais rápida (PDF p. 7 e p. 8, com a frase partida entre as duas páginas pelas legendas das figuras).

A obra dá a tabela de fonte de alimento por agente biótico (PDF p. 8): fungos de podridão parda, fungos de podridão mole e cupins dependem de celulose e hemicelulose; fungos de mofo e de mancha azul e os besouros que broqueiam madeira seca dependem de amido e de açúcares solúveis. A leitura dessa tabela é o argumento central de que o tratamento acerta o alvo errado quando o objetivo é resistência estrutural.

Sobre a perda de massa em si, um limite importante: os valores numéricos estão apenas nas Fig. 12 (cupim subterrâneo) e Fig. 13 (cupim de madeira seca), e o texto da extração não traz os percentuais. O que o texto declara é a direção:

> "For both dry-wood and subterranean termites, water-treated samples
> had a higher mass loss than the untreated ones, and the inner layer was
> more susceptible to degradation in relation to the outer skin, although
> the difference was not statistically significant." (PDF p. 7)

Quem precisar do percentual tem de ler os gráficos no PDF original.

O dano visual está tabelado (PDF p. 8). Cupim subterrâneo: 8.5 no controle de face externa (ataque leve), 4.8 no tratado de face externa (pesado), 8.4 no controle de face interna (ataque leve), 4.5 no tratado de face interna (pesado). Cupim de madeira seca: 0.5 no controle externo (dano superficial), 2.3 no tratado externo (dano moderado), 2.3 no controle interno (dano moderado), 2.5 no tratado interno (dano acentuado). As escalas correm em sentidos opostos, então os números só se comparam dentro de cada bloco.

A cor mudou de forma visível. A variação total de cor foi ΔE* = 16.28 (PDF p. 6). A claridade L* caiu de 63.15 para 48.95, o eixo a* subiu de 6.66 para 8.80 e o eixo b* caiu de 29.02 para 21.34 (PDF p. 6), o que corresponde a superfície mais escura e mais avermelhada. A obra associa o escurecimento ao que se vê em tratamento térmico, mas não encontra mudança química que o explique.

Na química, o FT-IR de 4000 a 550 cm−1 com resolução de 4 cm−1 (PerkinElmer Spectrum One com ATR, dois corpos de prova por grupo, sem secagem) não separou os grupos:

> "However, no significant changes were observed visually after treatment." (PDF p. 8)

As razões de intensidade confirmam a semelhança: I1723/3345 em 1.04 e 1.03, I1723/2900 em 1.00 e 1.00, I1723/1317 em 1.05 e 1.03, I1369/1317 em 1.00 e 1.00, I896/1317 em 0.97 e 0.98, para não tratado e tratado (PDF p. 9). Ou seja, o ensaio químico desta obra mede grupos funcionais por infravermelho, e não teores de extrativos, amido, lignina ou celulose.

Aqui está o ponto que a frente precisa registrar com clareza: a obra afirma que houve remoção de amido e açúcares, mas não quantifica extrativos, amido, lignina nem celulose. Não há tabela de composição química, nem método de determinação de teor (TAPPI, NBR ou equivalente), nem unidade de percentual de componente. A redução de amido aparece como afirmação de literatura e como inferência a partir da queda de densidade e do aumento de absorção. A única medida química direta é o FT-IR, que não achou diferença.

## 4. Números com sujeito e unidade

Uma linha por número, com o sujeito do ensaio e a página. Controle, aqui, é o bambu não lixiviado.

- Densidade, controle: 0.738 ± 0.021 g.cm−3, com 17.8% de umidade (PDF p. 4).
- Densidade, lixiviado: 0.566 ± 0.012 g.cm−3, com 18.0% de umidade (PDF p. 4).
- Redução de densidade após lixiviação: 23% (PDF p. 1 e p. 9).
- Teor de umidade antes do ensaio de secagem, controle: 78.4% (PDF p. 4).
- Teor de umidade antes do ensaio de secagem, lixiviado: 162.3% (PDF p. 4).
- Teor de umidade após 1 h de imersão, controle: 18.6% (PDF p. 4).
- Teor de umidade após 1 h de imersão, lixiviado: 29.8% (PDF p. 4).
- Teor de umidade entre 24 h e 1440 h de imersão, controle: 54.8% a 101.7% (PDF p. 5).
- Teor de umidade entre 24 h e 1440 h de imersão, lixiviado: 111.5% a 183.8% (PDF p. 5).
- Inchamento em espessura após 24 h, controle: 7.6% (PDF p. 5).
- Inchamento em espessura após 24 h, lixiviado: 16% (PDF p. 5).
- Inchamento em espessura após 1440 h, controle: 8.8% (PDF p. 5).
- Inchamento em espessura após 1440 h, lixiviado: 19.9% (PDF p. 5).
- MOR em flexão de três pontos, controle: 161.1 MPa (desvio 1.9), n = 5 (PDF p. 5).
- MOR em flexão de três pontos, lixiviado: 185.5 MPa (desvio 6.6), n = 5 (PDF p. 5).
- LOP em flexão de três pontos, controle: 123.4 MPa (desvio 8.4) (PDF p. 5).
- LOP em flexão de três pontos, lixiviado: 135.9 MPa (desvio 10.9), diferença não significante (PDF p. 5).
- MOE em flexão de três pontos, controle: 11.7 GPa (desvio 0.8) (PDF p. 5).
- MOE em flexão de três pontos, lixiviado: 14.0 GPa (desvio 1.1) (PDF p. 5).
- Energia específica em flexão, controle: 10.6 kJ/m2 (desvio 1.6) (PDF p. 5).
- Energia específica em flexão, lixiviado: 10.8 kJ/m2 (desvio 3.1) (PDF p. 5).
- Teor de umidade no ensaio de flexão, controle: 10.0% (PDF p. 5).
- Teor de umidade no ensaio de flexão, lixiviado: 10.9% (PDF p. 5).
- Fração volumétrica de fibras, controle: 47.1% (PDF p. 6).
- Fração volumétrica de fibras, lixiviado: 45.7% (PDF p. 6).
- Variação total de cor ΔE*, lixiviado contra controle: 16.28, sem unidade (PDF p. 6).
- Claridade L*, controle: 63.15 (desvio 2.59), 15 fotos por grupo (PDF p. 6).
- Claridade L*, lixiviado: 48.95 (desvio 2.64) (PDF p. 6).
- Eixo a*, controle: 6.66 (desvio 0.91) (PDF p. 6).
- Eixo a*, lixiviado: 8.80 (desvio 0.82) (PDF p. 6).
- Eixo b*, controle: 29.02 (desvio 4.03) (PDF p. 6).
- Eixo b*, lixiviado: 21.34 (desvio 2.76) (PDF p. 6).
- Razão de intensidade FT-IR I1723/3345, controle e lixiviado: 1.04 e 1.03 (PDF p. 9).
- Razão de intensidade FT-IR I1723/1317, controle e lixiviado: 1.05 e 1.03 (PDF p. 9).
- Razão de intensidade FT-IR I896/1317, controle e lixiviado: 0.97 e 0.98 (PDF p. 9).
- Dano visual por cupim subterrâneo, controle de face externa: 8.5, ataque leve (PDF p. 8).
- Dano visual por cupim subterrâneo, lixiviado de face externa: 4.8, pesado (PDF p. 8).
- Dano visual por cupim subterrâneo, controle de face interna: 8.4, ataque leve (PDF p. 8).
- Dano visual por cupim subterrâneo, lixiviado de face interna: 4.5, pesado (PDF p. 8).
- Dano visual por cupim de madeira seca, controle de face externa: 0.5, dano superficial (PDF p. 8).
- Dano visual por cupim de madeira seca, lixiviado de face externa: 2.3, dano moderado (PDF p. 8).
- Dano visual por cupim de madeira seca, controle de face interna: 2.3, dano moderado (PDF p. 8).
- Dano visual por cupim de madeira seca, lixiviado de face interna: 2.5, dano acentuado (PDF p. 8).
- Tempo de lixiviação aplicado: 30 dias em água corrente (PDF p. 2).
- Idade dos colmos: 3 anos, em Botucatu, SP (PDF p. 2).
- Corpos de prova físicos: 22.5 mm de comprimento, 19.9 mm de largura, 10.6 mm de espessura, em média (PDF p. 2).
- Corpos de prova de flexão: 10.3 mm de espessura, 26.1 mm de largura, vão de 160 mm, 5 por grupo (PDF p. 2).
- Taxa de carregamento na flexão: 2.5 mm/min, célula de carga de 5 kN (PDF p. 2).
- Precisão dos instrumentos: balança de 0.001 g, paquímetro de 0.01 mm (PDF p. 2).
- Perda de massa por cupins: declarada apenas como maior no lixiviado, sem percentual no texto; valores nas Fig. 12 e Fig. 13 (PDF p. 7).

## 5. O que a obra prova, e o que ela não prova

Prova, dentro do seu desenho: em D. asper de Botucatu, colhido com 3 anos e lixiviado 30 dias em água corrente, a densidade cai 23%, a absorção de água e o inchamento em espessura sobem, a resistência e a rigidez à flexão sobem cerca de 15% e 20%, a superfície escurece e o ataque das duas espécies de cupim causa mais dano e mais perda de massa que no controle não lixiviado. Prova também que, nesse material e com esse método, o FT-IR não detecta mudança de grupos funcionais e que a fração volumétrica de fibras não muda.

Não prova que a lixiviação remova amido em quantidade determinada, porque não mede amido. Não prova resistência a fungos, porque não ensaia fungo: as referências a fungo no texto são revisão de Ashaari e Mamat (2000) e Kaur et al. (2013, 2016). Não prova comportamento em serviço, porque não há ensaio de campo nem exposição prolongada. Não dá o percentual de perda de massa. Não cobre outra espécie, outra procedência, outra idade de colmo, outra temperatura de água nem outro regime de troca de água. A amostragem é de 5 colmos e 5 corpos de prova por grupo, com curvatura natural mantida nos corpos de prova, o que os próprios autores apontam como possível causa de MOE abaixo da literatura (PDF p. 6).

O achado que decide a aplicação está na conclusão: o ganho de flexão não compensa a perda de durabilidade e de estabilidade dimensional quando o uso é estrutural.

> "We conclude that water leaching treatment can help maintain the
> aesthetic aspect of bamboo poles during storage and transportation
> without compromising their mechanical properties. However, water
> leaching should be limited to applications that do not involve structural
> purposes, and the darkening effect, the higher water absorption, and
> lower dimensional stability should all be considered." (PDF p. 9)

Há também uma discordância declarada com a literatura anterior, que a obra não esconde: Kaur et al. (2013) e (2016) relataram melhor resistência de bambu lixiviado a fungos de podridão branca e em solo com cupins, e os autores classificam esses resultados como inesperados diante da fonte de alimento dos agentes (PDF p. 8).

## 6. Por que ela vale para quem trata bambu no Brasil

A espécie ensaiada, D. asper, é cultivada comercialmente no estado de São Paulo, e os colmos deste estudo vieram de um produtor nacional, creditado nos agradecimentos (PDF p. 9). No Brasil, a lixiviação em água é prática corrente em comunidades, em tanques e em cursos d'água, sem produto químico e sem equipamento. Esta obra dá a essa prática um número de perda de densidade, um número de ganho de flexão e um número de perda de estabilidade dimensional, todos medidos no mesmo lote de colmos brasileiros.

Para quem especifica estrutura, a conclusão é restritiva e serve de advertência: lixiviar não substitui preservação, e o colmo lixiviado entra em serviço com mais vazio interno e mais suscetibilidade a cupim. Para quem trabalha mobiliário, artesanato, linha de armazenamento e transporte de colmos, a obra oferece uma justificativa medida para usar o tratamento com outro fim: manter o aspecto do colmo, aceitando escurecimento, desde que a resistência não seja requisito de segurança.

Para pesquisa nacional, a ficha também serve de aviso metodológico. A obra mede composição química por FT-IR e conclui sobre amido por inferência e por literatura. Um estudo brasileiro que queira provar remoção de amido precisa medir amido por método quantitativo, e não herdar a conclusão.

## Limite desta ficha

A leitura foi integral: as 10 páginas do PDF, com camada de texto em todas elas, sem aviso de OCR no SINAL.json. O que não consegui extrair: os percentuais de perda de massa por cupim, que existem apenas como gráfico nas Fig. 12 e Fig. 13 e não aparecem em forma numérica no texto, e os detalhes de eixos e barras de erro dessas figuras. Também não há, na extração, valores de retração linear nem de retração volumétrica: a obra mede inchamento em espessura sob imersão e variação de umidade na secagem, e não retração. Quem citar esta obra para retração estará citando algo que ela não mediu.

A extração embaralha acentos em vários pontos, imprimindo o sinal antes da letra em nomes como Miquéias, Köppen e São Paulo, e usa hífen suave em quebras de linha, o que é artefato do PDF e não do original. As citações acima foram copiadas como estão na extração. As tabelas 2, 4, 5 e 7, que no PDF são tabelas, aparecem na extração como sequência de linhas, e a conferência de qual valor pertence a qual coluna foi feita por leitura da ordem impressa; recomendo conferir a Tabela 2 contra o PDF antes de usar MOR e MOE em cálculo. Não abri o PDF original, o repositório nem outra pasta do lote, conforme o regime do lote 3.

Permanece pendente a conferência humana dos números e a decisão de curadoria sobre publicar ou não a afirmação de remoção de amido, dado que a obra a sustenta por literatura e inferência.

## Autoria, assistência e responsabilidade

Esta ficha foi produzida por agente de IA a partir da leitura integral da extração da obra custodiada, sob o regime documental do Acervo Soberania Tecnológica, com conferência humana pendente. A seleção interpretativa, a perspectiva e a responsabilidade pela versão publicada permanecem com o autor.
