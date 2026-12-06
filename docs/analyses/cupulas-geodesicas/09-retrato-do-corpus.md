---
schema: ACERVO_RETRATO_DE_CORPUS_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
titulo: "Retrato do corpus a ser homologado, com o estado da arte"
data_revisao: 2026-11-30
---

# Retrato do corpus — cúpulas geodésicas

**Este documento não homologa nada.** Ele retrata o que existe, mede o que foi verificado e diz onde
o corpus **não** sustenta afirmação. A homologação é ato do soberano.

**Decisão do soberano registrada (30/11/2026):** *"artigo só depois de o corpus das fichas estar
homologado"*. Este retrato é insumo da homologação, não do artigo.

---

## 1. O corpus em números

| grandeza | valor |
|---|---|
| fichas **próprias** desta gaveta | **8** |
| fichas citadas por **stub** (outra gaveta, sem edição) | **9** |
| itens no recorte | **17** |
| fontes com **extração própria** (PDF relido) | **8 de 8** |
| fontes com análise semântica **por unidade** | **1 de 8** (A03-S1, Park 2022) |
| unidades semânticas validadas contra o literal | **12 de 12** |
| fontes **custodiadas** no Drive, com hash + reabertura | **8 textos + manifesto + metadados** |
| PDFs originais custodiados | **2 de 10** (ICC 500 e Burleigh) — os outros 8 são PDFs de terceiro com DOI |

### Por tipo documental

| tipo | fichas |
|---|---|
| `ficha-cientifica` | 3 — Park 2022, Faghih 2011, Mncwango 2019 |
| `ficha-academica` | 2 — González-Avilés 2024, Velasco Vega 2023 |
| `documento-de-patente` | 2 — Fuller 1954, South 1979 |
| `manual-tecnico` | 1 — FEMA P-361 |

**A assimetria que o retrato revela:** o corpus tem **uma patente de 1954 e uma de 1979** como
documentos primários da forma, **um manual normativo de 2021** sobre abrigo, **duas fontes térmicas**
(2011 e 2024), **uma de vento** (2022) e **uma de EPS como sistema habitacional** (2019). **Não há uma
única fonte de comportamento estrutural da cúpula geodésica** — nem de falha, nem de sismo, nem de
escala real. É um corpus de **forma, térmica e vento**, não de estrutura.

---

## 2. O que foi verificado, e como

| camada | estado | o que foi feito |
|---|---|---|
| **fonte** | feita | PDF identificado por prefixo, `sha256` medido, **re-extração própria** página a página |
| **contaminação da extração** | medida | comparação página a página contra `04_canonical/` — **41 % de perda em A03-S1** |
| **identidade** | feita | folha de rosto de cada PDF: autoria, ano, identificador (o cabeçalho herdado mentia em 5 de 8) |
| **escopo/evidência/limitação** | feita | 8 fichas, com `origem_sha256` **e** `texto_extraido_sha256` |
| **análise por unidade** | **1 de 8** | A03-S1: 12 unidades com página, span, papel semântico, modalidade, valor tipado, decisão |
| **sujeito-verbo por unidade** | **1 de 8** | idem |
| **custódia** | feita | `cupulas-geodesicas-extracao-20261130` no Drive: hash do provedor + reabertura de 2 arquivos |
| **homologação** | **não feita** | ato do soberano |

### O que a análise por unidade já encontrou (A03-S1)

Cinco achados que a ficha herdada não podia ter, e que mudam o que se pode afirmar:

1. **O artigo escreve `f/D = 0,5` onde o estudo inteiro é 0,05** (p. 14). Erro do próprio artigo —
   a unidade foi **excluída** (`FAIL`), e a ficha não pode citar f/D = 0,5.
2. **A Tabela 2 dá a série completa:** f fixo em 0,02 m, H de 0,04 a 0,20 m, **H/D de 0,1 a 0,5**,
   com f/D = 0,05 constante, em escala 1/150 (D = 0,4 m no modelo, 60 m real).
3. **A diferença entre f/D 0,05 e 0,1 na pressão interna média é declarada *insignificante***
   pelos autores (p. 11). Isso **proíbe** a leitura "a cúpula aberta se comporta melhor".
4. **O efeito de f/D aparece no pico externo e NÃO no interno** (p. 12) — distinção que a ficha
   precisa preservar.
5. **n = 10 amostras por f/D**, sem intervalo de confiança declarado.

**Eu mesmo errei duas unidades na primeira passada** — transcrevi `H = 0,04 m` quando a fonte diz
`0,04–0,2 m`, e afirmei que a Tabela 2 "deixava D sem conversão" quando ela traz `0,4 (60)`. As duas
foram pegas pela conferência de três âncoras contra o literal, e corrigidas com nota. **A verificação
não é enfeite: ela pegou o meu erro duas vezes em doze.**

