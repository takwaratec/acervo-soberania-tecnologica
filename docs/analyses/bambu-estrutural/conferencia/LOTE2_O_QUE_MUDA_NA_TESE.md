---
tipo_documental: sintese-critica
titulo: "O que as 16 fichas mudam na tese do artigo — e três coisas que eu previ errado"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
declaracao_ia: "síntese produzida com assistência de IA sobre fichas conferidas por script; nenhuma afirmação nova sem página de origem"
---

# O que o lote 2 faz com a tese, e o que ele desmente do plano

## A tese do artigo ganha três coisas que não tinha

### 1. O 15 MPa deixa de ser um número solto e passa a ter estatuto

A NEC-SE-GUADÚA fixa, em tabela (PDF p. 39; fólio 26), **15 MPa como tensão admissível de flexão** — não
como média medida. O último correspondente na mesma tabela é **45 MPa**; a própria norma, no Apêndice 6
(p. 106), tabela flexão última de **17,16 a 172,70 MPa para a mesma espécie, conforme a fonte**.

Isso transforma a frase mais forte do estado da arte ("15 MPa na Colômbia e 5 MPa no Peru") em algo mais
preciso e mais defensável: **o que circula como "resistência da Guadua" é, na origem, um admissível
normativo com coeficiente embutido — e o fator implícito real das tabelas da NEC é 2,6 na compressão e 5,8
no corte, não os 1,5–1,8 nominais** (a conta `Fu·FC/(Fs·FDC)` da própria norma não reproduz os valores
tabelados).

### 2. A variação regional passa a ter medida, não anedota

Rincon & Choque 2025 medem a mesma espécie em regiões colombianas e acham **compressão paralela admissível
de 1,88 MPa (Oiba, fundo) a 20,55 MPa (Tolima, topo) — 10,9×** (p. 7). Onze das dezoito células ficam
abaixo de 15 MPa.

Ou seja: existem regiões da Colômbia abaixo do valor que a norma equatoriana adota como piso. Isso não
contradiz a norma — **mostra que o admissível normativo é um teto de aplicação, não uma propriedade do
material**.

### 3. A pergunta "por que o Brasil não usa" ganha um elo técnico

Montoya 2006 (254 p., doutorado em Hamburgo) mede o que nenhuma ficha anterior media: **umidade de
equilíbrio a 20 °C (6,3 / 10,9 / 12,2 % em 35 / 65 / 85 % UR), anisotropia de retração 0,61 (radial maior
que tangencial — o inverso da madeira)** e compara quatro regimes de secagem com contagem de defeitos:
solar em ripas chega a 8,5 % em 16 dias; a câmara convencional zera azulamento mas eleva defeitos a 31,6 %.

A regra que sai daí é operacional: **janela colheita→secagem de no máximo 5 dias, ideal 2**.

## As três coisas que eu previ errado

### Ghavami não traz resistência

O plano dizia que Ghavami entraria como referência brasileira de propriedades. Ele entra — **mas não com
MPa**. O artigo de 2003 **não tem ensaio de compressão nem de flexão**: reporta geometria de colmo (D e t
decrescendo quase linearmente com a altura, internó máximo no ponto médio) e σ_b **adimensional**,
normalizada por σ_b,max que a obra não quantifica.

Consequência para a redação: citá-lo como "propriedades mecânicas" seria erro. Ele é fonte de **geometria e
de forma de solicitação** — que é justamente o que falta a quem modela colmo como barra.

### Rincon não traz flexão nem módulo

O plano prometia "evidência colombiana direta" para o comparativo de 15 MPa. A obra traz compressão,
cisalhamento e tração admissíveis — e **nenhum valor de flexão em MPa, nenhum MOE, nenhuma densidade
numérica**. A Tabela 7, rotulada "Average stress (MPa)", são teores de umidade repetidos da Tabela 9.

Mais grave para o uso: os corpos de prova estão entre **19,91 % e 131,34 % de umidade** — nenhum a 12 %. A
própria obra afirma relação inversa umidade–resistência sem normalizar. **Os valores são, portanto, um piso
subestimado, não um valor de projeto.**

### O lote não fecha a lacuna sísmica

Nenhuma das 16 mede resposta sísmica de estrutura de bambu. A única obra sísmica do núcleo continua sendo o
PUMA 2014, que já nasce fora do limite de deriva da norma brasileira.

## O que isso obriga a fazer antes de reescrever

1. **Refazer o confronto 15 × 5 MPa** com a NEC e o Rincon à mão, e decidir se a frase sobrevive — hoje ela
   mistura admissível normativo com média medida em bases de umidade diferentes.
2. **Corrigir a atribuição de Ghavami** onde o texto o citar como fonte de resistência.
3. **Não usar Rincon como valor de projeto** sem conversão de umidade — e declarar isso no texto, se ele for
   usado.

Nada disso é reescrita do estado da arte: é a lista de conferências que a reescrita precisa fazer primeiro.
