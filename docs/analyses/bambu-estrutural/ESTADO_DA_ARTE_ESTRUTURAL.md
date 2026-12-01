---
tipo_documental: estado-da-arte
titulo: "Estado da arte — bambu estrutural (núcleo de 23 fichas)"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-01
versao: 3
responsavel_curadoria: Fabio Takwara
escopo: "23 fichas do núcleo estrutural; ver ESCOPO_FRENTE_ESTRUTURAL.md"
escopo_head_auditado: "merge do PR #169 · 17da2116"
fontes_ancoradas: 23
fontes_no_eixo_material: 12
fontes_no_eixo_sistemas: 11
afirmacoes_ancoradas: 119
afirmacoes_eixo_material: 60
afirmacoes_eixo_sistemas: 59
declaracao_ia: "produção assistida por inteligência artificial; cada afirmação foi ancorada em ficha e página e conferida por script"
---

# Estado da arte — bambu estrutural

**Frente:** núcleo estrutural — **23 fichas**, 2.442 páginas de original.
**Âncoras:** 119 no total — **60 no eixo do material** (12 fichas) e **59 no eixo de sistemas** (11 fichas).
A soma por eixo é a contagem oficial; nenhuma ficha é contada sem ser citada.
**Versão:** 2, refeita depois de isolar o escopo. A versão 1 (42 fichas) está retirada e arquivada.
**Base:** fichas auditadas contra o original nas rodadas R1–R3B, e reconferidas por script nesta versão.
**Estado:** em revisão documental. Não homologado.

## O que mudou da versão 1 para esta

A versão 1 foi escrita sobre 42 fichas e misturava outros corpos de pesquisa com estrutura: ecologia de
floresta, fitorremediação, cultivo in vitro, entomologia, combustão em fogão e análise de ciclo de vida.
O critério estava errado — classificava pelo **material citado** ("fala de bambu, entra") em vez do
**objeto medido**.

O critério desta versão é o objeto: **a obra tem de medir ou dimensionar o bambu como elemento
construtivo** — colmo, painel, compósito, ligação, norma, sistema, patologia de obra.

A patente do microrreator catalítico saiu do núcleo nesta revisão: o próprio texto a descrevia como "não
estrutural", e mantê-la na contagem era contradição interna da peça.

Consequência medida, e é o número que corrige o que eu havia dito antes:

- no eixo do material, **3 de 50 âncoras** da versão 1 vinham de fora do núcleo — não 43; o eixo estava
  substancialmente correto e foi mantido, com as três linhas de fora removidas;
- no eixo do território, **68 de 68** — o eixo inteiro era ecologia e cadeia, e foi retirado, não
  reaproveitado aqui;
- no eixo de sistemas, **1 de 65**, removida.

O total: **72 de 183 âncoras (39%)** da versão 1 estavam fora do núcleo, concentradas no eixo do
território.

## O que este documento sustenta

Duas seções, cada afirmação com ficha e página:

1. **O material estrutural** — espécies, propriedades mecânicas, painéis, compósitos, densificação.
2. **Sistemas, ligações, normas e desempenho** — tipologias em obra, conexões, valores normativos, comportamento sísmico, patologias, fabricação.

## A tese que organiza as duas seções

O corpus não descreve um material com uma resistência. Descreve um material cujo número **depende de três
escolhas anteriores à conta**: a espécie, o teor de umidade e a norma adotada.

A mesma *Guadua angustifolia*, no mesmo 12% de umidade, é dimensionada com **15 MPa** de flexão na Colômbia
e no Equador e **5 MPa** no Peru — fator 3 (`marcal-2018-normas-internacionais-bambu`, p. 122).

E a orientação da lâmina decide o painel mais que a espécie: girar de paralelo para perpendicular leva o
módulo de 25.032 MPa a 2.237 MPa (`tarverdi-2024-paineis-bambu-achatado-colado`, p. 88).

Um número de bambu sem essas três informações não é comparável — e boa parte do corpus não as informa.

