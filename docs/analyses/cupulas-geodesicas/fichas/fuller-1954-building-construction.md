---
schema: ACERVO_FICHA_R1
ficha_id: FICHA_A01_Fuller_US2682235A
titulo: "Building Construction"
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
eixo: CUPULAS-GEODESICAS
tipo_documental: documento-de-patente
estado_documental: homologado-documentalmente
fonte_primaria: United States Patent 2,682,235
identificador: US2682235A
doi: NOT_VERIFIED
source_url: https://patents.google.com/patent/US2682235A/en
autor: "Richard Buckminster Fuller"
ano: 1954
origem_heranca: DOM-HAB-R1
origem_local: _privado/fontes-documentais/DOM-HAB-R1/03_originais/A01_US2682235A_Fuller_Building_construction.pdf
origem_sha256: 0cb85755d8761add06d661ac21e2f7a6a67d1a4bfcb3b9abd6a5bb0bd73e62db
origem_bytes: 1412987
data_revisao: 2026-11-30
texto_extraido_sha256: 844031d70ea392ede2fec90e0922f798937352c8d38a5e16a03191fc38818d09
texto_extraido_paginas: 12
texto_extraido_chars: 41201
extracao_propria: fitz 1.27.2.3, pagina a pagina, em 2026-11-30 — NAO herdada de 04_canonical
leitura: INTEGRAL — as 12 paginas lidas, incluindo as 6 folhas de desenho, a descricao e as 13 reivindicacoes
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
proveniencia: fonte integral no pacote historico DOM-HAB-R1, conferida por sha256 em 2026-11-30
mediada_por_terceiro: false
homologacao_automatica: false
---

# Building Construction

**Richard Buckminster Fuller** (1954) · United States Patent 2,682,235 ·
pedido **12/12/1951**, Serial **261.168** · concedida **29/06/1954** · **13 reivindicações**

## O que este documento é

Não é um estudo. É uma **patente de invenção**: um documento jurídico que descreve um dispositivo
para garantir exclusividade de exploração, com o dever de **descrever o melhor modo** conhecido de
executá-lo. Isso define o que se pode e o que **não** se pode extrair dela.

- **O que a patente faz com força:** define o objeto, fixa a terminologia, descreve variantes e
  afirma o modo de montagem com detalhe construtivo suficiente para alguém reproduzir.
- **O que a patente faz com fraqueza:** qualquer número de desempenho. Patente não tem ensaio, não
  tem protocolo, não tem curva, não tem fator de segurança, não tem amostra. Os números que
  aparecem são do **inventor sobre a própria invenção**, sem terceiro.

**Por que esta ficha existe no corpus:** ela é a **fonte primária da palavra "geodésico"** aplicada
a construção, e portanto o lugar onde o termo tem definição vinculante. Depois dela, "cúpula
geodésica" deixa de ser adjetivo de forma e passa a nomear uma **malha** com regra geométrica
declarada.

---

## 1. Definição — a patente define os termos antes de usá-los

É a seção mais valiosa do documento para o corpus, e a menos citada.

> "**Geodesic** — Of or pertaining to great circles of a sphere, or of arcs of such circles; as a
> geodesic line, hence a line which is a great circle or arc thereof; and as a geodesic pattern,
> hence a pattern created by the intersections of great circle lines or arcs, or their chords."
> — p. 7

| termo | definição literal da fonte | o que decide |
|---|---|---|
| **Geodesic** | grandes círculos de uma esfera e seus arcos; o *padrão* é a interseção dessas linhas ou de suas cordas | "geodésico" nomeia a **malha**, não a forma fechada nem o material |
| **Icosahedron** | "A polyhedron of twenty faces" | 20 faces é o ponto de partida, não detalhe |
| **Spherical icosahedron** | o icosaedro "exploded onto the surface of a sphere"; as arestas das faces **são linhas geodésicas** | a projeção é o que gera a curvatura |
| **Icosacap** | "Five spherical triangles of a spherical icosahedron, having a common vertex" | a calota de cinco triângulos é a unidade de montagem **e** o ponto singular |
| **Grid** | padrão de membros que se cruzam, "usually intersecting great circles forming patterns made up of equilateral triangles, diamonds or hexagons" | triângulo, losango e hexágono são o **mesmo** grid, visto de três formas |
| **Framework** | pode ser **esquelético** (barras) ou **contínuo** (chapas) | a patente reivindica os dois — não só treliça de barras |

