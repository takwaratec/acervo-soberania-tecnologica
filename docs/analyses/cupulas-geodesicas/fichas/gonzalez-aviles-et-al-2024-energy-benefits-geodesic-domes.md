---
schema: ACERVO_FICHA_R1
ficha_id: FICHA_A05_Gonzalez_Aviles_2024_Energy_Benefits_Geodesic_Domes
titulo: "Energy Benefits of Tourist Accommodation Using Geodesic Domes"
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
eixo: CUPULAS-GEODESICAS
tipo_documental: ficha-cientifica
estado_documental: homologado-documentalmente
fonte_primaria: Buildings 14(2):505
identificador: 10.3390/buildings14020505
doi: 10.3390/buildings14020505
source_url: https://doi.org/10.3390/buildings14020505
autor: "Ángel Benigno González-Avilés; Carlos Pérez-Carramiñana; Antonio Galiano-Garrigós; María Isabel Pérez-Millán"
ano: 2024
origem_heranca: DOM-HAB-R1
origem_local: _privado/fontes-documentais/DOM-HAB-R1/03_originais/A05_Gonzalez-Aviles_2024_Energy_Benefits_Geodesic_Domes.pdf
origem_sha256: 00b2a2b2cf65de43d29ead3b0ecc302c9fdfbd27b281df8b28e9178ea6ac1163
origem_bytes: 2544346
data_revisao: 2026-11-30
texto_extraido_sha256: 79cba51884416e24510db85b0aa0fc6973b22323a46a115415cdb6ace6adbb73
texto_extraido_paginas: 27
texto_extraido_chars: 77328
extracao_propria: fitz 1.27.2.3, pagina a pagina, em 2026-11-30 — NAO herdada de 04_canonical
leitura: INTEGRAL — 27 paginas lidas
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
proveniencia: fonte integral no pacote historico DOM-HAB-R1, conferida por sha256 em 2026-11-30
mediada_por_terceiro: false
homologacao_automatica: false
---

# Energy Benefits of Tourist Accommodation Using Geodesic Domes

**Ángel Benigno González-Avilés; Carlos Pérez-Carramiñana; Antonio Galiano-Garrigós; María Isabel
Pérez-Millán** (2024) · Buildings 14(2):505 · recebido **06/12/2023**, aceito **18/01/2024**,
publicado **12/02/2024** · CC BY 4.0 · **27 páginas**

## O que este documento é

É o único documento do corpus que trata **cúpula geodésica de frequência declarada aplicada a
habitação** — e o faz por **simulação energética** (DesignBuilder v.7.0.1.006 sobre EnergyPlus
v.23.1.0; geometria gerada em Dynamo/Revit). O objeto é **glamping** no planalto de Múrcia, Espanha,
zona climática **BSh** (semiárido frio de Köppen): três unidades com **a mesma área ocupável de
77,2 m²** e **a mesma solução construtiva** — um bloco prismático de referência, um domo geodésico
único de 5 m de raio e dois domos menores (3 m e 4 m de raio) com usos separados (dia/noite).

Isso define o que se pode e o que **não** se pode extrair:

- **O que o documento faz com força:** compara **formas sob a mesma envoltória construtiva, mesma
  área, mesma orientação e mesmo clima**, com metragem por mês e por m² para iluminação, ocupação,
  ganho solar, aquecimento, refrigeração, carga latente e horas de desconforto. É o conjunto de
  dados mais desagregado do corpus.
- **O ponto que a ficha precisa declarar antes de qualquer número:** a mesma área ocupável é
  mantida nos três casos, **mas não a mesma altura livre** (3,5 m no bloco, 5 m no domo único, 4 e
  3 m nos domos do caso 3). A comparação **não isola forma de volume**: o domo único encerra
  225 m³ contra 270 m³ do bloco; o caso 3, 176,6 m³. Parte do que o artigo chama de vantagem da
  "geometria" é vantagem de **menos volume climatizado para a mesma área de piso**. A fonte só
  menciona isso de passagem ("it has to cool a smaller volume", p. 22) e **não decompõe** o efeito.
