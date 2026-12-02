---
schema: ACERVO_FICHA_R1
ficha_id: FICHA_A08_FEMA_P361_2021
titulo: "Safe Rooms for Tornadoes and Hurricanes — Guidance for Community and Residential Safe Rooms"
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
eixo: CUPULAS-GEODESICAS
tipo_documental: norma-ou-regulamento
estado_documental: homologado-documentalmente
fonte_primaria: FEMA P-361, quarta edição, abril de 2021
identificador: FEMA P-361 (2021)
doi: NOT_VERIFIED
source_url: https://www.fema.gov/emergency-managers/risk-management/safe-rooms
autor: "Federal Emergency Management Agency (FEMA)"
ano: 2021
origem_heranca: DOM-HAB-R1
origem_local: .hermes/cache/scratch/reextracao/A08.reextraido.txt
origem_sha256: 4768892c9329b0fe6800e5520ce2b06ed310bb9ad19174883b4777a06235886f
origem_bytes: NOT_MEASURED
data_revisao: 2026-11-30
texto_extraido_sha256: 64b4e2ccc4218cc6fefd921fcfd528b1cff970d315a89147374a916dbd50958c
texto_extraido_paginas: 214
texto_extraido_chars: 572620
extracao_propria: fitz 1.27.2.3, pagina a pagina, em 2026-11-30 — NAO herdada de 04_canonical
leitura: INTEGRAL — 214 paginas lidas
unidades_json: unidades/A08.unidades.json
unidades_json_sha256: 0b81273471fd6a6fd63105cea063be6f95fa557017c13aee90d3982160944218
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
proveniencia: PDF publico da FEMA, quarta edicao (2021); texto extraido conferido por sha256 em 2026-11-30
mediada_por_terceiro: false
homologacao_automatica: false
---

# Safe Rooms for Tornadoes and Hurricanes — Guidance for Community and Residential Safe Rooms

**FEMA P-361, abril de 2021** · Quarta edição · 214 páginas · referência normativa: **ICC 500-2020**

## O que este documento é — e o que ele **não** é

Não é um manual de construção de habitação. É um **critério de projeto de abrigo de proteção de vida** ("near-absolute protection") para eventos de vento extremo. Essa é a primeira coisa que a fonte diz de si mesma:

> "A safe room is a hardened structure specifically designed to meet FEMA criteria and provide life-safety protection in extreme-wind events, including tornadoes and hurricanes." — p. 17

> "A safe room is an interior room, a space within a building, or an entirely separate building, designed and constructed to provide near-absolute life-safety protection for its occupants from extreme-wind events…" — p. 20

**Consequência para o corpus:** a FEMA P-361 **não** é norma de estrutura habitacional. Ninguém mora em abrigo. Ela regula a **casca endurecida que abriga pessoas durante o evento**, por 2 h (tornado) ou 24 h (furacão) (pp. 56–57, 169). Aplicar P-361 a uma casa em cúpula como "norma de habitação sob vento" troca o objeto do documento.

A ficha responde duas perguntas, sempre com página: **que números a norma fixa** (velocidades, mísseis, cargas, densidades, espessuras ensaiadas) e **qual o estatuto de cada um** — requisito de norma (ICC 500), critério adicional condicionado a **fundo federal** (FEMA Funding Criteria), ou melhor prática.

---

## 1. Estrutura da norma — como ela se organiza

O documento é dividido em duas partes declaradas (pp. 13–15):

**Parte A** — planejamento (projetistas, proprietários, autoridades, gestores de emergência, p. 14): A1 Propósito · A2 Risco de vento extremo · A3 Economia e custo-benefício · A4 Operação e manutenção.
**Parte B** — projeto ("corresponde aos capítulos 1 a 8 da ICC 500-2020", p. 15): B1 Administração · B2 Definições · B3 Estrutura e ensaio · B4 Implantação · B5 Densidade, acesso, egresso · B6 Incêndio · B7 Funções essenciais · B8 Métodos de ensaio.
**Anexos:** A Siglas · B Agradecimentos · C Lista de verificação · D **Matriz comparativa ICC 500 × FEMA**.

**Arquitetura normativa — o achado estrutural.** Cada capítulo de B abre com uma tabela "ICC 500 Requirement" × "FEMA Funding Criteria". A regra está escrita na fonte:

