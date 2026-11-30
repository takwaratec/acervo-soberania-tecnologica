---
schema: ACERVO_FICHA_R1
ficha_id: FICHA_P01-01_ICC_500_2020
titulo: "Highlights of ICC 500-2020 — ICC/NSSA Standard for the Design and Construction of Storm Shelters"
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
eixo: CUPULAS-GEODESICAS
tipo_documental: norma-ou-regulamento
estado_documental: homologado-documentalmente
fonte_primaria: "FEMA / International Code Council — Highlights of ICC 500-2020, August 2021"
identificador: ICC 500-2020 (highlights)
doi: NOT_VERIFIED
source_url: NOT_VERIFIED
autor: "International Code Council (ICC) e National Storm Shelter Association (NSSA)"
ano: 2021
origem_heranca: DOM-HAB-R1
origem_local: _privado/fontes-documentais/DOM-HAB-R1/_recuperados_20261130/P01-01_ICC_500_2020_Highlights_FEMA.pdf
origem_sha256: 429291787a51f6265f00f34f0eaf9b7b59a7518e487424846858278b9c4a632e
origem_bytes: 1444871
data_revisao: 2026-11-30
texto_extraido_sha256: 0b61b229c38e92627a01b18920d53000713fcc1d2485257ff61308357c9a9ae7
texto_extraido_paginas: 19
texto_extraido_chars: 43084
extracao_propria: fitz 1.27.2.3, pagina a pagina, em 2026-11-30 — NAO herdada de 04_canonical
leitura: INTEGRAL — 19 paginas lidas, incluindo as 2 figuras de mapa de vento (lidas so por legenda) e as 4 notas de rodape
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
proveniencia: binario recuperado e custodiado em 2026-11-30 (o placeholder de 481 B do pacote historico foi substituido na copia de trabalho), conferido por sha256
mediada_por_terceiro: false
homologacao_automatica: false
---

# Highlights of ICC 500-2020

**International Code Council (ICC) e National Storm Shelter Association (NSSA)** (2021) ·
*Highlights of ICC 500-2020*, **19 p.** · identificador `ICC 500-2020` · **sem DOI** (documento
institucional)

## O que este documento é — e o que não é

**É um resumo das mudanças** da edição 2020 da norma ICC 500 em relação à de 2014 — **não é a
norma**. A página 2 declara isso literalmente:

> "Portions of this publication **reproduce excerpts** from ICC 500-2020 ICC/NSSA Standard for the
> Design and Construction of Storm Shelters (ICC 500), International Code Council, Inc., Washington,
> D.C. **Reproduced with permission**." — p. 2

Em dois sentidos: (a) o documento nomeia seções e requisitos, mas **não reproduz o texto normativo**
— quem precisa do critério completo precisa da norma; (b) cada afirmação aqui é **paráfrase
editorial do ICC**, não o texto exigível — quem cita esta ficha cita um resumo.

**O que o corpus ganha:** o único documento da gaveta que define, com número e seção, **o que é um
abrigo contra tornado/furacão nos EUA** — vento, míssil, ocupantes, separação ao fogo, revisão por
pares. É a **régua** contra a qual uma cúpula teria de ser medida se alguém alegasse que ela é
abrigo. Par natural da FEMA P-361 (A08).

---

## 1. Escopo e história da norma

> "**Residential storm shelters** serve occupants of dwelling units and have an occupant capacity
> **not exceeding 16 people**. **Community storm shelters** are … not residential storm shelters;
> they may include shelters intended for use by the general public, by occupants of a specific
> campus or building, or a combination of both." — p. 1


| item | valor | página | estatuto |
|---|---|---|---|
| história | comitê **2003**; edições **2008, 2014, 2020** | 1 | declaração editorial |
| abrigo residencial | capacidade **≤ 16 pessoas** | 1 | **normativo** (via resumo) |
| abrigo comunitário | qualquer abrigo que não seja residencial | 1 | **normativo** |
| referência nos I-Codes | IRC e IBC desde **2009**; gatilho em **IBC §423**; guia correlato **FEMA P-361**, 4ª ed., abril/2021 | 1, 10 | **normativo** (via resumo) |

**Decisão: `PASS`.** O recorte de 16 pessoas separa **abrigo residencial** de **comunitário** e, com
isso, **dois regimes de exigência** (densidade, acessibilidade, ventilação, sanitários). Citar
"abrigo ICC 500" sem dizer qual apaga metade do requisito. A história da norma (comitê em **2003**;
edições de **2008, 2014 e 2020**) está na p. 1.

