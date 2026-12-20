---
schema: ACERVO_CAPITULO
gaveta: mamona-agroenergia
frente: MAMONA-AGROENERGIA
tipo_documental: sintese-critica
estado_documental: em-revisao-documental
homologacao_automatica: false
data_revisao: 2026-12-16
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
titulo: "A mamona por inteiro: o óleo que vira poliuretano, graxa e combustível — e o veneno que se concentra na torta"
---

# A mamona por inteiro: graxas, lubrificantes, combustível e o veneno

> **Síntese.** A mamona (*Ricinus communis* L.) é a planta que dá origem ao poliuretano vegetal desta
> gaveta, mas o óleo dela faz três coisas que a gaveta nunca contou: **espessa quase toda graxa de
> lítio** (o sabão de 12-hidroxiestearato de lítio sai do óleo de mamona hidrogenado), **lubrificou
> os motores rotativos da aviação** (até 30% misturado ao combustível), e **foi a aposta do programa
> brasileiro de biodiesel** — que não decolou porque o óleo é viscoso demais para a norma. E o veneno:
> **ricina**, uma proteína inativadora de ribossomos, que fica no endosperma da semente e se
> concentra na **torta** (não no óleo — a partição exclusiva não foi demonstrada). **Não é antraz** — antraz é bactéria (*Bacillus anthracis*), ricina é
> proteína; não têm relação. E o **mercado**: a Índia faz ~90% da mamona do mundo, o Brasil caiu
> para **~2%** (43,6 mil t em 2025, 94% na Bahia), e desde 2024 o país **importa mais óleo de mamona
> do que exporta** (8,5 mil t em 2025, 99% da Índia; 5 mil t de exportação em 2022, 609 t em 2025).
> Nada aqui é homologado; é leitura em revisão documental.

---

## 1. O que este capítulo é, e o que não é

**É** o capítulo de contexto que faltava à gaveta: a planta e o óleo que a frente trata
([index](../pu-vegetal/index.md)), os usos industriais que não são PU, o combustível e a toxina — com a fonte e o
local de cada número.

**Não é** ficha de fonte (não há ficha), não homologa, não substitui o
[estado-da-arte](../pu-vegetal/estado-da-arte.md) nem o [mapa de evidências](../pu-vegetal/mapa-de-evidencias.md). Onde o número
vem de página de PDF custodiado, a página está citada; onde vem de página web, o **recorte local**
está indicado e o arquivo está em `_privado/governanca-operacional/extracoes/pu-vegetal/mamona-20261216/`
(manifesto com `sha256` em `MANIFESTO_FONTES_MAMONA_20261216.json`).

**Nada é custodiado no Drive**: o `rclone` está com `invalid_grant` (exige reconexão OAuth do
soberano). A custódia desta rodada é local, em `_privado`.

---

## 2. A planta e o óleo

*Ricinus communis* L. (Euphorbiaceae) — a mamoneira. O óleo sai da semente: **50% de rendimento**
(Embrapa Ageitec, "Óleo e coprodutos"), **40–43%** (Embrapa, página da mamona sem ricina GM),
**35–55%** (Embrapa ComTec 171, p. 1). Os três números não batem e não devem ser harmonizados: são
cultivares, métodos e anos diferentes.

