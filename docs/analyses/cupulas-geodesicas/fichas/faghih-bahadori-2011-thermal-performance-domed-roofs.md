---
schema: ACERVO_FICHA_R1
ficha_id: FICHA_A04-S1_Faghih_Bahadori_2011_Domed_Roofs_Thermal
titulo: "Thermal Performance Evaluation of Domed Roofs"
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
eixo: CUPULAS-GEODESICAS
tipo_documental: ficha-cientifica
estado_documental: homologado-documentalmente
fonte_primaria: WREC 2011, Linköping Electronic Conference Proceedings, pp. 1946–1953
identificador: 10.3384/ecp110571946
doi: 10.3384/ecp110571946
source_url: https://doi.org/10.3384/ecp110571946
autor: "Ahmadreza K. Faghih; Mehdi N. Bahadori"
ano: 2011
origem_heranca: DOM-HAB-R1
origem_local: _privado/fontes-documentais/DOM-HAB-R1/03_originais/A04-S1_Faghih_Bahadori_2011_WREC_Thermal_Performance_Domed_Roofs.pdf
origem_sha256: 61b27a7550aaae51d2ce3b4b363c13e74dad27bee2074ec10c3d2fcefab87285
origem_bytes: 1577108
data_revisao: 2026-11-30
texto_extraido_sha256: 7b9940221588088360add49a6f7c5733e7339355d0a8558a06352606e42ab123
texto_extraido_paginas: 8
texto_extraido_chars: 22614
extracao_propria: fitz 1.27.2.3, pagina a pagina, em 2026-11-30 — NAO herdada de 04_canonical
leitura: INTEGRAL — 8 paginas lidas
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
proveniencia: fonte integral no pacote historico DOM-HAB-R1, conferida por sha256 em 2026-11-30
mediada_por_terceiro: false
homologacao_automatica: false
---

# Thermal Performance Evaluation of Domed Roofs

**Ahmadreza K. Faghih; Mehdi N. Bahadori** (2011) · WREC 2011, Linköping Electronic Conference
Proceedings, pp. 1946–1953 · identificador `10.3384/ecp110571946` · **8 páginas**

## O que este documento é

Não é um estudo de campos de ensaio nem de cúpula geodésica. É uma **comunicação de conferência
de simulação numérica** — rede térmica (modelo de resistências e capacitâncias nodais, 18 nós para
o domo, 12 para a cobertura plana) — aplicada a **um único dia quente (6 de agosto) em Yazd, Irã**,
a **um** edifício cilíndrico de 3 m de altura por 6 m de diâmetro, coberto de duas formas: **cobertura
plana** e **cobertura em domo**. O índice de comparação declarado é a **temperatura do ar interior
(IAT) ao longo do dia**.

Isso define o que se pode e o que **não** se pode extrair:

- **O que o documento faz com força:** controla a comparação (**mesma base, mesma espessura, mesmo
  material, mesmo clima, mesma orientação**) e entrega **números de máxima absoluta com hora**,
  além de três cenários de abertura com resultado explícito. E, ao contrário da maior parte da
  literatura de domo, **diz quando o domo perde**.
- **O que o documento faz com fraqueza:** é **um dia e um lugar**; a geometria do domo é
  **simplificada a uma pirâmide de base quadrada** para permitir os fatores de forma; a radiação
  solar absorvida vem de artigo anterior dos mesmos autores e **não é recalculada**; e os
  coeficientes convectivos são **adotados por caso**, não derivados do campo de escoamento de
  cada cenário.

**Por que esta ficha existe no corpus:** porque é a fonte que **desmonta a narrativa de que
aberturas melhoram o desempenho térmico do domo**. Os próprios números da fonte mostram que, com
abertura e vento, a **máxima sobe** de 37,09 °C para 37,46 °C. O que a abertura melhora é
**conforto**, que é outra grandeza — e a ficha mantém as duas separadas.

---

## 1. O desenho da comparação — o que está controlado e o que não

