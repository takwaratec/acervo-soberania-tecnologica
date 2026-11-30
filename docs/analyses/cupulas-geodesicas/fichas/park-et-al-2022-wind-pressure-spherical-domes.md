---
schema: ACERVO_FICHA_R1
ficha_id: FICHA_A03-S1_Park_2022_Wind_Pressure_Spherical_Domes
titulo: "Wind Pressure Characteristics Based on the Rise–Span Ratio of Spherical Domes with Openings on the Roof"
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
eixo: CUPULAS-GEODESICAS
tipo_documental: ficha-cientifica
estado_documental: homologado-documentalmente
fonte_primaria: Buildings 12(5):576
identificador: 10.3390/buildings12050576
doi: 10.3390/buildings12050576
source_url: https://doi.org/10.3390/buildings12050576
autor: "Min Jae Park; Sung Won Yoon; Yong Chul Kim; Dong Jin Cheon"
ano: 2022
origem_heranca: DOM-HAB-R1
origem_local: _privado/fontes-documentais/DOM-HAB-R1/03_originais/A03-S1_Park_2022_Wind_Pressure_Spherical_Domes.pdf
origem_sha256: cb8fcd20809d9ac75ab9d4cc8226b8575e103505b049a608b5a0d5aa145fbd5b
origem_bytes: 9760777
data_revisao: 2026-11-30
texto_extraido_sha256: fe2920c02f3e103f37f92469bdcb28ecdaff99be7de4792c61c40766a3f6d93d
texto_extraido_paginas: 19
texto_extraido_chars: 82814
extracao_propria: fitz 1.27.2.3, pagina a pagina, em 2026-11-30 — NAO herdada de 04_canonical
leitura: INTEGRAL — 19 paginas lidas
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
proveniencia: fonte integral no pacote historico DOM-HAB-R1, conferida por sha256 em 2026-11-30
mediada_por_terceiro: false
homologacao_automatica: false
---

# Wind Pressure Characteristics Based on the Rise–Span Ratio of Spherical Domes with Openings on the Roof

**Min Jae Park; Sung Won Yoon; Yong Chul Kim; Dong Jin Cheon** (2022) · Buildings 12(5):576 ·
recebido **24/03/2022**, aceito **27/04/2022**, publicado **29/04/2022** · CC BY 4.0 · **19 páginas**

## O que este documento é

Não é um estudo de cúpula geodésica. É um **ensaio de túnel de vento em modelo reduzido de domo
esférico liso com abertura central no topo**, escalado em 1/150, com eixo de variação no **f/D
(rise–span)** e no **H/D (altura de parede / vão)**. O modelo simula um **domo retrátil** — a
abertura não é furo de ventilação, é o vão de um teto que abre — e o objetivo declarado é propor
**coeficiente de pico de pressão líquida para dimensionamento de revestimento (cladding)**.

Isso define o que se pode e o que **não** se pode extrair:

- **O que o documento faz com força:** mede pressão em 20 tomadas com protocolo declarado
  (escala, velocidade, tempo de amostragem, número de amostras, correção de bloqueio) e entrega
  **números de pico com região geométrica definida**. É o único ensaio de túnel de vento do
  corpus, e o único que publica coeficiente para dimensionamento.
- **O que o documento faz com fraqueza:** é um **único modelo**, com **um único f/D = 0,05** (o
  f/D = 0,10 vem de artigo anterior do mesmo grupo), superfície lisa, sem densidade de
  ocupação — não há malha geodésica, não há barras, não há juntas, não há permeabilidade. E não
  há **nenhum** intervalo de confiança declarado.

**Por que esta ficha existe no corpus:** porque é a fonte que impede escrever "domo é mais
resistente ao vento". O que a fonte permite escrever é: **num domo esférico liso com 50% de
abertura central e f/D = 0,05, o pico negativo líquido no barlavento chega a −2,5** — e esse
número **ultrapassa o que a norma japonesa (AIJ-RLB 2015) prescreve para domo fechado**, que é o
que os autores usam como comparação.

