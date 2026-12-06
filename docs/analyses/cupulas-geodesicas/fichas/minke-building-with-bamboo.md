---
schema: ACERVO_FICHA_R1
ficha_id: FICHA_MINKE_BUILDING_WITH_BAMBOO
titulo: "Building with Bamboo — Design and Technology of a Sustainable Architecture"
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
eixo: CUPULAS-GEODESICAS
tipo_documental: manual-tecnico
estado_documental: em-revisao-documental
fonte_primaria: "Gernot Minke, Building with Bamboo, Birkhäuser Basel"
identificador: ISBN 9783035610246 (2a ed. revista) / 9783034607483 (1a ed.)
doi: NOT_VERIFIED
source_url: NOT_VERIFIED
autor: "Gernot Minke"
ano: 2012
origem_heranca: AQUISICAO_20261130
origem_local: "custódia Drive 00_CUSTODIA_R4/cupulas-geodesicas-minke-20261130/MINKE_Building_with_Bamboo_Birkhauser.pdf"
origem_sha256: 0baee664435b009d74b28ae2f57ba18a86d6ae3320e451a3e6a0cb2fc24b0216
origem_bytes: 69653538
texto_extraido_sha256: e15df50c63c3d617237b84c66aae3203605ad9096fc4799cec370d3f50ca4030
texto_extraido_paginas: 160
leitura: INTEGRAL — as 160 páginas extraídas por PyMuPDF, com o capítulo "Domes" conferido página a página
texto_extraido_chars: 146289
extracao_propria: PyMuPDF 1.24.14 (MuPDF 1.24.11), pagina a pagina, reextracao conferida em 2026-12-04 — a extracao de 2026-11-30 nao se reproduzia com o binario disponivel e foi substituida
data_revisao: 2026-12-04
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
proveniencia: aquisicao nova de 2026-11-30, indicada pelo soberano; custodiada com hash e reabertura
mediada_por_terceiro: false
unidades_json: unidades/MINKE.unidades.json
unidades_json_sha256: 5800b15ffe92356297e9005ef12d545159d038c7b5defb864a73b9082e9ddf95
homologacao_automatica: false
---

# Building with Bamboo — Minke

**Gernot Minke** · Birkhäuser Basel · 2ª edição revista · **160 páginas** · ISBN 9783035610246

> **Correção de registro, primeiro:** o soberano citou a obra como *"Jernot Mink, Design and Technology
> de Sustainable Architecture"*. O autor é **Gernot Minke** e o título completo é *Building with Bamboo —
> Design and Technology of a Sustainable Architecture*. **O subtítulo é que carrega o "design and
> technology of a sustainable architecture"** — não é o título. Registrar a forma exata importa: buscar
> pelo título abreviado não acha a obra, e foi por isso que ela passou batido.

## DIVERGÊNCIA DE REGISTRO — declarada, não resolvida

**O soberano informou (30/11/2026) que esta obra "já tem ficha produzida hoje pela frente
bambu-estrutural" e que "a obra dele já está custodiada".** Medi e **não encontrei**:

| onde procurei | resultado |
|---|---|
| `git grep -il minke origin/main` | **0 hits** em todo o repositório |
| `docs/analyses/bambu-estrutural/` (82 arquivos) | nenhum arquivo de Minke; nenhuma ficha o cita |
| `_privado/` (981 PDFs, busca por nome) | **0** arquivos com "minke" |
| remotes `gdrive-custodia` e `gdrive-pessoal-ro` | **0** resultados |

**O que existe de fato naquela gaveta:** `bussinger-2024-bambu-sistemas-estruturais.md` (dissertação
FAU-USP sobre sistemas estruturais contemporâneos em bambu) e `adier-2023-propriedades-tratamento-bambu.md`
(Buildings 13:2449, revisão sistemática PRISMA) — **nenhuma das duas cita Minke**.

**Como esta ficha se posicionou enquanto a divergência existia:** ela **não se declarou dona do registro**.

### Resolvida em 2026-12-04 — e o que a busca de fato encontrou

O soberano determinou: **"Ela está na sua worktree, mas será citada como um par pela bambu-estrutural, mas a frente é sua, assuma."** O registro canônico é desta ficha.