| parâmetro | valor da fonte | unidade | página | estatuto |
|---|---|---|---|---|
| edifício-base (os dois modelos) | cilindro de **3 de altura × 6 de diâmetro** | m | 4 | declaração de projeto |
| altura do domo | **3** | m | 4 | declaração de projeto |
| espessura de parede e telhado | **15** (0,15) | cm | 4 | declaração de projeto |
| dia modelado | **6 de agosto** (dia único) | data | 4 | **dado do caso** |
| local | Yazd, Irã — **31,54 N; 54,17 E** | coordenadas | 4 | dado do caso |
| máxima do ar ambiente no dia | **37,9** | °C | 4 | **dado do caso** |
| mínima do ar ambiente no dia | **21,7** | °C | 4 | dado do caso |
| ponto de orvalho | **8** | °C | 4 | dado do caso |
| condutividade da parede | **1,4** | W·m⁻¹·K⁻¹ | 3 | propriedade adotada |
| calor específico da parede | **880** | J·kg⁻¹·K⁻¹ | 3 | propriedade adotada |
| densidade da parede | **2300** | kg·m⁻³ | 3 | propriedade adotada |
| absortância, material comum | **0,8** | adimensional | 3 | premissa |
| absortância, telha vidrada | **0,4** | adimensional | 3 | premissa |
| emissividade de todas as superfícies | **0,85** | adimensional | 3, 5 | premissa |
| coeficiente convectivo interno | **3 / 4 / 6** conforme o caso | W·m⁻²·K⁻¹ | 3–4, 7–8 | **premissa por caso** |
| profundidade do solo considerada | **5** | m | 5 | premissa |
| temperatura média anual do solo em Yazd | **18** | °C | 5 | dado citado [14] |
| passo de tempo | **15** | s | 5 | declaração de método |
| critério de convergência | **0,1** °C de diferença de IAT entre o dia e o dia seguinte às 6 h | °C | 5 | declaração de método |
| velocidade de referência do vento | **48,6** a 400 m; **15** m/s na altura do edifício | m/s | 4 | premissa (ensaio anterior [6,7]) |
| Reynolds implícito | **5,8 × 10⁵** | — | 4 | calculado |

**Leitura (`PASS`, com ressalva de projeto).** A comparação é genuinamente controlada: **mesma
base, mesma espessura, mesmo material, mesmo dia, mesma orientação**. A cobertura é a única
variável. Isso é o que autoriza a chamar o resultado de efeito de forma — e é mais do que a maior
parte do corpus oferece.

**A ressalva é estrutural:** a rede térmica **não modela o domo como calota**. A fonte declara
que "in this geometry, the heights are similar to the actual model, but the **dome is assumed as a
triangular pyramid**. Each surface of this pyramid faces to the north, south, east or west. To have
similar base area, the base width and length are assumed to be **5,32 m**" (p. 4). Ou seja: o domo
computado é uma **pirâmide de quatro faces**, com área de telhado diferente da calota real, mas com
altura e base equivalentes. O artigo **informa** isso — e é a razão pela qual o número de 37,09 °C
não é a temperatura de um domo esférico: é a de uma aproximação poliédrica dela.

---

## 2. O resultado que decide — as três máximas

| caso | máxima do ar interno | hora | absortância da cobertura | página | estatuto |
|---|---|---|---|---|---|
| cobertura **plana** | **37,30** | 16:43 | 0,8 | 6 | **simulação** |
| **domo**, material comum | **37,09** | 17:35 | 0,8 | 6 | **simulação** |
| **domo**, telha vidrada | **36,04** | 17:35 | 0,4 | 6 | **simulação** |
| domo com abertura, **sem vento** | **42,95** | 16:27 | — | 7 | **simulação** |
| domo com abertura, **com vento** | **37,46** | 15:09 | — | 8 | **simulação** |
| domo **sem** abertura (referência do §5.2) | **37,09** | — | 0,8 | 7–8 | simulação |

**Leitura (`PASS`) — e a leitura é onde quase toda citação erra.** Três leituras que os números
sustentam, e uma que não sustentam:

1. **Domo contra plano, no mesmo material: 37,09 contra 37,30 °C — vantagem de 0,21 °C.** Não é
   "muito mais fresco". É **um quinto de grau** na máxima do dia.