---

## 1. O objeto medido — geometria, escala e abertura

| parâmetro | valor da fonte | unidade | página |
|---|---|---|---|
| escala de comprimento | **1/150** | — | 2, 4 |
| escala de velocidade | **1/3** | — | 4 |
| escala de tempo | **1/50** | — | 4 |
| vão D do modelo | **0,4** (60 em escala real) | m | 2–3 |
| flecha f do modelo | **0,02** (3 em escala real) | m | 2–3 |
| altura de parede H do modelo | **0,04 a 0,20** (6 a 30 em escala real) | m | 2–3 |
| f/D | **0,05** (fixo) | adimensional | 2–3 |
| H/D | **0,1 / 0,2 / 0,3 / 0,4 / 0,5** | adimensional | 3 |
| diâmetro do vão aberto | **0,2** | m | 3 |
| **razão de abertura** | **50** | % | 3 |
| tomadas de pressão | **20** (10 externas + 10 internas, uma linha) | unidades | 3 |
| direções de vento ensaiadas | **7** (0° a 180°, passo 30°) | direções | 3 |

**Leitura (`PASS`, declaração de projeto).** O modelo é **raso**: f/D = 0,05 significa flecha igual
a 5% do vão — uma calota de 60 m de diâmetro com 3 m de flecha em escala real. Isso está na faixa
que os autores chamam de "low span–rise ratios" e é **explicitamente fora** da faixa dos domos
construídos que eles próprios tabulam (0 a 0,2, com f/D típico de 0,06 a 0,18). Ver §5, limite 1.

**A Tabela 1 da fonte** (p. 2) lista oito domos retráteis construídos e seus f/D, adaptada de Lee
[14]: BC Place Stadium 0,06; Oita Big Eye Stadium 0,18; Nantong Stadium 0,08; National Stadium
0,09; Plaza De Toros Moralzarzal 0,10; Cowboy Stadium 0,14; Commerzbank Arena 0,00; University of
Phoenix Dome 0,14. **Consequência para o corpus:** f/D = 0,05 não é caso construído — é **extensão
para baixo** de uma série, escolhida porque o estudo anterior do grupo usou 0,10.

---

## 2. O protocolo — o que foi medido e como

| item | valor | página |
|---|---|---|
| túnel | camada limite, 2,2 m × 1,8 m, Tokyo Polytechnic University | 4 |
| perfil de aproximação | AIJ-RLB [16], topografia urbana, **α = 0,21** | 4 |
| velocidade média de referência | **7,8** m/s (no topo do modelo com H/D = 0,5) | 4 |
| intensidade de turbulência | **19,1** % | 4 |
| duração de cada registro | **12** s, equivalente a **10** min reais | 4–5 |
| amostras por condição | **10** | 4–5 |
| frequência de aquisição | **1000** Hz, filtro passa-baixa **300** Hz | 4 |
| média móvel | **1** s real (0,02 s no túnel, 20 pontos) | 4 |
| bloqueio máximo | **2,0** % — "data correction was unnecessary" | 4 |
| Reynolds (U·D/υ) | **1,8 × 10⁵ a 2,2 × 10⁵** | 5 |
| critério de Reynolds | acima de 1,0 × 10⁵ a separação fica estável [3] | 5 |

**Leitura (`PASS`).** O protocolo é completo e conferível: escala, velocidade, tempo, filtro,
bloqueio e Reynolds estão todos declarados. O ponto que a ficha **preserva como limite** é o
**n = 10**: a fonte usa "mean of the 10 samples" como valor de pico, e **não declara desvio, não
declara intervalo de confiança, não declara fator de pico**. Os coeficientes das Tabelas 8 e 9 são
a média de 10 máximos, não um fractil.

---