- *Safe room* **atende a ICC 500 inteira** mais os critérios FEMA adicionais (p. 20).
- "FEMA Funding Criteria are those for which the requirements of FEMA P-361 are more stringent than ICC 500" (p. 4).
- "All safe rooms are storm shelters, but not all storm shelters are safe rooms" (p. 20).

Ou seja: **ICC 500 é o piso; FEMA é o piso + critérios federais de financiamento.** A Matriz do Anexo D tem **11 entradas** (contagem própria): 106.2.1, 302.1, 304.1, 304.2, 305.1, 306.4.1, 402.1, 402.5, 402.6.1, 402.6.4, 603.1 (pp. 212–214). Nada mais diverge.

---

## 2. Terminologia — quatro níveis de proteção, e só dois são abrigo

Tabelas A1-1 (p. 21) e A2-2 (pp. 44–45):

| termo | o que é | proteção de vida a vento extremo? |
|---|---|---|
| **FEMA Safe Room** | estrutura endurecida; atende ICC 500 **e** critérios FEMA | **Sim** |
| **ICC 500 Storm Shelter** | atende ICC 500 (mínimo) | **Sim** |
| **BARA**, recovery shelter, HES, risk shelter, host shelter, EHPA, ARC 4496 | refúgio "menos vulnerável" (BARA) e abrigamento de evacuação/pós-evento | **Não** |

> "Regardless, because these areas were not specifically designed as safe rooms or storm shelters, their occupants **may be injured or killed** during an extreme-wind event." — p. 20 (BARA)

> "The BARA should be regarded as an **interim measure only** until a safe room is made available to the building occupants." — p. 39

**Não existe atalho normativo.** Uma cúpula de alvenaria que "é o lugar mais seguro da escola" é BARA por definição — e a norma diz que não é abrigo. Isso decide contra qualquer "cúpula = abrigo" por analogia.

**Residencial/comunitário fecha em 16:** Residential = serve unidades habitacionais, **≤ 16 pessoas** (p. 91); Community = qualquer outro (p. 91). Stand-alone = edifício separado (p. 92); Internal = sala no edifício-mãe, **estruturalmente independente**, projetada **assumindo a falha do edifício-mãe** (p. 92).

---

## 3. Velocidades de projeto — e o erro de leitura sobre "250 mph"

**Zonas de tornado** (Fig. B3-1, p. 103; construção em p. 106): **250 mph** onde quadrículas de 80 × 80 km (2.470 milhas²) tiveram **≥ 2 EF5** ou **≥ 10 EF4+EF5** (1950–2006, centro dos EUA); **200** na faixa do Golfo e Atlântico inferior (> 5 EF3 por quadrícula); **160** a leste das Rochosas (EF2 ou menor); **130** a oeste (só 2 EF4 e 10 EF3, zero EF5). Faixa: **130 a 250 mph** (nota (c) da Tabela B3-1, p. 95).

**Furacão e Alasca** (Figs. B3-2 e B3-3): continental **160–220**; Havaí e territórios **165–235**; Alasca **130–185 mph**. O mapa de furacão usa **MRI de 10.000 anos** (0,5% em 50 anos, p. 107) — escolha declarada do comitê, diante de 1.700 a 10.000 anos. **1.700 é o MRI do ASCE 7-05 para Occupancy Category IV** (p. 107): a norma de abrigo é mais conservadora que a de edifício essencial.

### 3.1 O número que a ficha precisa desarmar

> "For all residential safe rooms, the design wind speed, V_T, is required to be **250 mph, regardless of geographic location** and type of safe room, tornado, hurricane, or combination." — Tabela B3-1, p. 95

> "For all residential safe rooms, the design wind speed should be 250 mph, regardless of location **when FEMA funds are utilized**." — p. 28

É a velocidade de projeto de um **abrigo residencial com verba FEMA** — não de casa, escola, galpão ou cúpula habitacional. É o valor da **zona mais severa**, não valor universal. É velocidade de **3 s, 33 pés, Exposure C** (nota 1 da Fig. B3-1, p. 103), não média nem sustentada, e vem sempre acompanhada do míssil **15 lb 2x4 a 100 / 67 mph** (Tabela B3-5, p. 124).

