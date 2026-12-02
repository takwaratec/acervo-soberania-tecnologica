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
texto_extraido_sha256: fe3e6d28bb3d2e17d239a3ad8f1dfb6a117aadf4f365d39abae1d921ae1e8bbf
texto_extraido_paginas: 160
texto_extraido_chars: 146929
extracao_propria: fitz 1.27.2.3, pagina a pagina, em 2026-11-30
data_revisao: 2026-11-30
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
proveniencia: aquisicao nova de 2026-11-30, indicada pelo soberano; custodiada com hash e reabertura
mediada_por_terceiro: false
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

**Como esta ficha se posiciona enquanto a divergência existe:** ela **não se declara dona do registro**.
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
  extraído tem **146.929 caracteres em 160 páginas** — é a edição impressa escaneada/convertida, e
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
| texto extraído | `sha256 fe3e6d28bb3d2e17…`, 146.929 chars, extração própria de 2026-11-30 |
| origem | `bambucultura.co` (repositório de terceiro) — **não** o editor |

## Declaração de estado

- **NÃO homologada por este ato.** Fonte da frente `bambu-estrutural`, em fase curatorial; entra na peça de
  homologação marcada **fora do escopo**. A ata de 30/11/2026 (`15-ata-de-homologacao.md`) registra a
  exclusão: a homologação das 12 fichas do eixo **não** homologa esta. `estado_documental: em-revisao-documental`.
- **Análise semântica por unidade: PENDENTE.** A ficha tem página por afirmação e valores tipados do caso
  medido; falta o `papel_semantico`/`modalidade` por unidade.
- **Edição não confirmada pelo texto** — inferida pela paginação. Confirmar na folha de rosto impressa
  antes de citar edição no artigo.