**Afirmação da fonte (p. 7), asserção do inventor:** *"the visible pattern … does not necessarily
show grids of equilateral triangles"* — o padrão visível pode ser de triângulos, losangos ou
hexágonos, e as três coisas são o mesmo grid a três direções. **Consequência para a ficha:** contar
"triângulos na foto" para inferir frequência é erro; o que conta é o número de módulos **por aresta
do icosaedro**.

---

## 2. As afirmações de desempenho — e o status de cada uma

### 2.1 A comparação que virou folclore: 0,78 contra 50 lb/pé²

> "A good index to the performance of any building frame is the structural weight required to
> shelter a square foot of floor from the weather. **In conventional wall and roof designs the
> figure is often 50 lbs. to the sq. ft.** I have discovered how to do the job at around **0.78 lb.
> per sq. ft.** by constructing a frame of generally spherical form in which the main structural
> elements are interconnected in a geodesic pattern…" — p. 7

| grandeza | valor da fonte | unidade | denominador | status |
|---|---|---|---|---|
| peso estrutural da construção convencional | **50** | lb/pé² | pé² de piso | **estimativa do inventor**, sem fonte citada |
| peso estrutural do sistema geodésico | **0,78** | lb/pé² | pé² de piso | **afirmação do inventor**, sem ensaio |

**Decisão: `REVISAR` — este é o achado crítico da ficha.** A proporção de **64×** que se repete na
literatura secundária sai de dois números com estatutos diferentes e fracos:

1. **Os 50 lb/pé² não são medição.** É uma estimativa de ordem de grandeza que o próprio inventor
   atribui a "conventional wall and roof designs" sem citar uma única fonte, uma única obra, um
   único levantamento. Não há como conferir de onde saiu.
2. **Os 0,78 lb/pé² não são medição.** É a afirmação do inventor sobre o próprio sistema, no
   documento que pede a patente.
3. **O denominador é "pé² de piso", não "pé² de superfície de casca".** Numa cúpula, a área de
   piso é a projeção — a área de superfície é sempre maior. Comparar peso por pé² de piso favorece
   formas que encerram muito volume sobre pouco piso, e é exatamente o caso da esfera. A razão
   medida depende de qual denominador se escolhe, e a patente escolhe o favorável a ela.

**O que a ficha proíbe:** apresentar 50 lb/pé² como dado medido da construção convencional, ou a
razão 64× como resultado. O que se pode escrever, com a fonte: *o inventor estimou a construção
convencional em 50 lb/pé² e afirmou 0,78 lb/pé² para o próprio sistema — uma razão de 64 vezes que
não foi medida por ninguém.*

### 2.2 O único exemplar construído identificado: "8C270 Weatherbreak"

> "For example, the **'8C270 Weather break'** constructed in accordance with my invention will
> support **7 lbs. with each ounce of structure** and is able to withstand wind velocities up to
> **150 miles per hour**. It is a dome **49 ft. in diameter**, enclosing **20,815 cu. ft.** of
> space, yet the frame is made of light short struts which pack into a **bundle 2 ft. by 4 ft. by
> 5 ft.**, weighing only **1000 lbs.** The plastic skin weighs **140 lbs.**, making the total
> weight of this 'weatherbreak' a mere **1140 lbs.**" — p. 7

| grandeza | valor | unidade |
|---|---|---|
| diâmetro | **49** | pés (≈ 14,9 m) |
| volume encerrado | **20.815** | pés cúbicos (≈ 589 m³) |
| peso da estrutura (barras + nós) | **1.000** | lb (≈ 454 kg) |
| peso da pele plástica | **140** | lb (≈ 64 kg) |
| **peso total** | **1.140** | lb (≈ 517 kg) |
| carga suportada por onça de estrutura | **7** | lb por onça |
| vento resistido | **150** | mph (≈ 241 km/h) |
| volume do fardo desmontado | **2 × 4 × 5** | pés (40 pé³ ≈ 1,13 m³) |

**Decisão: `PASS` com ressalva de estatuto.** São as afirmações do inventor sobre um exemplar
**construído**, não um ensaio. Mas este é o dado mais concreto do corpus sobre leveza:
**1.140 lb para encerrar 589 m³**, com a estrutura inteira viajando num fardo de 1,13 m³.

