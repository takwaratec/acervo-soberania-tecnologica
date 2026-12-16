---
schema: ACERVO_MAPA_REPROCESSAMENTO
gaveta: pu-vegetal
frente: PU-VEGETAL
tipo_documental: indice-tematico
estado_documental: em-revisao-documental
homologacao_automatica: false
data_revisao: 2026-12-16
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
ledger_commit: bb4f6394f0b6e1769e13a23b4d9f2699110f6720
base_medida: ecd61582bae316fa987c4978ecc2a6699329a68c
titulo: "PU-VEGETAL — mapa de reprocessamento do corpus herdado da R1"
versao: 1
---

# PU-VEGETAL — mapa de reprocessamento

> **Síntese.** A frente `PU-VEGETAL` não começa do zero: herda 41 arquivos da R1, dos quais 36 são
> fichas com PDF custodiado no disco — 36 de 36 localizados, 1.981 páginas somadas. O que o
> reprocessamento tem que consertar é outra coisa: **21 das 36 fichas não têm âncora de página**,
> **nenhuma das 36 tem claims tipados**, e **2 fichas marcadas `homologado-documentalmente` são
> resumos de 1,5 KB sem claims**. Há ainda um defeito de arquivo medido: um PDF custodiado tem
> 1,5 MB de zeros depois do `%%EOF` e o hash declarado na ficha não é o do arquivo. A custódia no
> Drive não existe ainda (`rclone` com `invalid_grant`). Este documento é o inventário verificado e
> a fila; não é pesquisa nova e não homologa nada.

---

## 1. O que este documento é, e o que ele não é

**É** o passo de abertura do reprocessamento pela R4: o inventário verificado (contagem
conferida no disco, não presumida), o que o corpus já tem custodiado, o que falta, as
discrepâncias medidas, e a ordem de ataque.

**Não é** ficha de fonte, não é estado da arte (já existe:
[estado-da-arte.md](estado-da-arte.md)), não é homologação. Nada aqui foi promovido de estado. As
fichas continuam `em-revisao-documental` (40 de 42 arquivos; 2 já estão marcadas
`homologado-documentalmente` e isso é uma das divergências, seção 4.2).

**A lista precede o número.** Todo número deste mapa sai de
[RECORTE_PU_VEGETAL_R1.json](RECORTE_PU_VEGETAL_R1.json), que traz os 42 arquivos `.md` da gaveta um
a um com `sha256`, `bytes`, `tipo_documental`, `estado_documental` e, para as 36 fichas, o caminho
do PDF custodiado em `_privado/` com `sha256`, `bytes`, número de páginas e camada de texto medidas
com PyMuPDF (venv `~/.venvs/pdf`, PyMuPDF 1.24.14).