O que faz a mamona diferente de qualquer outra oleaginosa: **cerca de 90% da massa dos ácidos
graxos é ácido ricinoléico** (C18:1, 12-OH) — um ácido graxo com uma **hidroxila no meio da
cadeia** (Embrapa Ageitec; Rocha et al., 2013, p. 793: "aproximadamente 90% da massa do ácido graxo
... é ácido ricinoléico"). Essa hidroxila é o que dá ao óleo:

- **viscosidade maior que a de qualquer outro óleo vegetal** — por pontes de hidrogênio intra e
  intermoleculares (Embrapa Ageitec);
- **solubilidade em álcool** (metílico, etílico) — o que nenhum outro óleo vegetal comum tem;
- **valor de hidroxila de 163 mg de KOH/g** e **funcionalidade 2,7** (Rocha et al., 2013, p. 794) —
  é este número que interessa ao PU: o óleo é, ele mesmo, um **poliol**.

Cadeia do óleo, em três pontos: `OH` (→ poliuretano, graxa), `C=C` no C9 (→ dupla ligação, cura,
alterações), `COOH` (→ sabão, éster). O ComTec 171 (p. 1) registra que o óleo "é impróprio para o
consumo humano" e "o mais tradicional e importante subproduto da mamona é a torta".

As cultivares de referência da Embrapa na página (Figura 1): **BRS Nordestina, BRS Energia, BRS
Paraguaçú**.

---

## 3. Graxas e lubrificantes — o uso mais antigo e o mais invisível

### 3.1 O sabão que espessa a graxa de lítio

A graxa é **5–30% espessante + 65–90% lubrificante líquido** (Journal of Synthetic Lubrication,
2001). Num país que consome graxa industrial, o espessante mais comum é o sabão de lítio, e **o
sabão de lítio é feito de 12-hidroxiestearato de lítio** — obtido do **óleo de mamona hidrogenado**
(Tese UFRJ — Produção de biograxas, 2014, que cita Pryde, 1979: "a principal matéria-prima para
graxas, cujo espessante é sabão, o hidroxi estearato de lítio, é um derivado do óleo de mamona").

A cadeia é esta: óleo de mamona → hidrogenação → **ácido 12-hidroxiesteárico** → saponificação com
LiOH → **12-hidroxiestearato de lítio** → graxa de lítio. Não é uma aplicação exótica: é o uso que
mantém o insumo em circulação industrial mesmo quando o biodiesel não compra o óleo.

Os "óleos vegetais totais" para graxa existem (sabão **e** lubrificante vegetais, com 20% de sabão,
usando óleo de mamona: 2006; na base do processo, Journal of Synthetic Lubrication, 2001) — com a
vantagem declarada da biodegradabilidade e o problema declarado: a **estabilidade à oxidação**
(Dwivedi & Sapre, apud Tese UFRJ, 2014) e a faixa de uso: óleos vegetais como lubrificantes vão
"de −40 °C até no máximo 120 °C" (Rudnick, 2005, apud Tese UFRJ, 2014), e "não há produção de óleo
vegetal suficiente globalmente que permita o uso generalizado destes óleos como lubrificantes".

### 3.2 O óleo como lubrificante: por que funciona e onde falha

**Funciona** porque o ácido ricinoléico é **polar**: a hidroxila atrai o metal, o filme se adere e
a capacidade de carga em lubrificação de contorno é alta (Penrite, "The Rise and Fall of Castor
Oil", 2014). A experiência histórica é a dos motores rotativos da aviação do 1914–1918: como o
rotativo não tem cárter, o óleo ia misturado ao combustível — **até 30%**, conta Lansdown & Lee
("Aviation Lubricants", 11.2.1) — em regime de perda total, e a distribuição era tão violenta que só
o óleo vegetal insolúvel no combustível permanecia (o mineral dissolvido não segurava o filme). O
mesmo texto registra o consumo (Le Rhône: ~4 L/h num motor de 90 hp), a película de verniz polimerizado
que "lacava" o motor — e o efeito lateral: a película protegia da corrosão. **Castrol R40** ainda é
fabricado para rotativos antigos que restam voando. Há documento: a Rolls-Royce, em 19 de abril de
1920, responde "pure castor oil is quite satisfactory for lubricating aero engines. It is much better
than pure mineral oils. Great care should be taken to ensure that the castor oil is free from
acids."

**Falha** por: estabilidade oxidativa ruim — **goma** e verniz (Penrite: "excessive gum deposits
resulting in almost continual oil changes"; a própria revista da época), viscosidade muito alta a
frio e queda rápida a quente (idem), e o preço/fornecimento: o Air Ministry britânico abandonou o
óleo de mamona em **1929** por "availability and cost of petroleum-based oils" (SAE 810849, resumo).
Até a década de 1930 não foi substituído nas corridas; nas décadas seguintes, sim.

---

## 4. Combustível — a promessa que não decolou

A mamona foi a **carro-chefe** do Programa Nacional de Produção e Uso do Biodiesel (PNPB, 2004): o
Decreto 5.297/2004 instituiu o **Selo Combustível Social** com coeficiente de redução diferenciado
de 0,775 para o biodiesel de **mamona** produzido no Norte, Nordeste e semiárido (art. 2º). A
cartilha do MDA dá a escala: agricultores familiares (maioria Nordeste/semiárido) cultivaram **13
mil hectares** e venderam **5,8 mil toneladas** de grão em 2008; **46 mil hectares** e **24 mil
toneladas** em 2009.

E não virou combustível. A razão é físico-química e está declarada em todas as fontes:

- **viscosidade**: o óleo de mamona é "11 a 17 vezes superior à do diesel" (Tese FUGR); a Embrapa
  (2007, citando a Fundação Centro Tecnológico de Minas Gerais, 1983) fala em valores "100 vezes
  superiores"; "somente a mamona apresenta restrições à produção de biodiesel, em função de sua
  elevada viscosidade";
- a **Resolução ANP nº 7/2008** fixa viscosidade cinemática entre **3 e 6 mm²/s** — e o biodiesel
  feito **somente** de mamona "não é adequado às especificações técnicas de densidade e
  viscosidade" (Tese FUGR, lendo a Resolução); a saída é a **mistura** (blenda);
- a transesterificação em si é possível (rendimentos de 67–70% em rota metílica variável; a
  solubilidade em álcool atrapalha a separação glicerol/biodiesel — resumo SBQ).

O balanço de 2012 do caderno da Comissão de Agroenergia da ANA é a frase de encerramento: "não há
até hoje biodiesel feito de mamona" — e por isso mesmo as cooperativas do semiárido "planejam ...
criar pequenas unidades de esmagamento ... buscando outros mercados mais nobres" (farmacêutico,
cosmético, óleos industriais).

**Interpretação (do autor, não resultado medido):** o fracasso como combustível não é fracasso do
óleo. É a norma de combustível que não aceita a viscosidade — a mesma propriedade que faz do óleo
um bom lubrificante e um poliol. A leitura de que as três aplicações competem pelo mesmo insumo e
que o preço da viscosidade decide o mercado é **hipótese**, coerente com os dados de cada ramo, mas
não demonstrada por séries de preço (não medidas).

---

## 5. O mercado — quem planta, quem exporta, e o Brasil importador

### 5.1 A produção mundial: Índia ~90%, Brasil ~2%

Dados FAOSTAT (**snapshot datado**, consultado em 2026-12-16 via três fontes secundárias que
reproduzem a série — a extração primária arquivada não foi consultada; a versão da FAOSTAT deve ser
conferida antes de tratar a participação como exata):

| país | 2023 (t) | 2024 (t) | participação 2023 |
|---|---:|---:|---:|
| Índia | 1.979.718 | 1.587.531 | ~90% |
| Moçambique | 73.648 | 73.598 | 3,35% |
| **Brasil** | **43.064** | **39.844** | **1,96%** |
| China | 20.000 | 20.000 | 0,91% |
| Tailândia | 12.000 | 12.000 | — |
| total mundial | ~2,2 milhões | ~1,82 milhão | — |

A participação de 2024 (Brasil 39.844 ÷ 1,82 mi) é **~2,2%** — a ordem de grandeza é a mesma:
"menos de 10%" está certo; "cerca de 2%" é mais informativo.

Fontes: Indian Journal of Agricultural Marketing 39(3), 2025, p. 83 (tabela FAOSTAT 2025: Índia,
Moçambique e Brasil somaram 95,26% da produção de 2023; Índia 19,79 lakh t = 1,98 mi t); Tridge
(FAO code 0265, 2023: Índia 2,0 bi kg, Moçambique 73,6 mi kg, Brasil 43,1 mi kg, China 20,0 mi kg,
Tailândia 12,0 mi kg); GlobalStatsX (FAOSTAT 2024: Índia 1.587.531 t, Moçambique 73.598, Brasil
39.844, China 20.000). As três contam a mesma coisa e batem no essencial — e o número de Moçambique
(73.648 t) é o mesmo no IJAM e no Tridge; a China aparece em queda em 5 anos (170 mi kg → 20 mi
kg, Tridge).

**A ressalva do soberano está certa na ordem de grandeza**: o Brasil é **menos de 10%** do montante
global — hoje, **cerca de 2%**. E a produção **está crescendo**, pelo IBGE: 39,8 mil t em 2024 →
**43,6 mil t em 2025** (+9,5%), em **49,2 mil ha** colhidos, com **94,4% na Bahia** (região de
Irecê); o rendimento subiu de 567 kg/ha (2015) para 887 kg/ha (2025). O piso recente foi 2017
(13,5 mil t); desde 2020 vem acima de 35 mil t. A **Conab** (2º levantamento 2026/27, nov/2026)
trabalha a safra agrícola — 114,2 mil t em 2026/27, −5,6% ante 2025/26 —, número **diferente** do IBGE
(que mede o ano civil) porque são metodologias distintas: **metodologias diferentes, não usar um para corrigir o outro**. O próprio
boletim da Conab cita o movimento de importação.

**A ressalva "China e Índia como maiores exportadores" precisa de correção:** os dois são os maiores
produtores, não os dois maiores exportadores. A Índia exporta o **óleo** (não exporta nem importa
semente — NCDEX, 2024); a China **importa óleo da Índia**, converte em derivados e revende como
produto de alto valor agregado (IJAM, 2025, p. 83) — a China é o grande **transformador**, não o
segundo exportador de óleo (**hipótese**, não fluxo de derivados verificado). Em 2024 o WITS/UN
Comtrade lista **Índia, Países Baixos e Alemanha** como primeiros exportadores de óleo de mamona —
a China não aparece em segundo. O segundo exportador de óleo, **historicamente**, era o **Brasil**
(Embrapa Ageitec, "Estatísticas", página atualizada em 2022, que situa o Brasil em segundo lugar e
registra 2001 como o ano em que a Índia respondeu por 85% das exportações mundiais). **Já não é**:
em 2024 o ranking de exportadores do WITS/UN Comtrade tem Índia, Países Baixos e Alemanha — sem o
Brasil entre os três primeiros (dado de 2024; não se afirma a posição de 2026).

Histórico de uso para **iluminação** — a lamparina: a mamona tem uso antigo como óleo de lâmpada. No
**Egito antigo**, Miniaci et al. (2018) registram oferta de óleo de mamona para as lamparinas do
templo de Amun (século VIII a.C.; para os trabalhadores de Deir el-Medina o uso é apresentado como
possibilidade, não certeza) e Copley et al. (2005, doi:10.1039/B500403A) identificaram óleo de
mamona em resíduos de lâmpadas arqueológicas de Qasr Ibrim. Para **Pérsia** e **Índia** a
Encyclopaedia Iranica registra o uso de óleo de rícino em lamparinas das camadas pobres (*čerāḡ-e
mūšī*) e o *Travancore State Manual* (Índia, séc. XX) descreve o óleo de mamona "comumente usado
como óleo de lamparina"; a lâmpada de querosene torna-se popular **por volta de 1850–1860** (Wikipedia "Oil lamp": a Argand
é substituída pela de querosene por volta de 1850; Hołubiec, *The History of Kerosene Lamps*, 1971,
p. 767 (p. 30 do PDF), situa a rápida popularização europeia por volta de 1860) — a data é de ordem de grandeza; na Pérsia, a Iranica
situa o querosene como fonte principal **após 1890** — abandono gradual, não substituição num ano
(E'temad al-Saltana escreve em 1886, com exagero, que a naftha já substituía o óleo de rícino). Para a **China antiga** a busca desta rodada não achou fonte primária
suficiente — fica como pesquisa em aberto, **não** como ausência.

### 5.2 O Brasil era o maior — e perdeu o posto em 1982

| ano | produção mundial (t) | Brasil | Índia | China | fonte |
|---|---:|---:|---:|---:|---|
| 1962 | 404.961 | **56%** | 24% | 9% | FAO 2014, Univates |
| 1972 | 646.158 | **60%** | 23% | 11% | idem |
| 1974 | ~1,10 mi t (derivado de 573 mil t / 52%) | **~52%** (573 mil t) | — | — | Agroanalysis (FGV) |
| 1982 | 727.726 | 26% | 47% | 21% | idem |
| 1992 | 1.053.120 | 10% | 59% | 28% | idem |
| 2002 | 909.304 | 19% | 47% | 29% | idem |
| 2012 | 1.900.489 | **1%** | 86% | 9% | idem |
| 2023 | ~2,2 mi t | 1,96% | ~90% | 0,91% | FAOSTAT |

(Fonte do bloco 1962–2012: Silva et al., *Análise da oferta brasileira de mamona 1961–2012*,
Estudo & Debate, tabela 2, p. 10–11; FGV/Agroanalysis: "em 1974 a produção brasileira ...
chegou a representar cerca de 52% do total mundial (573 mil t) ... Desde 1982, o Brasil deixou de
ser o maior produtor de mamona, superado pela Índia". A linha de 1974 é derivada: se 573 mil t são
~52% do mundo, o total fica em ~1,10 milhão t — a fonte dá o valor brasileiro e a participação, não
o total mundial.)

Os marcos do declínio, todos com documento:

- **1952** (IEA-SP): o Brasil era "o maior produtor e exportador" do mundo; a Bahia na liderança,
  São Paulo em segundo; as compras eram **principalmente dos Estados Unidos**; o valor do óleo já
  superava o da baga.
- **1974** (auge): 52% da produção mundial; o óleo também no auge; a criação da **Coceom**
  (Comissão Coordenadora das Exportações de Óleo de Mamona) para conter a queda de preço; quotas
  até a extinção em **1980** (Agroanalysis/FGV).
- **1981/82**: a Índia ultrapassa o Brasil na produção e no mercado de óleo; **1983/84**: a China
  também, "ligeiramente" (Agroanalysis). A década de 1980 é a saída definitiva do topo.
- **2004/2005**: o Nordeste fazia 97% da safra nacional, a Bahia 87% (Irecê) (ver Silva et al.,
  Estudo & Debate; e os dados do PNPB).
- **1984/85**: a Bahia chegou a **340 mil hectares** de mamona (IBGE, citado por Repórter Brasil /
  BiodieselBR, 2009) — hoje são 49,2 mil ha no país inteiro (IBGE/PAM).

### 5.3 O Brasil hoje importa o óleo que já usou

Comex Stat (Aduana/MDIC), NCM 1515.30.00 "óleo de rícino (mamona) e frações":

| ano | importação | exportação |
|---|---:|---:|
| 2022 | 93 t | 5.000 t |
| 2023 | — | 4.900 t |
| 2024 | 2.400 t | ~1.100 t* |
| 2025 | **8.500 t** / US$ 14 mi | 609 t |
| jan–out 2026 | 4.600 t / US$ 7,4 mi | 298 t |
| jan–set 2026 (acumulado do ano) | 7,3 mi US$ | 0,65 mi US$ |
| out/2025–set/2026 (12 m) | 5,0 mil t / US$ 8,2 mi (Índia 94%) | 335,7 t / US$ 965 mil |

Fontes: Biomercado (3 dez 2026), lendo Comex Stat; ncmbrasil (Comex Stat, 12 meses até set/2026,
que mostra a Índia com **94,0%** do valor e as importações em queda de 40,6% na janela anual —
por baixo dos US$ 14 mi por volume); *2024 pela UN Comtrade/WITS (exportação ≈ 1.131 t / US$ 2,93
mi; importação ≈ 2.442 t; 2025 importação ≈ 8,73 mil t / US$ 15,17 mi — próximos, não idênticos aos
números do Comex Stat porque as janelas e as fontes de reporte diferem). **A virada é 2024**: "o
país, que até 2023 vendia mais óleo de mamona do que comprava, passou a ser importador líquido a
partir de 2024" (Biomercado). A leitura é por **ano** — não é condição permanente — e a janela de
12 meses até set/2026 não é o acumulado jan–out/2026: são recortes distintos.

Isso responde à pergunta do soberano: **"provavelmente importamos muitos derivados de mamona, se
não o próprio óleo" — sim, o próprio óleo, e desde 2024 mais do que se exporta.** A semente também
entra: NCM 1207.30.90 — **1,1 mil t e US$ 846 mil nos 12 meses até set/2026, 100% do Paraguai**
(ncmbrasil). E o óleo que chega é 94–99% **indiano**.

### 5.4 A "lacuna de mercado" — e o que ela exige de provar

A leitura de que existe uma lacuna de mercado é **compatível com os números, mas permanece hipótese**:
um país com 340 mil ha de mamona em 1984/85, capacidade industrial instalada para processar a safra
inteira (Embrapa Ageitec — página histórica, atualizada em 2022, não medida hoje), e hoje 49,2 mil
ha, importa 8,5 mil t de óleo. Em ordem de grandeza: 24 mil t de semente (produção do PNPB em 2009)
a 40% de rendimento davam ~9,6 mil t de óleo — a importação de 2025 está nessa faixa, mas os
períodos não são comparáveis; a conta é de ordem de grandeza, não de equivalência.

Mas a lacuna tem **duas hipóteses e não uma**:

1. **A produção caiu e a indústria ficou** — a queda de área (de 340 mil ha na Bahia em 1984/85 —
   safra em que o Brasil ainda dominava o mercado de óleo — para 49,2 mil ha no país inteiro em 2025)
   abriu o buraco que a importação preenche. Se for só isto, a lacuna é de **produção** (preço ao
   produtor, crédito, cultivar, risco climático);
2. **A demanda mudou de lado** — o óleo de mamona virou insumo químico de graxa, tinta, nylon 11 e
   PU: quem compra é a indústria de químicos, e o óleo passa por derivatização. Um importador de
   óleo que reexporta derivados tem um perfil de demanda diferente do de um país que exportava graxa
   e óleo bruto.

**Não medido nesta rodada** (e que decidiria entre as duas): o que o Brasil importa **além** do
óleo — derivados (pistas de classificação: ácido 12-hidroxiesteárico, NCM 2918.19.30; ácido
sebácico, NCM 2917.13.21 — **códigos de comércio não provam origem mamona**; os NCM 29xx cobrem
ésteres e ácidos que também saem da mamona por hidrólise/alcalis), quanto vale, e para quem; o preço
doméstico da baga × o preço CIF do óleo importado; a capacidade ociosa das esmagadoras. A frase do
soberano "a mamona está sendo mais cultivada nos últimos anos" tem base parcial: o IBGE mostra
**produção** subindo 9,5% (2024→2025) e rendimento +56% em dez anos, mas a **área caiu 40%** na
década (82,4 → 49,2 mil ha). É mais produtividade do que expansão — e ainda abaixo do pico
histórico.

---

## 6. O veneno — ricina, não antraz

### 6.1 O que é a ricina

**RIP do tipo 2** (ribosome-inactivating protein): duas cadeias, A e B, ligadas por ponte de
dissulfeto. A **cadeia A** é a enzima: depurina a adenina A4324 do rRNA 28S e impede a ligação do
fator de elongação; uma única molécula de cadeia A inativa **~1.500 ribossomos por minuto** (taxa descrita em condições
experimentais, não universal em organismos). A
**cadeia B** é a lectina que liga galactose na superfície celular e leva o complexo para dentro da
célula (Sowa-Rogozińska et al., 2019, *Toxins* 11(6):350, doi:10.3390/toxins11060350).

Toxicidade, como está na mesma revisão:

- **DL50 por inalação: 3–5 µg/kg**; **DL50 oral: 20 mg/kg** (a via oral é ~4.000 a ~6.700 vezes
  menos potente, conforme o extremo de 5 ou de 3 µg/kg) — valores da revisão, **por rota e em
  modelo experimental, não doses humanas estabelecidas**;
- dose letal humana **estimada**: **~1,78 mg** para um adulto médio (cálculo da fonte, não dose
  conhecida);
- a CDC a classifica como **agente de seleção da Categoria B**; e a Convenção sobre Armas Químicas (CWC), com
  **193 Estados-partes**, trata o agente como químico controlado — a obrigação depende do agente, da
  finalidade e das regras aplicáveis (não é "crime em 192 países" em qualquer hipótese).

Onde está: **endosperma da semente**, **1,5% a 2,0%** da semente (Embrapa Ageitec — dado da fonte,
não teor constante de toda cultivar). É **solúvel em
água** e **insolúvel no óleo** — "por apresentar essa característica, a ricina apenas contamina a
torta ou farelo e é insolúvel no óleo" (Embrapa Ageitec). Isto é a chave de tudo: **a ricina se concentra na
torta; o problema é a torta** — o que não é o mesmo que dizer que o óleo é sempre limpo sem controle
de processo (a partição exclusiva não foi demonstrada).

Outras moléculas: a **ricinina** (alcaloide, 87 a 150 mg por 100 g de sementes — ComTec 171, p. 2;
muito menos tóxica, é hoje o biomarcador de exposição) e o **complexo alergênico CB-1A** (12,5% do
peso da torta — ComTec 171, p. 2).

Doses letais animais, **na base da massa de sementes, não da ricina purificada**: "de 0,1 g/kg para
equinos até 2,3 g/kg para suínos" (Embrapa, página da mamona sem ricina GM — e há variação entre
fontes da própria Embrapa para o valor em suínos: reproduzir a fonte, não a constante); "para
humanos, a ingestão de **cinco sementes** pode ser letal" (frase da fonte; "podem", não um limiar
previsível); "em alguns países, como os Estados Unidos, é proibido o cultivo da mamona por conta
da ricina" (idem).

### 6.2 A torta — o coproduto que a toxina tornou problema

Cada tonelada de óleo extraído gera **1,28 tonelada de torta** (ComTec 171, p. 2 — rendimento
reportado na fonte, não invariável de qualquer processo); a torta tem
**~45% de proteína** (Embrapa Ageitec) e é ótima para alimentação animal — se não fossem a ricina e
os alergênicos. O que se faz hoje:

| tratamento | condição | redução/inativação no ensaio |
|---|---|---:|
| autoclavagem (15 psi) | 60 min | 100% |
| Ca(OH)₂ | 4% (m/m), 8 h | 100% |
| Ca(OH)₂ | 40 g/kg, 8 h | 100% |
| NaOH | 0,75 mol/L, 8 h | 91% |

(Fonte: Embrapa Ageitec, Tabelas 1 e 2, adaptadas de Anandan et al., 2005; "100%" é o resultado do
**ensaio citado**, não eficácia universal ou segurança industrial — a fonte mede redução/inativação,
não remoção química universal.) E o veredito da Embrapa: "**nenhum destes tratamentos mostrou-se
rentável e seguro fora dos experimentos laboratoriais**".

A alternativa em pesquisa é a **mamona sem ricina por RNAi**: silenciamento gênico da ricina,
confirmado por Northern blot, ELISA, hemaglutinação e espectrometria de massa; sementes testadas em
células epiteliais de intestino de rato e ensaios in vivo com proteínas totais (sem efeito tóxico
mesmo a 15–230 vezes a DL50 i.p.); **ainda em casa de vegetação**, sem cultivar comercial (Embrapa,
"Mamona sem ricina geneticamente modificada").

### 6.3 O caso Markov (1978)

7 de setembro de 1978, ponte de Waterloo, Londres: o dissidente búlgaro **Georgi Markov** sentiu
uma picada na coxa, viu um homem pegando um guarda-chuva; morreu **três dias depois** (FRUS
1977–1980, Vol. XX, doc. 86). O laudo: morte por "introdução de toxina vegetal, ricina, contida em
uma minúscula esfera de metal". O FRUS registra também o limite probatório: os exames de tecido
**não detectaram a toxina**; o corpo a decompõe sem deixar rastro. O caso é a razão de a ricina ser
conhecida do público; ele é **testemunho histórico**, não referência toxicológica.

### 6.4 "Antraz" é outra coisa

A pergunta do soberano foi: *veneno (antraz?)*. A resposta:

- **antraz** (ou carbúnculo) é uma **doença bacteriana** causada por *Bacillus anthracis*, um
  bacilo Gram-positivo **esporulado**; não é contagioso entre pessoas e se trata com antibióticos
  (ciprofloxacino, doxiciclina). O caso midiático foram as cartas contaminadas nos EUA em 2001;
- **ricina** é uma **proteína** da semente da mamona; não tem esporo, não é bactéria, não há
  antibiótico; não é contagiosa pessoa a pessoa;
- também não confundir **ricina** (a toxina, proteína) com **ricinina** (o alcaloide) nem com
  **ricinoléico** (o ácido graxo do óleo);
- "antrax" em inglês é *anthrax*; em português é **antraz**. Não há, em nenhuma fonte, antraz na
  mamona.

---

## 7. Por que isso importa para o PU vegetal

1. **O poliol é o óleo, não é o veneno.** O ácido ricinoléico é ~90% do óleo e 163 mg de KOH/g de
   hidroxila (Rocha et al., 2013, p. 794, "recomendado para uso em poliuretanos"). A ricina está no
   endosperma, é hidrofílica e se concentra na torta (o óleo comum não é controle de resíduos): **a
   rota do PU herdada da R1 (Araujo 1992, Chierice) não passa por destoxificação** — passa pela
   qualidade do óleo.
2. **Hipótese: a economia da mamona depende da torta** (leitura, não medido). A torta tem **~45% de proteína**
   (Embrapa Ageitec); o impedimento para virar ração é a **ricina e os alergênicos** (seção 6.2),
   não a proteína. Ou a torta é destoxificada com custo, ou é fertilizante, ou vem a linhagem GE —
   e a hipótese é que isso decide a viabilidade do cultivo. (O
   peso da proteína no **valor monetário** da semente não é medido nas fontes consultadas; a
   afirmação é sobre massa, não sobre preço.)
3. **As três rotas competem pelo mesmo óleo** (leitura, não medido): química (PU, 12-HSA de graxa,
   tintas, nylon 11), lubrificante (óleo polar, filmes), combustível (biodiesel, a que a
   viscosidade barra). A hipótese é que o óleo de mamona seja uma commoditie pequena e cara, cujo
   comprador decisivo é a química, não o posto — falta a série de preço que sustente a frase.
4. **A agenda da tese autoral** ([TESE_AUTORAL_ESPUMA_NO_COLMO_20261216](../pu-vegetal/TESE_AUTORAL_ESPUMA_NO_COLMO_20261216.md))
   usa o mesmo poliol para a espuma dentro do colmo: o que este capítulo acrescenta é o
   ramal da graxa e o ramal do combustível — dois usos industriais que, por hipótese, sustentam
   o preço do óleo (o preço não foi medido).

---

## 8. O que ainda não está custodiado, e o que não foi medido

Fontes desta rodada (baixadas em 2026-12-16, `sha256` no `MANIFESTO_FONTES_MAMONA_20261216.json`, em
`_privado/governanca-operacional/extracoes/pu-vegetal/mamona-20261216/`):

| arquivo | fonte | tipo |
|---|---|---|
| `embrapa-ageitec-oleo-e-coprodutos.html` | Embrapa Ageitec — Óleo e coprodutos (mamona) | página web |
| `embrapa-mamona-sem-ricina-gm.html` | Embrapa — Mamona sem ricina GM (ativo) | página web |
| `embrapa-comtec171-torta-de-mamona.pdf` | Embrapa ComTec 171 (Beltrão, 2002) — Torta de mamona: fertilizante e alimento | PDF, 6 p. |
| `rocha-2013-quimicanova-pu-mamona-energeticos.pdf` | Rocha et al. (2013), Quim. Nova 36(6):793–799 | PDF, 7 p. |
| `sowa-rogonzinska-2019-toxins-ricin.html` | Sowa-Rogozińska et al. (2019), Toxins 11(6):350 | página web do PMC |
| `frus-d86-markov.html` | FRUS 1977–1980, Vol. XX, doc. 86 | arquivo diplomático |
| `ncm-15153000-oleo-de-ricino.html` | ncmbrasil — NCM 1515.30.00 (Comex Stat, 12 m até set/2026) | página web |
| `ncm-12073090-sementes-de-ricino.html` | ncmbrasil — NCM 1207.30.90 (sementes) | página web |
| `biomercado-mamona-2025.html` | Biomercado, 3 dez 2026 — PAM/IBGE 2025 + Comex Stat | página web |
| `embrapa-ageitec-estatisticas-mamona.html` | Embrapa Ageitec — Estatísticas (2010, produtividade, exportações) | página web |
| `biodieselbr-mamona-2009.html` | Repórter Brasil/BiodieselBR (2009) — Bahia 340 mil ha em 1984/85 | página web |
| `univates-2012-oferta-mamona-1961-2012.pdf` | Silva et al., Estudo & Debate — oferta 1961–2012 (tabela FAO) | PDF, 19 p. |
| (sem cópia) WITS/UN Comtrade 2024–2025 | classificação de exportadores/importadores 151530 | consulta web, 2026-12-16 |
| (sem cópia) Miniaci et al. 2018; Copley et al. 2005 (doi:10.1039/B500403A) | óleo de mamona em lamparinas do Egito antigo (Amun, Qasr Ibrim) | artigo/livro |
| (sem cópia) Encyclopaedia Iranica, "Lighting equipment"; Travancore State Manual | lamparinas de óleo de rícino na Pérsia e na Índia | referência histórico |
| (sem cópia) Hołubiec, "The History of Kerosene Lamps", Kwartalnik Historii Nauki i Techniki 16(4), 1971, p. 767 (p. 30 do PDF) | popularização europeia da lâmpada de querosene (~1860) | artigo |

**Citadas sem custódia local** (só o recorte de busca): IJAM 39(3):83 (2025); Tridge; GlobalStatsX;
FGV/Agroanalysis; NCDEX 2023/24; tese FUGR; caderno ANA 2012; Decreto
5.297/2004 (o planalto rejeitou a conexão); Embrapa 2007 (RPA); cartilha do PNPB (MDA) — a página
do MDA devolveu HTML vazio; SAE 810849; Lansdown & Lee, ch. 11; Penrite (2014); tese UFRJ (2014);
Journal of Synthetic Lubrication (2001, 2006). **Todas precisam de download e custódia** antes de
virarem citação com página.

**Não medido:** importação brasileira de **derivados** da mamona (além do óleo: 12-HSA, ricinoleato,
ésteres; NCMs 29xx) e destino; preço doméstico da baga × CIF do óleo importado; capacidade ociosa
das esmagadoras; preço histórico do 12-HSA; o teor exato de ricina por cultivar brasileira; e se
existe norma da ANP atual (a 7/2008 foi lida por terceiro). Não há ficha de fonte para este
capítulo — as fichas da gaveta não cobrem mamona-combustível nem mamona-graxa.