## 3. O resultado que decide — pressão de pico no barlavento e o que a norma não cobre

### 3.1 Os números medidos (H/D = 0,5, linha L1 = barlavento)

Os valores de pressão são **módulos** (valores absolutos de coeficiente negativo), como a fonte os
apresenta; `abs(Cpe)` = módulo do coeficiente externo, `abs(Cpi)` = módulo do interno.

| grandeza | valor absoluto | posição | página | estatuto |
|---|---|---|---|---|
| abs(Cpe,mean) no bordo do telhado (parede) | **1,5** | raio normalizado = 1, L1 | 7 | **medido** |
| abs(Cpe,mean) estável para raio < 0,55 (reatamento) | sem valor declarado | raio < 0,55 | 7 | medido, sem número |
| abs(Cpe,mean) no bordo da abertura (L7) | **0,6** — 2,3× menor que L1 | raio normalizado = 0,5 | 7 | **medido** |
| **abs(Cpe,min) máximo** (pico negativo externo) | **2,8** | raio normalizado ≈ 0,95, L1 | 7 | **medido** |
| abs(Cpi,mean) no barlavento e no centro | **semelhante** às do lado externo correspondente | L1 e L4 | 6 | medido, sem número |
| abs(Cpi,mean) no sotavento — magnitudes e variação | **semelhantes** às do externo (separação atinge o lado interno) | L7 | 6 | medido, sem número |
| abs(Cpi,min) máximo (L7) | **1,7** | raio normalizado = 0,5 | 7 | **medido** |
| abs(Cpe,min) máximo (L7) | **1,6** | raio normalizado = 0,5 | 7 | **medido** |
| Cpn,min e Cpn,max em L7 | **1,2** (ambos) | raio normalizado = 0,5 | 10 | **medido** |
| Cpn,max em L7 (H/D = 0,1) | **0,3** | raio normalizado = 1 | 8 | **medido** |

**Leitura (`PASS`).** O mecanismo descrito na fonte, e que vale transcrever: no barlavento a
pressão **negativa domina** por separação no bordo; **quanto menor o f/D, maior a distância de
reatamento e maior o vórtice**, o que **aumenta o pico negativo e reduz o pico positivo** (pp. 2,
11, 18, conclusão 4). O caso mais crítico de pressão positiva é o de **menor** H/D (0,1), e não o
maior — a fonte diz que "the effects of the positive pressure on the entire region significantly
decreased when H/D was greater than 0.3" (p. 7).

### 3.2 O coeficiente proposto e a comparação com a norma

| região | Cpn,min (H/D 0,1 → 0,5) | Cpn,max (H/D 0,1 → 0,5) | página |
|---|---|---|---|
| **Ra** (barlavento, raio ≤ 0,6) | −2,2 / −2,5 / −2,5 / −2,5 / −2,3 | 0,7 (só H/D = 0,1 declarado) | 17–18 |
| **Rb** (sotavento, raio > 0,6) | −1,2 (só H/D = 0,1 declarado) | 1,2 (só H/D = 0,1 declarado) | 17–18 |
| AIJ-RLB 2015, Ra / Rb / Rc (domo **fechado**, f/D = 0,05, H/D = 0,25) | −4,8 / −2,7 / −1,3 | 1,3 / 0,4 / 0,1 | 16 |
| proposta anterior para f/D = 0,10 [13], Ra / Rb | −2,0 a −2,4 / −1,8 a −2,3 | 1,4 a 1,0 / 1,1 a 1,0 | 16 |

**Leitura (`PASS`, com ressalva de leitura da tabela).** A tabela de proposta (Tabela 8, p. 17) e
a de proposta de pico positivo (Tabela 9, p. 18) têm **células vazias**: a fonte declara um único
valor por região quando "the effect of the H/D change was insignificant", mas **não repete o valor
em cada linha**. Portanto: a região Rb do negativo e as duas regiões do positivo têm **um** valor,
não cinco. Escrever "−2,5 para todos os H/D em Ra e Rb" seria ler a tabela por linha, que é o que
a fonte não fez. A ficha registra a leitura correta: **Ra negativo varia com H/D; Rb negativo e
todo o positivo são valores únicos**.