**Estatuto: NORMATIVO_CONDICIONAL** — (a) abrigo **residencial** (≤ 16 pessoas) e (b) **fundo federal**. Abrigo comunitário pago com recurso próprio segue o mapa: 130 mph na zona de 130. A uniformidade é justificada por custo: "With small residential safe rooms, the cost differential… is far less significant than for community safe rooms" (p. 96).

**Terceiro uso do mesmo número:** no IBC/IRC §§ 423.3/423.4, 250 mph é **limiar de obrigação legal** — escolas K-12 com carga ≥ 50, centrais 911, quartéis de bombeiro/polícia/ambulância e COE só precisam de abrigo **se estiverem na zona de 250 mph** (pp. 23, 27, 79).

---

## 4. Mísseis de ensaio — a parte mais dura e mais citável da fonte

A norma não mede a casca por cálculo: **manda acertá-la com um pedaço de madeira** (Tabelas B3-3, B3-4 e B3-5, pp. 122–124). Células vertical / horizontal, em mph:

| cenário | míssil | regra | V=250 | V=235 | V=200 | V=160 | V=130 |
|---|---|---|---|---|---|---|---|
| tornado comunitário (B3-3, p. 123) | **15 lb 2x4** | tabela | 100 / 67 | — | 90 / 60 | 84 / 56 | 80 / 53 |
| furacão comunitário (B3-4, p. 123) | **9 lb 2x4** | vert. **0,50 × V**; horiz. **0,10 × V** | — | 118 / 24 | 100 / 20 | 80 / 16 | — |
| residencial FEMA (B3-5, p. 124) | **15 lb 2x4** | fixo em 250 | 100 / 67 | — | — | — | — |

*(células vertical / horizontal, em mph; furacão de 220 e 180 mph segue a mesma regra linear.)*

**A razão dos números, declarada:** **100 mph para 250** vem de simulação do TTU e **67 mph = 2/3 da horizontal** (p. 183); tornado fica em **0,4–0,6 × V** (p. 184). Furacão usa **0,5 × V**, de Lin et al. (2007) — o 2x4 alcança 0,4 × V após ≈ 16 pés (5 m) e 0,5 × V após ≈ 33 pés (10 m) (pp. 184–185). **O 2x4 é escolha de risco, não de probabilidade** — "one of the most serious threats for penetration" (p. 182), e a fonte reconhece que peças grandes voam mais devagar. **Contraste com edifício comum:** o 9 lb 2x4 do ASTM E1996 tem impacto máximo ≈ **55 mph**; em abrigo de furacão, **80–118 mph** (nota de p. 183) — o **dobro**.

### 4.1 O que a fonte dá como **arranjo que passou** no ensaio (não cálculo)

| sistema | configuração que passou | página |
|---|---|---|
| alvenaria de bloco (CMU) | 6" grauteado + #4 @ 36"; 8" grauteado + #5 @ 48" | 187 |
| concreto armado, parede | **6"** para parar 15 lb @ 100 mph sem "threshold spalling"; ICF seção uniforme ≥ **4"** | 189 |
| concreto armado, laje | **4"** sobre fôrma removível ou steel deck, para 15 lb @ 67 mph | 190 |
| aço, chapa | **12 ga ou mais pesada** sempre passa; 14 ga ou mais leve perfura se apoiada | 186 |
| madeira | compensado + adesivo ASTM D3498 + parafusos #8 ≥ 1½" a ≤ 6" o.c. | 186 |
| deformação aceitável · consolidação | **< 3"** para dentro · vazios derrubam a resistência (Moore 2013, Fig. B8-17) | 186, 189 |

**Interpretação (minha, declarada):** são as únicas espessuras do corpus que vêm de ensaio de impacto com míssil declarado — e são de **parede de abrigo**, não de cúpula. Transferi-las para casca curva muda o sistema estrutural e o carregamento.

---

## 5. Cargas e critérios de projeto