---

## 2. O número que o corpus mais usa — e o papel dele

> "The following structures must include a storm shelter constructed in accordance with ICC 500
> when located in a **250 mph wind speed zone for tornadoes** per Figure 304.2(1) of ICC 500: 911
> call stations; emergency operations centers; fire, rescue, and ambulance stations; police
> stations; K-12 school buildings with an occupant load of **50 or more**." — p. 1

| item | valor | página | estatuto |
|---|---|---|---|
| zona de vento que obriga abrigo | **250 mph ≈ 402 km/h** (tornado), Fig. 304.2(1) | 1 | **normativo condicional** (via IBC §423) |
| estruturas obrigadas | 911, COE, bombeiros/resgate/ambulância, polícia; escolas K-12 com **≥ 50** ocupantes | 1 | **normativo condicional** |

**Decisão: `PASS` com ressalva de leitura — achado crítico da ficha.**

**250 mph não é o requisito de projeto de toda estrutura.** É **gatilho geográfico** que obriga
certas ocupações críticas a *incluir* um abrigo. Uma casa comum não é obrigada por esse número; uma
escola com ≥ 50 ocupantes é, **se** estiver na zona de 250 mph.

**O mesmo 250 mph tem outro papel na FEMA P-361 (A08)**: lá é **carga de projeto de abrigo
residencial** elegível a financiamento FEMA. Mesmo número, **dois papéis** — *condição de
obrigatoriedade* aqui, *critério de dimensionamento* lá. Somar as duas fichas sem ler o `estatuto`
produz erro.

---

## 3. Critérios estruturais e de ensaio

> "The standard requires testing where the capacity of the storm shelter envelope **cannot be
> determined by engineering calculations**." — p. 3

> "Loads and load combinations derived from … **ASCE 7**, Minimum Design Loads and Associated
> Criteria for Buildings and Other Structures **(2016) are required** for storm shelter design.
> Wind load parameters that are modified by ICC 500 for all shelters include **wind speed, exposure
> category, directionality factor, and enclosure classification**. For tornado storm shelters,
> changes in **internal pressures due to atmospheric pressure change and topographic effects** must
> also be considered." — p. 3

| requisito | o que o resumo declara | página | estatuto |
|---|---|---|---|
| base de cargas | **ASCE 7 (2016)**, modificado pelo ICC 500 em velocidade, exposição, direcionalidade e vedação | 3 | **normativo** |
| tornado: pressão interna | variação por **mudança de pressão atmosférica** e **efeitos topográficos** | 3 | **normativo** |
| cargas além do vento | chuva, carga viva de piso e cobertura, hidrostática e inundação, **diferentes do ASCE 7** | 3 | **normativo** |
| blindagem (*shielding*) | **proibido** reduzir carga por causa de edifício vizinho — "porque o outro pode falhar" | 3 | **normativo** |
| conexões com o hospedeiro | deve resistir à **força máxima** transmitida | 3 | **normativo** |
| mísseis | tamanho depende do **tipo de tempestade**; velocidade depende de tipo, vento e **orientação** | 3 | **normativo** |
| *laydown* e queda | novos **raio de queda** e **raio de tombamento**; impacto somado à carga viva de cobertura; **fator mínimo 2,0** × peso | 3, 9 | **normativo** |
| fundações | ACI **318** (ou **332** para unifamiliar/duplex) | 3–4 | **normativo** |
| vedações | juntas, vãos e penetrações; acima do limite → **proteção de abertura**; junta pré-moldada até **¾ in** (parede ≥ 6 in, laje ≥ 4 in) | 3, 10 | **normativo** |
| penetração circular | limiar para exigir IPS sobe de **2¹⁄₁₆ in** para **2½ in** | 10 | **normativo** |

**Conversões da ficha (não estão na fonte):** 2¹⁄₁₆ in = 52,4 mm; 2½ in = 63,5 mm; ¾ in = 19,0 mm.

**Decisão: `PASS`.** A frase sobre blindagem é o princípio de projeto mais valioso do resumo:
*"not permitted to lessen wind loads … because **the other building may fail**"* (p. 3). Proximidade
de outra construção **não é alívio**.

---

## 4. Mísseis de impacto — o critério que decide se uma cúpula pode ser abrigo

> "Resistance to wind-borne debris hazards is addressed through **missile impact testing
> requirements**. Representative test missile sizes are a **function of the shelter's designated
> storm type**, whereas test missile speeds **vary with storm type, shelter design wind speed, and
> orientation** (vertical or horizontal) of the shelter assembly or component." — p. 3
> (com os *bullets* da página removidos entre as duas frases)