**E o achado que a conclusão da fonte afirma (p. 18, item 5):** o pico negativo líquido **excedeu
o valor proposto no barlavento**, e "both the negative and positive peak net pressure coefficients
exceeded the AIJ-RLB and proposed values in the leeward region". Ou seja: **aplicar a norma de domo
fechado a um domo com 50% de abertura central pode subestimar a carga de revestimento.**

#### 3.2.1 O erro do próprio artigo — e por que ele não derruba o achado

O artigo escreve **`f/D = 0.5`** em **três** passagens (pp. 13, 14 e 18), sempre no mesmo parágrafo
que trata das duas inclinações estudadas. **Esse valor não existe no desenho experimental:** o estudo
inteiro compara **f/D = 0,05** e **f/D = 0,10** — são **mais de 130 ocorrências** de 0,05 e de 0,10
contra **três** de 0,5, e a própria conclusão 5 (p. 18) fecha assim:

> "The experimental results when **f/D = 0.05** was compared with the peak net pressure coefficient
> values proposed in the AIJ-RLB and in previous studies…"

**Conta da curadoria, declarada como conta da curadoria:** a única leitura que preserva a coerência
interna da frase é **0,05**. Em 0,10 o texto da mesma página diz que **só a faixa de diâmetro
normalizado 0,85–1** foi influenciada pela pressão positiva — o oposto de "the whole surface". Ou seja:
**em 0,05 a afirmação "todo o telhado sob pressão positiva" é consistente com o resto do artigo; em 0,10
ela se contradiz.**

**Portanto o número `0.5` é NÃO RECUPERÁVEL e esta ficha não o cita.** O que a unidade sustenta, e o que
a ficha usa, são três coisas que o erro não contamina:

1. **Em f/D = 0,05 o telhado inteiro fica sob pressão positiva** por recuperação de pressão (p. 13–14) —
   resultado qualitativo de um dos dois casos efetivamente medidos.
2. **Com f/D = 0,10, só a faixa de diâmetro normalizado 0,85–1** (p. 14) — a diferença entre as duas
   inclinações é a substância, e está declarada.
3. **Os coeficientes de pico MEDIDOS excedem os valores da AIJ-RLB** no barlavento e no sotavento para
   f/D = 0,05 (conclusão 5, p. 18) — e este é, para o corpus, **o achado mais forte do artigo**: a norma
   que se usa para dimensionar revestimento de domo **subestima** a carga quando o domo tem abertura.

### 3.3 Por que o pico negativo **cai** no líquido — e por que isso não protege o revestimento

| grandeza | valor (absoluto) | página | estatuto |
|---|---|---|---|
| abs(Cpe,min) no barlavento (H/D = 0,5) | **2,8** | 7 | **medido** |
| abs(Cpn,min) proposto para a mesma região (Ra, H/D = 0,5) | **2,3** | 17 | **proposta** |
| redução do pico negativo ao passar de externo para líquido (ficha) | **≈ 18%** | — | **derivada pela ficha** |

**Leitura (`PASS`) com ressalva de escopo.** O mecanismo que a fonte descreve (p. 9) é de
**cancelamento**: "a negative mean pressure was observed in the case involving the internal roof
surface, suggesting that the actions of internal pressure on the roof were **opposite to those of the
negative external pressures**. In this case, the negative net pressure on the roof could be **reduced
by offsetting** the internal and external pressures."