| grandeza | valor | página | estatuto |
|---|---|---|---|
| **K_d** (direcionalidade) | **1,0** — ASCE 7 permite 0,85, **proibido aqui** | 111–112 | NORMATIVO |
| **G** (rajada) · **GC_pi** | **0,85** (rígido) · **±0,55** (dispensa ventilação APC) | 114 | ASCE 7 · melhor prática |
| **Exposure** | tornado: **C** obrigatória; furacão comunitário: **C ou D**, B só excepcional | 111 | NORMATIVO |
| **K_zt** (topográfico) | tornado: **não precisa exceder 1,0** | 112 | NORMATIVO |
| sobrecarga de cobertura | tornado **≥ 100 psf** · furacão **≥ 50 psf** | 100 | NORMATIVO |
| chuva (furacão) | **+ 6 pol/h** sobre a taxa de 100 anos/1 h | 100 | NORMATIVO |
| impacto laydown / queda | **≥ 2,0 ×** o peso do objeto | 125 | NORMATIVO (ICC 500-2020) |
| cobertura de solo que dispensa ensaio de míssil | **12"** vertical · **36"** horizontal (≤ 2:12) | 124 | NORMATIVO |
| conflito de critérios | FEMA P-361 > ICC 500 > IBC/IRC 2021 | 96–97 | NORMATIVO |
| abrigo interno | projetar **como se a edificação-mãe falhasse** | 99, 110 | NORMATIVO |

**O que a norma não faz:** não calcula vento de tornado por raio de vórtice, translação ou rugosidade. Usa **velocidade de 3 s em Exposure C** por zona determinística (p. 102) e reconhece a limitação — as divisas de zona "are not drawn or intended to be interpreted as precise geographic coordinates"; perto da linha, **adota-se a zona mais alta** (p. 113).

---

## 6. Ocupação, acesso e egresso

Densidades (NORMATIVO), em pé² útil por pessoa:

| tipo | pé/sentado | cadeira de rodas | cama/maca | página |
|---|---|---|---|---|
| tornado, comunitário | **5** | 10 | 30 | 151 |
| furacão, comunitário | **20** | 20 | 40 | 152–153 |
| tornado, residencial (1–2 fam. / outra) | **3** / 5 | — | — | 154 |
| furacão, residencial (1–2 fam. / outra) | **7** / 10 | — | — | 154 |

Área bruta → útil (p. 153): mobília concentrada **−50%**, desconcentrada **−35%**, plano aberto **−15%**. Egresso adicional é obrigatório se a capacidade **> 16** e o código exigir só 1 saída (p. 157). Abertura de escape: comunitário **5,7 pé² · 24"×20"**, residencial **30"×24"** (p. 158). Porta residencial a **≤ 150 pés** de porta externa da casa (pp. 136, 138). Tornado comunitário: **5 min a pé** (¼ milha, 1.320 pés a 3 mph) ou **½ milha de carro** (p. 138, FEMA/HMA). Campus: **1.000 pés** entre a saída da edificação-fonte e a entrada (p. 79, IBC).

**Regra que o exemplo de p. 157 revela:** sala de 4.900 pé²; uso normal (assembleia sem assentos fixos, 7 pé²/pessoa) → 700 pessoas; uso abrigo (20 pé²/pessoa) → **245**; a 0,20 pol/ocupante, 140 pol de saída (4 portas de 36") contra 49 pol (2 de 32") se fosse uso único. **A densidade do abrigo não é a do cotidiano, e o egresso segue o uso cotidiano** — que é maior.

---

## 7. Segurança contra incêndio — e as exceções

| item | ICC 500 (piso) | FEMA Funding Criteria |
|---|---|---|
| separação parede entre abrigo comunitário e edifício-mãe | **2 h**, com **4 exceções** (p. 163) | 2 h, **sem exceção** |
| abrigo residencial · sistema de incêndio · extintores | sem separação exigida · conforme uso normal, **sem** necessidade de funcionar no evento (p. 164) · obrigatórios por pavimento (p. 166) | idem |

As **quatro exceções** da ICC 500 ao 2 h (Tabela B6-1, p. 163): (1) capacidade ≤ 16; (2) subsolo/enterrado, capacidade < 50, ≥ 2 portas separadas por ≥ ⅓ da diagonal; (3) capacidade < 50 com saída adicional direta ao exterior; (4) ≥ 2 portas com ≥ 50% do egresso direto ao exterior.

**Estatuto:** exceção que **desaparece** com fundo FEMA — a ficha do ICC 500 registra a regra, esta registra a exceção, e só as duas juntas estão certas.

