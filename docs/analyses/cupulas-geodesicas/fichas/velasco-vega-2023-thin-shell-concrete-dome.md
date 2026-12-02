---
schema: ACERVO_FICHA_R1
ficha_id: FICHA_A06-S1_Velasco_Vega_2023_Thesis
titulo: "Thermal Performance of Thin-Shell Concrete Dome Structures"
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
eixo: CUPULAS-GEODESICAS
tipo_documental: ficha-academica
estado_documental: homologado-documentalmente
fonte_primaria: "Brigham Young University — Undergraduate Honors Thesis 316"
identificador: BYU-UHT-316
doi: NOT_VERIFIED
source_url: https://scholarsarchive.byu.edu/studentpub_uht/316
autor: "Daira Sofía Velasco Vega"
orientador: "Kendrick Monroe Shepherd"
ano: 2023
origem_heranca: DOM-HAB-R1
origem_local: _privado/fontes-documentais/DOM-HAB-R1/03_originais/A06-S1_Velasco_Vega_2023_Thermal_Performance_Thin_Shell_Concrete_Domes.pdf
origem_sha256: b8ad278c5fdc4d079b82d99912fceda807b9f14ac13bf9d79edf99dc008692c6
origem_bytes: 41617191
data_revisao: 2026-11-30
texto_extraido_sha256: a9e2bcfb3a190d61a2326a89538b0acdcb06dd01659ab6f0d0f21fb6f115d489
texto_extraido_paginas: 51
texto_extraido_chars: 58993
extracao_propria: fitz 1.27.2.3, pagina a pagina, em 2026-11-30 — NAO herdada de 04_canonical
leitura: INTEGRAL — 51 paginas lidas, incluindo as 4 paginas em branco (3, 5, 7, 9), as 3 fichas de figuras e as 6 paginas de referencias
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
proveniencia: fonte integral no pacote historico DOM-HAB-R1, conferida por sha256 em 2026-11-30
mediada_por_terceiro: false
homologacao_automatica: false
---

# Thermal Performance of Thin-Shell Concrete Dome Structures

**Daira Sofía Velasco Vega** (2023) · *Undergraduate Honors Thesis* 316, Brigham Young
University, Depto. de Engenharia Civil e de Construção · orientador **Kendrick Monroe Shepherd** ·
defesa **agosto/2023**, depósito **03/07/2023** · **51 páginas** de PDF (40 numeradas + 6 de
referências)

## O que este documento é

Não é artigo revisado por pares. É **tese de graduação** (*honors thesis*) depositada no
*ScholarsArchive* da BYU.

- **Força:** descreve **um sistema construtivo real e construído** — o *Triple Dome Home* da BYU —
  com espessura de cada camada, propriedades tabeladas e citadas, equações por extenso e esquema
  numérico declarado até o passo de tempo. É o documento mais **explícito nos métodos** da gaveta.
- **Fraqueza:** o resultado principal é de **modelo computacional 1D** sobre parede plana
  equivalente. A validação experimental cobre **um mês de primavera**; as demais estações são só
  numéricas.

**Por que esta ficha existe:** é a única fonte da gaveta que quantifica **atraso térmico**
(*lag time*, Φ) e **fator de decremento** (*DF*) de uma cúpula de concreto de casca fina contra
envoltória de madeira, e entrega as equações, permitindo conferência independente.

**Nomenclatura:** o objeto é **casca fina de concreto monolítico insuflado** — o mesmo sistema da
patente de South (A02), citada pela autora ([25], p. 38). **A tese não é sobre cúpula geodésica:**
não há malha de barras, nó nem frequência em nenhuma página. Está na gaveta porque o corpus a usa
como referência do "outro caminho" de cúpula.

---

## 1. O objeto construído

> "Computational thermal analysis was performed to model temperature fluctuations inside a
> representative section of an **80-sq m (approx. 850-sq ft)** experimental insulated concrete
> thin-shell structure located at the **BYU campus in Provo, Utah**." — p. 14