**Consequência que a ficha explicitamente separa do desempenho estrutural:** o pico **líquido** ser
menor que o **externo** não significa que o revestimento esteja mais protegido. A **fixação** do
painel de cobertura trabalha contra o externo, e a **pele** contra o líquido. São duas verificações
distintas, e a fonte só publica coeficiente de projeto para o líquido (Tabelas 8 e 9). Um painel
dimensionado pela pele com 2,3 pode estar subdimensionado na fixação, que vê 2,8. **Nenhuma das duas
é medição de carga atuante** — ambas são coeficientes adimensionais a multiplicar pela pressão
dinâmica de projeto.

### 3.4 A distinção que a ficha herdada não podia ter

| observação | o que a fonte diz | página |
|---|---|---|
| pressão **média** interna, f/D 0,05 vs 0,10 | abs(Cpi) ligeiramente **menor** em 0,05; relação declarada **"insigniﬁcant"** | 11 |
| pico negativo **externo**, bordo da abertura | 0,10 **maior** que 0,05 | 12 |
| pico negativo **interno**, bordo da abertura | **semelhante nos dois casos** | 12 |
| pico positivo **externo** | 0,10 **maior** que 0,05 ("owing to the effect of the roof rise") | 12 |

**Decisão: `PASS` — e esta é a unidade que restringe o que a ficha pode afirmar.** O efeito do f/D
aparece no **externo** e **não** aparece no **interno**. A explicação que a fonte dá é "because the
roof had a different shape" (p. 12). A consequência: **"f/D afeta a pressão de pico" é afirmação
mais forte que a fonte num sentido e mais fraca noutro** — afeta o pico externo, não o interno. E
a razão de o interno não variar é a própria abertura: com 50% de abertura central, a pressão
interna fica dominada pela pressão negativa que entra pelo furo, e não pela forma da casca.

---

## 4. Valores tipados — índice de tudo que a fonte afirma em número

| # | grandeza | valor | unidade | página | estatuto |
|---|---|---|---|---|---|
| 1 | escala de comprimento | 1/150 | — | 2 | declaração de método |
| 2 | escala de velocidade | 1/3 | — | 4 | declaração de método |
| 3 | escala de tempo | 1/50 | — | 4 | declaração de método |
| 4 | vão do modelo (real) | 0,4 (60) | m | 2 | declaração de projeto |
| 5 | flecha do modelo (real) | 0,02 (3) | m | 2 | declaração de projeto |
| 6 | altura de parede (real) | 0,04–0,20 (6–30) | m | 2 | declaração de projeto |
| 7 | f/D do estudo | 0,05 | adimensional | 2 | declaração de projeto |
| 8 | f/D do estudo anterior comparado | 0,10 | adimensional | 2 | declaração de projeto |
| 9 | faixa de f/D de domos construídos | 0–0,2 | adimensional | 2 | **citação de literatura** [14,15] |
| 10 | f/D de domos retráteis tabelados | 0,00 a 0,18 | adimensional | 2 | citação de literatura [14] |
| 11 | razão de abertura | 50 | % | 3 | declaração de projeto |
| 12 | α do perfil de aproximação | 0,21 | adimensional | 4 | declaração de método |
| 13 | velocidade média de referência | 7,8 | m/s | 4 | **medido** |
| 14 | intensidade de turbulência | 19,1 | % | 4 | medido |
| 15 | duração do registro | 12 (≡ 10 min real) | s | 4 | declaração de método |
| 16 | amostras por condição | 10 | unidades | 4 | declaração de método |
| 17 | frequência de aquisição | 1000 | Hz | 4 | declaração de método |
| 18 | filtro passa-baixa | 300 | Hz | 4 | declaração de método |
| 19 | bloqueio máximo | 2,0 | % | 4 | medido |
| 20 | Reynolds | 1,8–2,2 × 10⁵ | — | 5 | calculado |
| 21 | abs(Cpe,mean) no bordo, L1 | 1,5 | adimensional | 7 | **medido** |
| 22 | abs(Cpe,mean) no bordo da abertura, L7 | 0,6 | adimensional | 7 | medido |
| 23 | razão L1/L7 no bordo | 2,3 | vez | 7 | medido (derivado na fonte) |
| 24 | **abs(Cpe,min) máximo** | **2,8** | adimensional | 7 | **medido** |
| 25 | abs(Cpi,min) máximo, L7 | 1,7 | adimensional | 7 | medido |
| 26 | abs(Cpe,min) máximo, L7 | 1,6 | adimensional | 7 | medido |
| 27 | Cpn,min = Cpn,max, L7 | 1,2 | adimensional | 10 | medido |
| 28 | Cpn,max, L7, H/D = 0,1 | 0,3 | adimensional | 8 | medido |
| 29 | Cpn,min proposto, Ra | −2,2 / −2,5 / −2,5 / −2,5 / −2,3 | adimensional | 17 | **proposta** |
| 30 | Cpn,min proposto, Rb | −1,2 | adimensional | 17 | proposta |
| 31 | Cpn,max proposto, Ra | 0,7 (H/D = 0,1) | adimensional | 18 | proposta |
| 32 | Cpn,max proposto, Rb | 1,2 (H/D = 0,1) | adimensional | 18 | proposta |
| 33 | AIJ-RLB Cpn,min, Ra/Rb/Rc | −4,8 / −2,7 / −1,3 | adimensional | 16 | norma, reproduzida |
| 34 | AIJ-RLB Cpn,max, Ra/Rb/Rc | 1,3 / 0,4 / 0,1 | adimensional | 16 | norma, reproduzida |
| 35 | Cpi assumido no cálculo do AIJ-RLB | 0 e −0,5 | adimensional | 15 | premissa |
| 36 | fronteira das regiões Ra/Rb | raio 0,6 | adimensional | 17 | declaração de método |