## O que continua fora do alcance, e não é falha desta versão

- **Durabilidade em serviço.** Há ensaio acelerado e há patologia retrospectiva de uma obra; não há série
  de exposição longa com manutenção registrada.
- **Produtividade de colmo por hectare.** Nenhuma obra do núcleo mede. Área de floresta é outro corpo de
  pesquisa, e foi retirada junto com o eixo do território.
- **Custo e escala industrial.** Há descrição de barreiras, não curva de custo.
- **Transferência entre espécies.** Quase toda medição mecânica é de uma espécie por estudo, com dois
  colmos por espécie no caso mais citável.

## O material estrutural

### O que está estabelecido

**Siglas.** MOR (*modulus of rupture*) é a tensão de ruptura na flexão (MPa); MOE (*modulus of elasticity*) é a rigidez (GPa); LOP é a tensão no fim do trecho reto da curva `godoy-junior-2024-pretratamento-alcalino-densificacao` (p. 61-62). Os ensaios são flexão em três pontos, em corpos de prova pequenos, sob norma de madeira ou painel (ASTM D143, D790, D1037, D7264), não de colmo inteiro (s/p.).

**Espécies.** O núcleo é *Dendrocalamus asper*, com *D. giganteus* e *Bambusa* de apoio. Scharfenberg ensaia três espécies de Uberaba, dois colmos por espécie e dez repetições por célula; a *P. aurea* alcança 367,13 ± 49,25 MPa de tensão última (com nó, face interna) e módulo de até 22,82 GPa `scharfenberg-2024-flexao-tres-especies-brasil` (p. 7). No painel laminado de Rusch, a *D. asper* registra MOR de 146,8 MPa e a *P. aurea* o maior módulo, 19.603 MPa; densidade de painel de 0,75 a 0,79 g/cm³ `rusch-2019-paineis-bambu-laminado` (s/p.). Reghin, com Bambu Laminado Colado (BLaC — lâminas coladas sob pressão) de *D. giganteus* e PU de mamona, mede 0,79 g/cm³ e 74,67 MPa em compressão `reghin-2018-bambu-laminado-colado` (s/p.).

**Colmo e peça.** Em ripas de *D. giganteus* a 12% de umidade, sob NBR 7190, Pereira mede compressão paralela de 70,3 MPa sem nó e 63,4 MPa com nó, flexão de 167,0 e 112,1, tração de 245,4 e 111,9 MPa; o BLaC da mesma tese cai para 65,5, 98,9 e 143,7 MPa — a colagem regulariza a peça e, aqui, custa resistência `pereira-2012-projeto-bambu` (p. 104).

**Nó e face.** Scharfenberg isola face e nó: no estático, o nó aumentou as três propriedades, e posicionar a face externa na zona tracionada também `scharfenberg-2024-flexao-tres-especies-brasil` (p. 13). Pereira mede o inverso: em ripas, todos os valores com nó ficaram abaixo dos sem nó `pereira-2012-projeto-bambu` (p. 104). Não se contradizem: um ensaia lâmina com nó na seção, o outro ripa.

**Densificação: ganho e preço.** Sá prensa *D. asper* de 3 a 5 anos a 140 °C e 5 MPa por 15 min: a densidade sobe de 0,79 para 0,92 g/cm³ (sem casca) e 0,99 g/cm³ (com casca); o MOR vai de 170,10 para 241,30 e 311,80 MPa, com módulo de 23,11 a 31,44 GPa `sa-2022-densificacao-dendrocalamus-asper` (p. 59). O aproveitamento sobe de 28% a 46% `sa-2022-densificacao-dendrocalamus-asper` (p. 66-67). O custo é dimensional: em quatro semanas, o inchamento radial chega a ~45% sem casca, 17,5% com ela, 9% no laminado `sa-2022-densificacao-dendrocalamus-asper` (p. 48-49); um ciclo úmido-seco estabiliza o laminado, quatro os densificados `sa-2022-densificacao-dendrocalamus-asper` (p. 66-67).