> "The weight and weight tolerances for both tornado and hurricane missiles are **unchanged**, but
> missile lengths are now provided in **ranges** (e.g., **10 feet to 15 feet for tornado missiles**)
> instead of lengths with tolerances … Because impact energy and momentum are **independent of
> missile length**, the range of missile lengths has increased significantly … accounts for
> differences across **allowable missile wood species**." — p. 15

| item | valor | página | estatuto |
|---|---|---|---|
| comprimento do míssil de tornado | faixa **10 a 15 pés** (3,05 a 4,57 m) — "e.g." | 15 | **normativo** (exemplo de faixa) |
| peso e tolerâncias | **inalterados** na edição 2020 | 15 | **normativo** |
| energia × comprimento | energia e momento **independem do comprimento**; a faixa acomoda **espécies de madeira admissíveis** | 15 | justificativa editorial |
| teste de pressão | **estática e cíclica** para abrigos e componentes | 5 | **normativo** |
| portas | dupla com hardware igual: ensaia **uma** folha; hardware diferente: **as duas**; novos critérios para rolante e seccional | 15 | **normativo** |
| *spall* | distância ao anteparo esclarecida; exceção **deletada** | 15 | **normativo** |

**Decisão: `PASS`.** O achado que a ficha preserva: **a energia do míssil é o critério, e ela
independe do comprimento.** Ler "10 a 15 pés" como ensaio "mais brando" (ou mais severo) é erro: a
faixa acomoda espécies de madeira com a mesma massa e a mesma velocidade. **Peso e tolerâncias não
mudaram.**

**O que isso diz ao corpus, sem que a fonte diga:** nenhuma fonte da gaveta submete uma cúpula a
ensaio de míssil ICC 500 — Park 2022 mede pressão de vento em domo aberto, Velasco mede fluxo
térmico, Fuller descreve geometria. **A distância entre "a norma define o míssil" e "o sistema
absorve o míssil" é a lacuna experimental do corpus**, e segue aberta.

---

## 5. O que mudou em 2020 — governança, uso e manutenção

É a maior parte do documento (pp. 6–15): as mudanças que importam a quem **opera** o abrigo, não só
a quem o projeta.

| mudança | conteúdo | página |
|---|---|---|
| **revisão por pares (109.2)** | 2014: capítulos **3, 5, 6, 7**; 2020 acrescenta **cap. 4** e **§§ 106, 107, 110, 111** | 7 |
| **contratação e independência** | revisor contratado pelo **proprietário**, "to discourage potential peer reviewer bias"; 109.3 exige **declaração de conflito**; 109.4, **qualificação documentada**; 109.5.1 manda alterações no sistema resistente ao revisor | 7 |
| **novos 108, 113 e Ap. A** | operação/manutenção no alvará **e** SSPEOP para o *certificate of occupancy* (§108); avaliação e reparo de abrigos existentes (§113); plano **opcional** (Ap. A) | 6, 7, 15 |
| **submissões (106.1)** | exigidas em **todo** alvará, seladas por **RDP** (antes: só "onde exigido pelo AHJ") | 6 |
| **gatilho de ocupação** | de "**mais de 50**" para "**50 ou mais**"; limiares de revisão por pares, separação ao fogo e cap. 7 **caem em 1** | 6 |
| **separação ao fogo (603.1)** | mínimo **2 horas** entre abrigo comunitário e o restante do edifício, com exceções | 13 |
| **novo 602.1, proteção contra incêndio** | sistemas exigidos no uso normal **não** precisam funcionar no evento de projeto | 12 |
| **ventilação mecânica** | **5 pé³/min por ocupante** em tornado e furacão | 14 |
| **novos 507.3 e 508.7** | ferragem no lado desprotegido **travada/desabilitada** contra destravamento por detrito; placa em **cada** abertura avisando que ela sai do abrigo | 12 |
| **míssil e penetração** | faixa de 10–15 pés, peso inalterado; limiar de IPS na penetração circular de 2¹⁄₁₆ in para **2½ in** | 10, 15 |
| **cargas novas** | roda de veículo (tipicamente abrigo enterrado) e carga viva de piso por tipo de tempestade; junta pré-moldada até **¾ in** | 8, 10 |
| **clima** | novas cartas de chuva 100 anos/1 h (Alasca, Havaí, oeste dos EUA) e dado local aprovado; carta de vento de furacão com dados **até 2018**, **10.000 anos** de recorrência; **Alasca** passa a critérios de furacão | 8–9 |
| **mat. perigosos (cap. 4)** | seção **deletada** por poder atrasar abrigos urbanos | 10 |