**Contradição declarada:** incêndio pede evacuar, vento extremo pede abrigar. A fonte resolve por "defend in place" para fogo pequeno e evacuação para fogo grave (p. 164); **melhor prática: saída direta ao exterior** (p. 166).

---

## 8. Funções essenciais — durações que a ficha usa como prazos

Ocupação mínima e operação de standby power: **2 h** (tornado) e **24 h** (furacão, até 2–3 dias em tempestade lenta; pp. 169, 173). Standby ativa em **60 s** (emergência, **10 s**; p. 173). Ventilação mecânica **5 cfm/pessoa** (p. 172). Água para saneamento **1 + 1,5 = 2,5 gal/pessoa** (p. 171). Primeiros socorros Class A, ANSI/ISEA Z308.1, com exceção para equipes de saúde (p. 175). Vasos sanitários: tornado 1 (≤ 250), 2 (251–500), +1/500; furacão +1 a cada **50** (p. 170).

**Leitura crítica:** "2 h / 24 h" **não** é resistência estrutural, e sim **operação mínima dos sistemas** — a estrutura resiste ao evento, os sistemas operam pelo prazo. É mínimo e frequentemente excedido (p. 57: Brookwood, AL, 27/04/2011).

---

## 9. Valores tipados — índice de tudo que a fonte afirma em número

§3: velocidades (130/160/200/250 tornado; 160–220, 165–235, 130–185 furacão/Alasca; MRI 10.000). §4: mísseis 15/9/15 lb; 100/67, 90/60, 84/56, 80/53; 0,50 e 0,10 × V; 6"/4"/12 ga. §5: K_d 1,0, G 0,85, GC_pi ±0,55, 100/50 psf, 6 pol/h, 2,0×, 12"/36". §6: densidades 5·10·30 / 20·20·40 / 3·5 / 7·10; −50/−35/−15%; 5,7 pé²; 150; 1.000 pés. §7: 2 h e 4 exceções. §8: 2/24 h; 60/10 s; 5 cfm; 2,5 gal; 1/50 vasos.

Números que aparecem **só aqui**:

| grandeza | valor | página | estatuto |
|---|---|---|---|
| capacidade máxima residencial | **16** pessoas | 91 | NORMATIVO |
| limite de 11 divergências entre ICC 500 e FEMA (§1) | 11 itens | 212–214 | contagem própria |
| tornado registrados 1950–2006: texto **vs.** Tabela B3-2 | **49.296 vs. 47.449** | 105–106 | dado NOAA — **§11** |
| nota vizinha à tabela: 1950–2011 | 56.221 | 106 | dado NOAA |
| F4 / F5 na Tabela B3-2 | 1,01% / 0,10% | 106 | dado NOAA |
| mortes EF3 / EF4 / EF5 (1950–2019) · parcela EF3+ | 1.334 / 2.384 / 1.347 · ≈ 85% | 108, 29 | dado NOAA |
| ano mais letal (2011) · tornado mais letal (Joplin, 22/05/2011) | 553 · 161 mortes | 18 | dado NWS |
| recursos FEMA em abrigos (até nov/2020) | ≈ USD 1,2 bi · > 40.000 resid. · ≈ 2.200 comunit. | 24 | dado administrativo |
| queda/ensaio de telhado (Clemson 2000) | barril de concreto de **1.000 lb** de **50 pés** | 127 | referência citada |

**Nenhuma linha é medição feita por esta ficha.** Requisitos e ensaios de terceiro, ou estatísticas que a fonte reproduz.

---

## 10. Limitações — o que este documento **não** pode sustentar