**Densificação com pré-tratamento.** Godoy deslignifica com NaOH 2,5 mol/L e Na₂SO₃ 0,4 mol/L a 25 °C ou 100 °C, seca em estufa ou ambiente e prensa a 160 °C até 50% de redução de espessura `godoy-junior-2024-pretratamento-alcalino-densificacao` (p. 57). A tensão de compressão cai de 17 MPa para 7 a 13,4 MPa, e o grupo fervido e seco ao ambiente exige só 40% da tensão do não tratado `godoy-junior-2024-pretratamento-alcalino-densificacao` (p. 74-75). O produto piora: MOR de 266,7 cai para 144,6 a 190,9 MPa (−29% a −46%), LOP de 174,2 para 90,9 a 118,7 MPa, MOE de 19,2 para 12,9 a 15,8 GPa `godoy-junior-2024-pretratamento-alcalino-densificacao` (p. 73-74). O menor inchamento em 24 h (19,05% contra 40,79%) é do grupo menos denso `godoy-junior-2024-pretratamento-alcalino-densificacao` (p. 70-71). Ele conclui que aquela concentração, em sistema aberto e a 50%, não basta `godoy-junior-2024-pretratamento-alcalino-densificacao` (p. 89).

**Painéis.** Tarverdi cola bambu achatado-densificado de *D. asper* com PU de rícino a 170 °C e 200 bar, obtendo 1,102 a 1,255 g/cm³ `tarverdi-2024-paineis-bambu-achatado-colado` (p. 83). Lâminas paralelas com faces internas coladas (P IN-IN) chegam a MOR de 239,24 MPa e MOE de 25.032 MPa, com absorção de 4,47% em 24 h; externa-externa fica em 225,62 e 17.705; a perpendicular despenca para 107,31 a 131,97 MPa e 2,2 a 3,4 GPa `tarverdi-2024-paineis-bambu-achatado-colado` (p. 88). Orientação de lâmina é projeto.

**Compósitos.** Partículas finas (< 1,18 mm) substituem 5% a 13% do volume de bio-agregados miúdos num bioconcreto com 55% de cimentos suplementares; a compressão aos 28 dias vai de 9,04 a 10,42 MPa, com módulo de 3,20 GPa em 10% `rmat-2024-bioconcreto-particulas-bambu` (p. 10). Aos 90 dias, a referência chega a 10,14 MPa e o traço de 13% cai a 9,79 MPa `rmat-2024-bioconcreto-particulas-bambu` (p. 10-11). A cinza de *B. vulgaris* a 600 °C supera o índice de desempenho da NBR 12653 e rende 10 a 15% de ganho na compressão de argamassas com 10% de cinza `mendonca-2018-substituicao-cimento-cinzas-bambu` (p. vi-vii). Santos mistura fibras de *B. vulgaris* a poliéster com lama vermelha, cobre e caulim: tração de 41,07 MPa, flexão de 150,94 MPa e impacto Charpy de 38,56 kJ/m² `santos-2020-composito-bambu-residuos-industriais` (p. 7-8).

### O que é frágil ou contestado

**Origem das espécies.** O artigo mais citável declara duas vezes que *B. tuldoides*, *D. asper* e *P. aurea* são nativas do Brasil `scharfenberg-2024-flexao-tres-especies-brasil` (p. 2). São asiáticas; o artigo não emprega uma vez “asiático” `scharfenberg-2024-flexao-tres-especies-brasil` (p. 2). Valem como medição, não como evidência sobre nativo.

**Nó: estático e impacto divergem.** A tabela de impacto traz *D. asper* com 0,150 J/mm², o maior valor, mas a conclusão atribui a melhor condição à *P. aurea* `scharfenberg-2024-flexao-tres-especies-brasil` (p. 12). A fonte atribui a inversão ao tamanho desigual dos corpos de prova e registra que o nó, que melhora o estático, **reduz** a energia absorvida no impacto `scharfenberg-2024-flexao-tres-especies-brasil` (p. 13). Nenhum valor vale sem carregamento declarado.