> "The home was constructed by **inflating a thin polyurethane membrane** … Afterwards, a layer of
> **insulation about 76 mm (3 in)** … **thick was sprayed on the interior** of the membrane followed
> by a **76 mm (3 in) layer of sprayable concrete**. … the **rebar was replaced with fiberglass**
> with some exceptions where the rebar needed to be curved." — pp. 10–11

*Frase atravessa a quebra 10/11; a legenda da Figura 2 cai no meio dela na extração.*

| elemento | o que a fonte declara | página | estatuto |
|---|---|---|---|
| área da estrutura experimental | **80 m² (≈ 850 pé²)** | 14 | declaração de projeto |
| forma | membrana de poliuretano insuflada (**forma perdida**) | 10 | descrição construtiva |
| camada 2 | isolamento SPF, **76 mm (3 in)**, pulverizado **no interior** da membrana | 10–11 | descrição construtiva |
| camada 3 | concreto pulverizável, **76 mm (3 in)** | 11 | descrição construtiva |
| armadura | **fibra de vidro** em vez de aço, com exceções curvas | 11 | descrição construtiva |
| propriedade **medida** | condutividade e densidade do concreto, **28 dias**, cura a **100% UR** | 11, 15 | **medido** |

**Divergência interna que a ficha registra e não resolve.** A tese diz em pp. 10–11 que a espuma
vai **no interior** da membrana, seguida do concreto. Mas o resultado central afirma que o
desempenho depende de o SPF estar **no exterior do concreto**: "*placement of SPF on the outside of
the concrete is critical*" (p. 24) e "*the concrete dome structure with SPF on the outside of the
concrete*" (p. 34). As duas frases só são compatíveis se o concreto ficar por dentro e a espuma
imediatamente por fora dele, contra a membrana. **Nenhuma página traz a seção descrita em texto
inequívoco** — a Figura 2 é imagem e a extração devolve só as legendas (p. 11). Quem replica
precisa resolver isso na figura.

---

## 2. Métodos — o que a tese calculou

> "Transient thermal analysis through a typical **flat composite wall** … ∂T/∂t = ∂/∂x
> (κ/ρCp · ∂T/∂x)." — p. 15, eq. (1)

| parâmetro | valor declarado | página | estatuto |
|---|---|---|---|
| dimensionalidade | **1D** ("one-dimensional transient thermal analysis") | 21 | afirmação da autora |
| esquema temporal / espacial | **Euler implícito** / **diferenças centrais** | 21 | escolha de método |
| passo de tempo | **Δt = 10 s** | 21 | escolha de método |
| resolução espacial | **Δx = 10 mils (0,01 in ≈ 0,254 mm)** | 21 | escolha de método |
| convergência | diferença entre dias sucessivos **< 1e−4** | 21 | escolha de método |
| *h*ᵢ interno | **2,2 W·m⁻¹·K⁻¹** (ASHRAE [46, p. 19]) | 19 | valor de referência |
| *h*ₒ externo | **21,6 W·m⁻¹·K⁻¹** (ASHRAE [46, p. 17]) | 19 | valor de referência |
| T interna | **20 °C**, exceto **13 °C no inverno** | 19, 22 | condição imposta |
| superfícies | "gray surfaces", **absortividade = emissividade** (λ = ε) | 19 | hipótese |
| clima | Utah Climate Center, Lindon UT, 10 min, **2010–2022 (12 anos)** | 15 | dado de terceiro |
| radiação | **só onda curta** (média) | 15 | limitação declarada |
| temperatura sol-air | Tₒ = Tₒ∞ + λ·q_sol/hₒ | 19 | modelo |

**Três consequências que a fonte não enuncia e a ficha enuncia como leitura própria:**

1. **A geometria é 3D, o modelo é 1D parede plana.** A autora reconhece: *"geometry was not taken
   into account even though the curvature of concrete dome structures may affect thermal
   behavior"* (p. 29). Fator de forma, autossombreamento e incidência angular solar estão fora.