**Base medida:** `main` `ecd61582bae316fa987c4978ecc2a6699329a68c`, caminho
`docs/analyses/pu-vegetal`. O espelho da frente está no ledger `r4-claims` em `bb4f6394` (abertura
`PU-VEGETAL`, PR #329, `main` `b0d31faf`).

---

## 2. Inventário verificado

### 2.1 Por tipo documental (42 arquivos `.md`)

| tipo_documental | arquivos |
|---|---:|
| ficha-cientifica | 23 |
| ficha-academica | 8 |
| estado-da-arte-com-agenda-experimental | 3 |
| ficha-tecnica-de-produto | 2 |
| laudo-ou-certificado-de-ensaio | 1 |
| documento-de-patente | 1 |
| documento-institucional | 1 |
| estado-da-arte | 1 |
| indice | 1 |
| instrumento-de-pesquisa | 1 |
| **total** | **42** |

**41 herdados da R1 + 1 documento novo** (a tese autoral,
[TESE_AUTORAL_ESPUMA_NO_COLMO_20261216.md](TESE_AUTORAL_ESPUMA_NO_COLMO_20261216.md)). Dos 42, **36
são fichas** (as 33 fichas de fonte mais o laudo UL 94, a patente US 8,338,498 e o registro FDA
K091382); 6 são artefatos internos (índice, estado da arte, agenda de pesquisa, mapa de lacunas,
mapa de evidências, tese).

### 2.2 Custódia binária local — 36 de 36

Os 36 PDFs existem no disco e foram localizados um a um:

| origem no `_privado/` | PDFs |
|---|---:|
| `fontes-cientificas/set_5_PU-Vegetal_Complementar/` (lote biomédico A/B/C) | 14 |
| `fontes-documentais/pu-vegetal-2026-07-14/` (painéis, produtos, UL 94, Naccache) | 11 |
| `fontes-documentais/DOM-HAB-R1/03_originais/` (P03-01 e P03-02) | 2 |
| `fontes-academicas/` (lotes diversos) | 8 |
| `fontes-documentais/reintegracao-2026-07-22/` (PIBITI, Pereira) | 1 |
| `fontes-documentais/caderno-02-2026-07-20/` (Wei et al.) | 1 |
| `fontes-documentais/chatbot-takwara-2026-07-14/` (Vianna) | 1 |
| **total** | **36** |

**Medição de texto (sem OCR):** 1.981 páginas, 3.131.903 caracteres extraíveis. Nenhum dos 36
PDFs é digitalizado sem camada de texto — a mediana mínima por página é 211 caracteres (a patente
US 8,338,498, texto de duas colunas) e 668 (Vianna 1997). Há **28 páginas sem texto** em 12
documentos (Araujo 5 de 125, Vianna 7 de 71, Silva 2 de 175, Cazella 2, Oliveira 2, Silvaneto 2,
lopes-osb 0, etc.) — páginas isoladas, provavelmente figuras ou plantas. **OCR só se a figura
tiver texto citável.**

### 2.3 Custódia no Drive — não feita

Nenhum manifesto de custódia de `PU-VEGETAL` no Drive foi localizado em
`_privado/governanca-operacional/` (o `CUSTODIA_CORPUS_BAMBU_DRIVE_20261130.json` é da frente
`BAMBU-SCIENCE`, outro corpus). Medido agora:

```
rclone lsd <remoto-do-drive-pessoal>  →  invalid_grant: maybe token expired?
```

`rclone` não alcança o Drive sem reconexão OAuth do soberano (é ato dele, não meu). Até lá,
**a custódia no Drive está pendente e bloqueada** — e o que existe é a custódia local em `_privado/`.

---

## 3. O que o reprocessamento tem que consertar

Estas são medições, não opinião. Cada uma tem caminho e número no JSON.

### 3.1 Âncora de página — 15 de 36 fichas têm; 21 não têm

O protocolo R4 pede citação com página de leitura do PDF. **15 fichas citam página** (entre 8 e 36
ancoras `p.`/`pp.`/`página`); **21 fichas não têm nenhuma âncora** — são as de texto sintético,
com "## 6. Principais achados" em bullets sem página.

| sem âncora (21) | páginas do PDF | bytes da ficha |
|---|---:|---:|
| wei-et-al-2022-tubos-bambu-espuma-pu | 18 | 5.980 |
| marinho-pu-mamona-bambu-polimeros | 5 | — |
| mohd-radzi-ali-et-al-2026-bamboo-fibre-polyurethane-foam | 17 | 1.538 |
| chen-tai-2018-castor-oil-polyurethane-bamboo-charcoal | 12 | 1.522 |
| certificado-ul94-imperveg-2010 | 4 | 3.172 |
| ficha-tecnica-imperveg-ug132a | 1 | 3.333 |
| ficha-tecnica-mamonex-rd70 | 1 | 3.101 |
| carvalho-2023-paineis-casca-mamona-pu | 74 | 3.464 |
| cazella-2022-paineis-pinus-pet-pu | 107 | 3.307 |
| dias-2024-absorcao-fibras-compostos | 145 | 3.495 |
| ficha-pibit-lucas-aciole-painel-acustico | 83 | 4.653 |
| kamaruddin-et-al-2022-tratamento-alcalino-capim-limao | 26 | 6.989 |
| leithold-2015-biodegradacao-bioespumas | 55 | 3.769 |
| lopes-2020-composto-bagaco-cana | 106 | 3.271 |
| lopes-2020-osb-residuos-bambu | 96 | 3.378 |
| medeiros-2023-compositos-pu-quitosana | 213 | 5.781 |
| melo-2023-composto-reparo-madeira | 114 | 3.785 |
| naccache-tratamentos-bambu-concreto | 13 | 3.235 |
| oliveira-2019-paineis-eucalipto-couro-pu | 78 | 3.161 |
| silvaneto-2026-paineis-pinus-pet-pu | 99 | 4.633 |
| vianna-1997-pu-mamona-tracao | 71 | 2.672 |

As 15 que já citam página: araujo-1992, dontos-2005, frascino-braile-2003, gurgel-2011,
ignacio-2002, kubrusly-2012, saran-2011, saran-2014, teixeira-ramalho-1999,
teixeira-kuramae-ramalho-1999, fda-k091382, patente-us-8338498, barbirato-2022, costa-2022,
silva-1996.

### 3.2 Claims e cobertura — 0 de 36 têm

Nenhuma das 36 fichas tem `claims` tipados nem `cobertura_materiais` — os campos do
`MTCC/FICHA/2`. O padrão de reprocessamento (precedente em `docs/analyses/soberania-social/README.md`)
é: **ficha sem claims reprova por cobertura, não por opinião de revisor**. É o núcleo do que o
motor tem que fazer.

### 3.3 Schema da ficha — 24 no modelo longo, 12 no curto

24 fichas usam o modelo longo (seções 1 a 6, com "Estrutura e organização", "Referencial teórico",
"Metodologia", "Achados", "Avaliação crítica"); **12 usam o modelo curto** (só síntese e blocos
temáticos), entre elas as 2 marcadas homologadas.

### 3.4 Duas fichas `homologado-documentalmente` são resumos sem claims

- `chen-tai-2018-castor-oil-polyurethane-bamboo-charcoal.md` — 1.522 B, `ficha_id:
  FICHA_P03-01_Castor_Oil_PU_Bamboo_Charcoal`, seções "Escopo", "Evidência principal", "Claims
  suportados", "Limitações" — todas genéricas, sem um único número do artigo.
- `mohd-radzi-ali-et-al-2026-bamboo-fibre-polyurethane-foam.md` — 1.538 B, `ficha_id:
  FICHA_P03-02_Bamboo_Fibre_PU_Foam`, mesmo molde.

Ambas trazem `estado_documental: homologado-documentalmente` e `proveniencia: fonte integral e
identidade documental conferidas no acervo privado`, mas **a ficha não sustenta nenhum claim
próprio** (o texto é a mesma frase da descrição). O estado homologado contradiz o índice da gaveta
("`em-revisao-documental`. Nada homologado"). **Não altero o estado delas aqui** — o ato de
rebaixar estado é do soberano; o que este mapa faz é registrar a divergência e apontar as PDFs:
`_privado/fontes-documentais/DOM-HAB-R1/03_originais/P03-01_...pdf` (12 p.) e `P03-02_...pdf` (17 p.).

### 3.5 Um PDF custodiado está com padding e o hash não confere

`marinho-pu-mamona-bambu-polimeros.md` declara `hash_sha256: 092addc3841aafeddd5cb538faadb2e0765f3f19b7fc2f9287c8b022da3ba7df`.
O PDF custodiado (`_privado/fontes-academicas/2013-marinho-pu-mamona-particulas-bambu/original.pdf`)
tem **4.194.304 bytes** (exatamente 4 MiB) e o seu **conteúdo real termina em 2.659.835 bytes**
(`%%EOF`), com **1.534.469 bytes de zeros** no fim. O `MANIFESTO.json` do pacote registra o hash do
arquivo com padding: `805b96eb...`. O `sha256` do conteúdo até o `%%EOF` é `852a5f06...`.

**Interpretação:** o texto do PDF está completo (termina em `%%EOF`; 5 páginas, 24.099 caracteres
extraíveis); o que está errado é o **arquivo** (padding) e, por consequência, o hash da ficha. A
correção exige re-obter o original do `alice.cnptia.embrapa.br` (URL no `MANIFESTO.json`) e
reconferir o `092addc3...`; até então, este é **o único hash de ficha que não confere**.

Outros 6 hashes declarados conferem: araujo (cheio), barbirato, costa, silva (cheios),
medeiros e silvaneto (prefixos de 12 hex, batem com o prefixo do custodiado).

---

## 4. O que o corpus já prova — e o que não prova

Não refaço aqui a síntese. O [estado-da-arte.md](estado-da-arte.md) e o
[mapa-de-evidencias.md](mapa-de-evidencias.md) já a têm, e o
[mapa-de-lacunas.md](mapa-de-lacunas.md) já lista **L1 a L10**. Os marcos que o reprocessamento
não pode perder:

- **origem:** Araujo (1992) registra o início em **1983**; outras obras (Ignácio 2002, Frascino &
  Braile 2003, Dontos 2005, Saran 2011) citam **1984** — `SINGLE_CANONICAL_ORIGIN_YEAR=NONE`,
  tensão registrada, não harmonizar.
- **Kryptonite:** FDA 510(k) **K091382 (2009)**, Classe II, titular Doctors Research Group, Inc.;
  patente **US 8,338,498 B2 (2012)**; `BRAZIL_TO_KRYPTONITE_TECH_TRANSFER=NOT_DEMONSTRATED`.
- **lacuna que a tese autoral focaliza:** **L5** — colmo natural preenchido com espuma vegetal não
  foi ensaiado; a referência mais próxima é Wei et al. (2022), tubo de lâminas + epóxi + espuma
  petroquímica.
- **limites:** `GENERAL_CLINICAL_EFFICACY_DEMONSTRATED=NO`, `GENERAL_LONG_TERM_SAFETY_DEMONSTRATED=NO`,
  `DIRECT_CONTRADICTION_DEMONSTRATED=NO`, `REPLICATION_FAILURE_DEMONSTRATED=NO`.

---

## 5. Ordem de ataque recomendada

A ordem é a do objeto, não a do arquivo. As três chaves de leitura são: (a) o que a tese autoral
precisa para ser lida; (b) o estudo de caso nacional; (c) o resto do corpus.

**P0 — o núcleo da tese autoral da espuma no colmo (7 documentos).**
São os que a pergunta do autor depende de citar com página:

| documento | págs. | tem âncora? | problema medido |
|---|---:|---|---|
| wei-et-al-2022-tubos-bambu-espuma-pu | 18 | não | sem âncora; é a referência mais próxima (L5) |
| marinho-pu-mamona-bambu-polimeros | 5 | não | sem âncora; PDF com padding e hash divergente (3.5) |
| barbirato-2022-osb-bambu-pu | 19 | sim (8) | conferir se as âncoras são página do PDF |
| mohd-radzi-ali-et-al-2026-bamboo-fibre-polyurethane-foam | 17 | não | stub de 1,5 KB homologado sem claims (3.4) |
| chen-tai-2018-castor-oil-polyurethane-bamboo-charcoal | 12 | não | stub de 1,5 KB homologado sem claims (3.4) |
| ficha-tecnica-mamonex-rd70 | 1 | não | declaração de fabricante; não é prova de desempenho |
| certificado-ul94-imperveg-2010 | 4 | não | amostra isolada LCP100267; não se estende a bambu–PU (L4) |

**P1 — estudo de caso nacional (Chierice / IQSC-USP / Kryptonite): 12 fichas + 2 de corroboração.**
A base A/B/C do `set_5` (14 PDFs) já tem âncora de página nas fichas — o reprocessamento aqui é
sobretudo **claims tipados e cobertura** (3.2), não re-extração. Os dois arquivos de corroboração
(B04-X01 Yoshioka; B04-X02 UNESP 1992) estão custodiados em
`fontes-cientificas/set_5_PU-Vegetal_Complementar/06_lote-B-raizes-biomedicas/04_B04-X_origem-institucional/`
e ainda não têm ficha própria.

**P2 — painéis, compósitos e ensaios (17 fichas).**
Sem âncora em sua maioria (carvalho, cazella, dias, melo, oliveira, silvaneto, lopes ×2, medeiros,
leithold, naccache, pibit, kamaruddin, vianna, costa, silva). Costa e silva já citam página (P1 de
esforço menor). Vianna tem 7 de 71 páginas sem texto; naccache 13 p.

**Regra de ouro do reprocessamento (já escrita em `soberania-social/README.md`):** ficha que não
declara leitura integral e que não tem claims reprova por cobertura. Nada é homologado por este
mapa; nada é apagado.

---

## 6. Pendências declaradas

1. **Custódia no Drive** — bloqueada por `invalid_grant` do `rclone`; exige reconexão OAuth do
   soberano. Não há manifesto de custódia do corpus `PU-VEGETAL` no Drive.
2. **Referências dos artigos que ainda não estão custodiadas** — não levantadas nesta medição; é a
   "pesquisa externa" que o soberano autorizou (16/12/2026), a fazer depois da fila P0.
3. **Lote B/C de fichas curtas** — 12 fichas no schema curto precisam passar ao modelo longo.
4. **Duas fichas homologadas sem claims** (3.4) — decisão do soberano sobre o estado.
5. **Hash de Marinho** (3.5) — re-obter o original no repositório da Embrapa.

---

## 7. O que este mapa não autoriza concluir

- Não afirma que o reprocessamento está feito: é o inventário e a fila.
- Não afirma que os números das fichas estão certos: afirmam o que a ficha diz; a conferência
  contra a página é o passo seguinte.
- Não afirma equivalência entre os PDFs custodiados e os originais publicados: mediu
  `sha256` do arquivo local; contra o editor, só onde a ficha declara o hash (6 de 7 conferem,
  1 diverge).
- Não transforma ausência de PDF em ausência de obra: 36 de 36 estão custodiados localmente; a
  custódia no Drive é que falta.
- Não muda escopo nem estado de nenhuma frente: `PU-VEGETAL` é dona de
  `docs/analyses/pu-vegetal/**` desde `bb4f6394` (PR #329).