**Nenhum destes números é intervalo de confiança.** São médias de 10 amostras ou propostas
derivadas delas. A distinção entre "medido" e "proposta" na coluna de estatuto é a diferença entre
o que o túnel devolveu e o que os autores decidiram publicar como coeficiente de projeto.

**O que falta na tabela e é tão importante quanto ela, declarado como ausência:** a Tabela 3 da
fonte declara "**10 min sample number: 10**" (p. 4), mas **não declara** — nem no texto, nem em
tabela — o **desvio-padrão** das 10 amostras e o **fator de pico** (razão entre máximo e média)
usado para obter os coeficientes de pico. A ausência é **verificada por busca no texto extraído**:
"standard deviation" ocorre **0 vezes**, "confidence interval" **0 vezes**, "coefficient of
variation" **0 vezes**; "peak factor" ocorre **1 vez**, e apenas no título de uma referência
citada (Lo [23], p. 19), não no corpo. Para projeto de revestimento num domo aberto, é exatamente
o que falta.

---

## 5. Limitações — o que este documento **não** pode sustentar

1. **Não é cúpula geodésica.** O modelo é casca esférica lisa e contínua. Não há malha de barras,
   nós, painéis desiguais nem rugosidade de junta. **Nenhum número desta ficha transfere para um
   domo geodésico de frequência IV** — a rugosidade superficial é, aliás, o que Letchford e Sarkar
   [2] mediram como redutor de sucção no ápice (p. 1).
2. **A condição ensaiada é uma abertura extrema:** 50% do vão aberto no centro. A conclusão existe
   para esta abertura, não para aberturas menores ou fora de centro: "a peak net pressure
   coefﬁcient … for an open dome roof with a rise–span ratio of 0.05" (p. 1).
3. **f/D = 0,05 está fora da faixa construída** (0 a 0,2, p. 2). Calota de 60 m com 3 m de flecha.
   Comparar com hemisfério é erro de escopo.
4. **n = 10, sem desvio e sem intervalo.** Os "picos" são médias de 10 máximos de 10 minutos; não
   há fractil, fator de pico nem dispersão declarada. Para confiabilidade de projeto é
   insuficiente — e a fonte não afirma o contrário.