2. **Tᵢ fixa pressupõe condicionamento funcionando.** Literal: *"the interior temperature was
   prescribed to be 20 °C. This would add an assumption of the use of heating/cooling systems,
   making their use implicit"* (p. 29). O 13 °C do inverno "matched the average experimental
   temperature" (p. 29). **O que a tese mede é o fluxo necessário para manter a temperatura** — não
   o desempenho passivo sem condicionamento.
3. **O cabeçalho da Tabela 3 traz unidade errada.** Diz "¯qᵢ (W·m⁻²·K⁻¹)" (p. 23), mas a eq. (5)
   define qᵢ = hᵢ(T|ₓ₌L − Tᵢ∞), que é **W/m²**. A unidade impressa é a de um coeficiente.

**Tabela 1 (p. 16), propriedades adotadas:**

| material | esp. (in/m) | ρ (kg/m³) | k (W·m⁻¹·K⁻¹) | Cp (J·kg⁻¹·K⁻¹) | ε |
|---|---|---|---|---|---|
| concreto | 3 / 0,0762 | **2215** | **2,711** | 1000 [29] | – |
| SPF | 3 / 0,0762 | 38,4 [30] | 0,022 [30] | 2100 [31] | – |
| membrana PVC | 0,02 / 0,000508 | 1300 [32] | 0,23 [32] | 970 [32] | 0,9 [33] |
| solo (argila arenosa) | variável | 1400 [34] | 2,45 [35] | 1459 [35] | 0,9 [36] |

**Decisão: `PASS` com ressalva de estatuto.** A tese é explícita que **só ρ e k do concreto vêm de
corpos de prova próprios** (p. 15); Cp do concreto, ρ e k do SPF e todos os parâmetros do solo e do
PVC vêm de literatura citada. E o **Cp do SPF (2100 J/kgK) é anômalo** — 3 a 4× o típico de
poliuretano rígido, e maior que o do concreto. A ficha **não corrige**: registra que o valor é de
[31] (Tian 2011, PCM em metais porosos), sem demonstrar a transferência para o SPF.

---

## 3. Resultado central — Tabela 3 (p. 23)

| estação | L=0 | 3 in | 6 in | 12 in | 24 in | 36 in | **TW** (montante) | **TI** (*bay*) |
|---|---|---|---|---|---|---|---|---|
| **Φ inverno (h)** | 2,05 | 2,71 | 4,36 | 7,96 | 15,3 | **22,3** | **6,61** | 1,21 |
| **DF inverno** | 0,00196 | 0,00194 | 0,00161 | 0,00069 | 0,00012 | **0,00002** | **0,10082** | 0,03763 |
| Φ primavera (h) | 1,92 | 2,72 | 4,58 | 8,13 | 15,1 | 22,0 | 6,78 | 1,32 |
| DF primavera | 0,00202 | 0,00196 | 0,00166 | 0,00073 | 0,00013 | 0,00002 | 0,10812 | 0,03794 |
| Φ verão (h) | 2,02 | 2,86 | 4,76 | 8,21 | 15,1 | 21,9 | 7,22 | 1,22 |
| DF verão | 0,00200 | 0,00197 | 0,00168 | 0,00075 | 0,00013 | 0,00002 | 0,10908 | 0,03781 |
| Φ outono (h) | 2,14 | 2,54 | 4,34 | 7,96 | 15,1 | 22,1 | 6,68 | 1,07 |
| DF outono | 0,00200 | 0,00195 | 0,00164 | 0,00072 | 0,00013 | 0,00002 | 0,10514 | 0,03778 |
| \|¯qᵢ\| inverno (W/m²) | 0,05 | 0,05 | 0,05 | 0,04 | 0,04 | 0,04 | **5,30** | 0,90 |
| \|¯qᵢ\| verão (W/m²) | 0,07 | 0,07 | 0,06 | 0,06 | 0,06 | 0,06 | **6,53** | 1,25 |

TW = montante de madeira (~10% da parede); TI = espaço isolado entre montantes (~90%) (p. 23).
`unidades/A06-S1.unidades.json` U04.

**Três leituras que os números sustentam, com estatuto de modelo:**