**Duas contas que a fonte não faz e a ficha faz, declarando que são minhas:**

- **Peso por pé² de piso** (o índice que ele mesmo propõe): área de piso de 49 pés de diâmetro =
  π·24,5² = **1.885 pé²**. Logo 1.140/1.885 = **0,60 lb/pé²** — *abaixo* dos 0,78 que ele afirma
  como média do sistema. O exemplar é melhor que a média declarada, não pior.
- **Razão carga/peso próprio:** 7 lb por onça = 7 × 16 = **112×** o peso da estrutura. Isso é carga
  admissível por peso, não carga aplicada — é uma afirmação de eficiência, não de ensaio.

**Uma terceira conta que a fonte não faz e que muda a leitura do exemplar:** pelo diâmetro e pelo
volume, o 8C270 **não é meia-esfera**. Um hemisfério de 49 pés encerraria 30.800 pé³; a fonte declara
20.815 pé³, o que dá **68%** de um hemisfério. É **cúpula rasa**. E a patente confirma que o pé não
fica no equador: o "ground line" A–A pode ser deslocado, de modo que o zênite caia "within one of the
spherical triangles" em vez de no centro do icosacap (p. 9). **Consequência:** o volume declarado é
compatível com uma calota, não com uma esfera inteira, e qualquer conta de área de casca a partir do
volume precisa do ângulo de corte — que a patente **não declara**. A ficha não estima esse ângulo.

**"150 mph" é afirmação, não resultado de ensaio de vento.** Não há túnel, não há pressão medida,
não há direção declarada. A ficha **não** pode escrever "resiste a furacão de categoria 4" — pode
escrever que o inventor afirma resistência a 150 mph.

### 2.3 A razão de esbeltez e a frequência — o que faz o número ter sentido

> "The number of modules into which each edge of the spherical iscosahedron is divided is **largely
> a matter of choice**. In the framework of Figs. 1, 2, 5 and 6, the number is **16**. Therefore we
> say the **frequency is 16**. But it might be 8 or 4 or some other number. **Generally speaking,
> the larger the structure the greater will be the frequency selected** in order to keep the sizes
> of individual struts within practicable limits for ease of manufacture, storage, packing,
> shipment, handling and erection." — p. 9

| parâmetro | valor | observação |
|---|---|---|
| frequência do exemplo | **16** | módulos por aresta do icosaedro |
| frequências admitidas | **4, 8, 16, "some other number"** | a frequência é **escolha de projeto** |
| comprimento de barra | **≈ 4 pés** | para cúpula de 40 pés |
| diâmetro externo da barra | **1⅞"** | tubo de alumínio |
| espessura de parede | **0,032"** | — |
| **razão de esbeltez** | **24:1** | comprimento / dimensão transversal |
| liga | **61ST** (alumínio) | designação da época |
| nº de comprimentos diferentes (freq. 16, barras) | **56** | — |
| nº de comprimentos diferentes (freq. 8) | **16** | — |
| nº de comprimentos diferentes (freq. 1?) | **5** | dígito corrompido na extração; ver §7 |
| nº de tipos de losango (freq. 16) | **20** por esfera | variante de chapas |
| nº de tipos de hexágono (freq. 16) | **10** por esfera (9 hexágonos + 1 pentágono) | idem |

**Decisão: `PASS`.** Este é o bloco que **torna comparáveis** as fontes do corpus. A patente diz
com todas as letras que a frequência é escolha e cresce com o tamanho. Portanto:

> **"Cúpula geodésica" sem frequência é metade da informação.** Park 2022 trabalha com frequência
> declarada; González-Avilés 2024 usa frequência IV. Comparar os dois sem dizer isso é comparar
> objetos diferentes.

**Sobre a esbeltez 24:1:** é escolha de projeto, não limite normativo. A patente não diz até onde
uma barra pode esbelta antes de flambar — e é exatamente essa lacuna que a ficha §5 registra como
ausente do corpus.

### 2.4 As variantes por tamanho — a patente tem faixa de aplicação declarada