5. **Um túnel, um modelo, um grupo.** Os autores têm duas afiliações coreanas e uma japonesa, e o
   f/D = 0,10 de comparação vem de artigo anterior do mesmo grupo (Cheon et al. [13]). Sem
   replicação independente.
6. **Direção de vento só até 180°**, por simetria declarada e citando literatura anterior. A
   simetria é premissa, não medição própria em todos os ângulos.
7. **Mede pressão, não resistência.** Sem carga, deslocamento, colapso ou dano. A afirmação de que
   danos de revestimento ocorrem em domos abertos vem de Cheon et al. [7], citada na introdução
   (p. 2), não de ensaio deste artigo.
8. **Sem entorno real e sem interferência entre edificações.** Um modelo isolado, perfil urbano
   genérico, sem obstrução a montante.

---

## 6. O que esta ficha muda no corpus

- **É o único ensaio de vento do corpus, e o único que publica coeficiente de projeto.** A fonte
  não é cúpula geodésica, mas é o que existe de medição de pressão no acervo. As demais fichas
  (A01 Fuller, A02 South, A05 González-Avilés, A06 Velasco-Vega) tratam vento como premissa ou
  como afirmação de autor. Esta mede.
- **Estabelece o vocabulário de pico que o corpus precisa:** Cpe, Cpi, Cpn, pico negativo e
  positivo, barlavento e sotavento, com definição operacional explícita (média dos máximos de 10
  amostras, p. 13) e com a fronteira de região em raio 0,6 (p. 17).
- **Separa o que o f/D move e o que não move:** o externo sim, o interno não. Qualquer ficha que
  use "f/D controla a pressão" precisa dizer em qual superfície.
- **Documenta que a norma de domo fechado pode subestimar** um domo com 50% de abertura — é o
  achado de projeto que sustenta a necessidade de estudar abertura separadamente.
- **Delimita a lacuna do corpus:** não há, no acervo, ensaio de vento em **domo geodésico** — só
  em casca lisa. Isso deve aparecer como lacuna declarada, não como transferência.
- **Dá ao corpus o primeiro par de coeficientes de pico que atravessa duas verificações:** a fonte
  diz explicitamente que o pico líquido **difere** do externo (p. 9) e que o coeficiente proposto é
  para **cladding** (p. 17). É a distinção que permite, adiante, comparar com A01 Fuller (cuja
  patente só afirma vento resistido, sem coeficiente) sem fundir as grandezas.
- **Registra que a série do grupo é incompleta no acervo:** o ponto f/D = 0,10, que é o par de
  comparação de todo o §4, está em Cheon et al. [13], **fora** do corpus. Sem ele, os números de
  f/D = 0,05 desta ficha ficam sem referência interna.

**O que esta ficha NÃO autoriza escrever:** que domos geodésicos resistem ao vento X; que o
coeficiente −2,5 vale para qualquer domo aberto; que o domo é mais ou menos seguro que o prisma
(esta fonte não compara com prisma); que o resultado vale para f/D acima de 0,05 ou abertura
diferente de 50%; que há confiabilidade estatística no pico (n = 10, sem dispersão declarada).

---

## 7. Fonte e integridade da extração

| item | valor |
|---|---|
| arquivo no pacote histórico | `_privado/fontes-documentais/DOM-HAB-R1/03_originais/A03-S1_Park_2022_Wind_Pressure_Spherical_Domes.pdf` |
| bytes | 9.760.777 |
| sha256 | `cb8fcd20809d9ac75ab9d4cc8226b8575e103505b049a608b5a0d5aa145fbd5b` |
| páginas | 19 |
| texto extraído | `sha256 fe2920c02f3e103f…`, **82.814 chars**, extração própria, página a página |
| leitura | **integral** — as 19 páginas |

**Marcas da extração, preservadas de propósito:**