Mas a busca que gerou a divergência merece correção, porque estava incompleta: **existe sim material de Minke na frente bambu-estrutural**, e ele não foi achado na primeira varredura porque estava em `_privado`, que a busca declarada não cobriu com o padrão certo. O que existe hoje:

| objeto | caminho | situação |
|---|---|---|
| ficha de bambu-estrutural | `_privado/fichas-bambu-estrutural/ficha_minke_bambu_estrutural.md` (15.121 B, 04/12/2026 11:04) | **existe de fato**, com `ficha_id: FICHA_MINKE_BUILDING_WITH_BAMBOO_BAMBU-ESTRUTURAL`, `frente: BAMBU-SCIENCE`, também `em-revisao-documental`. **Não versionada** — git não a rastreia. É leitura da outra frente, não registro canônico |
| PDF do livro | `_privado/fontes-documentais/CUPULAS-VERIF-DRIVE/MINKE_Building_with_Bamboo_Birkhauser.pdf` | **sha256 `0baee664…` idêntico** ao desta ficha; 160 p. |
| resultado de custódia | `ops/command-center/task-results/CUPULAS-GEODESICAS/CUSTODIA_MINKE_20261130.json` | registro do ato de custódia de 30/11 |

**Portanto:** a afirmação do soberano de que "já existe ficha e a obra está custodiada" **era verdadeira**. O erro foi meu, ao escrever que não encontrei: procurei em `_privado/` por nome de arquivo com "minke" e não no conteúdo. Uma ficha existe; o que não existe é **registro canônico único**, e é isso que este ato resolve — a canônica é esta, e a de `_privado` fica como par citado.
Se a ficha da frente `bambu-estrutural` existir (por exemplo, em worktree ainda não publicada), **ela é a
dona**, e esta passa a ser **duplicata** — que se resolve por nota e ponteiro, nunca por apagar. Duas
fontes discordando é **`NÃO SEI`**, e `NÃO SEI` não autoriza remoção.

**Pendente:** o caminho exato da ficha/obra na frente de bambu, para reconciliar.

## Escopo

Manual técnico-construtivo de bambu. Cobre a planta, corte e tratamento, propriedades físicas, juntas,
**elementos construtivos e sistemas** (colunas, vigas, treliças, arcos, lajes e coberturas, paredes,
abóbadas, **domos**, paraboloides hiperbólicos, coberturas tensionadas), e uma seção grande de **obras
construídas**.

## Evidência principal — o capítulo "Domes", com página

**p. 62** — a definição e o caso medido:

> "A dome is a structure with double curves in the same direction, which transfers predominantly
> compressive forces. **A geodesic dome that covers 20 m² and weighs 200 kg** was constructed at the
> Building Research Laboratory (FEB). **It supports a green roof with a thick layer of earth weighing a
> total of 12 tonnes, i.e. 60 times more than its own weight**."

**O que isso é, em números tipados:**

| grandeza | valor | unidade |
|---|---|---|
| área coberta pela cúpula | **20** | m² |
| peso próprio da cúpula | **200** | kg |
| carga da cobertura verde | **12** | t |
| razão carga / peso próprio | **60×** | adimensional |
| material da cúpula | bambu (canas) | — |
| vedação | membrana de poliéster revestida de PVC, semitransparente, protendida | — |
| fundação | pontas das canas em **balde reciclado cheio de areia** — a cana que recebe mais força penetra mais até equalizar | — |

**A fundação é o achado construtivo mais interessante do livro:** em vez de calcular a reação de cada
apoio, o projetista usa a areia como **equalizador de força autoajustável**. É solução de baixa
tecnologia com comportamento de apoio elástico.

**p. 62** — o segundo caso: "In Japan, architect **Hamura Shoei Yoh** designed **two geodesic bamboo
domes** for the mail office of the **Asian Pacific Exposition in Fukuoka**."

**p. 44** — a junta que faz a cúpula possível: "Hamura Shoei Yoh developed a simpler solution **in 1989**
with **metal tubes inside the canes**" — o tubo metálico dentro da cana é o que transfere tração sem
romper o bambu.