1. **Não é norma de habitação.** Abrigo se ocupa por 2 h/24 h e se abandona. Sem conforto, durabilidade de décadas, térmica ou acústica — ventilação e aquecimento existem para sobreviver, não para confortar (p. 173).
2. **Não autoriza "250 mph" universal.** É abrigo residencial com verba federal (p. 95); comunitário segue o mapa, 130–250.
3. **Não autoriza transferir espessura de abrigo para casca de cúpula.** 6" de CA é parede de abrigo; nenhuma cúpula do corpus foi ensaiada com 15 lb a 100 mph por esta norma.
4. **Não cobre vento de tornado modelado.** Mapa determinístico de zonas por frequência histórica de NOAA, não campo de vento; a fonte alerta que a escala é grosseira (p. 113).
5. **Fora do escopo:** tsunami (p. 144), neve nas combinações (p. 99), altíssima capacidade — estádios e anfiteatros "beyond the scope" (p. 19), e custo, tratado só qualitativamente (p. 46).
6. **A edificação-mãe é suposta falhar** e não alivia carga (pp. 99, 110): a resistência da casa hospedeira é irrelevante para o abrigo.
7. **Míssil é um só.** Ensaia-se **um** 2x4; vigas, torres e veículos entram como "laydown"/"rollover" por fator 2,0 sobre o peso (p. 125), sem ensaio de míssil equivalente.
8. **Mudança climática não entra na velocidade de projeto**, embora a fonte recomende checar elevação do mar em 50 anos (p. 146).

---

## 11. Marcas da extração — o que conferir no PDF antes de citar

| achado | evidência | decisão |
|---|---|---|
| **Contagem de tornado inconsistente na própria fonte.** O texto diz "a total of 49.296 tornadoes were recorded" (p. 105); a Tabela B3-2 imprime "Totals **47.449**" (p. 106). Diferença de **1.847**. | pp. 105–106 | **NÃO SEI qual é o correto.** Cito os dois com página e não uso nenhum em cálculo. |
| **Terceiro número no mesmo lugar:** nota de p. 106 diz "There were **56.221** recorded tornadoes between 1950 and 2011". | p. 106 | Período diferente (1950–2011); registrado como série, não como discrepância. |
| **"250 mph" com três estatutos** (FEMA residencial; zona do mapa; limiar de obrigação do IBC). | pp. 95, 106, 79 | Separados ao longo da ficha. |
| **Páginas 208–211 são checklists gráficos** — o texto traz só o cabeçalho. | pp. 208–211 | Nenhuma afirmação desta ficha vem delas. |
| **"ISEAI"** onde se espera "ISEA" (ANSI/ISEA Z308.1); **"Tornadores"** no título desta ficha. | pp. 175; — | A sigla citada como está; o título corrigido antes da entrega. |

**Integridade:** `sha256` do texto extraído confere com `A08.unidades.json` (`64b4e2cc…`). O hash do PDF (`4768892c…`) vem das unidades; como o binário não acompanha esta pasta, é **NÃO MEDIDO** aqui. Lidas **214/214** páginas.

---

## 12. O que esta ficha muda no corpus

- **Fecha a porta do erro "cúpula = abrigo".** Quatro níveis de vocabulário, e o intermediário (BARA) ainda deixa morrer por definição.
- **Dá o estatuto exato de 250 mph:** abrigo **residencial**, **fundo federal**, ≤ 16 pessoas, míssil 15 lb a 100/67 mph.
- **Estabelece ICC 500 como piso e FEMA como piso+** — quem cita só ICC 500 cita o mínimo.
- **Únicas espessuras do corpus vindas de ensaio de impacto com míssil declarado** (6" CA, 4" laje, 12 ga aço, CMU 6"/8" grauteado) — todas de **parede de abrigo**, não de casca curva.
- **Régua de duração e dotação** (2 h / 24 h; 5 cfm/pessoa; 1 galão/pessoa de água potável no furacão) para comparar qualquer "abrigo em cúpula" proposto.

**O que esta ficha NÃO autoriza escrever:** que a FEMA exige 250 mph para estruturas em geral; que uma cúpula de alvenaria de 6" é abrigo FEMA por ser "endurecida"; que a norma fornece vento de tornado modelado; que "abrigo" e "casa" têm o mesmo critério.

## Declaração de estado

- **Não homologada.** `estado_documental: homologado-documentalmente`. Homologação é ato do soberano.
- **Leitura:** integral, **214/214 páginas**.
- **Análise por unidade:** `unidades/A08.unidades.json` — 5 unidades, **5 PASS**, 0 REVISAR (sha256 `0b812734…`).
- **Conferência desta ficha contra as unidades:** U01 (p. 17) OK; U02 (p. 20) OK; U03 (p. 20) OK; U04 (p. 28) OK; U05 (p. 165) OK.
- **Proveniência:** documento público de terceiro; o binário não acompanha esta pasta.