- **A extração herdada de `04_canonical/A03-S1.canonical.txt` perdeu cerca de 41% do documento**
  (48.864 chars contra 82.814), com perdas de 2.400 a 4.200 caracteres nas páginas 3, 8, 10, 13 e
  15. **As 19 páginas existem nas duas** — a perda não aparece na contagem de páginas. Esta ficha
  é escrita sobre a extração própria, cujo `sha256` foi conferido contra o JSON de unidades
  semânticas.
- **As fontes são duplicadas no PDF:** cada página de texto tem uma versão `FOR PEER REVIEW` com
  texto cortado à direita (por exemplo, `pres-` / `ar` / `o` no lugar de "pressure taps… are").
  O corpo da ficha cita a versão final, não a de revisão. Onde o corte importa, está registrado.
- O extrator devolveu as ligaduras **ﬁ** e **ﬂ** como caracteres Unicode (157 e 34 ocorrências),
  preservados como estão (`signiﬁcant`, `ﬁgure`, `ﬂow`).
- **Hifenização de fim de linha preservada** em 62 pontos (`reat-\ntachment`, `nega-\ntive`,
  `bound-\nary`). Citado como está; o texto do artigo imprime a palavra com hífen.
- **Uma lacuna de extração, declarada:** a fonte tem **23 figuras legendadas** (Figuras 1 a 23),
  várias com subpainéis (a–c) e com a Figura 1 e a Figura 7 repetidas na versão de revisão. **Nenhuma
  delas foi extraída como imagem.** Os valores escritos como "≈" nas §§3.1 e 3.2 são os que o texto
  declara em palavras ("close to 0", "approximately 0.95"); o que só existe no gráfico **não está
  nesta ficha**. Quem precisar da curva depressão × raio normalizado deve abrir o PDF.
- **Um número da fonte está errado, e a ficha não o usa:** na p. 14 o artigo escreve "In the case
  of **f/D = 0.5**, the whole surface of the roof was influenced by the positive pressure", mas o
  estudo inteiro compara **f/D = 0,10 com f/D = 0,05**, e a Tabela 2 só existe para 0,05. O mesmo
  erro reaparece nas conclusões, p. 18, item 1 ("both the f/D = 0.1 and f/D = **0.5** cases").
  **Registrado como erro do artigo; a ficha não cita f/D = 0,5.**
- **A frase do pico interno chega truncada na extração** (`although the difference was insi`) por
  quebra de coluna; a continuação `insigniﬁcant` aparece no bloco seguinte da mesma página e foi
  conferida. Nenhuma palavra foi completada por inferência.
- **Tabelas 8 e 9 têm células vazias na extração** e provavelmente no impresso: a fonte declara
  valor único por região onde H/D é insignificante, sem repetir o número. Ver §3.2.
- **Referências citadas e não adquiridas** que o corpus deveria perseguir: Cheon et al. [13],
  *Materials* 2021, 14, 5266 — **é a fonte do f/D = 0,10 com o qual este artigo compara** e está
  fora do acervo; AIJ-RLB 2015 [16] — norma japonesa, reproduzida por tabela e não adquirida.

## Declaração de estado

- **Não homologada.** `estado_documental: homologado-documentalmente`. Homologação é ato do soberano.
- **Leitura:** integral, 19/19 páginas.
- **Análise por unidade:** `unidades/A03-S1.unidades.json` — 12 unidades: 11 `PASS` e 1 `FAIL`
  (U10, por causa do "f/D = 0,5" que não existe no desenho experimental).
- **Não substitui** a ficha herdada em `09_fichas/`, que segue intacta no pacote original.
- **Proveniência:** a fonte é de terceiro e o binário **não acompanha o repositório** (`_privado/`
  é ignorada). Quem clona vê esta ficha e **não vê o PDF**: a verificação do `sha256` é
  `NÃO MEDIDO` fora da base local.