| variante | construção | faixa de diâmetro declarada |
|---|---|---|
| Figs. 1–9 | **uma** esfera, barras, juntas deslizantes | "up to approximately **50 feet**" |
| Figs. 10–12 | **duas** esferas concêntricas, vértices afundados ("involuted", "dimpled") | "between approximately **50 and 140 feet**" |
| Figs. 13–14 | **duas** esferas, treliça de tripernas opostas (claras/escuras) + tirantes | "from approximately **140 feet** in diameter and upwards" |
| Figs. 15–18 | **chapas** de losango entrelaçadas | material contínuo, não barras |

**Decisão: `PASS`.** A patente **não** propõe um sistema único — propõe três faixas. Isso desmonta a
leitura de "a cúpula geodésica de Fuller" como uma coisa só: acima de ~43 m o sistema já é de duas
camadas, com tração explícita.

### 2.5 As 13 reivindicações — o que é efetivamente protegido

| nº | reivindica | dependência |
|---|---|---|
| 1 | esfera com elementos em padrão geodésico de grandes círculos formando **grid a três direções** de triângulos equiláteros | independente |
| 2 | como 1, com **juntas deslizantes de travamento** | independente |
| 3 | padrão uniforme global de arcos de grande círculo num grid a três direções | independente |
| 4 | **treliças** que se cruzam em padrão geodésico | independente |
| 5 | elementos alinhados a grandes círculos, lados de cada elemento **substancialmente iguais** | independente |
| 6 | **linhas de centro** dos elementos em planos de grande círculo | independente |
| 7 | como 6, formando treliça cujos pontos **externos** ficam numa superfície esférica | dep. 6 |
| 8 | como 7, com os pontos **internos** numa segunda esfera concêntrica | dep. 7 |
| 9 | elementos **contínuos** (não barras) em planos de grande círculo | independente |
| 10 | como 9, arestas do grid formando parte de **icosaedro esférico** | dep. 9 |
| 11 | **chapas** interligadas com linhas de centro em planos de grande círculo | independente |
| 12 | como 11, cantos das chapas **entalhados** para travamento com as vizinhas | dep. 11 |
| 13 | como 11, com os cantos dos entalhes também em grande círculo | dep. 11 |

**Leitura crítica das reivindicações:** a patente protege **geometria**, não desempenho. Nenhuma
reivindicação menciona carga, vento, peso ou resistência — porque reivindicação de número exige
prova de número, e a patente não tem. **Isso é o que a ficha pode afirmar com segurança:** o que
Fuller patenteou é um modo de organizar barras sobre uma esfera, e o faz de forma ampla (três
independentes sobre a mesma ideia de grid geodésico, mais as variantes de chapa e de duas camadas).

---

## 3. Construção e montagem — o que a patente ensina de fato

> "In erecting the framework it is best to start by assembling the struts which are to form the very
> top of the dome, i. e. at the center of the icosacap… Working radially outward in all directions,
> the dome will begin to take form and **will gradually be lifted as the work proceeds** until in
> the end it rests with its lowermost struts against the ground." — p. 9

> "One of the characteristics of the completed framework is that it is **virtually self-locking**.
> Once properly assembled… it will not come apart except by more or less uniform expansion of all
> its parts." — p. 9

**Mecanismo:** a auto-travagem vem da **compressão gravitacional** agindo ao longo do padrão de
grande círculo — cada barra empurra a seguinte, e o conjunto se fecha por anel. A patente é explícita
que esse travamento tem um modo de falha: **"something akin to a blowout in a pneumatic tire"**, uma
força interna localizada que expande uma região. A solução dela é a **junta com mola** (Figs. 7–9):
parafuso com mola helicoidal, apertado até "driven solid" para rigidez máxima, ou menos apertado
para flexibilidade — **o mesmo nó serve a duas filosofias estruturais, por ajuste de aperto**.

| elemento | descrição da fonte |
|---|---|
| junta | corpo "ball-like" em duas partes (25 externa tipo sino, 27 interna), flange curvo complementar |
| fixação | parafuso 28 + **mola helicoidal 29** |
| ancoragem das barras | peça tubular (30) com ombro no fim da barra, presa por rebite/pino/parafuso (31) |
| ancoragem ao solo | cintas ou cabos de grande círculo nas arestas do icosaedro; ou sapatas individuais; ou barras embutidas no concreto |
| montagem variante | chapas entrelaçadas com sobreposição **horária ou anti-horária**, que impõe ao conjunto uma ação de **"turbining"** — o travamento vem da mão da sobreposição |