**Percentuais de Sá divergem.** O resumo traz +47% de MOR e +124% de MOE `sa-2022-densificacao-dendrocalamus-asper` (p. 8); a conclusão, +44,80% e +26,20% (p. 67); o corpo do texto, 41,9% e 81,3% (p. 60, na mesma ficha). Pelas tabelas (p. 59), o ganho real com casca é +83,3% de MOR e +36,0% de MOE `sa-2022-densificacao-dendrocalamus-asper` (p. 59). Divergência interna não harmonizada.

**Ganho de densidade.** O MOR por unidade de densidade sobe de 215 a 315 MPa·cm³/g do laminado ao densificado com casca `sa-2022-densificacao-dendrocalamus-asper` (p. 46). Godoy normaliza, e a diferença entre tratado e não tratado encolhe `godoy-junior-2024-pretratamento-alcalino-densificacao` (p. 74). Sem o caminho, “MOR de 312 MPa” não fecha.

**Módulos suspeitos.** Tarverdi reporta MOE de 25.032 MPa no paralelo e 2.237 MPa no perpendicular, sem discutir a razão de dez vezes `tarverdi-2024-paineis-bambu-achatado-colado` (p. 88); o cisalhamento do mesmo grupo aparece como 7,15 MPa na tabela e 7.015 MPa no texto `tarverdi-2024-paineis-bambu-achatado-colado` (p. 93). Pereira declara o módulo de compressão subestimado por falta de extensômetro `pereira-2012-projeto-bambu` (p. 146).

**“Estrutural” no título não é ensaio.** Santos mede corpos de prova, não componente `santos-2020-composito-bambu-residuos-industriais` (p. 166), e o pico de tração da fibra de 30 mm ocorre com 1% (33,11 MPa), caindo a 19,58 MPa com 3% `santos-2020-composito-bambu-residuos-industriais` (p. 97).

**Norma colombiana contra ensaio.** Com dez colmos de *Guadua angustifolia*, tração paralela entre 11% e 20% de umidade não variou de forma relevante `ficha-efecto-humedad-guadua-gutierrez-2014` (p. 249) — o oposto da queda de até 20% prevista pela NSR-10 na mesma faixa `ficha-efecto-humedad-guadua-gutierrez-2014` (p. 249). Único caso do núcleo em que a medição contraria norma.

**Nativas: agenda.** Coreia conclui que *Guadua weberbaueri* e outras *Guadua* do Acre têm propriedades compatíveis com as consagradas `contecc-2025-especies-nativas-amazonia-construcao` (p. 3), numa revisão sem dados experimentais próprios, que não traz os valores numéricos `contecc-2025-especies-nativas-amazonia-construcao` (p. 2).

**Sem medição.** Reghin não mediu MOR nem MOE: faltaram taliscas `reghin-2018-bambu-laminado-colado` (s/p.); Mendonça mede argamassa, não concreto `mendonca-2018-substituicao-cimento-cinzas-bambu` (p. vi-vii). “Todos medem MOR” é falso.

### O que este eixo não permite concluir

- **Ranquear espécies: inviável.** Scharfenberg usa dois colmos por espécie — limitação que ele registra `scharfenberg-2024-flexao-tres-especies-brasil` (p. 7); Sá, Godoy, Tarverdi e Pereira ensaiam uma espécie cada.
- **Valor de projeto: sem dado.** Nenhuma fornece coeficiente de segurança; Gutiérrez-González o declara `ficha-efecto-humedad-guadua-gutierrez-2014` (p. 249).
- **Comparação exige condicionamento.** Scharfenberg condiciona a 40% de umidade relativa, não aos 12% normais `scharfenberg-2024-flexao-tres-especies-brasil` (p. 7).
- **Durabilidade e fogo: sem dado.** Nenhuma mede apodrecimento, intempérie ou fogo `godoy-junior-2024-pretratamento-alcalino-densificacao` (p. 90).
- **Custo e escala: sem dado.** Sá mede aproveitamento de bancada, não preço `sa-2022-densificacao-dendrocalamus-asper` (p. 66-67); Godoy não mediu efluente, reagente, custo `godoy-junior-2024-pretratamento-alcalino-densificacao` (p. 89).
- **Compósito não é laminado.** O bioconcreto entrega 10,42 MPa, um décimo de um laminado; os autores condicionam o uso à carga requerida `rmat-2024-bioconcreto-particulas-bambu` (p. 13).
- **Densificação: conta aberta.** Os dois trabalhos de *D. asper* densificado divergem sobre o custo-benefício `sa-2022-densificacao-dendrocalamus-asper` (p. 66-67).