---

## 3. Estado da arte — o que o corpus cobre e o que não cobre

### 3.1 As quatro perguntas que o eixo faz

| pergunta | o que o corpus tem | veredito |
|---|---|---|
| **Qual é a forma e de onde vem?** | Fuller 1954 (patente), South 1979 (patente do Monolithic Dome), May 2015 (Jena, historiografia), Minke (domo de bambu, p. 62–64) | **coberto** — por patente e por historiografia; **nenhum estudo de forma** |
| **Como se comporta termicamente?** | Faghih & Bahadori 2011 (WREC), González-Avilés 2024 (simulação), Velasco Vega 2023 (tese, modelo 1D) | **parcial** — duas modelagens e uma simulação; **zero medição em campo** |
| **Como se comporta sob vento?** | Park 2022 (túnel, domo **aberto**) | **parcial e deslocado** — cobre cúpula com abertura no topo, não a fechada |
| **Aguenta evento extremo?** | FEMA P-361 2021 e ICC 500 2020 (normas de **abrigo**, não de cúpula) | **não cobre** — as normas definem o que o abrigo precisa cumprir, não o que a cúpula cumpre |
| **Como se comporta estruturalmente?** | **nada adquirido**; Minke (p. 62) descreve um domo construído que sustenta 60× o próprio peso | **não cobre** — há objeto em escala real com afirmação de carga, mas **sem ensaio**; e as três fontes que cobrem a lacuna não foram adquiridas (§3.2) |

### 3.2 As lacunas que o retrato expõe

**Nenhuma fonte do corpus submete a cúpula geodésica a ensaio estrutural com protocolo e curva
carga-deslocamento.** As duas "medições" instrumentadas são túnel de vento (Park, escala 1/150) e
laboratório de material (Mncwango, EPS — que nem é cúpula). As duas térmicas são modelo e simulação.

> **Correção de escopo (P3 do Teco R1, 30/11/2026).** A redação anterior dizia "nenhuma fonte do
> corpus mede a cúpula geodésica em escala real" — **é falso e foi corrigido**. A ficha de **Minke**
> (p. 62) descreve uma cúpula geodésica de bambu **construída**, com 20 m² e 200 kg, que sustenta
> cobertura verde de **12 t = 60× o próprio peso**, no Building Research Laboratory (FEB). É um
> objeto em escala real com **afirmação de carga**, e ele está na gaveta. A negativa que sobrevive é
> a estreita: **não há ensaio estrutural** — a ficha de Minke não traz protocolo de ensaio nem curva
> carga-deslocamento, e as demais fontes não medem a estrutura. A anterior era mais ampla do que o
> corpus sustentava, e caiu porque o corpus cresceu (Minke entrou depois que este retrato foi
> escrito).
>
> **Retificação de 2026-12-04, por determinação do soberano:** a Minke **não está "fora desta
> homologação por ser de outra frente"**. A frente é esta, `CUPULAS-GEODESICAS`; a frente
> `bambu-estrutural` cita a ficha como par. Ela está fora da ata de 30/11 apenas porque foi
> finalizada depois, em 2026-12-04, e entra na fila de homologação do eixo junto com as demais.

**A estrutura está ausente do corpus — mas não da literatura.** Não há fonte *adquirida* sobre:
capacidade portante da treliça geodésica, falha de nó, flambagem de membro, comportamento sísmico,
ou durabilidade de junta. A patente de Fuller **descreve** o princípio; não mede nada.

**Três fontes que cobrem exatamente essa lacuna foram identificadas na auditoria do Teco R1
(30/11/2026) e ainda NÃO estão no corpus** — a lacuna é de aquisição, não de inexistência:

| fonte | o que cobre | situação |
|---|---|---|
| **Guan, Y.; Virgin, L.N.; Helm, D.** — *Structural behavior of shallow geodesic lattice domes*, Int. J. Solids and Structures, 2018 | pós-flambagem de treliça geodésica, com ensaio | `10.1016/j.ijsolstr.2018.07.022` — não adquirida |
| **Pilarska, D.; Maleska, T.** — *Numerical Analysis of Steel Geodesic Dome under Seismic Excitations*, Materials 14(16):4493, 2021 | comportamento sísmico de domo geodésico | `10.3390/ma14164493` — não adquirida |
| **Skejić, D. et al.** — *Analysis of prefabricated steel dome nodal connection behaviour*, Građevinar 71(2):85–93, 2019 | **nó** de ligação pré-fabricada, com ensaio laboratorial | `10.14256/JCE.2464.2018` — não adquirida |