**Decisão: `PASS`.** A mudança de 2020 é **de governança, não de carga**: o maior bloco trata de
quem revisa, quem paga o revisor e quem mantém o abrigo — não de quanto vento ele resiste. O
problema que a norma resolveu foi **de independência**, não de engenharia. E §113 (avaliação,
manutenção e reparo de abrigo existente) e §108 (responsabilidade do proprietário) são **novos**
(pp. 6–7): a vida útil do abrigo passa a ser objeto da norma.

---

## 6. Valores tipados — tudo que o resumo afirma em número

| # | grandeza | valor | unidade | página | estatuto |
|---|---|---|---|---|---|
| 1 | capacidade máxima de abrigo residencial | 16 | pessoas | 1 | **normativo** |
| 2 | zona de vento que obriga abrigo (tornado) | 250 (≈402) | mph (km/h) | 1 | **normativo condicional** |
| 3 | carga de ocupantes em escola K-12 obrigada | ≥ 50 | pessoas | 1 | **normativo condicional** |
| 4 | comitê / edições | 2003 / 2008, 2014, 2020 | ano | 1 | declaração editorial |
| 5 | base de cargas | ASCE 7 (2016) | — | 3 | **normativo** |
| 6 | fator de impacto de detrito em queda | ≥ 2,0 | × peso | 9 | **normativo** |
| 7 | junta pré-moldada / espessura para a exceção | ¾ / 6 e 4 | in | 10 | **normativo** (exceção) |
| 8 | limiar de penetração circular para IPS | 2½ (antes 2¹⁄₁₆) | in | 10 | **normativo** |
| 9 | revisão por pares: 2014 → 2020 | 3, 5, 6, 7 → + cap. 4 e §§ 106, 107, 110, 111 | — | 7 | **normativo** |
| 10 | limiar de ocupação → revisão por pares e cap. 7 (antes/agora) | > 50 / ≥ 50 | pessoas | 6 | **normativo** |
| 11 | separação ao fogo entre abrigo comunitário e hospedeiro | 2 | horas | 13 | **normativo** |
| 12 | taxa de ventilação mecânica | 5 | pé³/min/ocupante | 14 | **normativo** |
| 13 | faixa de comprimento do míssil de tornado | 10 a 15 (3,05 a 4,57) | pés (m) | 15 | **normativo** (exemplo) |
| 14 | igualdade de peso e tolerância do míssil | inalterada | — | 15 | declaração editorial |
| 15 | intervalo médio de recorrência do mapa de furacão | 10.000 | anos | 8 | **normativo** |
| 16 | ano de dados no modelo de furacão | até 2018 | ano | 8 | declaração editorial |
| 17 | versão do guia FEMA correlato | P-361, 4ª ed., abril/2021 | — | 10 | referência |

**Nenhuma linha é medição.** São **critérios normativos** (o valor a atender) e **declarações
editoriais** (o que o ICC relata que mudou). A ficha não confunde: a linha 1 é o que se deve
cumprir; a linha 4 é o que se deve ler como histórico.

---

## 7. Limitações — o que este documento **não** pode sustentar

1. **É resumo, não norma:** cita seções e resume mudanças; não dá o texto de nenhum critério (p. 2).
   Onde há divergência de interpretação, a fonte é a norma — e ela não está no corpus.
2. **Norma americana**, para jurisdições dos EUA: não é norma brasileira e não se transfere por
   analogia.
3. **Abrigo não é habitação.** O objeto é *storm shelter* — sobrevivência por tempo limitado — **não**
   edifício de ocupação permanente. Um domo habitado **não** é abrigo ICC 500 pelo fato de ser domo.
4. **250 mph é gatilho de obrigatoriedade**, não o vento de projeto universal (p. 1).
5. **As Figuras 1 e 2 são mapas em imagem** e a extração devolve só o título: **a ficha não cita
   vento de projeto para nenhum local**.
6. **Sem verificação de sistema construtivo** nem certificação de tipologia. Sem DOI e sem URL.
8. **Em quatro pontos o resumo remete à FEMA P-361** (notas 1–4, pp. 10, 11, 13) para "amendments
   to this standard requirement": há uma camada de requisito **fora** dele, que a ficha registra e
   não inventa.

---

## 8. O que esta ficha muda no corpus