### Lacunas de medição

- **Tração de painel.** O eixo mede quase só flexão; tração paralela aparece em ripas e compósitos, nunca em painel densificado `pereira-2012-projeto-bambu` (p. 104).
- **Aderência.** Tarverdi mede cisalhamento em painel, com divergência interna declarada `tarverdi-2024-paineis-bambu-achatado-colado` (p. 93); Reghin mede 7,81 MPa numa só fórmula de adesivo `reghin-2018-bambu-laminado-colado` (s/p.). Falta série estatística.
- **Umidade em painel.** Sá cicla lâminas `sa-2022-densificacao-dendrocalamus-asper` (p. 66-67); Tarverdi leva absorção a 600 h em painel `tarverdi-2024-paineis-bambu-achatado-colado` (p. 84-86). Falta painel ciclado, medido depois.
- **Idade.** Scharfenberg não determinou a idade dos colmos `scharfenberg-2024-flexao-tres-especies-brasil` (p. 7); Godoy usa três anos `godoy-junior-2024-pretratamento-alcalino-densificacao` (p. 52-53). A comparação entre trabalhos herda isso.
- **Escala.** Valores de seções pequenas: comparar com ISO 22157 exige correção `scharfenberg-2024-flexao-tres-especies-brasil` (p. 7).
- **Nativa caracterizada.** Nenhuma mede espécie reconhecidamente nativa; a cobertura amazônica é revisão sem dados `contecc-2025-especies-nativas-amazonia-construcao` (p. 2).
- **Normalização.** Só Godoy normaliza; os demais reportam tensão bruta, sem separar processo de compactação `godoy-junior-2024-pretratamento-alcalino-densificacao` (p. 74).
- **Cinza em concreto.** Mendonça mede argamassa `mendonca-2018-substituicao-cimento-cinzas-bambu` (p. vi-vii); ninguém substitui cimento em concreto com agregado graúdo.

## Sistemas, ligações e desempenho

### O que está estabelecido

**Quanto bambu portante foi medido em obra.** O levantamento mais amplo do corpus é paulista: 16 obras, 2003-2023, das quais 6 em campo — `bussinger-2024-bambu-sistemas-estruturais` (p. 28). Cinco espécies dominam, as do INBAR (rede internacional do bambu); a *Guadua angustifolia*, referência mundial, não aparece na amostra — `bussinger-2024-bambu-sistemas-estruturais` (p. 30). Vão e altura aparecem em dois casos externos: o ginásio The ARC, em Bali (2021), com arcos de *D. asper* de 14 m e vão livre aproximado de 19 m — `santos-2024-poetica-narrativa-tectonica-bambu` (p. 110) —, e o Refúgio das Borboletas, em Cavalcante-GO — `santos-2024-poetica-narrativa-tectonica-bambu` (p. 146).

**O precedente mais antigo do corpus: painel bambu-argamassa.** A dissertação de 1990 (EESC-USP) ensaiou 16 vigas de bambu-argamassa de 3 × 20 × 120 cm com *Bambusa gigantea* e três tratamentos — CCA, Pentox e frio asfalto —, e o frio asfalto deu a menor absorção de água em 24 h, 2,3% — `cordero-1990-casa-paineis-bambu-argamassa` (p. 70). A conclusão recomenda o sistema para habitação de baixa renda — `cordero-1990-casa-paineis-bambu-argamassa` (p. 112). Duas ressalvas medidas: o 3,8% que a própria fonte apresenta como comparação de absorção é declarado por ela como **evaporação** da testemunha — `cordero-1990-casa-paineis-bambu-argamassa` (p. 51) —, e o scan tem OCR imperfeito, com trechos ilegíveis marcados na ficha.