1. **DF do concreto é 3 a 4 ordens menor que o da madeira.** 36 in: **0,00002** contra **0,10082**
   → **≈ 5.041×**. Sem solo (L=0): 0,00196 contra 0,10082 → **≈ 51×**. A tese não escreve essas
   razões; **são conta da ficha.**
2. **O atraso cresce com o solo, mas não linearmente:** 2,05 → 7,96 h (12 in) → 22,3 h (36 in). De
   24 para 36 in são +7 h para +12 in de solo — retorno decrescente.
3. **O fluxo absoluto quase não cai com o solo.** |¯qᵢ| inverno vai de 0,05 a 0,04 (**−20%**),
   enquanto o DF cai 98%. Com Tᵢ fixa, o fluxo médio é governado pela **diferença média** de
   temperatura; o solo muda a **amplitude**, não a média. A tese redige corretamente "reduces in
   amplitude" (p. 24), mas o leitor apressado lê "reduz o fluxo".

**A frase "12 horas com 460 mm" — contradição interna:**

> "The results indicate that a **12-hour time lag may be achievable through the use of 460 mm
> (18 in) of soil**." — p. 24

**18 in não está tabelado** (a série é 0, 3, 6, 12, 24, 36 in). Interpolando entre 12 in (7,96 h) e
24 in (15,3 h), 18 in daria **≈ 11,6 h** — coerente com "may be achievable". Mas **460 mm = 18,11
in** e o valor tabelado mais próximo é 15,3 h a 24 in. A ficha registra as duas leituras e não usa
o número: o que a fonte sustenta é **15,3 h a 0,61 m** e **22,3 h a 0,91 m**.

---

## 4. Validação experimental — curta, com troca de estação

> "The interior experimental temperatures that were recorded in the **spring** match the
> computational results … very well. The lag time … was approximately **2.5 hours for winter**
> using the experimental data. This corroborated the computational analysis for … **0 mm of
> soil**." — p. 24

| item | valor | página | estatuto |
|---|---|---|---|
| duração da coleta | "**a month** … during the **spring** season" | 4 | declaração |
| intervalo de registro | média a cada **10 min** | 11 | declaração |
| lag experimental | **≈ 2,5 h** | 24 | **medido** (campo) |
| lag computacional L=0 | **2,05 h** (inverno) / **1,92 h** (primavera) | 23 | modelo |
| concordância | "match … very well" (figura), sem erro | 24 | afirmação |

**Decisão: `REVISAR`.** Três problemas, nenhum inventado:

1. **Troca de estação:** coleta na **primavera** (p. 4, p. 24), mas o lag é declarado "for
   **winter**" (p. 24) e comparado à série de inverno.
2. **Nenhum erro numérico:** "match very well" é adjetivo sobre a Fig. 14 (p. 33), sem RMSE, erro
   médio ou desvio.
3. **Modelo 1D de parede plana contra casca curva** — a curva "may affect thermal behavior"
   (p. 29). A concordância valida um ponto de termopar, não a geometria.

**Permite escrever** que o modelo reproduziu a temperatura interna em **um mês de primavera**, com
lag de ≈ 2,5 h. **Não permite** "validado experimentalmente" em geral, em todas as estações.

---

## 5. Achado mais transferível: a inversão do SPF

> "by simply **reversing the placement of the concrete and SPF**, the heat flux of the concrete
> structure **increases to ranges comparable to those of the traditional structure** … Thus,
> placement of SPF on the outside of the concrete is critical." — p. 24

| configuração | resultado declarado | página |
|---|---|---|
| SPF **por fora** | fluxo "**at least an order of magnitude smaller**" que o tradicional | 24 |
| SPF **por dentro** (invertido) | fluxo "comparable to those of the traditional structure" | 24 |

**Decisão: `PASS` como afirmação da autora sobre resultado de modelo.** É o achado mais
transferível: **a casca de concreto não é isolante, é massa.** Com o isolante do lado errado, a
cúpula empata com parede de madeira. Os valores do caso invertido **não estão tabelados** — só a
frase e as figuras (imagens); **a ficha não cita número para ele.**

---