- **O que o documento faz com fraqueza:** **todos os resultados são simulação** sobre um modelo
  cujo envelope é genérico (OSB + celulose, U = 0,257 W/m²K). Não há medição em domo construído, não
  há incerteza, não há análise de sensibilidade dos parâmetros — e os próprios autores admitem que
  **as premissas de conforto não estão conclusivamente estabelecidas** (p. 22).

**Por que esta ficha existe no corpus:** porque é a fonte que **obriga a separar cada número do seu
denominador**. Os "52%" que circulam na literatura secundária não são domo contra bloco: são
**dois domos contra um domo**. E o número que a fonte usa para domo contra bloco é outro (83% de
volume, 21% de envelope, 29% de juntas) — grandezas **geométricas**, não energéticas.

---

## 1. Os três casos — geometria, área e o que fica constante

| parâmetro | caso 1 (referência) | caso 2 (domo) | caso 3 (dois domos) | página |
|---|---|---|---|---|
| forma | bloco prismático 10 × 7,72 × 3,5 m | hemisfério geodésico, r = 5 m | domos r = 3 m + r = 4 m | 6 |
| **frequência** | — | **IV 1/2** (Classe I) | IV 1/2 | 7, 10 |
| área ocupada | 77,2 m² | 77,2 m² (77,25) | 77,2 m² (27,81 + 49,44) | 6, 20 |
| **área de envelope** | **201,3 m²** | **154,11 m²** | 55,48 + 98,63 = 154,11 m² | 6, 20 |
| área em contato com o solo | 77,2 m² | 77,2 m² | 77,2 m² | 6 |
| altura livre | 3,5 m | 5 m | 4 m e 3 m | 6, 21 |
| **volume ocupado** | **270 m³** | **225 m³** | **176,6 m³** | 21 |
| arestas | — | **712** (freq. IV 1/2); 480 em outro trecho | — | 7, 20 |
| juntas (comprimento) | — | **716 m** | 1.001 m (429 + 572) | 21 |
| U da envoltória | **0,257** W/m²K | idêntica | idêntica | 16 |
| U do vidro | **1,761** W/m²K (ISO 15099/NFRC) | idêntica | idêntica | 16 |