- **Dá a régua numérica do abrigo:** 250 mph (condicional), míssil de 10–15 pés, impacto 2,0,
  separação de 2 h, ventilação de 5 pé³/min/ocupante. Sem isso, "abrigo" era adjetivo.
- **Fixa os dois papéis do 250 mph:** **gatilho** aqui, **carga de projeto** na FEMA P-361 (A08) —
  impede somar o mesmo número como se fosse uma coisa só.
- **Separa abrigo residencial (≤ 16) de comunitário** e mostra **dois regimes** — derruba
  "requisitos ICC 500 para abrigo" sem qualificador.
- **Registra que a edição 2020 mexeu em governança e vida útil**, não em carga: revisão por pares
  ampliada, revisor contratado pelo proprietário, §113, §108 e Apêndice A.
- **Preserva o princípio de blindagem:** proximidade de outro edifício **não** alivia carga (p. 3).
- **Deixa explícita a lacuna:** nenhuma fonte da gaveta submete uma cúpula ao ensaio de míssil e
  pressão exigido. A norma define o alvo; o corpus não tem o tiro.

**O que esta ficha NÃO autoriza escrever:** que uma cúpula geodésica atende ICC 500; que 250 mph é
o vento que "a cúpula precisa resistir"; que o abrigo é residência; que a norma foi adotada no
Brasil; que ventilação, sanitários ou sinalização valem para habitação comum; que a ICC 500
certifica produto; que "10–15 pés" significa míssil menor que o de 2014.

---

## 9. Fonte e integridade da extração

| item | valor |
|---|---|
| arquivo | `_privado/fontes-documentais/DOM-HAB-R1/_recuperados_20261130/P01-01_ICC_500_2020_Highlights_FEMA.pdf` |
| bytes | 1.444.871 |
| sha256 | `429291787a51f6265f00f34f0eaf9b7b59a7518e487424846858278b9c4a632e` |
| páginas | **19** (15 numeradas + capa, créditos, sumário) |
| texto extraído | `sha256 0b61b229c38e9262…`, **43.084 chars**, extração própria de 2026-11-30 |
| leitura | **integral** — 19/19 |
| hashes | conferem com `ICC500.unidades.json` (medidos) |

**Marcas da extração, preservadas de propósito:**

- **O placeholder de 481 bytes.** `03_originais/` traz para este documento um arquivo de **481
  bytes** com hash diferente (`0a258d47…`) — **não é o PDF**. O binário real (1.444.871 bytes,
  `42929178…`) está em `_recuperados_20261130/`, e é o que esta ficha usa.
- **Paginação dupla:** as páginas **impressas** vão de 1 a 15 (PDF 5 = p. 1), e os números desta
  ficha são os impressos; capa, créditos e sumário não têm número.
- **Figuras 1 e 2 são mapas de vento em imagem** e a extração devolve só título e fonte ("SOURCE:
  ICC 500 (2020) FIGURE 304.2(1); USED WITH PERMISSION"): **nenhuma afirmação vem de leitura de mapa.**
- **Notas 1–4** (pp. 10, 11, 13) com "Ibid." e remissão à FEMA P-361 **embutidas no corpo** como
  sobrescrito ("General:1", "siting:2"): lidas como notas, não como conteúdo.
- **Marcadores de lista quebrados** (glifo de *bullet* como linha isolada). Preservado.
- **Ponto e vírgula fora de ordem no original** (`"storm shelters (ICC 500). , is a referenced
  standard"`, p. 1): a ficha cita a ideia, não o literal.

## Declaração de estado

- **Não homologada.** `estado_documental: homologado-documentalmente`; homologação é do soberano.
- **Leitura:** integral, 19/19 páginas.
- **Análise por unidade:** `unidades/ICC500.unidades.json` — **5 unidades, todas `PASS`**
  (natureza do documento, gatilho de 250 mph, critério de míssil, faixa de comprimento, revisão por
  pares).
- **Achados fora das unidades:** (a) a queda do limiar de 51 para 50 ocupantes (p. 6) e suas
  consequências; (b) o fator de impacto mínimo de 2,0 (p. 9); (c) a ventilação de 5 pé³/min/ocupante
  (p. 14); (d) as notas que remetem a requisitos FEMA fora do resumo; (e) o placeholder de 481 bytes
  em `03_originais/`.
- **Pendência aberta:** obter a **ICC 500-2020 integral** para conferir §304.2(1), §402.1, §502 e
  cap. 8 — o resumo não os reproduz.
- **Proveniência:** o binário real está fora do repositório, em `_privado/`; o `sha256` é
  `NÃO MEDIDO` fora da base local.