## 6. Valores tipados — tudo que a fonte afirma em número

| # | grandeza | valor | unidade | página | estatuto |
|---|---|---|---|---|---|
| 1 | área da estrutura | 80 (≈850 pé²) | m² | 14 | declaração de projeto |
| 2 | espessura de SPF e concreto | 76 (3) | mm (in) | 10–11 | descrição construtiva |
| 3 | espessura da membrana PVC | 0,02 | in | 16 | dado de material |
| 4 | ρ e k do concreto | 2215 / 2,711 | kg/m³; W·m⁻¹·K⁻¹ | 16 | **medido** |
| 5 | Cp do concreto; Cp do SPF | 1000 [29]; 2100 [31] | J·kg⁻¹·K⁻¹ | 16 | literatura (**Cp do SPF anômalo**) |
| 6 | ρ, k, Cp e ε do solo | 1400 / 2,45 / 1459 / 0,9 [34–36] | ver §2 | 16 | literatura |
| 7 | *h*ᵢ / *h*ₒ | 2,2 / 21,6 | W·m⁻²·K⁻¹ | 19 | referência ASHRAE |
| 8 | T interna prescrita | 20 / 13 | °C | 19, 22 | condição imposta |
| 9 | Φ inverno, L=0 → 36 in | 2,05 → **22,3** | h | 23 | **modelo** |
| 10 | DF inverno, L=0 → 36 in | 0,00196 → **0,00002** | – | 23 | **modelo** |
| 11 | Φ e DF do montante de madeira (TW), inverno | 6,61 / 0,10082 | h / – | 23 | **modelo** |
| 12 | Φ e DF do *bay* isolado (TI), inverno | 1,21 / 0,03763 | h / – | 23 | **modelo** |
| 13 | \\|¯qᵢ\\| inverno, concreto (0→36 in) | 0,05 → 0,04 | W/m² | 23 | **modelo** |
| 14 | \\|¯qᵢ\\| inverno e verão, madeira | 5,30 / 6,53 | W/m² | 23 | **modelo** |
| 15 | fração da parede em montante | ≈10 | % | 23 | hipótese do modelo |
| 16 | lag experimental | ≈2,5 | h | 24 | **medido** (primavera) |
| 17 | solo para lag de 12 h | 460 (18) | mm (in) | 24 | **sem valor tabelado** |

**Nenhuma linha de 9 a 15 é medição** — são saída de script 1D sobre parede plana. As `medido`
são (4) propriedade do concreto e (16) lag de campo.

---

## 7. Limitações — o que esta tese **não** pode sustentar

1. **Análise 1D numa geometria que é 3D.** Declarado pela autora: *"computed in one dimension
   although, in reality, the heat flow happens in three dimensions"* (p. 29).
2. **Emissividade e radiação não foram medidas; vieram da literatura.** Literal: *"The radiation
   and emissivity **were not measured** from the membrane … instead the values where found in
   **different research papers**"* (p. 29). **Radiação de onda longa não foi considerada** (p. 29).
3. **A geometria curva não entra no modelo** (p. 29).
4. **Tᵢ é prescrita**: mede-se fluxo para manter a temperatura, não temperatura sem condicionamento.
5. **Validação de um mês de primavera, sem erro numérico**, com estação trocada (§4).
6. **Propriedades tratadas como constantes** ("as functions of temperature and/or moisture", p. 29).
7. **Cp do SPF implausível** (2100 J/kgK) e sem sensibilidade declarada (§2).
8. **Tese de graduação**, não artigo revisado por pares.
9. **Nada de estrutura, vento, fogo, sismo ou custo.** "Approaching a passive structure" (p. 30) é
   conclusão térmica; nenhuma página verifica se a casca de 76 mm resiste a carregamento.
10. **Ordem das camadas ambígua no texto** (§1).

---

## 8. O que esta ficha muda no corpus

- **Dá os dois indicadores térmicos comparáveis da gaveta** — **Φ** e **DF** — com série por
  espessura de solo e referência de parede de madeira.