2. **Telha vidrada: 36,04 °C — vantagem de 1,26 °C sobre a cobertura plana e de 1,05 °C sobre o
   domo de material comum.** O ganho **não vem da forma**, vem da **absortância**: 0,4 contra 0,8.
   A fonte trata isso como "particularly when the dome is covered with glazed tiles", mas o
   mecanismo está na absortância declarada, não na curvatura. A ficha separa as duas coisas.
3. **A abertura piora a máxima em todos os cenários.** Com vento: **37,46 contra 37,09** (+0,37 °C).
   Sem vento: **42,95 contra 37,09** (+5,86 °C). A fonte é explícita: "without wind flow, openings
   cannot be helpful" (p. 7) e "in the wind flow condition the thermal performance of the building
   with no opening is better" (p. 8).
4. **A hora do pico se desloca:** plano às 16:43, domo às 17:35 — **52 minutos de atraso**, que é
   efeito de inércia e de área de casca, não de temperatura absoluta.

**A fonte diz o mesmo na conclusão, e sem rodeio:** "For no wind flow condition, the **FRB performs
better than the DR** one" (p. 8). É a única frase do corpus em que uma fonte de simulação de domo
declara, na conclusão, que a cobertura plana ganha. A ficha não pode citar uma metade.

**O que a fonte faz com o cenário sem vento.** A explicação declarada (p. 7): com abertura e sem
vento, o coeficiente convectivo externo **cai** (velocidade de ar junto da parede e do telhado
reduz), a convecção **reduz**, e a radiação para o céu **aumenta** por causa do maior salto de
temperatura entre parede e céu. O saldo é a IAT subir para 42,95 °C. É coerente com o mecanismo, e
é o único ponto do artigo em que a abertura não é nem desempenho nem conforto: é **agravamento**.

---

## 3. A distinção que a ficha preserva — desempenho térmico contra conforto

> "So again in the wind flow condition the thermal performance of the building with no opening is
> better, however the air flow inside the building caused by openings can be **helpful for human
> comfort** on warm days." — p. 8

| grandeza | com abertura | sem abertura | o que mede |
|---|---|---|---|
| **máxima do ar interno** | 37,46 °C | **37,09 °C** | desempenho térmico da envoltória |
| **vazão de ar interna** | **1,28** m³/s (rede de fluxo, p. 8) | 0 (declarado: ṁ = 0 quando não há abertura, p. 5) | ventilação e conforto |
| **coeficiente convectivo interno** | **6** W·m⁻²·K⁻¹ | 3 ou 4 | premissa de cada caso |

**Uma terceira grandeza, que a fonte também menciona e que não é nem uma nem outra:** o artigo
declara (p. 6) que "wind direction does not have considerable affect on the thermal performance of
buildings" e volta a isso na conclusão (p. 8, "not an important parameter"). Isso é uma afirmação
sobre **estabilidade do resultado**, não um resultado: sem tabela por direção, sem série de casos, a
ficha registra como declaração dos autores e **não** usa como condição de transferência.

**Decisão: `PASS`. Esta é a unidade que a ficha herdada não separava.** As duas frases estão no
mesmo parágrafo, e são grandezas diferentes:

- **Desempenho térmico** = temperatura do ar interno. Aqui **a abertura perde**, em todos os casos.
- **Conforto** = movimento de ar sobre a pele, que reduz a sensação de calor sem reduzir a
  temperatura. Aqui **a abertura pode ganhar**, e a fonte não mede isso — afirma.

**O que a ficha pode escrever com a fonte:** *"o domo com abertura tem máxima 0,37 °C acima do domo
fechado; os autores atribuem à abertura um ganho de conforto que não quantificam"*. O que **não**
pode: "aberturas melhoram o desempenho térmico do domo" — é o oposto do que os números dizem.

**Uma nota de método sobre o 1,28 m³/s:** é resultado de **rede de fluxo** (Eqs. 20–23, com Cp
adotados de −1,1 no furo do ápice, 1,0 na abertura de barlavento e 0,3 na de sotavento; coeficiente
de descarga 0,65), com **a velocidade de 15 m/s tomada constante ao longo do dia**. A fonte
declara a simplificação (p. 8). Não é medição.

---

