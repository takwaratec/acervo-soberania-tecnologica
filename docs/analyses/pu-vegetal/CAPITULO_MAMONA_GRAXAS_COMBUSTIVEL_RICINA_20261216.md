---
schema: ACERVO_CAPITULO
gaveta: pu-vegetal
frente: PU-VEGETAL
tipo_documental: sintese-critica
estado_documental: em-revisao-documental
homologacao_automatica: false
data_revisao: 2026-12-16
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
titulo: "A mamona por inteiro: o óleo que vira poliuretano, graxa e combustível — e o veneno que fica na torta"
---

# A mamona por inteiro: graxas, lubrificantes, combustível e o veneno

> **Síntese.** A mamona (*Ricinus communis* L.) é a planta que dá origem ao poliuretano vegetal desta
> gaveta, mas o óleo dela faz três coisas que a gaveta nunca contou: **espessa quase toda graxa de
> lítio** (o sabão de 12-hidroxiestearato de lítio sai do óleo de mamona hidrogenado), **lubrificou
> os motores rotativos da aviação** (até 30% misturado ao combustível), e **foi a aposta do programa
> brasileiro de biodiesel** — que não decolou porque o óleo é viscoso demais para a norma. E o veneno:
> **ricina**, uma proteína inativadora de ribossomos, que fica no endosperma da semente e contamina a
> **torta**, não o óleo. **Não é antraz** — antraz é bactéria (*Bacillus anthracis*), ricina é
> proteína; não têm relação. Nada aqui é homologado; é leitura em revisão documental.

---

## 1. O que este capítulo é, e o que não é

**É** o capítulo de contexto que faltava à gaveta: a planta e o óleo que a frente trata
([index](index.md)), os usos industriais que não são PU, o combustível e a toxina — com a fonte e o
local de cada número.

**Não é** ficha de fonte (não há ficha), não homologa, não substitui o
[estado-da-arte](estado-da-arte.md) nem o [mapa de evidências](mapa-de-evidencias.md). Onde o número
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

**Interpretação:** o fracasso como combustível não é fracasso do óleo. É a norma de combustível que
não aceita a viscosidade — a mesma propriedade que faz do óleo um bom lubrificante e um poliol.
As três aplicações competem pelo mesmo insumo, e o preço da viscosidade é o que decide o mercado.

---

## 5. O veneno — ricina, não antraz

### 5.1 O que é a ricina

**RIP do tipo 2** (ribosome-inactivating protein): duas cadeias, A e B, ligadas por ponte de
dissulfeto. A **cadeia A** é a enzima: depurina a adenina A4324 do rRNA 28S e impede a ligação do
fator de elongação; uma única molécula de cadeia A inativa **~1.500 ribossomos por minuto**. A
**cadeia B** é a lectina que liga galactose na superfície celular e leva o complexo para dentro da
célula (Sowa-Rogozińska et al., 2019, *Toxins* 11(6):350, doi:10.3390/toxins11060350).

Toxicidade, como está na mesma revisão:

- **DL50 por inalação: 3–5 µg/kg**;
- **DL50 oral: 20 mg/kg** (a via oral é ~4.000 vezes menos potente);
- dose letal humana estimada: **~1,78 mg** para um adulto médio;
- a CDC a classifica como **agente de seleção da Categoria B**; e a convenção sobre armas químicas
  (CWC) transforma a purificação não declarada em crime em 192 países.

Onde está: **endosperma da semente**, **1,5% a 2,0%** da semente (Embrapa Ageitec). É **solúvel em
água** e **insolúvel no óleo** — "por apresentar essa característica, a ricina apenas contamina a
torta ou farelo e é insolúvel no óleo" (Embrapa Ageitec). Isto é a chave de tudo: **o óleo sai
limpo; o problema é a torta**.

Outras moléculas: a **ricinina** (alcaloide, 87 a 150 mg por 100 g de sementes — ComTec 171, p. 2;
muito menos tóxica, é hoje o biomarcador de exposição) e o **complexo alergênico CB-1A** (12,5% do
peso da torta — ComTec 171, p. 2).

Doses letais animais: "de 0,1 g/kg para equinos até 2,3 g/kg para suínos"; "para humanos, a
ingestão de **cinco sementes** pode ser letal"; "em alguns países, como os Estados Unidos, é
proibido o cultivo da mamona por conta da ricina" (Embrapa, página da mamona sem ricina GM).

### 5.2 A torta — o coproduto que a toxina tornou problema

