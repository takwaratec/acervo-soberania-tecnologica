---
schema: ACERVO_INSTRUMENTO_PESQUISA_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
titulo: "Nota de correção ao pacote herdado DOM-HAB-R1"
data_revisao: 2026-11-28
---

# Nota de correção ao pacote herdado DOM-HAB-R1

**Função.** O pacote herdado é **histórico e não se reescreve**. Mas ele carrega defeitos medidos, e
o reprocessamento pela R4 vai lê-lo como fonte. Esta nota é o que impede que o defeito seja herdado
em silêncio: cada item declara **o que está errado, onde foi medido, e o que vale**.

**Regra:** quando a correção é de **nome de arquivo**, ela é aplicada (o nome não é conteúdo). Quando é
de **conteúdo de extração ou de metadado de registro**, ela entra aqui, **nunca como edição do
arquivo** — registro de época não se emenda; corrige-se por anexo.

---

## 1. RENOMEADO — `A03-S1`, o binário com nome de outro autor

| item | valor |
|---|---|
| nome antigo | `03_originais/A03-S1_**Jiang**_2022_Numerical_Wind_Spherical_Structures.pdf` |
| nome novo | `03_originais/A03-S1_Park_2022_Wind_Pressure_Spherical_Domes.pdf` |
| bytes | 9.760.777 |
| sha256 antes = depois | `cb8fcd20809d9ac75ab9d4cc8226b8575e103505b049a608b5a0d5aa145fbd5b` |
| primeiro bytes | `%PDF-` |
| obra real (folha de rosto + Crossref) | **Park, M.J.; Yoon, S.W.; Kim, Y.C.; Cheon, D.J. (2022)** — *Wind Pressure Characteristics Based on the Rise–Span Ratio of Spherical Domes with Openings on the Roof*, **Buildings 12(5):576**, DOI `10.3390/buildings12050576` |

**O rename não muda um byte** — provado por sha256 idêntico dos dois lados.

### O que continua errado, e não foi editado

`05_md/A03-S1.original.md` — **cabeçalho de extração** — declara:

```
TITLE:  Numerical Investigations of Wind Loads on Spherical Structures with Various Types of Configurations
AUTHOR: Jiang et al.
DOI:    10.3390/buildings12050576
```

**O DOI é de Park; o título e o autor não.** A extração foi feita do PDF certo (a página 1 do canônico
traz a citação de Park), mas o cabeçalho foi preenchido com metadados de **outra obra**. **Não
reescrevi:** o arquivo é registro de extração de época, e a R4 que reprocessa precisa ver o que estava
escrito quando o canônico foi gerado.

### E o mesmo erro está na matriz de relação da herança

`00_controle/SOURCE_RELATION_MATRIX_A03_A04_A06_SUPPLEMENTS.json` registra para `A03-S1`:

```
ORIGINAL_TITLE:  Behaviour of a hemispherical dome subjected to wind loading
SUPPLEMENTAL_TITLE: Numerical Investigations of Wind Loads on Spherical Structures…
AUTHORS_OVERLAP: NO (Montes/Fernandez vs Jiang et al.)
RELATION_CLASS:  INDEPENDENT_RELATED_EVIDENCE
SAME_METHOD:     PARTIAL (… A03-S1 = spherical structures various ARs SST k-omega CFD)
```

**Consequência curadorial:** a relação "evidência independente relacionada a Montes & Fernandez" foi
construída descrevendo **um artigo de Jiang**. Park não é esse artigo: é **estudo em túnel de vento**
(56 tomadas de pressão, 7 direções, topografia urbana α=0,21, escala 1/150) de **cúpula esférica com
abertura central de 50% no topo**, f/D 0,05 e H/D 0,1–0,5 — **cúpula aberta**, não a hemisférica
fechada de ferrocimento de Montes.

**Portanto:** `A03-S1` é evidência relacionada ao **vento em cúpula**, sim — mas **não é o
suplementar de Montes**, e a rótula `ORIGINAL_ID: A03` da matriz está apontando para a obra errada.
A relação correta é com a **pergunta** (pressão de vento em cúpula), não com a **obra**.

---

## 2. CONFIRMADO — Faghih são duas publicações, e a herança já sabia

**Conferido no Crossref em 28/11** — as duas resolvem, e são objetos distintos:

| | WREC 2011 | *Energy and Buildings* 2011 |
|---|---|---|
| título | *Thermal Performance Evaluation of Domed Roofs* | *Thermal performance evaluation of domed roofs* |
| veículo | Linköping Electronic Conference Proceedings | Energy and Buildings |
| páginas | 1946–1953 (**8 pp.**) | 1254–1263 (**10 pp.**) |
| tipo Crossref | `proceedings-article` | `journal-article` |
| data | 2011-11-03 | 2011-06 |
| DOI | `10.3384/ecp110571946` | `10.1016/j.enbuild.2011.01.002` |
| autores | Faghih, Bahadori | Faghih, Bahadori |

**A matriz da herança já declarava a relação:**

```
RELATION_CLASS:      PRECURSOR_WORK / PARALLEL_PUBLICATION (conference version)
SAME_DATASET:        LIKELY YES (same study, conference 8p vs journal 10p)
SUBSTITUTION_STRENGTH: HIGH
NOTES:               "… appears to be precursor/parallel … to be verified via content comparison"
```

**Decisão do soberano (28/11): fichar as duas.** A que **sustenta a afirmação de projeto** é a do
periódico — é ela que o catálogo registra e é ela que passa por revisão. A WREC entra como
**precursora documentada**, com nota de relação, e **não substitui** a outra.

**O que a herança pedia e ainda não foi feito:** *"to be verified via content comparison"*. As duas
têm 8 e 10 páginas — a diferença de duas páginas é provavelmente discussão e referências, mas
**ninguém comparou o conteúdo**. Isso é pendência declarada, não trabalho concluído.

---

## 3. O que esta nota NÃO faz

- **Não renumera o catálogo mestre.** A divergência de códigos (`A05` na ficha × `A06` no catálogo,
  etc.) segue **decisão pendente do soberano**: renumerar o catálogo ou manter o código antigo como
  sinônimo. O que já existe é o mapa de identidade em `03-cruzamento-fonte-ficha.md`.
- **Não corrige os 13 arquivos que citam o nome antigo do binário.** Eles são registro histórico; a
  nota é o que declara o novo nome. Corrigir cada um apagaria o rastro de que a divergência existiu.
- **Não compara o conteúdo** das duas versões de Faghih.

---

## 4. Resumo executável

| item | estado |
|---|---|
| binário `A03-S1` renomeado | **feito**, sha256 idêntico |
| cabeçalho `05_md/A03-S1.original.md` | **não editado** — registro de época, defeito declarado aqui |
| matriz de relação `A03-S1` | **não editada** — defeito declarado aqui; relação real é com a pergunta, não com a obra |
| Faghih: duas versões confirmadas por Crossref | **feito** |
| Faghih: fichar as duas | **decidido** — periódico sustenta; WREC é precursora documentada |
| Faghih: comparação de conteúdo | **pendente** |
| renumeração do catálogo | **pendente de decisão do soberano** |