Atribuição: as três foram levantadas pelo auditor (P2 do Teco R1), não pela curadoria desta gaveta.
A consequência para o artigo é direta — **"o corpus não cobre estrutura" continua verdadeiro sobre o
corpus, e deixa de ser verdadeiro sobre a literatura no momento em que estas três entrarem**.

**A transferência para o sistema de parede é sempre por analogia.** Mncwango (EPS) e Faghih (domo de
tijolo/adobe, clima quente e seco) entram como evidência **relacionada**, não como evidência do sistema.

### 3.3 Onde o corpus ainda não tem ficha

- **Ripper/LILD** — 4 lacunas P0 registradas no próprio pacote herdado, sem fonte capturada
- **Seixas 2024/2025**, **Barth 2016**, **Salcido 2016** — citados no corpus, sem ficha
- **normas aplicáveis** — as brasileiras não foram capturadas; a única norma no corpus é americana (FEMA)
- **a segunda publicação de Faghih** (Energy and Buildings, 10 pp.) — a herança pediu comparação de
  conteúdo e ninguém fez

---

## 4. O que o corpus sustenta hoje, em uma frase por afirmação

| afirmação | sustento | força |
|---|---|---|
| "a cúpula geodésica é uma treliça de elementos triangulares" | Fuller 1954, patente | **forte** — é a definição do documento primário |
| "o domo monolítico é feito por membrana + PU + concreto projetado" | South 1979, patente | **forte** — é o método patenteado |
| "a cobertura em domo reduz ganho térmico em clima quente e seco" | Faghih 2011 (WREC, 8 pp.) | **média** — modelagem, uma versão de congresso, sem comparação com a de periódico |
| "domos geodésicos têm vantagem energética sobre prisma de mesma área" | González-Avilés 2024 | **média-baixa** — simulação com volume não controlado |
| "a pressão de vento em domo aberto depende de f/D e H/D" | Park 2022 | **média** — túnel, n=10, domo aberto, e com um erro de digitação do próprio artigo |
| "o sistema atende requisito de abrigo contra tornado" | FEMA P-361 2021 | **não sustenta** — a norma define o requisito, não certifica o sistema |

**A coluna "força" não é homologação.** É o que a leitura de hoje permite dizer — e a distância entre
"média" e "forte" é exatamente onde o corpus precisa de fonte nova, não de mais prosa.

---

## 5. O que falta para a homologação

| # | item | dono |
|---|---|---|
| 1 | análise por unidade nas **7 fontes restantes** (hoje 1 de 8) | executor |
| 2 | checagem sujeito-verbo por unidade nas 7 | executor |
| 3 | fichas das fontes que faltam (Ripper/LILD e companhia) | executor, quando houver fonte |
| 4 | comparação de conteúdo entre as duas versões de Faghih | executor |
| 5 | **leitura e homologação** ficha a ficha | **soberano** |

**O item 1 é o que separa este retrato de um corpus homologável.** As 8 fichas hoje dizem o que a
fonte faz, com que escopo e com que limite — mas só **uma** tem afirmação ancorada em página, com
sujeito, verbo e modalidade verificados. Nas outras sete, a fidelidade é de leitura, não de unidade.

---

## 6. Custódia

| objeto | onde | prova |
|---|---|---|
| 8 textos re-extraídos + manifesto + metadados | `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/cupulas-geodesicas-extracao-20261130` | hash do provedor nos 10 objetos + **reabertura** de 2 (A03-S1 e o manifesto), recalculados localmente |
| 2 PDFs recuperados (ICC 500, Burleigh) | `.../00_CUSTODIA_R4/dom-hab-r1-recuperados-20261130` | idem, com reabertura |
| fichas e unidades | repositório, branch `hermes/cupulas-geodesicas-corpus-20261128-r1` | versionado |

**Por que custodiar a extração, e não só o PDF:** o PDF é de terceiro e já tem DOI; o que **não** existe
em lugar nenhum é o **texto sobre o qual a análise foi feita**. Custodiar a extração é o que permite a um
auditor conferir a unidade contra o mesmo texto que o curador leu — sem isso, ele re-extrai, obtém outro
texto (a variância mediu 41 % num dos casos entre extratores), e a comparação não fecha.

---

## 7. Limites declarados deste retrato

- **A força de cada afirmação é julgamento curadorial**, não medida. Marquei onde é julgamento.
- **A densidade numérica é um proxy** de quanto a fonte mede (decimais por mil caracteres: 0,1 nas
  patentes, 4,8 a 5,6 nas empíricas) — não é avaliação de qualidade.
- **O corpus não foi comparado com a literatura externa.** "Estado da arte" aqui significa *o que este
  corpus cobre das perguntas do eixo*, não *o que a literatura mundial sabe*. Confundir os dois é o erro
  que faria a gaveta parecer completa quando ela é pequena.