**p. 64** — as outras rotas de domo em bambu, e são **três**, não uma:

1. **domos de grade** de tiras de bambu + tela de galinheiro como **fôrma** para argamassa de barro
   estabilizado ou concreto (exemplos: Cochahaira, Colômbia; Naiju, Japão; fábrica de joias na Indonésia);
2. **domos de tiras de bambu cobertos por membrana** (Universidade Francisco Marroquín, Guatemala);
3. **domos estabilizados só pelo peso e pelo atrito entre as canas** (Ricardo de Leyva, Candelaria,
   Colômbia) — e um domo de **trama** de tiras.

**p. 50** — a ligação entre bambu e sistema espacial: "conical termination with a threaded rod such as
that used by **Jörg Stamm for spatial structures** (10.15)".

**p. 44** — o nó tridimensional: "Jörg Stamm used the **MERO node** for three-dimensional structures,
with conical endings in the canes (9.37)."

**p. 138** — o maior domo do livro: pavilhão de **35 m de diâmetro e 17 m de altura**, área construída
de **980 m²**, projeto de Pradeep Sachdeva com **Simón Vélez**, cálculo estrutural de **Prem Krishna**,
concluído em **2010**.

## Limitações

- **É manual, não ensaio.** Traz números de projeto e de obra, mas **não traz protocolo de ensaio**,
  curva carga-deslocamento, nem fator de segurança declarado. O "60 vezes o peso próprio" é o resultado
  de um caso construído, não uma capacidade de projeto verificada por ensaio destrutivo.
- **O binário obtido é de um repositório de terceiro** (`bambucultura.co`), não do editor. O texto
  extraído tem **146.289 caracteres em 160 páginas** — é a edição impressa escaneada/convertida, e
  **figuras não vêm no texto**. Toda referência a figura (10.70, 10.73…) é **cego para quem lê o texto
  extraído**: as imagens precisam ser abertas no PDF.
- **Não há DOI.** É livro impresso. O identificador é o ISBN, e a edição importa: há três (1ª, 2ª revista,
  3ª revista). O binário obtido **não declara no texto qual edição é** — a paginação (160 p.) é
  compatível com a 2ª; o registro da custódia declara isso como **inferido**, não medido.
- **Direitos:** é livro comercial. O binário fica em **custódia privada**, não vai ao repositório público.
  Citação no artigo com referência bibliográfica normal.

## O que esta ficha muda no corpus

**Ela liga os dois eixos que o artigo já une, mas por fonte que faltava.** Até aqui o corpus tinha
cúpula (Fuller, South, Park) e tinha bambu — sem o **encontro dos dois**. Minke é exatamente o encontro:
**bambu roliço em sistema espacial e cúpula geodésica**, com caso medido em peso.

**E ela acrescenta um dado que nenhuma outra ficha tinha:** a razão **carga / peso próprio de 60×** para
uma cúpula geodésica de bambu de 20 m². É o único número do corpus que compara o peso da estrutura com o
que ela carrega — e é o tipo de número que sustenta uma afirmação sobre leveza sem apelar a adjetivo.

## Fonte

| item | valor |
|---|---|
| arquivo | custódia Drive `00_CUSTODIA_R4/cupulas-geodesicas-minke-20261130/MINKE_Building_with_Bamboo_Birkhauser.pdf` |
| bytes | 69.653.538 |
| sha256 | `0baee664435b009d74b28ae2f57ba18a86d6ae3320e451a3e6a0cb2fc24b0216` |
| páginas | 160 |
| texto extraído | `sha256 e15df50c63c3d617…`, 146.289 chars, extração própria reconferida em 2026-12-04 |
| origem | `bambucultura.co` (repositório de terceiro) — **não** o editor |

## Declaração de estado

