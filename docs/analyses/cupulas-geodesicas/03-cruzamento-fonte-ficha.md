---
schema: ACERVO_INSTRUMENTO_PESQUISA_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
titulo: "Cruzamento fonte–ficha: catálogo, herança e acervo público"
data_revisao: 2026-11-28
---

# Cruzamento fonte → ficha → acervo público

**Por que este documento existe.** A auditoria Teco (28/11/2026, veredito **REPLANEJAR**)
encontrou o bloqueante central: **os códigos de endpoint da herança estão deslocados em relação ao
catálogo mestre**, e versões diferentes da mesma pesquisa foram tratadas como se fossem a mesma
fonte. Sem este cruzamento, "vira stub" e "vira ficha nova" são decisões tomadas sobre um mapa
errado.

**Regra que vale daqui em diante:** nenhuma decisão de stub ou de ficha nova se toma pelo código de
endpoint. O código é **proveniência**; a identidade da obra é **autor + ano + DOI/versão**.

---

## 1. O deslocamento, medido

| ficha em `09_fichas/` | código na ficha | ID no catálogo mestre | desvio |
|---|---|---|---|
| `FICHA_A01_Fuller_US2682235A` | A01 | `DOM-HAB-R1-A01` Fuller 1954 | **confere** |
| `FICHA_A02_South_US4155967A` | A02 | `DOM-HAB-R1-A02` South 1979 | **confere** |
| `FICHA_A03-S1_Park_2022_Wind_Pressure` | A03-S1 | — | **não existe no catálogo** |
| `FICHA_A04-S1_WREC_2011` | A04-S1 | `DOM-HAB-R1-A05` Faghih 2011 | **deslocado +1** |
| `FICHA_A05_Gonzalez_Aviles_2024` | A05 | `DOM-HAB-R1-A06` González-Avilés 2024 | **deslocado +1** |
| `FICHA_A06-S1_Velasco_Vega_2023` | A06-S1 | `DOM-HAB-R1-A07` Velasco Vega 2024 | **deslocado +1, e ano diverge** |
| `FICHA_A07_Mncwango_2019_EPS` | A07 | `DOM-HAB-R1-A08` Mncwango 2019 | **deslocado +1** |
| `FICHA_A08_FEMA_P361_2021` | A08 | `DOM-HAB-R1-A09` FEMA P-361 2021 | **deslocado +1** |
| `FICHA_P03-01_Castor_Oil_PU` | P03-01 | — | não existe no catálogo |
| `FICHA_P03-02_Bamboo_Fibre_PU_Foam` | P03-02 | — | não existe no catálogo |

**A causa é uma só:** quando as fichas `A03-S1` (Park) e `A04-S1` (WREC) foram inseridas como
**suplementares**, os IDs do catálogo **não foram renumerados** — mas as fichas seguintes foram
nomeadas pela posição na fila de leitura, não pelo ID da fonte. Daí o deslocamento de um degrau em
toda a série a partir de González.

E o catálogo tem um `A03` que **não é** Park: é *"Monolithic Dome Institute, 1976 — The First
Monolithic Dome"*, agrupado em `A_HISTORIA_PATENTES`. Ou seja: `A03` na ficha = Park; `A03` no
catálogo = domo monolítico de 1976. **Mesmo código, duas obras diferentes.**

---

## 2. Faghih — duas publicações, não uma

| campo | valor |
|---|---|
| **versão WREC 2011** | World Renewable Energy Congress, DOI `10.3384/ecp110571946` |
| **versão de periódico** | *Energy and Buildings*, DOI `10.1016/j.enbuild.2011.01.002` |
| o que a ficha privada diz | a WREC é **precursora/paralela**, não a versão do registro |
| o que a ficha pública cobre | a versão **WREC** |

**Consequência:** o catálogo registra o artigo de periódico; a ficha pública descreve o trabalho de
congresso. **Ficham-se as duas versões**, com nota de relação, porque o conteúdo pode divergir e a que
sustenta a afirmação é a do registro.

**Confirmado por Crossref em 28/11** (as duas resolvem, e são objetos distintos):

| | WREC | *Energy and Buildings* |
|---|---|---|
| título | *Thermal Performance Evaluation of Domed Roofs* | *Thermal performance evaluation of domed roofs* |
| veículo | Linköping Electronic Conference Proceedings | Energy and Buildings |
| páginas | 1946–1953 (**8 pp.**) | 1254–1263 (**10 pp.**) |
| tipo | `proceedings-article` | `journal-article` |
| data | 2011-11-03 | 2011-06 |
| DOI | `10.3384/ecp110571946` | `10.1016/j.enbuild.2011.01.002` |

**E a própria herança registra a relação**, em `SOURCE_RELATION_MATRIX_A03_A04_A06_SUPPLEMENTS.json`:
`RELATION_CLASS: PRECURSOR_WORK / PARALLEL_PUBLICATION (conference version)`,
`SAME_DATASET: LIKELY YES (same study, conference 8p vs journal 10p)`,
`SUBSTITUTION_STRENGTH: HIGH`. Ou seja: **o documento que a frente devia ter aberto antes de decidir
já dizia isso.** A confirmação externa não contradiz a herança — confirma que ela estava certa, e que
eu não a li antes.

---

## 3. O que decide stub, e o que decide ficha nova