**Ligações: o que a revisão de 2019 conclui.** A revisão divide as conexões em duas famílias tradicionais, encaixe e amarração, e quatro grupos modernos: parafusadas, com chapas de aço, com preenchimento interno e outras, incluindo impressão 3D — `china-bamboo-connections-review-2019` (p. 713). O ganho mais citado compara três juntas com braçadeiras de aço às tradicionais boca de peixe e às parafusadas com argamassa: rigidez 29% e resistência 250% maiores — `china-bamboo-connections-review-2019` (p. 719). Reforço de CFRP (polímero reforçado com fibra de carbono) elevou o cisalhamento em 18,4% — `china-bamboo-connections-review-2019` (p. 724); braçadeiras de madeira elevaram a capacidade em 40% — `china-bamboo-connections-review-2019` (p. 725). O gargalo é econômico: com diâmetro irregular, a conexão metálica é feita sob medida e "não pode ser industrializada em produção em massa" — `china-bamboo-connections-review-2019` (p. 720). Os métodos existentes "não são completamente satisfatórios" em capacidade, rigidez, durabilidade e eficiência construtiva — `china-bamboo-connections-review-2019` (p. 726). Na prática paulista, a boca de peixe foi abandonada a partir de 2003, por incompatibilidade com as espécies, fissura e dificuldade de execução — `bussinger-2024-bambu-sistemas-estruturais` (p. 122).

**Normas: o que cada uma prescreve.** A dissertação de 2018 sistematiza a genealogia do bambu-colmo: a indiana IS 15912 e as ISO 22156/22157 como formadoras, a colombiana NSR-10 (Reglamento Colombiano de Construcción Sismo Resistente, Título G, 2010) como marco regional, e a peruana NTE E.100 e a equatoriana NEC-SE-GUADÚA, adaptadas — `marcal-2018-normas-internacionais-bambu` (s/p.). No Brasil, a série ABNT NBR 16828:2020 (Parte 1, projeto; Parte 2, ensaio) é o marco — `bussinger-2024-bambu-sistemas-estruturais` (p. 128); a NBR 17043:2023 padroniza varas de 3 ou 6 m, conicidade até 1% e encurvamento L/100 — `bussinger-2024-bambu-sistemas-estruturais` (p. 76). A ISO 22156:2021 cria três classes de serviço por umidade de equilíbrio: abaixo de 12%, abaixo de 20% e entre 20% e 30% — `bussinger-2024-bambu-sistemas-estruturais` (p. 101). A redundância estrutural — suportar a remoção de um elemento sem colapso —, ausente em 2004, entrou na ISO em 2021 e só em conceito na NBR 16828-1 — `bussinger-2024-bambu-sistemas-estruturais` (p. 99).

**Onde os valores divergem.** Para a mesma *Guadua angustifolia*, a 12% de umidade, a NSR-10 e a equatoriana fixam 15 MPa de flexão, e a peruana 5 MPa (um terço) — `marcal-2018-normas-internacionais-bambu` (p. 122). Em compressão paralela, Colômbia e Equador dão 14 MPa e o Peru 13 MPa — `marcal-2018-normas-internacionais-bambu` (p. 116). A compressão perpendicular de 1,4 MPa vale só para entrenós preenchidos com argamassa de cimento — `marcal-2018-normas-internacionais-bambu` (p. 116). Para ligação alternativa, a norma equatoriana exige estudo científico com pelo menos 30 ensaios — `marcal-2018-normas-internacionais-bambu` (p. 131).