## 4. Valores tipados — índice de tudo que a fonte afirma em número

| # | grandeza | valor | unidade | página | estatuto |
|---|---|---|---|---|---|
| 1 | altura × diâmetro do edifício-base | 3 × 6 | m | 4 | declaração de projeto |
| 2 | altura do domo | 3 | m | 4 | declaração de projeto |
| 3 | espessura de parede/telhado | 15 (0,15) | cm | 4 | declaração de projeto |
| 4 | base equivalente do modelo piramidal | 5,32 | m | 4 | **simplificação declarada** |
| 5 | nós da rede térmica — domo / plano | 18 / 12 | nós | 4 | declaração de método |
| 6 | máxima do ambiente no dia | 37,9 | °C | 4 | dado do caso |
| 7 | mínima do ambiente no dia | 21,7 | °C | 4 | dado do caso |
| 8 | ponto de orvalho | 8 | °C | 4 | dado do caso |
| 9 | coordenadas | 31,54 N; 54,17 E | graus | 4 | dado do caso |
| 10 | absortância, material comum | 0,8 | — | 3 | premissa |
| 11 | absortância, telha vidrada | 0,4 | — | 3 | premissa |
| 12 | emissividade | 0,85 | — | 3, 5 | premissa |
| 13 | k da parede | 1,4 | W·m⁻¹·K⁻¹ | 3 | propriedade adotada |
| 14 | C da parede | 880 | J·kg⁻¹·K⁻¹ | 3 | propriedade adotada |
| 15 | ρ da parede | 2300 | kg·m⁻³ | 3 | propriedade adotada |
| 16 | ρ do piso | 1300 | kg·m⁻³ | 5 | propriedade adotada |
| 17 | k do piso | 0,75 | W·m⁻¹·K⁻¹ | 5 | propriedade adotada |
| 18 | C do piso | 970 | J·kg⁻¹·K⁻¹ | 5 | propriedade adotada |
| 19 | Cᵥ do ar | 717 | J·kg⁻¹·K⁻¹ | 4 | propriedade adotada |
| 20 | h convectivo interno | 3 / 4 / 6 | W·m⁻²·K⁻¹ | 3–8 | **premissa por caso** |
| 21 | profundidade do solo | 5 | m | 5 | premissa |
| 22 | temperatura anual média do solo | 18 | °C | 5 | dado citado [14] |
| 23 | passo de tempo | 15 | s | 5 | declaração de método |
| 24 | critério de convergência | 0,1 | °C | 5 | declaração de método |
| 25 | velocidade a 400 m | 48,6 | m/s | 4 | premissa (ensaio anterior) |
| 26 | velocidade no topo do domo | 15 | m/s | 4, 8 | premissa |
| 27 | Reynolds | 5,8 × 10⁵ | — | 4 | calculado |
| 28 | **máxima IAT, cobertura plana** | **37,30** (16:43) | °C | 6 | **simulação** |
| 29 | **máxima IAT, domo, comum** | **37,09** (17:35) | °C | 6 | **simulação** |
| 30 | **máxima IAT, domo, vidrada** | **36,04** (17:35) | °C | 6 | **simulação** |
| 31 | **máxima IAT, domo com abertura, sem vento** | **42,95** (16:27) | °C | 7 | **simulação** |
| 32 | **máxima IAT, domo com abertura, com vento** | **37,46** (15:09) | °C | 8 | **simulação** |
| 33 | vazão com abertura e vento | 1,28 | m³/s | 8 | resultado de rede de fluxo |
| 34 | Cp no furo do ápice | −1,1 | — | 7 | premissa (citada [6,7]) |
| 35 | Cp na abertura de barlavento | 1,0 | — | 7 | premissa (citada) |
| 36 | Cp na abertura de sotavento | 0,3 | — | 7 | premissa (citada) |
| 37 | coeficiente de descarga das aberturas | 0,65 | — | 7 | premissa |

**Nenhuma linha aqui é medição de campo.** Todas as temperaturas são saída de um modelo com
premissas declaradas. A coluna de estatuto é o que separa "simulação" de "dado do caso" (o clima) e
de "premissa" (as propriedades e os coeficientes convectivos).