| obra | ficha pública | decisão |
|---|---|---|
| Fuller 1954 (patente US2682235A) | `fundamentos/fuller-1954-building-construction` | **stub** |
| South 1979 (patente US4155967A) | `fundamentos/south-1979-building-structure-method` | **stub** |
| Park 2022 (vento, *Buildings* 12(5):576) | `fundamentos/park-et-al-2022-wind-pressure-spherical-domes` | **stub** — e o PDF em `03_originais` precisa ser renomeado |
| Faghih & Bahadori 2011 **WREC** | `fundamentos/faghih-bahadori-2011-thermal-performance-domed-roofs` | **stub** para a WREC |
| Faghih & Bahadori 2011 ***Energy and Buildings*** | **não existe** | **ficha nova** |
| González-Avilés 2024 | `fundamentos/gonzalez-aviles-et-al-2024-energy-benefits-geodesic-domes` | **stub** |
| Mncwango & Allopi 2019 | `fundamentos/mncwango-allopi-2019-expanded-polystyrene-dwellings` | **stub** |
| FEMA P-361 2021 | `fundamentos/fema-2021-safe-rooms-tornadoes-hurricanes` | **stub** |
| Velasco Vega 2023/2024 | `frentes-documentais/dom-hab-r1/fichas/velasco-vega-2023-...` (legado) | **migrar** para `fundamentos/`, depois stub |
| Domos monolíticos 1976 (A03 do catálogo) | **não existe** | **ficha nova** |
| Santos 2021 (análise numérica) | `fundamentos/santos-2021-cupula-geodesica-analise-numerica` | **stub** — mas **não está** nem nas 10 fichas nem nas 29 linhas do catálogo |
| Montes & Fernandez 2001 (A04 do catálogo) | **não existe** | **ficha nova** |
| Castor oil PU + bambu (P03-01) | **não existe** | **ficha nova** |
| Espuma PU com fibra de bambu (P03-02) | **não existe** | **ficha nova** |

**Achado que não estava em nenhum dos dois lados:** a ficha `santos-2021-cupula-geodesica` existe no
acervo público e **não tem linha no catálogo mestre nem ficha na herança**. É fonte que entrou no
acervo por outra via e o eixo de cúpulas precisa adotar com proveniência declarada.

---

## 4. Duas divergências de ano, e uma de nome de arquivo

1. **Velasco Vega:** a ficha diz 2023; o catálogo diz 2024. O PDF é `A06-S1_Velasco_Vega_2023_...`.
   Pelo título (*Thermal Performance of Thin-Shell Concrete Dome Structures*) é **tese de
   graduação/honors thesis** — a data tem de ser lida na folha de rosto, não inferida do nome.
2. **Park — e aqui o defeito é maior que um nome.** O PDF em `03_originais` se chamava
   `A03-S1_**Jiang**_2022_Numerical_Wind_Spherical_Structures.pdf`, e o cabeçalho de
   `05_md/A03-S1.original.md` declarava:

   - `TITLE: Numerical Investigations of Wind Loads on Spherical Structures with Various Types of
     Configurations`
   - `AUTHOR: Jiang et al.`
   - `DOI: 10.3390/buildings12050576`

   **O DOI é de Park et al. 2022** (*Wind Pressure Characteristics Based on the Rise–Span Ratio of
   Spherical Domes with Openings on the Roof*, *Buildings* 12(5):576 — conferido no Crossref). **A
   extração foi feita do PDF certo** — a página 1 do canônico traz a citação de Park — **mas o
   cabeçalho foi preenchido com metadados de uma obra que não está ali.** Título, autor e nome do
   arquivo descrevem um artigo de Jiang; o conteúdo é Park.

   **E o mesmo erro está na matriz de relação da herança**, que registra
   `ORIGINAL_TITLE: Behaviour of a hemispherical dome subjected to wind loading` e
   `AUTHORS_OVERLAP: NO (Montes/Fernandez vs **Jiang et al.**)`. Ou seja: **`A03-S1` nasceu, na
   cabeça de quem montou o pacote, como um artigo de Jiang sobre estruturas esféricas**, e o PDF que
   entrou no lugar dele é o de Park. A relação declarada ("evidência independente relacionada a
   Montes & Fernandez") pode até valer — mas **não para Park**, que estuda cúpula aberta com
   abertura no topo, f/D 0,05 e H/D 0,1–0,5, e não a cúpula hemisférica fechada de Montes.

   **Corrigido nesta rodada:** o binário foi renomeado para
   `A03-S1_Park_2022_Wind_Pressure_Spherical_Domes.pdf`, `sha256` idêntico antes e depois
   (`cb8fcd20...fbd5b`, 9.760.777 bytes, `%PDF-`). **O cabeçalho `05_md/A03-S1.original.md` NÃO foi
   reescrito** — é registro de extração de época; a correção entra como nota, não como edição.
3. **Monolithic Dome Institute:** o catálogo registra 1976 como *"The First Monolithic Dome"*, que é
   **evento**, não publicação. Não é fonte fichável no sentido do acervo — é **marco histórico**, e
   vai para o estado da arte, não para ficha de obra.

---

## 5. O que este cruzamento NÃO resolve

- **A origem histórica do deslocamento** não está documentada em lugar nenhum da herança. O que
  está medido é a divergência; a decisão de renumerar o catálogo ou de manter o código antigo como
  sinônimo é do soberano.
- **Os dois `-S1`** (suplementares) não têm linha no catálogo mestre. Se são fontes do corpus, o
  catálogo está incompleto — e ele é a fonte que a próxima rodada vai ler.