**Comportamento sísmico: medido e calculado.** O único ensaio dinâmico do corpus é peruano, em escala 1:20 (mesa Shake Table II), com dois modelos excitados pelo sismo de Kobe — um de pavimento único, só de colmo, e um misto, de três pavimentos, com coluna central de concreto e contraventamento de bambu — `ficha-desempenho-sismico-bambu-concreto-puma-2014` (s/p.). O sensor foi um smartphone calibrado contra a mesa — `ficha-desempenho-sismico-bambu-concreto-puma-2014` (s/p.). O deslocamento relativo de 0,115 cm no modelo vira 2,3 cm em escala real, e daí 2,3/300 = 7,6/1000 de deriva — `ficha-desempenho-sismico-bambu-concreto-puma-2014` (s/p.): admissível pela norma peruana de bambu e madeira (10/1000) e não pela de concreto armado (7/1000). O autor declara que o trabalho não basta para atestar estruturas acima de dois pavimentos — `ficha-desempenho-sismico-bambu-concreto-puma-2014` (s/p.).

**Patologias em obra real.** O Quiosque do Coco, no Parque do Tucumã, em Rio Branco-AC, cobertura em *Guadua* sp. com cerca de 11 anos, tratada com InKabor a 5%, sem manutenção programada: 100% das 55 peças afetadas, 55% com mais de uma patologia, fissuras em 100% das peças (98% longas, ultrapassando o nó) — `contecc-2025-patologias-quiosque-coco-rio-branco` (p. 4). O mesmo padrão aparece em São Paulo: fissuras nas varas em todos os seis casos, antes ou depois da entrega — `bussinger-2024-bambu-sistemas-estruturais` (p. 119).

**Fabricação digital e protensão.** A tese de 2021 simulou três seções de laminado numa malha reticulada: 445, 892 e 1.355 kg, com deslocamentos de 13,94, 3,76 e 1,71 cm — `ruggiero-2021-estruturas-reticuladas-bambu-laminado` (p. 239). A patente UFMG PI 1106035-2 B1 (depósito 2011, concessão 2022) protege um colmo protendido por cabos externos: 6 m, espaçadores a cada 2 m, deslocamento lateral de 122 mm sob 10,73 kN — `moreira-silva-2022-bambu-protendido` (s/p.).

**Industrialização do laminado.** Sete etapas, da espécie à colagem — `martins-2021-industrializacao-bambu-laminado` (p. 47) —, com 30% do colmo em ripas — `martins-2021-industrializacao-bambu-laminado` (p. 101). No mundo, 20 empresas de bambu engenheirado, 13 na China — `alves-2025-bambu-engenheirado-clb` (p. 170); o CLB (cross-laminated bamboo) tem 3 a 8 camadas — `alves-2025-bambu-engenheirado-clb` (p. 381) — e supera o CLT (madeira laminada cruzada) em flexão e compressão — `alves-2025-bambu-engenheirado-clb` (p. 378).

### O que é frágil ou contestado

- **O vão de 19 m é desenhado, não medido.** As 16 obras paulistas não tiveram ensaio mecânico nem análise estrutural detalhada, e a autora recomenda ambos como pesquisa futura — `bussinger-2024-bambu-sistemas-estruturais` (p. 124).
- **O corpus documenta projeto, não comportamento.** A análise de The ARC e Ananda House é qualitativa — `santos-2024-poetica-narrativa-tectonica-bambu` (p. 30).
- **A deriva de 7,6/1000 é cálculo sobre um deslocamento medido.** O topo é medido pelo acelerômetro do celular; a conversão e a divisão pela altura de entrepiso são do autor, e o modelo admite material que "é bambu, mas não é bambu estrutural", sem geometria oca — `ficha-desempenho-sismico-bambu-concreto-puma-2014` (s/p.).
- **A revisão de conexões não declara método.** Não informa bases nem critérios de busca; os ganhos são de terceiros — `china-bamboo-connections-review-2019` (p. 713).
- **As duas amostras não se conversam.** Em 2019, a junta impressa em 3D é a fronteira — `china-bamboo-connections-review-2019` (p. 726); o levantamento paulista excluiu o desenho algorítmico — `bussinger-2024-bambu-sistemas-estruturais` (p. 19).
- **A fonte sísmica diverge de si mesma.** Cita ondas de 1,5 cm/2 Hz na calibração, depois 2 cm em 1, 2 e 3 Hz, e a conclusão fala em "4 Hz", que o ensaio não registra — `ficha-desempenho-sismico-bambu-concreto-puma-2014` (s/p.). A carga gravitacional aparece como 1.000 kg/m² na coluna e 800 kg/m² no ensaio — `ficha-desempenho-sismico-bambu-concreto-puma-2014` (s/p.).
- **A patente de protensão não é série experimental:** uma peça, sem espécie — `moreira-silva-2022-bambu-protendido` (s/p.).
- **A superioridade do CLB sobre o CLT vem da literatura**, não de ensaio próprio — `alves-2025-bambu-engenheirado-clb` (p. 378).
- **O caso goiano de 63 m² em *D. asper* foi construído fora de norma** — colunas enterradas, óleo queimado —, com vida útil de 10 anos — `marcal-2018-normas-internacionais-bambu` (p. 134). É protótipo, não levantamento.