Cada tonelada de óleo extraído gera **1,28 tonelada de torta** (ComTec 171, p. 2); a torta tem
**~45% de proteína** (Embrapa Ageitec) e é ótima para alimentação animal — se não fossem a ricina e
os alergênicos. O que se faz hoje:

| tratamento | condição | remoção |
|---|---|---:|
| autoclavagem (15 psi) | 60 min | 100% |
| Ca(OH)₂ | 4% (m/m), 8 h | 100% |
| Ca(OH)₂ | 40 g/kg, 8 h | 100% |
| NaOH | 0,75 mol/L, 8 h | 91% |

(Fonte: Embrapa Ageitec, Tabelas 1 e 2, adaptadas de Anandan et al., 2005.) E o veredito da
Embrapa: "**nenhum destes tratamentos mostrou-se rentável e seguro fora dos experimentos
laboratoriais**".

A alternativa em pesquisa é a **mamona sem ricina por RNAi**: silenciamento gênico da ricina,
confirmado por Northern blot, ELISA, hemaglutinação e espectrometria de massa; sementes testadas em
células epiteliais de intestino de rato e ensaios in vivo com proteínas totais (sem efeito tóxico
mesmo a 15–230 vezes a DL50 i.p.); **ainda em casa de vegetação**, sem cultivar comercial (Embrapa,
"Mamona sem ricina geneticamente modificada").

### 5.3 O caso Markov (1978)

7 de setembro de 1978, ponte de Waterloo, Londres: o dissidente búlgaro **Georgi Markov** sentiu
uma picada na coxa, viu um homem pegando um guarda-chuva; morreu **três dias depois** (FRUS
1977–1980, Vol. XX, doc. 86). O laudo: morte por "introdução de toxina vegetal, ricina, contida em
uma minúscula esfera de metal". O FRUS registra também o limite probatório: os exames de tecido
**não detectaram a toxina**; o corpo a decompõe sem deixar rastro. O caso é a razão de a ricina ser
conhecida do público; ele é **testemunho histórico**, não referência toxicológica.

### 5.4 "Antraz" é outra coisa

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

## 6. Por que isso importa para o PU vegetal

1. **O poliol é o óleo, não é o veneno.** O ácido ricinoléico é ~90% do óleo e 163 mg de KOH/g de
   hidroxila (Rocha et al., 2013, p. 794, "recomendado para uso em poliuretanos"). A ricina está no
   endosperma, é hidrofílica e fica na torta: **a rota do PU herdada da R1 (Araujo 1992, Chierice)
   não passa por destoxificação** — passa pela qualidade do óleo.
2. **A economia da mamona é a torta.** Um terço do valor da semente é a proteína (45%) que hoje não
   pode ser ração. Ou a torta é destoxificada com custo, ou é fertilizante, ou vem a linhagem GE — o
   que se decide é a viabilidade do cultivo.
3. **As três rotas competem pelo mesmo óleo**: química (PU, 12-HSA de graxa, tintas, nylon 11),
   lubrificante (óleo polar, filmes), combustível (biodiesel, a que a viscosidade barra). O óleo de
   mamona é uma commoditie pequena e cara; quem o compra é a química, não o posto.
4. **A agenda da tese autoral** ([TESE_AUTORAL_ESPUMA_NO_COLMO_20261216](TESE_AUTORAL_ESPUMA_NO_COLMO_20261216.md))
   usa o mesmo poliol para a espuma dentro do colmo: o que este capítulo acrescenta é o
   ramal da graxa e o ramal do combustível — os dois usos industriais que dão ao óleo o preço que
   ele tem.

---

## 7. O que ainda não está custodiado, e o que não foi medido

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

**Citadas sem custódia local** (só o recorte de busca): tese FUGR; caderno ANA 2012; Decreto
5.297/2004 (o planalto rejeitou a conexão); Embrapa 2007 (RPA); cartilha do PNPB (MDA) — a página
do MDA devolveu HTML vazio; SAE 810849; Lansdown & Lee, ch. 11; Penrite (2014); tese UFRJ (2014);
Journal of Synthetic Lubrication (2001, 2006). **Todas precisam de download e custódia** antes de
virarem citação com página.

**Não medido:** produção brasileira de mamona no ano (só os números do Selo, 2008 e 2009); preço
histórico do 12-HSA; balanço de mercado do óleo (Índia, China, Brasil); o teor exato de ricina por
cultivar brasileira; e se existe norma da ANP atual (a 7/2008 foi lida por terceiro). Não há ficha
de fonte para este capítulo — as fichas da gaveta não cobrem mamona-combustível nem mamona-graxa.