**Leitura (`PASS`, com duas inconsistências internas registradas).** A comparação é limpa no
essencial: **mesma área, mesma envoltória, mesma orientação, sem divisórias internas** ("it was
decided to disregard the existence of interior partitions, in order to check for the volumetric
implication of the energy analysis", p. 6). O que muda é **forma e volume**.

Duas inconsistências da fonte, para registro e não para correção:

1. **Número de arestas:** a p. 7 diz que "Frequency IV 1/2 uses a greater number of edges (**712**)
   than frequencies III 5/12 (225) or III 7/12 (315)"; a p. 20 diz "The dome maintains its number of
   edges (**480**)". Duas contagens diferentes no mesmo artigo, para o mesmo domo. **A ficha não
   escolhe uma**: registra as duas e não usa nenhuma como dado.
2. **Dimensões do caso 3:** a p. 6 descreve "3 m radius … and another with a 4 m radius"; a p. 21
   fala em "a dome of 3 m **in height** and another of 4 m **in height**"; e a legenda da Figura 21
   (p. 20) fala em diâmetro. Raio, altura e diâmetro aparecem misturados. A ficha usa **raio**,
   como a seção de casos (p. 6).

---

## 2. O resultado que decide — e o denominador de cada número

### 2.1 Domo contra bloco: as grandezas que a fonte mede

| grandeza | caso 1 (bloco) | caso 2 (domo) | diferença | página | estatuto |
|---|---|---|---|---|---|
| envelope para a mesma área | 201,3 m² | **154,11 m²** | **21% menos** (declarado pela fonte) | 21 | **geometria** |
| volume ocupado | 270 m³ | **225 m³** | 17% menos (**derivado pela ficha**) | 21 | **geometria** |
| aquecimento sensível (anual) | **2.857,70** kWh | **2.157,46** kWh | 24% menos (**derivado pela ficha**) | 18 | simulação |
| refrigeração sensível (anual) | **−944,18** kWh | **−1.218,84** kWh | 29% mais (**derivado pela ficha**) | 18 | simulação |
| iluminação (anual) | 1.998,17 kWh | 2.025,19 kWh | 1,4% mais | 18 | simulação |
| ganho solar por janelas (anual) | **597,19** kWh | **2.006,02** kWh | **3,4× mais** | 18–19 | simulação |
| horas de desconforto, qualquer roupa | 3.517,34 h | **3.242,84 h** | **8% menos** | 19 | simulação |
| umidade relativa média anual | 53,15 % | 52,11 % | 1 p.p. menos | 19 | simulação |
| carga latente anual | 622,74 kWh | 631,15 kWh | 1,4% mais | 19 | simulação |

**Leitura (`PASS`) — o dado que a narrativa do artigo esconde.** O domo **ganha no aquecimento
(−24%) e perde na refrigeração (+29%)**. Isso não é detalhe: é a consequência direta do **ganho
solar 3,4 vezes maior**. Os autores dizem isso com clareza na p. 19: "the dome has a higher efficiency
in colder months, but its geometry reduces its efficiency in warmer months as it receives a larger
area of solar radiation". É uma **troca**, não uma vantagem líquida.

**O denominador dos 9%.** A fonte também afirma que "case study 2 (dome) invests **9% less** in zone
heating than case study 1 (reference block), due to the fact that the envelope behaves worse,
generating more energy losses per square metre overall", e o mesmo 9% para ventilação externa
(p. 16). A Tabela 3, porém, dá **24%** para aquecimento — calculado pela ficha como
(2.857,70 − 2.157,46)/2.857,70. Os dois coexistam sem conciliação declarada: 9% pode ser leitura por
m² de envelope, 24% o total. A fonte **não explicita**, e a ficha **não escolhe**: registra as duas e
usa a que tem tabela, marcando a diferença como derivada.

**A frase da própria fonte sobre o envelope do domo é contraintuitiva e vale transcrever:** o domo
tem **menos** área de envoltória (154,11 contra 201,3 m²) e, mesmo assim, "the envelope behaves
worse". A explicação que a fonte dá é "due to the fact that the envelope behaves worse, generating
more energy losses per square metre overall" — **perdas por m² maiores**, não por área total. Com
trocas de calor por m² maiores e menos m², o saldo de aquecimento sai menor (2.157 contra 2.858 kWh)
e o de refrigeração maior (−1.219 contra −944 kWh). A ficha preserva as duas metades: **menos
envelope, pior por metro quadrado**.

### 2.2 Os "52% e 24%" — o achado crítico da ficha

> "Case 3 requires **24%** less energy for lighting than case 2: 20,775 Wh/m² versus 27,060 Wh/m².
> Case 3 requires **52%** less energy consumption for cooling than case 2: 5215 Wh/m² vs. 10,025
> Wh/m²." — p. 21

> "It is confirmed that the use of differentiated day and night spaces in geodesic domes improves
> the energy performance by requiring **24% less energy for lighting and 52% less energy
> consumption for cooling**, compared to **other conventional examples** with the same surface
> area." — p. 23

| comparação | quem contra quem | valor | página |
|---|---|---|---|
| refrigeração, **caso 3 contra caso 2** | dois domos contra **um domo** | −52% | 21 |
| iluminação, **caso 3 contra caso 2** | dois domos contra **um domo** | −24% | 21 |
| ventilação externa, **caso 3 contra caso 2** | dois domos contra **um domo** | −36% (22.086 vs 34.293 Wh/m²) | 21 |
| consumo elétrico anual, caso 3 vs caso 2 | dois domos contra um domo | −14% (60.966 vs 70.534 Wh/m²) | 21 |

**Decisão: `REVISAR` — este é o erro de leitura que o corpus herdado cometeu.** As duas frases
existem no artigo, e a segunda (p. 23) **descreve a comparação errada**: chama "other conventional
examples with the same surface area" o que é, nos números, **caso 3 contra caso 2** — dois domos
contra um domo. O abstract (p. 1) repete a versão errada: "The results quantify an energy benefit of
52% for cooling consumption using the geodesic dome solution **compared to a traditional prismatic
solution**".

**O que a ficha proíbe:** citar 52% e 24% como vantagem do domo sobre o prisma. O que se pode
escrever: *52% e 24% são a diferença entre dois domos e um domo; a comparação domo contra bloco está
na Tabela 3 e dá +29% de refrigeração, não −52%.*

### 2.3 O que a fonte chama de "economia" e é volume

| afirmação | valor | grandeza real | página |
|---|---|---|---|
| "cases 2 and 3 reduce the interior volume by **83% and 65%**" | 83% / 65% | **volume** (denominador: mesma área ocupável) | 21, 23 |
| "a dome … implies a **saving of 17% in volume**" | 17% | volume (270 → 225 m³) | 21 |
| "4m represents a **22% savings in volume**" | 22% | volume (225 → 176,6 m³) | 21 |
| "allows for a **savings of 35% in volume** for the same occupied surface area" | 35% | **volume** | 22 |
| "**21% less envelope**" | 21% | área de envoltória | 21 |

**Decisão: `PASS` com ressalva.** Os 35% da conclusão (p. 22) são de **volume** — e o artigo às vezes
encurta para "savings" sem o substantivo. A ficha **sempre** escreve "de volume". O mesmo vale para
83% e 65%, que são volume — não energia. E há uma tensão aritmética dentro da própria fonte: 65% de
redução de volume para o caso 3 "com a mesma área" não é compatível com (270 − 176,6)/270 = 34,6%;
a ficha registra a discrepância e **não usa** 83%/65% como dado de energia.

### 2.4 A refrigeração: onde o domo não ganha

> "The values obtained from both analyses have a dispersion of less than **3%**, which indicates that
> the behaviour of both architectures is **similar** at coping with the cooling of the area." — p. 17

**Decisão: `PASS`.** Comparando caso 1 e caso 2 num dia desfavorável (15 de julho), a diferença de
temperatura é **menor que 3%**. O domo **não é mais fresco** que o bloco no resfriamento — é
**parecido**. A diferença que a fonte atribui ao domo ("advantage against solar radiation due to the
inclination of the faces", p. 17) é qualitativa e não vem acompanhada de número.

**Consequência direta:** a afirmação do abstract de que "the results show that the thermal performance
of the investigated DR is better than a FR" **não** aparece nos dados de refrigeração deste artigo —
aparece só no consumo anual de aquecimento, e é anulada pelo ganho solar no verão.

---

## 3. O ganho solar — a variável que decide o sinal

| mês | caso 1 (bloco) | caso 2 (domo) | razão | página |
|---|---|---|---|---|
| janeiro | **33,26** kWh | **135,27** kWh | 4,1× | 18, 22 |
| julho | **67,47** kWh | **207,68** kWh | 3,1× | 19, 22 |
| **ano** | **597,19** kWh | **2.006,02** kWh | 3,4× | 18 |

**Leitura (`PASS`).** O ganho solar por janelas do domo é **3,4 vezes maior** que o do bloco. Em
**janeiro** isso é **vantagem** (reduz aquecimento: 2.157 contra 2.858 kWh). Em **julho**, é
**desvantagem** (aumenta refrigeração: −1.218,84 contra −944,18 kWh). **Ganho solar não é consumo** —
o sinal depende da estação e de o sol entrar ou ser bloqueado. A fonte diz isso (p. 19: "makes it
necessary to protect the dome during the warm months"), e a ficha não pode citar 135 kWh como
"benefício" sem citar o sinal.

**Nota aritmética que a ficha faz e declara como sua:** a divisão de 33,26/135,27 dá 4,07; a fonte
escreve "**almost five times lower**" (p. 22). A ficha usa **4,1×**, não "cinco vezes".

**A mesma aritmética aplicada ao caso 2 contra o caso 1, no ano, e o que ela revela.** O domo tem
3,4 vezes o ganho solar do bloco (2.006,02 contra 597,19 kWh) e, no entanto, a refrigeração sensível
anual sobe apenas de 944,18 para 1.218,84 kWh — **29%** —, enquanto o aquecimento cai 24%. Ou seja: o
ganho solar adicional (+1.408,83 kWh) **não se converte integralmente** em carga de refrigeração. A
fonte não discute o destino dessa diferença (ventilação, inércia, abertura de janelas, sombreamento
das faces inclinadas) e a ficha **não estima**. Registra o fato: **ganho solar não é consumo**, e a
relação entre os dois depende de fatores que o artigo não decompõe.

---

## 4. As premissas que a fonte admite não estar estabelecidas

| parâmetro | valor | página |
|---|---|---|
| zona de conforto, bulbo seco | **20 a 24** °C | 22 |
| setpoint de aquecimento / refrigeração | 19 °C / 27 °C | 22 |
| limite da zona estendida no verão | **29** °C, UR 20 a 80% | 22 |
| com resfriamento por massa | **31** °C, UR 5 a 80% | 22 |
| umidade relativa de conforto | **20 a 80** % | 22 |
| atividade metabólica adotada | **1,1** met | 11 |
| zona climática (Köppen) | **BSh** | 6, 11 |
| média anual do ar | **≈18** °C (3 a 35 °C) | 12 |
| máxima de bulbo seco no ano | **33,7** °C (agosto); mínima **2** °C (janeiro) | 13 |
| horas anuais dentro da faixa de conforto | **988** h (**11,3%**) | 15 |
| horas ganhas por sombreamento de janelas | **1.345** h (**15,4%**) | 15–16 |
| horas ganhas por ganho solar direto de alta massa | **1.712** h (**19,5%**) | 16 |

**Decisão: `PASS` — e é a ressalva que o corpus precisa preservar.** Os autores escrevem, sobre as
premissas de conforto: "**neither of these premises have been conclusively established**" (p. 22).
Isso é a ressalva deles sobre o **próprio** modelo. Some-se a isso o fato de que **os setpoints
influenciam fortemente as horas de conforto** ("strongly influence the hours of comfort and
discomfort", p. 22) — ou seja, o resultado de desconforto é sensível a uma escolha, e a fonte não
faz sensibilidade.

---

## 5. Valores tipados — índice de tudo que a fonte afirma em número

| # | grandeza | valor | unidade | página | estatuto |
|---|---|---|---|---|---|
| 1 | área ocupada — os três casos | 77,2 | m² | 6 | declaração de projeto |
| 2 | envelope do bloco | 201,3 | m² | 6 | geometria |
| 3 | envelope do domo (caso 2) | 154,11 | m² | 6 | geometria |
| 4 | envelope dos dois domos (55,48 + 98,63) | 154,11 | m² | 20 | geometria |
| 5 | raio do domo (caso 2) | 5 | m | 6 | declaração de projeto |
| 6 | raio dos domos (caso 3) | 3 e 4 | m | 6 | declaração de projeto |
| 7 | área dos domos do caso 3 | 27,81 e 49,44 | m² | 20 | geometria |
| 8 | altura livre, caso 2 | 5 | m | 7 | declaração de projeto |
| 9 | frequência | IV 1/2 (Classe I) | — | 10 | **declaração de projeto** |
| 10 | arestas — freq. IV 1/2 (p. 7) | 712 | unidades | 7 | **conflito interno** |
| 11 | arestas — domo (p. 20) | 480 | unidades | 20 | **conflito interno** |
| 12 | arestas — freq. III 5/12 / III 7/12 | 225 / 315 | unidades | 7 | citação interna |
| 13 | comprimento de juntas, caso 2 | 716 | m | 21 | geometria |
| 14 | comprimento de juntas, caso 3 | 1.001 (429 + 572) | m | 21 | geometria |
| 15 | redução de juntas, caso 3 → caso 2 | 29 | % | 21 | geometria |
| 16 | U da envoltória | 0,257 | W/m²K | 16 | premissa |
| 17 | U do vidro | 1,761 | W/m²K | 16 | premissa |
| 18 | volume — bloco / caso 2 / caso 3 | 270 / 225 / 176,6 | m³ | 21 | geometria |
| 19 | redução de envelope, domo vs bloco | 21 | % | 21 | **geometria** |
| 20 | redução de volume, domo vs bloco | 17 | % | 21 | geometria |
| 21 | redução de volume, caso 3 vs caso 2 | 22 | % | 21 | geometria |
| 22 | redução de volume "com usos diferenciados" | 35 | % | 22 | geometria |
| 23 | redução de volume, casos 2 e 3 vs bloco | 83 / 65 | % | 21, 23 | geometria (ver §2.3) |
| 24 | aquecimento sensível anual — bloco / domo | 2.857,70 / 2.157,46 | kWh | 18 | **simulação** |
| 25 | refrigeração sensível anual — bloco / domo | −944,18 / −1.218,84 | kWh | 18 | **simulação** |
| 26 | iluminação anual — bloco / domo | 1.998,17 / 2.025,19 | kWh | 18 | simulação |
| 27 | ganho solar por janelas anual — bloco / domo | 597,19 / 2.006,02 | kWh | 18 | simulação |
| 28 | ganho solar, janeiro — bloco / domo | 33,26 / 135,27 | kWh | 18, 22 | simulação |
| 29 | ganho solar, julho — bloco / domo | 67,47 / 207,68 | kWh | 19, 22 | simulação |
| 30 | desconforto anual (qualquer roupa) — bloco / domo | 3.517,34 / 3.242,84 | h | 19 | simulação |
| 31 | UR média anual — bloco / domo | 53,15 / 52,11 | % | 19 | simulação |
| 32 | carga latente anual — bloco / domo | 622,74 / 631,15 | kWh | 19 | simulação |
| 33 | dispersão caso 1 × caso 2 no resfriamento | < 3 | % | 17 | **resultado de simulação** |
| 34 | iluminação, caso 3 vs caso 2 | 20.775 vs 27.060 (−24%) | Wh/m² | 21 | **simulação (domo vs domo)** |
| 35 | refrigeração, caso 3 vs caso 2 | 5.215 vs 10.025 (−52%) | Wh/m² | 21 | **simulação (domo vs domo)** |
| 36 | ventilação externa, caso 3 vs caso 2 | 22.086 vs 34.293 (−36%) | Wh/m² | 21 | simulação (domo vs domo) |
| 37 | consumo elétrico anual, caso 3 vs caso 2 | 60.966 / 70.534 (−14%) | Wh/m² | 21 | simulação (domo vs domo) |
| 38 | horas anuais em conforto na região | 988 (11,3%) | h | 15 | simulação climática |
| 39 | sombreamento de janelas | 15,4% (1.345 h) | % | 15 | simulação climática |
| 40 | zona de conforto, bulbo seco | 20–24 | °C | 22 | **premissa (não conclusiva, p. 22)** |
| 41 | limite verão, zona estendida | 29 (31 com massa) | °C | 22 | premissa |
| 42 | temperatura média anual da região | ≈18 (3 a 35) | °C | 12 | dado climático |
| 43 | máxima/mínima de bulbo seco do ano | 33,7 / 2 | °C | 13 | dado climático |

**26 dos 43 números são de simulação; 12 são de geometria; os demais são premissa ou dado
climático.** Nenhum é medição de campo. A coluna de estatuto é o que impede tratar "52%" (domo contra
domo) e "83%" (volume) como se fossem a mesma classe de resultado.

---

## 6. Limitações — o que este documento **não** pode sustentar

1. **Tudo é simulação, sobre envelope genérico.** OSB + celulose + OSB + tinta mineral, U = 0,257
   W/m²K (pp. 8, 16). Sem domo construído medido: os projetos da Ecoproyecta (p. 3) dão a
   localização, não o objeto de ensaio.
2. **Os 52% e 24% não comparam domo com bloco.** São caso 3 contra caso 2 (p. 21). O abstract (p. 1)
   e a conclusão (p. 23) os apresentam contra "solução prismática" / "outros exemplos convencionais":
   **a fonte se contradiz**, e a ficha segue os números, não a prosa.
3. **Um clima, uma orientação, uma envoltória.** BSh em Múrcia; "depending on the climate … solar
   control … will be of vital importance" (p. 19). Em clima frio o sinal do ganho solar se inverte.
4. **Sem incerteza e sem sensibilidade** de U, infiltração ou setpoint — e a fonte admite que os
   setpoints "strongly influence the hours of comfort and discomfort" (p. 22).
5. **Premissas de conforto não conclusivas, por declaração dos autores** (p. 22).
6. **Duas inconsistências internas não resolvidas:** arestas 712 (p. 7) contra 480 (p. 20);
   aquecimento −9% (p. 16) contra −24% (Tabela 3, p. 18). A ficha não concilia.
7. **Sem estrutura, vento ou sismo.** A capacidade portante "is not the aim of this research" (p. 21).
8. **Os softwares não interoperam**, por declaração dos autores (p. 23): "the associated parametric
   information is lost in the process" — aviso sobre a fidelidade do modelo.
9. **Não separa efeito de forma e de volume.** Caso 2 tem 225 m³ contra 270 m³ com a mesma área;
   parte da diferença é de volume aquecido, não de geometria. A fonte atribui tudo a "geometry".

---

## 7. O que esta ficha muda no corpus

- **É a única fonte de frequência declarada aplicada a habitação no corpus** — **frequência IV 1/2**
  (Classe I), com 5 m de raio, 5 m de altura livre, 77,2 m². Comparável com A01 Fuller, que declara
  frequência 16 como escolha de projeto. **"Cúpula geodésica" sem frequência não é objeto
  comparável** — e esta ficha é onde a regra fica concreta.
- **Corrige o erro de denominador que o corpus herdado cometeu.** 52% e 24% são **dois domos contra
  um domo**. Domo contra bloco, na Tabela 3, dá **+29% de refrigeração** — o oposto do sinal.
- **Separa três classes de número que a literatura secundária mistura:** geometria (21% de envelope,
  17%/35%/83%/65% de volume), simulação (kWh anuais por caso) e comparação domo-domo (Wh/m² por
  mês). Nenhuma das três é "economia de energia do domo contra a casa".
- **Documenta que o ganho solar é a variável que inverte o sinal sazonalmente** (3,4× mais ganho;
  vantagem no inverno, desvantagem no verão).
- **Dá o dado de volume ocupado com o denominador declarado** (mesma área ocupável), que é a base de
  qualquer comparação de "economia de material".

- **Dá ao corpus o contraste direto com A04 Faghih & Bahadori:** lá a vantagem do domo sobre a
  cobertura plana na máxima do dia é **0,21 °C**, e o ganho apreciável vem da **absortância**; aqui a
  vantagem, quando existe, vem do **ganho solar** e se **inverte** no verão. Duas fontes, dois
  mecanismos, e nenhuma delas sustenta "domo é mais fresco" como regra. É a razão pela qual o corpus
  precisa das duas fichas juntas e não de uma síntese de adjetivos.
- **Coloca a fonte ao lado de A04 Faghih & Bahadori sem fundir os números:** lá, a vantagem do domo
  sobre a cobertura plana na máxima do dia é **0,21 °C** e o ganho apreciável vem da **absortância**
  (telha vidrada); aqui, a vantagem — quando existe — vem do **ganho solar** e **se inverte** no
  verão. Duas fontes, dois mecanismos, nenhuma delas sustentando "domo é mais fresco" como regra.
- **Registra o que a fonte não decompõe:** forma × volume. O domo único climatiza 225 m³ contra 270
  m³ do bloco para a **mesma área de piso**; parte do resultado é de volume, não de curvatura. A
  decomposição não foi feita e a ficha a declara como lacuna de método, não como achado.

**O que esta ficha NÃO autoriza escrever:** que o domo geodésico economiza 52% de refrigeração
frente a uma casa prismática; que o domo é mais fresco no verão (a dispersão é <3% em relação ao
bloco, e a refrigeração simulada é **29% maior**); que 83% e 65% são energia (são volume); que o
resultado vale para outro clima; que o domo é mais eficiente em geral (ganha no aquecimento, perde
na refrigeração, empata no resfriamento); que há medição em campo (não há).

---

## 8. Fonte e integridade da extração

| item | valor |
|---|---|
| arquivo no pacote histórico | `_privado/fontes-documentais/DOM-HAB-R1/03_originais/A05_Gonzalez-Aviles_2024_Energy_Benefits_Geodesic_Domes.pdf` |
| bytes | 2.544.346 |
| sha256 | `00b2a2b2cf65de43d29ead3b0ecc302c9fdfbd27b281df8b28e9178ea6ac1163` |
| páginas | 27 |
| texto extraído | `sha256 79cba51884416e24…`, **77.328 chars**, extração própria, página a página |
| leitura | **integral** — as 27 páginas |

**Marcas da extração, preservadas de propósito:**

- **Vinte e duas figuras legendadas (Figuras 1 a 22), nenhuma extraída como imagem.** É a razão de
  as pp. 4, 12, 13 e 17 trazerem entre 618 e 1.470 caracteres: são pranchas. A Tabela 3 (pp. 18–19)
  é a exceção — é tabela e **foi** extraída, com as quebras de coluna abaixo. Todos os números desta
  ficha vêm de **tabela ou de texto**, nenhum de leitura de gráfico; a ficha **não descreve** o que
  só existe na imagem.
- **A Tabela 3 sai desmontada por quebra de coluna.** Os valores anuais negativos chegam partidos
  (`−296.3` / `7`, `−395.5` / `9`, `−1218.8` / `4`) e tiveram de ser relidos como **−296,37**,
  **−395,59**, **−1218,84**. A releitura é conferível pela soma dos doze meses; a ficha declara que
  **reconstruiu a célula**, não que copiou.
- **A Tabela 3 tem um segundo efeito de quebra de coluna:** os valores saem divididos também em número
  e decimal, e o total anual reproduz a soma dos doze meses (caso 1: **−944,18** kWh; caso 2:
  **−1.218,84** kWh), o que confirma a releitura. Registrado como marca de extração.
- **Hifenização de fim de linha preservada** em 119 pontos (`geomet-rical`, `com-pleta`,
  `exis-tence`). Citado como está.
- **Nove ocorrências de `?`** no arquivo, **todas em URL** (`?ad_source`, `?oq`, `?source`) —
  não são ligaduras perdidas. **Nenhuma ligadura ﬁ/ﬂ foi extraída como `?`** neste arquivo.
- **Erro tipográfico da fonte:** "33,7**v**°C" (p. 13) — o `v` é resíduo de compilação LaTeX. A
  ficha usa **33,7 °C** e registra.
- **Referências citadas e não adquiridas** que o corpus deveria perseguir: **[42] Soares & Arruda
  (2016)** — é a fonte dos "30% em materiais e 50% em energia de aquecimento" que o artigo cita na
  p. 5 e chama de "estimativa"; **[57] Soares & Arruda (2020)** — a fonte dos "30% de materiais e
  50% de energia" contra alvenaria convencional (p. 6); **[46] CORE, estudo paramétrico de cúpulas
  de barras** — citado para o efeito de altura relativa. **Nenhuma das três está no acervo**, e as
  duas primeiras são as que dão ao artigo a moldura de "economia de 50%" que o texto repete.

## Declaração de estado

- **Não homologada.** `estado_documental: homologado-documentalmente`. Homologação é ato do soberano.
- **Leitura:** integral, 27/27 páginas.
- **Análise por unidade:** `unidades/A05.unidades.json` — 9 unidades, **9 `PASS`**. As decisões de
  unidade e as desta ficha coincidem na separação domo-domo × domo-bloco, no 35% de volume e no
  sinal do ganho solar.
- **Não substitui** a ficha herdada em `09_fichas/`, que segue intacta no pacote original.
- **Proveniência:** a fonte é de terceiro e o binário **não acompanha o repositório** (`_privado/`
  é ignorada). Quem clona vê esta ficha e **não vê o PDF**: a verificação do `sha256` é
  `NÃO MEDIDO` fora da base local.