---

## 5. Limitações — o que este documento **não** pode sustentar

1. **Um dia, um lugar.** 6 de agosto em Yazd. A conclusão fala de "warm days", a evidência é **um
   dia**. "Clima quente e seco" é generalização dos autores, não do dado. Sem inverno, sem anual.
2. **O domo não é calota na conta.** Pirâmide de quatro faces, base 5,32 m (p. 4). Área de telhado,
   fatores de forma e radiação são os da pirâmide; 37,09 °C vale para a aproximação.
3. **A radiação absorvida não é calculada aqui** — vem de [8], **ausente do corpus**. Erro lá,
   resultado herdado aqui.
4. **Coeficientes convectivos escolhidos por caso:** 3 / 4 / 6 W·m⁻²·K⁻¹ (pp. 3–8), justificados em
   palavras, sem sensibilidade.
5. **Direção do vento só qualitativa**, sem tabela por direção (§3).
6. **Sem validação experimental da rede térmica.** [6,7] validaram o escoamento, não a rede.
7. **O ganho de conforto não é quantificado.** "Helpful for human comfort" (p. 8) é a frase inteira.
8. **Não é cúpula geodésica:** casca contínua e homogênea, sem malha, junta ou ponte térmica.

---

## 6. O que esta ficha muda no corpus

- **É a fonte que impede a narrativa "domo é mais fresco".** No mesmo material, a vantagem na
  máxima é **0,21 °C**; o ganho apreciável (1,26 °C) vem da **telha vidrada**, isto é, da
  absortância 0,4 contra 0,8 — não da curvatura.
- **Estabelece que abertura piora a máxima, sempre.** 37,46 contra 37,09 °C com vento; 42,95
  contra 37,09 °C sem vento. Qualquer material do acervo que apresente abertura como estratégia de
  resfriamento precisa dizer que o argumento é **conforto**, não temperatura.
- **Cria o par conceitual desempenho/conforto que atravessa o corpus.** É a distinção que vai
  reaparecer em A05 González-Avilés (zonas de conforto) e que nenhuma ficha anterior separava.
- **Dá a única comparação controlada de forma no corpus:** mesmo edifício, mesmas propriedades,
  mesmo dia, mesma orientação; só a cobertura muda. É o desenho que as demais fontes de simulação
  não têm.
- **Delimita a lacuna de validação:** o corpus **não tem** medição de temperatura interior de domo
  real em clima quente e seco. Todas as fontes de desempenho térmico são simulação ou cálculo.
- **Dá o contraste histórico que o corpus precisa:** o texto resume cinco posições anteriores sobre
  **por que** o domo seria mais fresco — Bahadori (1998) [1], Konya [2], Mainstone [3] (perda maior
  por radiação refletida do solo e do céu), Olgyay [4] (menor radiação solar absorvida) e Tang [5],
  que **refutou** Bahadori e mostrou **maior** radiação solar e transferência de calor pelo domo
  (p. 2). O resultado deste artigo — ganho solar maior, IAT máxima praticamente igual — **não
  confirma** nem a tese de Bahadori nem a de Olgyay. É o registro de que a "sabedoria" do domo fresco
  nunca teve consenso e que a fonte mais citada do corpus (Bahadori) foi contestada antes de 2011.

**O que esta ficha NÃO autoriza escrever:** que o domo é significativamente mais frio que a
cobertura plana (a diferença é 0,21 °C num modelo simplificado); que abertura é boa para
resfriamento passivo (piora a máxima em todos os cenários); que o resultado vale para verão inteiro
ou outra localidade; que a telha vidrada "é melhor por ser cerâmica" (o mecanismo declarado é
absortância); que o número 37,09 °C é de um domo esférico real (é de uma pirâmide equivalente).

---

## 7. Fonte e integridade da extração

| item | valor |
|---|---|
| arquivo no pacote histórico | `_privado/fontes-documentais/DOM-HAB-R1/03_originais/A04-S1_Faghih_Bahadori_2011_WREC_Thermal_Performance_Domed_Roofs.pdf` |
| bytes | 1.577.108 |
| sha256 | `61b27a7550aaae51d2ce3b4b363c13e74dad27bee2074ec10c3d2fcefab87285` |
| páginas | 8 (pp. 1946–1953 do anais) |
| texto extraído | `sha256 7b99402215880883…`, **22.614 chars**, extração própria, página a página |
| leitura | **integral** — as 8 páginas |