**Decisão: `PASS`.** O achado construtivo que a ficha preserva: **a montagem de cima para baixo é o
que dispensa andaime** — a cúpula sobe conforme é montada, apoiada em si mesma. É descrição de
patente, não resultado de obra documentada; mas é a descrição mais detalhada do corpus sobre como
uma geodésica se ergue.

---

## 4. Valores tipados — índice de tudo que a fonte afirma em número

| # | grandeza | valor | unidade | página | estatuto |
|---|---|---|---|---|---|
| 1 | peso estrutural convencional | 50 | lb/pé² | 7 | **estimativa do inventor** |
| 2 | peso estrutural geodésico | 0,78 | lb/pé² | 7 | afirmação do inventor |
| 3 | diâmetro do 8C270 | 49 | pés | 7 | exemplar construído |
| 4 | volume encerrado | 20.815 | pé³ | 7 | exemplar construído |
| 5 | peso da estrutura | 1.000 | lb | 7 | exemplar construído |
| 6 | peso da pele | 140 | lb | 7 | exemplar construído |
| 7 | peso total | 1.140 | lb | 7 | exemplar construído |
| 8 | carga por onça de estrutura | 7 | lb/onça | 7 | afirmação do inventor |
| 9 | vento resistido | 150 | mph | 7 | afirmação do inventor |
| 10 | volume do fardo | 40 | pé³ (2×4×5) | 7 | exemplar construído |
| 11 | frequência do exemplo | 16 | módulos/aresta | 9 | declaração de projeto |
| 12 | frequências admitidas | 4, 8, 16 | módulos/aresta | 9 | declaração de projeto |
| 13 | comprimento de barra (D = 40 pés) | ≈ 4 | pés | 9 | declaração de projeto |
| 14 | diâmetro externo da barra | 1⅞ | polegadas | 9 | declaração de projeto |
| 15 | espessura de parede | 0,032 | polegadas | 9 | declaração de projeto |
| 16 | razão de esbeltez | 24:1 | adimensional | 9 | declaração de projeto |
| 17 | nº de comprimentos (freq. 16) | 56 | unidades | 11 | declaração de projeto |
| 18 | nº de comprimentos (freq. 8) | 16 | unidades | 11 | declaração de projeto |
| 19 | nº de tipos de losango (freq. 16) | 20 | tipos/esfera | 11 | declaração de projeto |
| 20 | nº de tipos de hexágono (freq. 16) | 10 | tipos/esfera | 11 | declaração de projeto |
| 21 | faces do icosaedro | 20 | faces | 7 | definição |
| 22 | triângulos por icosacap | 5 | triângulos | 7 | definição |
| 23 | faixa de diâmetro, 1 camada | até 50 | pés | 8 | declaração de projeto |
| 24 | faixa de diâmetro, 2 camadas afundadas | 50–140 | pés | 10 | declaração de projeto |
| 25 | faixa de diâmetro, treliça de tripernas | ≥ 140 | pés | 10 | declaração de projeto |
| 26 | escala de gabarito de projeto | 1 polegada : 1 pé | razão | 11 | método |

**Nenhuma linha desta tabela é medição.** É a distinção mais importante da ficha: 26 números, zero
ensaio.

---

## 5. Limitações — o que este documento **não** pode sustentar

1. **Não há um único ensaio.** Nenhum protocolo, nenhuma amostra, nenhuma curva carga-deslocamento,
   nenhum fator de segurança. Os 150 mph e os 7 lb/onça são afirmação do inventor.
2. **Não há análise estrutural.** Nenhum esforço calculado, nenhuma verificação de flambagem, nenhum
   dimensionamento de nó com carga declarada. A razão de esbeltez 24:1 é escolha, não verificação.
3. **Nenhuma verificação independente do exemplar.** "8C270 Weatherbreak" é nomeado uma vez, sem
   local, sem data, sem cliente, sem relato de terceiro. Se foi construído, a patente é o único
   registro.
4. **Não há desempenho térmico, acústico, de fogo ou de durabilidade** — em nenhuma variante.
5. **O denominador favorável.** A comparação 0,78 vs 50 usa peso por **pé² de piso**, não por área
   de casca. A esfera maximiza volume por piso; a comparação é feita na métrica que a favorece.