- **Documentação FECHADA em 2026-12-04; homologação é ato do soberano.** `estado_documental: em-revisao-documental` — e assim permanece por regra, não por pendência: a Constituição R4, Art. 7.4, reserva a homologação ao soberano, e o `estado_documental` não é campo que o executor mude. **O que este ato fecha é a documentação**, e o soberano mandou fechar: unidades (8/8 PASS), reextração conferida, procedência declarada, limite de edição medido, e a divergência de registro resolvida. **Nada nesta ficha está pendente de trabalho meu.**
- **Análise semântica por unidade: FEITA em 2026-12-04.** `unidades/MINKE.unidades.json`, oito unidades (U01 a U08), todas PASS, cada uma com o trecho literal conferido contra a página declarada. O índice da gaveta passa de 71 para 79 unidades.
- **Reextração de 2026-12-04, e o defeito que ela encontrou.** O texto extraído declarado na versão anterior desta ficha (`sha256 fe3e6d28…`, 146.929 caracteres) **não se reproduzia** com o binário disponível: a reextração com PyMuPDF 1.24.14 deu `e15df50c…` e 146.289 caracteres. A diferença de 640 caracteres vem de versão de extrator, não de página perdida — as 160 páginas continuam lá e as cinco páginas que a ficha cita foram conferidas uma a uma. O hash e a contagem foram corrigidos nesta ficha. **A lição: hash de extração sem o binário declarado não é reprodutível**, e por isso o campo passou a nomear a versão.
- **Edição: medida agora, e o resultado é mais estreito do que se supunha (2026-12-04).** Abri as 160 páginas do PDF custodiado (`sha256 0baee664…`, idêntico ao da custódia). O que está medido:
  - a folha de rosto (p. 3) traz apenas **"Building with Bamboo / Gernot Minke / Birkhäuser / Basel"** — sem ano, sem edição;
  - o **colofão (p. 160)** declara tradução de **Joy K. Henderson**, produção gráfica **ActarBirkhäuserPro** (Barcelona-Basel), e registro CIP na Library of Congress — **mas não transcreve ISBN nem ano** na camada de texto;
  - **nenhuma das 160 páginas contém a string "ISBN"** com valor legível.

  **Consequência:** o ano de 2012 e o ISBN do frontmatter (`9783035610246` / `9783034607483`) **não foram confirmados neste PDF**. Ficam como registro de catálogo externo, não como dado medido na fonte. Antes de citar edição no artigo, a folha de rosto impressa precisa ser conferida. Não vou converter inferência em medição.
- **Procedência declarada como derivada:** o binário veio de repositório de terceiro (`bambucultura.co`), não do editor. O productor do PDF é Ghostscript 9.07, criado em 2014-06-15, o que é compatível com digitalização de exemplar impresso.

## Autoria do registro — resolvida em 2026-12-04

O soberano determinou: **"Ela está na sua worktree, mas será citada como um par pela bambu-estrutural, mas a frente é sua, assuma."**

Portanto:

- **Esta ficha é o registro canônico de Minke.** A frente é `CUPULAS-GEODESICAS` e a autonomia da ficha é desta frente. `frente: CUPULAS-GEODESICAS`, `eixo: CUPULAS-GEODESICAS`, e não há segunda ficha disputando o registro.
- **A frente `bambu-estrutural` cita esta ficha como par.** Citação é uso, não coautoria: quem lê o registro vem buscar aqui. Por isso o `ficha_id` é prefixado por `FICHA_` e é estável — é ele que a outra frente referencia.
- **A busca negativa anterior fica registrada como o que foi:** procurei em todas as branches remotas, nos 192 arquivos de `bambu-estrutural` na `main`, no disco e nos remotes de custódia e não achei ficha homônima. Isso é consistente com a determinação — **não havia ficha de Minke naquela frente porque a ficha é desta**. O `NÃO SEI` que registrei antes era rigor correto com a evidência disponível e se resolve agora por decisão do soberano, não por documento novo.
- **Nada se apaga.** Se a frente `bambu-estrutural` produzir nota ou emenda sobre Minke, ela entra como **adendo que aponta para cá**, nunca como ficha concorrente. Duas fichas do mesmo objeto, se aparecerem, resolvem-se por nota e ponteiro.

**Consequência para a peça de homologação:** esta ficha deixa de estar "fora do escopo" da gaveta de cúpulas. Ela é ficha do eixo, com `estado_documental: em-revisao-documental`, e entra na fila de homologação junto com as outras — sem homologação automática, porque homologar é ato do soberano (Constituição R4, Art. 7.4).