- **Separa "massa térmica" de "isolamento" com número:** DF do concreto sem solo já é ≈51× menor
  que a do montante; e a inversão do SPF (§5) mostra que o ganho grande é da **posição** do
  isolante.
- **Expõe as hipóteses:** 1D, parede plana, Tᵢ prescrita, radiação de literatura — impede citar
  "redução de fluxo em cúpula de concreto" como medição de campo.
- **Corrige o folclore do "460 mm = 12 horas"** (§3): não há valor tabelado a 18 in.
- **Fecha a ligação South (A02) → Velasco (A06)**: 76 mm de concreto + 76 mm de espuma, por duas
  fontes.

**O que esta ficha NÃO autoriza escrever:** que a cúpula "reduz o consumo em X%" (a tese mede
fluxo com Tᵢ fixa, não consumo); que "460 mm dão 12 h" (sem valor tabelado); que o modelo foi
validado de forma geral (um mês, sem erro); que o desempenho vale para cúpula curva; que o sistema
é geodésico; que se mediu emissividade; que os resultados valem fora do clima do norte de Utah.

---

## 9. Fonte e integridade da extração

| item | valor |
|---|---|
| arquivo no pacote histórico | `_privado/fontes-documentais/DOM-HAB-R1/03_originais/A06-S1_Velasco_Vega_2023_Thermal_Performance_Thin_Shell_Concrete_Domes.pdf` |
| bytes | 41.617.191 |
| sha256 | `b8ad278c5fdc4d079b82d99912fceda807b9f14ac13bf9d79edf99dc008692c6` |
| páginas | **51** de PDF (40 numeradas + 6 de referências; 4 em branco) |
| texto extraído | `sha256 a9e2bcfb3a190d61…`, **58.993 chars**, extração própria |
| leitura | **integral** — 51/51 |
| hashes | conferem com `A06-S1.unidades.json` (medidos) |

**Marcas da extração, preservadas de propósito:**

- **Páginas 3, 5, 7 e 9 com 0 caracteres** — os **versos em branco** do padrão de tese (capa,
  rosto, abstract, sumário, listas). **Nenhuma afirmação vem delas.**
- **Equações (1)–(14) com quebras internas** (por serem *display math*): a ficha cita a forma
  reconstruída e não emenda o literal.
- **`ariations` em vez de `Variations`** no título da Figura 10 (p. 27) — o `V` inicial se perdeu.
  Registrado, não rescrito.
- **Acento como glifo separado:** `Sof´ıa` (p. ii), `Alval´a`, `P´erez-Lombard` (pp. 37–39).
- **Tabela 2 com espessura impossível:** "Polyethylene Fiber Barrier", **0,006 in** e **0,1397 m**
  (p. 16) — 0,006 in = 0,000152 m; o valor em metros repete o da fibra de vidro. A ficha registra e
  **não usa a tabela da madeira em nenhuma conta**.
- **Figuras 8–14 sem dados em texto** (só legendas). Por isso a ficha não cita valores da
  validação nem do caso invertido.
- **Paginação:** p. 1 do texto = PDF 12; p. 40 = PDF 51. Os números aqui são os **impressos**,
  cruzados com o sumário (p. v) e a Lista de Tabelas (p. vii): Tabela 1 = p. 16, Tabela 3 = p. 23.

## Declaração de estado

- **Não homologada.** `estado_documental: homologado-documentalmente`; homologação é do soberano.
- **Leitura:** integral, 51/51 páginas (4 vazias).
- **Análise por unidade:** `unidades/A06-S1.unidades.json` — **5 unidades, todas `PASS`**; dois
  achados desta ficha **não estão nas unidades** e ficam como pendência: "460 mm/18 in" (§3) e a
  ambiguidade da ordem de camadas (§1).
- **Pendências abertas:** confirmar no PDF impresso (pp. 10–11 e Figura 2) a ordem exata das
  camadas; e o valor a 18 in na Tabela 3, se existir em outra versão da tese.
- **Proveniência:** binário de 41,6 MB sob `_privado/`, **fora do repositório**: o `sha256` é
  `NÃO MEDIDO` fora da base local.