6. **Documento de 1954.** Os materiais citados (liga 61ST, pele plástica) são os da época. Nada aqui
   autoriza transferir os números para alumínio, aço ou compósito atuais.
7. **Não cobre cúpula fechada sob vento real.** Nenhuma direção de vento, nenhuma distribuição de
   pressão. Para isso o corpus tem Park 2022 — e Park é **domo aberto**.

---

## 6. O que esta ficha muda no corpus

- **É a fonte vinculante do termo.** Depois dela, "geodésico" tem definição de fonte primária:
  **malha de grandes círculos**, não forma fechada. Qualquer ficha ou artigo que use "geodésica" como
  sinônimo de "cúpula" está usando o termo contra a fonte que o cunhou.
- **Estabelece a frequência como variável de projeto** e a faz crescer com o tamanho, o que torna
  obrigatório declarar frequência quando se compara desempenho entre estudos.
- **Dá o único conjunto de números de um exemplar construído** de cúpula geodésica no corpus, com
  peso total, volume e transporte — e isso é o que sustenta "leveza" sem adjetivo.
- **Prova que a patente protege geometria, não desempenho** — o que explica por que o corpus
  precisa de outras fontes para qualquer afirmação de resistência.

**O que esta ficha NÃO autoriza escrever:** que a cúpula geodésica pesa 64 vezes menos que a
construção convencional (razão de duas estimativas); que resiste a 150 mph (afirmação sem ensaio);
que Fuller demonstrou eficiência estrutural (ele reivindicou um arranjo, não mediu nada).

---

## 7. Fonte e integridade da extração

| item | valor |
|---|---|
| arquivo no pacote histórico | `_privado/fontes-documentais/DOM-HAB-R1/03_originais/A01_US2682235A_Fuller_Building_construction.pdf` |
| bytes | 1.412.987 |
| sha256 | `0cb85755d8761add06d661ac21e2f7a6a67d1a4bfcb3b9abd6a5bb0bd73e62db` |
| páginas | 12 (6 folhas de desenho + 6 de texto) |
| texto extraído | `sha256 844031d70ea392ed…`, **41.201 chars**, extração própria, página a página |
| leitura | **integral** — as 12 páginas |

**Marcas da extração, preservadas de propósito:**

- As páginas 1–6 são **folhas de desenho** e o texto extraído delas é ruído de OCR (`Z5`, `\'J`,
  `g`, `_ If '>`). **Nenhuma afirmação desta ficha vem delas** — servem para confirmar que há 6
  tipos de junta e 4 variantes desenhadas.
- O extrator devolveu `?` no lugar da ligadura **fl** (`?oor`, `?gure`, `de?ne`, `con?guration`), e
  hifenização de fim de linha preservada (`build ing`, `inven tion`, `struc ture`). Citado como está.
- **Um número está corrompido:** na lista de frequências, o texto traz `"With a frequency of 1i, only
  5 different lengths would be used"` — `1i` é leitura de OCR, e a série coerente (16→56, 8→16)
  sugere **4**. **Não corrijo no corpo da fonte:** registro como **NÃO SEI** e a ficha não usa este
  número. Quem for citar frequência 4 deve verificar no PDF impresso.
- **Referências citadas pela patente (p. 12):** uma anterior — **Pantke, US 1.773.851, 26/08/1930**
  — e um artigo de *Engineering News-Record*, p. 602, **28/04/1938**. Ambas **não adquiridas**; a
  Pantke pode ser anterioridade relevante e está registrada como lacuna.

## Declaração de estado

- **Não homologada.** `estado_documental: homologado-documentalmente`. Homologação é ato do soberano.
- **Leitura:** integral, 12/12 páginas.
- **Análise por unidade:** `unidades/A01.unidades.json` — 7 unidades, 6 `PASS` e 1 `REVISAR`
  (a de U01, por causa dos 50 lb/pé²).
- **Não substitui** a ficha herdada em `09_fichas/`, que segue intacta no pacote original.
- **Proveniência:** a fonte é de terceiro e o binário **não acompanha o repositório** (`_privado/` é
  ignorada). Quem clona vê esta ficha e **não vê o PDF**: a verificação do `sha256` é `NÃO MEDIDO`
  fora da base local.