### O que este eixo não permite concluir

- **Que o Brasil tenha projeto verificado em escala real.** Nenhuma obra brasileira do corpus tem cálculo ou ensaio de ligação publicado.
- **Que a norma brasileira cubra o produto.** A NBR 16828 é de 2020 e de colmo; a NBR 17043 é de 2023, posterior às obras — `bussinger-2024-bambu-sistemas-estruturais` (p. 79).
- **Que o laminado colado tenha norma.** O projeto recorre à NBR 7190, de madeira; não há norma de BaLC (laminado colado de bambu) — `martins-2021-industrializacao-bambu-laminado` (p. 56).
- **Que os valores estrangeiros valham aqui.** Eles vêm de outra cadeia e outro território — `marcal-2018-normas-internacionais-bambu` (p. 116).
- **Que se projete a partir de simulação.** A malha foi verificada em software, sem protótipo nem ligações, e sem vento nem minoração — `ruggiero-2021-estruturas-reticuladas-bambu-laminado` (p. 239).
- **Que a patologia do quiosque seja do material.** A inspeção foi visual e tátil — `contecc-2025-patologias-quiosque-coco-rio-branco` (p. 3).

### Lacunas normativas e de ensaio

- **Não há ensaio de ligação com protocolo comum.** Cada estudo usa sua geometria e carga; faltam ensaios como os da madeira — `china-bamboo-connections-review-2019` (p. 714).
- **A inspeção não tem norma.** O diagnóstico usou a NBR 5674, de manutenção, por falta de norma de bambu — `contecc-2025-patologias-quiosque-coco-rio-branco` (p. 4).
- **A durabilidade dos engenheirados é lacuna declarada**: faltam padronização e dados em condições extremas — `alves-2025-bambu-engenheirado-clb` (p. 369).
- **O ensaio sísmico parou em 1:20**, num arranjo; falta corpo inteiro e ensaio de ligação — `ficha-desempenho-sismico-bambu-concreto-puma-2014` (s/p.).
- **A classificação de varas é manual.** Todos os casos paulistas classificaram antes de executar — `bussinger-2024-bambu-sistemas-estruturais` (p. 122).
- **A redundância é regra nova, pouco praticada**: entre as obras paulistas, só o Centro de Cultura Max Feffer a adotou explicitamente — `bussinger-2024-bambu-sistemas-estruturais` (p. 124).
- **A industrialização trava na matéria-prima**: sem plantações comerciais, com adesivo importado e política nacional não regulamentada, o laminado fica em potencial — `martins-2021-industrializacao-bambu-laminado` (p. 101).

> **Nota de ancoragem.** A revisão de conexões foi conferida no original para esta seção: pp. 719, 720, 724, 725, 726 e 727 do periódico. A ficha não trazia esses locais; as demais âncoras `s/p.` são de fichas sem paginação interna.