**Marcas da extração, preservadas de propósito:**

- **As equações saem desmontadas.** O extrator devolve cada símbolo em linha própria
  (`h`, `V`, `=`, `2`, `38`, `.0`) sem a estrutura do layout original. As Eqs. 1–23 estão no
  arquivo, mas **ilegíveis como fórmula**. A ficha **não transcreve nenhuma equação**: os
  parâmetros usados foram lidos do texto corrido, onde a fonte os repete em palavras.
- **Caracteres de símbolo privado (PUA)** ocupam o lugar de glifos de fonte embutida: `\uf026`
  (16 ocorrências, no lugar de pontos de variável — `m`-, `q`-, `V`-barra), `\uf8fa`, `\uf8ef`,
  `\uf8fb`, `\uf8f9` (colchetes e chaves de equação). **Nenhuma afirmação desta ficha depende
  deles.**
- **Oito figuras legendadas (Figs. 1 a 8), nenhuma extraída como imagem.** As Figs. 1 e 2 (corte de
  um domo típico e modelo do domo de referência) e as Figs. 3–8 (geometria simplificada, redes
  térmicas e curvas de temperatura) existem no PDF, não no texto extraído. A ficha cita um gráfico
  **apenas** onde o texto repete o número em palavras; o perfil horário completo da IAT **não** está
  aqui e não deve ser reconstruído por leitura de imagem.
- **Uma linha de figura não foi extraída** (`Fig. 2`, o modelo do domo de referência, p. 2). O
  texto ao redor é contínuo e a figura é referenciada; a ficha **não descreve o que está na
  figura**.
- **Hifenização de fim de linha não ocorre** neste arquivo (0 ocorrências) — as linhas quebram em
  espaço, o que sugere fonte sem hifenização automática.
- **Ligaduras ﬁ/ﬂ ausentes:** o texto traz "significant", "flow" com caracteres separados; a
  extração **não** produziu ligadura combinada, ao contrário de A03-S1 e A05.
- **Uma anomalia de conteúdo:** na Tabela 1 (p. 6) as três linhas têm a mesma coluna "Wind
  Direction: South" e absortâncias 0,8 / 0,8 / 0,4, mas **não há linha para o cenário sem vento**,
  que aparece só no §5.3.1 (p. 7). A ficha registra a lacuna em vez de completar.
- **Referências citadas e não adquiridas** que o corpus deveria perseguir: **[8] Faghih &
  Bahadori, "Solar Radiation on Domed Roofs", Energy and Buildings 41 (2009) 1238–1245** — é a
  fonte dos dados de radiação absorvida usados aqui, **ausente do acervo**; [5] Tang, Meir & Etzion,
  Solar Energy 74 (2003) 273–286 — o artigo que **refutou** Bahadori [1] e que o próprio texto
  cita como discordância (p. 2).

## Declaração de estado

- **Não homologada.** `estado_documental: homologado-documentalmente`. Homologação é ato do soberano.
- **Leitura:** integral, 8/8 páginas.
- **Análise por unidade:** `unidades/A04-S1.unidades.json` — 7 unidades, **7 `PASS`**.
- **Nota de identificação:** este é o artigo **de congresso** (WREC 2011, novembro). Os mesmos
  autores publicaram o artigo de periódico *Energy and Buildings* 43(6):1254–1263, **junho de
  2011** — portanto **anterior** —, com o mesmo edifício de referência e o mesmo desenho. A ficha
  **não funde os dois**: os números aqui citados são os da versão de congresso, lida integralmente.
- **Não substitui** a ficha herdada em `09_fichas/`, que segue intacta no pacote original.
- **Proveniência:** a fonte é de terceiro e o binário **não acompanha o repositório** (`_privado/`
  é ignorada). Quem clona vê esta ficha e **não vê o PDF**: a verificação do `sha256` é
  `NÃO MEDIDO` fora da base local.
