---
tipo_documental: instrumento-de-pesquisa
titulo: "Leitura integral delegada — C3_bioconcreto.md (Siqueira 2025)"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
identificador: "insumo de leitura da ficha siqueira-2025-vigas-blc-bioconcreto"
declaracao_ia: "relatorio produzido por leitor delegado; cada numero foi reconferido por mim contra o PDF antes de entrar na ficha"
---

# C3 — Cap. 2.3 (revisão sobre bioconcretos), Cap. 3 (dosagem da argamassa) e início do Cap. 4 (programa experimental e primeiros resultados dos bioconcretos de bambu graúdo)

**Obra:** SIQUEIRA, Thaís Pinto Lôbo. *Desenvolvimento de vigas compósitas de bambu laminado colado–bioconcreto de bambu: experimentação e modelagem*. Tese (Doutorado) — COPPE/UFRJ, novembro de 2025. 236 p. Orientadores: Romildo Dias Toledo Filho e M'hamed Yassin Rajiv da Gloria.

**Recorte lido:** páginas da tese **36 a 96** = **PDF 63 a 123** (61 páginas do PDF). O recorte começa no fim de 2.3.2 (meio do parágrafo de p. 36), cobre 2.3.3 a 2.3.6, 2.4–2.5 (conclusão da revisão), o Cap. 3 integral e o Cap. 4 até 4.2.2.1 (densidade aparente, Tab. 4-2). A página PDF 124 (tese 97) já é a Figura 4-8 e não foi incluída.

**Método de leitura:** texto extraído (`/tmp/siqueira.json`, índice 0 = página 1) lido integralmente página a página; números e tabelas conferidos abrindo o próprio PDF no `pymupdf` (`get_text` por linha/palavra, renderização em imagem e inspeção visual das Tab. 3-1, 3-4, 3-8, dos fluxogramas 3-1 e 4-1 e de parágrafos cujo texto parecia embaralhado). Onde a extração estava truncada ou fora de ordem, o texto foi recomposto pela geometria das palavras no PDF e conferido visualmente — as ocorrências estão registradas como notas na seção 3.

**Mapa do recorte:** tese 36–50 (PDF 63–77) = 2.3.3 a 2.3.6 e lacunas de literatura; tese 50–62 (PDF 77–89) = 2.4 (CLT, glulam, BLC) e 2.5 (conclusão da revisão); tese 63–85 (PDF 90–112) = Cap. 3 integral (materiais, dosagem, resultados, conclusões); tese 86–96 (PDF 113–123) = abertura do Cap. 4, produção dos BCB, Vee-Bee, densidade aparente.

---

## 1. Objeto do capítulo

O recorte reúne três objetos distintos:

1. **Revisão do estado da arte em bioconcretos (2.3) e em peças laminadas (2.4).** Em 2.3.3–2.3.6 discute-se, respectivamente: o consumo de ligantes como problema ambiental dos bioconcretos (tese 36, PDF 63); a compatibilidade química bioagregado–matriz (tese 39–42, PDF 66–69); trabalhabilidade, densidade e absorção de água (tese 42–45, PDF 69–72); e propriedades mecânicas dos bioconcretos (tese 45–50, PDF 72–77). Em 2.4 compara-se CLT, glulam e BLC (tese 50–61, PDF 77–88) e em 2.5 fecham-se as lacunas da literatura (tese 61–62, PDF 88–89).
2. **Desenvolvimento do traço da argamassa matriz do bioconcreto (Cap. 3, tese 63–85, PDF 90–112).** O objetivo declarado é "a formulação de uma composição que assegure moldabilidade adequada e desempenho mecânico mínimo compatível com aplicações estruturais, aspecto essencial para viabilizar o uso da biomassa de bambu nesse contexto" (tese 63, PDF 90). O programa tem **cinco etapas** (Fig. 3-1, tese 64, PDF 91), avaliadas por **tempo de Vee-Bee** (consistência) e **compressão uniaxial** (resistência), com módulo de elasticidade aos 28 dias.
3. **Produção e primeiros resultados dos bioconcretos (Cap. 4, tese 86–96, PDF 113–123).** Frações volumétricas de partículas graúdas de bambu de **15%, 20%, 25% e 30%** em substituição **total** ao agregado graúdo convencional; no recorte aparecem o programa experimental, o procedimento de mistura, as tabelas de consumo, os métodos de Vee-Bee, densidade, capilaridade, compressão, Poisson, compressão diametral modificada e flexão em 3 pontos, além dos resultados de **Vee-Bee** (4.2.1) e **densidade aparente** (4.2.2.1). Absorção capilar (a partir de 4.2.2.2, tese 98, PDF 125) **está fora do recorte**.

---

## 2. Métodos (materiais, corpos de prova, quantidades, normas)

### 2.1 Materiais — Cap. 3 (tese 63–73, PDF 90–100)

**Bambu (tese 65–69, PDF 92–96).**
- Fornecedor: "empresa Bambu Ambiental, localizada na cidade de Duque de Caxias, Rio de Janeiro" (tese 65, PDF 92). A tese **não declara a espécie** do bambu usado nas partículas (a espécie *Phyllostachys edulis* aparece só no cap. 5, para as ripas do BLC — fora do recorte).
- Preparação em quatro etapas declaradas ("secagem, corte, trituração com peneiramento, tratamento térmico e homogeneização" — tese 65, PDF 92; a lista tem, de fato, cinco itens).
- Colmos de **40 a 180 cm** cortados em segmentos de **15 a 30 cm** (tese 65, PDF 92); triturador **Fragmaq FT-75** (tese 65, PDF 92).
- Classificação em peneiras de **12,50 mm** e **4,75 mm**, em três frações; a fração de interesse (partículas graúdas) é a passante em 12,50 mm e retida em 4,75 mm (tese 65, PDF 92). "Em média, 42% do material triturado apresentava granulometria adequada para o presente estudo, enquanto 58% tinham dimensão inferior a 4,75 mm" (tese 66, PDF 93).
- Tratamento térmico: imersão em água a **80 °C por 1 hora**, proporção **água:bambu de 10:1**, "conforme indicado por Silva (2019)"; enxágue e secagem ao sol ou em câmara a **40 °C por 48 a 72 horas** (tese 66, PDF 93). Motivo: elevada quantidade de extrativos em bambus de colheita recente e em estágio jovem (tese 66, PDF 93).
- Caracterização dimensional: comprimento médio **22,20 mm** (6,89 a 64,24 mm); largura média **5,70 mm** (1,93 a 11,50 mm); razão de aspecto média **5,04** (1,13 a 22,86) (tese 67, PDF 94).
- Massa específica e massa específica aparente por **NBR NM 52 (ABNT, 2002)** — norma de agregado miúdo, escolhida deliberadamente; a **NBR NM 53 (ABNT, 2022)** foi descartada porque o cesto metálico não se adequaria ao formato das partículas (tese 68–69, PDF 95–96).
- Massa específica **1,14 g/cm³**; massa específica aparente **0,54 g/cm³**; absorção de água **57,43%**; o ensaio de absorção segue "o procedimento indicado por (Da Gloria, 2020; Sá, 2022)" (tese 69, PDF 96).

**Materiais cimentícios (tese 69–71, PDF 96–98).**
- Cimento **CP II-F 40**, metacaulinita e cinza volante (tese 69, PDF 96).
- Massa específica por picnometria a hélio (Accupyc/Micrometrics, NUMATS): cimento **3,05 g/cm³**, metacaulinita **2,73 g/cm³**, cinza volante **1,92 g/cm³** (tese 70, PDF 97; Tab. 3-1).
- Composição química por fluorescência de raios-X (Shimadzu EDX-720) (tese 70, PDF 97; Tab. 3-1).
- Granulometria por difração a laser (Mastersizer 2000, Malvern) (tese 71, PDF 98; Fig. 3-7). **Não são dados valores** de módulo de finura nem de diâmetros característicos dos materiais cimentícios no texto.

**Areia (tese 71–72, PDF 98–99).** Massa específica **2,47 g/cm³** e absorção **2,06%** por NBR NM 52 (tese 71, PDF 98); granulometria por peneiramento conforme **NBR NM 248 (ABNT, 2003)** e classificação por **NBR 7211 (ABNT, 2009)** (tese 72, PDF 99). Módulo de finura e dimensão máxima característica são "determinados" a partir da Fig. 3-8 (tese 72, PDF 99), mas **os valores não são escritos** no texto do recorte.

**Superplastificante (tese 72–73, PDF 99–100).** **Glenium 51 (BASF)**, terceira geração, base éter policarboxilato; pH **5–7**; densidade **1,067–1,107 g/cm³**; teor de sólidos **28,5–31,5%**; viscosidade **< 150 cps** (Tab. 3-2, tese 73, PDF 100), valores do fabricante.

### 2.2 Programa de dosagem — Cap. 3 (tese 73–78, PDF 100–105)

- **Volume de bambu fixado em 25%** do volume total de bioconcreto durante todo o estudo de dosagem da argamassa (tese 73, PDF 100).
- **Trabalhabilidade:** tempo de Vee-Bee, **IS 1199:1959** (tese 73, PDF 100; procedimento em tese 75–77, PDF 102–104; escala de consistência na Tab. 3-4, tese 77, PDF 104). Equipamento "em conformidade com a norma IS 1199:1959": mesa vibratória sobre suportes elásticos e recipiente cilíndrico (tese 75, PDF 102).
- **Metacaulinita fixa em 30% da massa de materiais cimentícios**; testadas três proporções **cimento/metacaulinita/cinza volante: 40/30/30, 50/30/20 e 60/30/10**, todas com **a/mc = 0,35** (tese 73, PDF 100).
- **Areia/mc:** 0,5; 1,0 e 1,5, com a/mc fixa em 0,35; "valores superiores a 2,0 foram descartados após testes preliminares apontarem prejuízo significativo à trabalhabilidade" (tese 74, PDF 101).
- **a/mc:** 0,35; 0,32 e 0,30, "juntamente com a definição do teor mínimo necessário de aditivo superplastificante" (tese 74, PDF 101).
- **Cloreto de cálcio** como acelerador de pega (tese 74, PDF 101; resultados em tese 83, PDF 110). O teor de CaCl₂ **não é declarado** no recorte (ver seção 7).
- **Cura:** úmida vs. seca nas formulações consideradas ideais (tese 74, PDF 101; resultados em tese 84, PDF 111).
- **Corpos de prova de compressão:** cilíndricos **75 mm de diâmetro × 150 mm de altura**, **cinco CPs por mistura** (tese 77, PDF 104); prensa **Shimadzu de 1000 kN** (Laboratório de Ensaios Mecânicos do NUMATS), controle de deslocamento a **0,3 mm/min**; deformação axial por **LVDTs em pares opostos**; resistência aos **7 e 28 dias** (tese 77, PDF 104). **Norma do ensaio de compressão não é citada** neste ponto.

**Tabelas 3-3 (consumo, kg/m³, tese 74, PDF 101), 3-5 a 3-7 (resultados)**: ver seção 3. A Tab. 3-3 lista **oito formulações**: as três proporções de ligante (a/mc 0,35; ar/mc 1,0), as três relações de areia (a/mc 0,35), as relações a/mc 0,32 e 0,30 — e uma **oitava linha idêntica** à de a/mc 0,30 (mesmos consumos), que difere apenas pelo **SP = 4,35 kg/m³** (tese 74, PDF 101). Ou seja: a Tab. 3-3 identifica o superplastificante por linha, mas **não explicita a qual linha correspondem os resultados de CaCl₂** (Tab. 3-8).

### 2.3 Produção dos bioconcretos — Cap. 4 (tese 86–88, PDF 113–115)

- **Superplastificante:** mínimo de **0,5%** em massa de materiais cimentícios passou a **0,75%** para todas as misturas, após testes incrementais de **0,05%**, porque a mistura com 30% de bambu exigiu mais aditivo; o valor foi mantido constante para não contaminar a comparação (tese 87, PDF 114).
- **Mistura** em betoneira de **100 litros**, em seis passos: (1) mistura prévia da água total (hidratação + compensação) com o SP; (2) homogeneização dos materiais secos por 1 minuto; (3) adição de 80% da água com SP durante 30 s; (4) mistura contínua por 2:30 min; (5) pausa de 1 min com raspagem do fundo e adição dos 20% restantes; (6) mistura final por 2 minutos (tese 88, PDF 115).
- **Moldagem** em três camadas, formas lubrificadas com óleo mineral; adensamento em mesa vibratória **68 Hz por 15 s** por camada (tese 88, PDF 115).
- **Cura:** 24 h nos moldes protegidos; desmoldagem e armazenamento em **câmara seca a 60% UR e 21 ± 2 °C** até 28 dias (tese 88, PDF 115).
- **Consumo de materiais** na Tab. 4-1 (tese 88, PDF 115): ver seção 3.

### 2.4 Ensaios do Cap. 4 descritos no recorte (tese 88–93, PDF 115–120)

- **Densidade aparente:** massa e dimensões geométricas dos cilindros após 28 dias de cura seca; ρ = m/V (tese 89, PDF 116).
- **Absorção de água por capilaridade:** "protocolo 275 da RILEM (2025)", que prevê 48 h; aqui estendido a **uma semana (170 horas)**; **4 CPs por mistura**, 75 × 150 mm; secagem em estufa a **60 ± 2 °C** até constância de massa; vedação lateral com fita impermeabilizante; lâmina de água constante de **5 mm**; Mw = (M − M₀)/A em **kg/m²** (Equação 15) (tese 89–90, PDF 116–117). Os resultados ficam fora do recorte.
- **Coeficiente de Poisson:** três LVDTs — dois axiais e um transversal — aos 28 dias (tese 90–91, PDF 117–118).
- **Compressão diametral modificada:** entalhes em "V" de 90° nas laterais opostas mais um par de entalhes retilíneos de **5 mm de largura e 6 mm de profundidade** nas duas faces; prensa Shimadzu **100 kN**, **0,1 mm/min**; roletes de aço de **6 mm de diâmetro × 85 mm** e placas de alumínio **80 × 9 × 1 mm³**; dois clip-gagues na meia-altura (tese 91–93, PDF 118–120). Metodologia "baseada em trabalhos anteriores, como os de Da Gloria (2020) e Lameiras, Barros e Azenha (2015)" (tese 91, PDF 118).
- **Flexão em 3 pontos:** **cinco CPs prismáticos entalhados de 75 × 75 × 280 mm³**, entalhe central de **12 mm de altura × 2,5 mm de largura** "segundo indicado pelo Model Code 2010"; prensa Shimadzu AGX **100 kN**, **0,1 mm/min**; clip-gauge em chapas de 2 mm e LVDT no centro (tese 93, PDF 120). Os resultados ficam fora do recorte.

---

## 3. Resultados numéricos

Todas as tabelas abaixo são transcrições literais das tabelas da tese (a ordem das colunas foi mantida; os parênteses são, nas Tab. 3-5 a 3-8, **coeficiente de variação em %** conforme legenda das Tab. 4-2 e 4-3; nas Tab. 3-5 a 3-8 **a tese não repete a legenda**, e os parênteses aparecem logo após as médias — ver nota (b)).

### Tab. 3-1 — Composição química e densidade (tese 70, PDF 97)
| Elemento | Cimento | Metacaulinita | Cinza volante |
|---|---|---|---|
| CaO | 76,858% | 0,133% | 2.290% |
| SiO₂ | 12,584% | 57,615% | 50.963% |
| Al₂O₃ | – | 34,673% | 34.194% |
| Fe₂O₃ | 5,371% | 3,065% | 5.333% |
| SO₃ | 3,900% | 1.433% | 1.593% |
| K₂O | 0,517% | 0.476% | 3.521% |
| SrO | 0.375% | 0,006% | 0.024% |
| TiO₂ | 0.310% | 2,014% | 1.240% |
| MnO | 0.084% | – | 0.046% |
| BaO | – | 0,443% | 0.594% |
| ZrO₂ | – | 0,107% | 0.111% |
| CuO | – | 0,015% | – |
| ZnO | – | 0.016% | 0.045% |
| Rb₂O | – | 0,005% | 0.028% |
| Y₂O₃ | – | – | 0.012% |
| NbO | – | – | 0.006% |
| **Densidade [g/cm³]** | **3,05** | **2,73** | **1,92** |

*Nota (a):* o separador decimal alterna entre vírgula e ponto na própria tabela (ex.: CaO cimento 76,858% e cinza volante 2.290%) — literalmente como está impresso; conferido no PDF renderizado. As colunas não somam 100% (cimento ≈ 99,6%; metacaulinita ≈ 99,9%; cinza ≈ 99,5% — soma própria, a tese não a apresenta).

### Tab. 3-2 — Glenium 51 (tese 73, PDF 100)
| Descrição | Especificação |
|---|---|
| pH | 5 – 7 |
| Densidade (g/cm³) | 1,067 – 1,107 |
| Teor de sólidos (%) | 28,5 – 31,5 |
| Viscosidade (cps) | < 150 |

### Tab. 3-3 — Consumo de materiais (kg/m³) (tese 74, PDF 101)
| C/Mk/CV | a/mc | ar/mc | B | C | Mk | CV | A | Ah | Ac | SP |
|---|---|---|---|---|---|---|---|---|---|---|
| 40/30/30 | 0,35 | 1,0 | 135.25 | 260.27 | 195.20 | 195.20 | 650.68 | 227.74 | 77.63 | 0.00 |
| 50/30/20 | 0,35 | 1,0 | 135.25 | 330.87 | 198.52 | 132.35 | 661.75 | 231.61 | 77.63 | 0.00 |
| 60/30/10 | 0,35 | 1,0 | 135.25 | 403.92 | 201.96 | 67.32 | 673.19 | 235.62 | 77.63 | 0.00 |
| 60/30/10 | 0,35 | 1,5 | 135.25 | 341.77 | 170.88 | 56.96 | 854.42 | 199.36 | 77.63 | 0.00 |
| 60/30/10 | 0,35 | 0,5 | 135.25 | 493.69 | 246.85 | 82.28 | 411.41 | 287.99 | 77.63 | 0.00 |
| 60/30/10 | 0,32 | 1,0 | 135.25 | 510.49 | 255.25 | 85.08 | 425.41 | 272.26 | 77.63 | 0.00 |
| 60/30/10 | 0,30 | 1,0 | 135.25 | 522.35 | 261.17 | 87.06 | 435.29 | 261.17 | 77.63 | 0.00 |
| 60/30/10 | 0,30 | 1,0 | 135.25 | 522.35 | 261.17 | 87.06 | 435.29 | 261.17 | 77.63 | 4.35 |

Legenda da tese: "B: bambu; C: cimento; Mk: metacaulinita; CV: cinza volante; A: areia; Ah: água de hidratação; Ac: água de compensação; SP: superplastificante" (tese 74, PDF 101). *Nota:* nas sete primeiras linhas o SP vale 0,00 kg/m³, embora o texto (tese 74, PDF 101) diga que o superplastificante foi testado **nesta mesma etapa**; a única linha com SP > 0 repete exatamente os consumos da linha anterior.

### Tab. 3-4 — Escala de consistência (IS 1199:1959) (tese 77, PDF 104)
| Consistência | Tempo de Vee-Bee (s) |
|---|---|
| Terra úmida | 20 a 40 |
| Muito seco | 10 a 20 |
| Seco | 5 a 10 |
| Plástico | 3 a 5 |
| Semi-fluido | 1 a 3 |
| Fluido | < 1 |

*(Terceira coluna da tabela é qualitativa; transcrita na seção 4 quando pertinente.)* Conferida no PDF renderizado: impressa exatamente assim.

### Tab. 3-5, 3-6, 3-7, 3-8 — Resultados de dosagem
| Var. | Formulação | Vee-Bee (s) | fc 7 d (MPa) | fc 28 d (MPa) | E 28 d (GPa) | Tabela / página |
|---|---|---|---|---|---|---|
| ligante | 40/30/30 | 14 | 5,85 (1,89) | 7,56 (2,69) | 6,13 (2,49) | Tab. 3-5 — tese 79 (PDF 106) |
| ligante | 50/30/20 | 18 | 7,95 (0,83) | 10,04 (1,49) | 7,50 (4,07) | Tab. 3-5 — tese 79 (PDF 106) |
| ligante | 60/30/10 | 19 | 9,63 (0,70) | 11,04 (2,99) | 6,77 (7,58) | Tab. 3-5 — tese 79 (PDF 106) |
| areia/mc | 0,5 | 16 | 10,17 (1,13) | 11,42 (1,22) | 7,70 (2,60) | Tab. 3-6 — tese 80 (PDF 107) |
| areia/mc | 1,0 | 19 | 9,63 (0,70) | 11,04 (2,99) | 6,77 (7,58) | Tab. 3-6 — tese 80 (PDF 107) |
| areia/mc | 1,5 | 20 | 9,58 (2,26) | 11,57 (1,53) | 8,40 (4,29) | Tab. 3-6 — tese 80 (PDF 107) |
| a/mc | 0,35 | 19 | 9,63 (0,70) | 11,04 (2,99) | 6,77 (7,58) | Tab. 3-7 — tese 81 (PDF 108) |
| a/mc | 0,32 | 30 | 10,93 (1,02) | 12,61 (3,25) | 9,50 (3,80) | Tab. 3-7 — tese 81 (PDF 108) |
| a/mc | 0,30 + 0,5% SP | 10 | 13,13 (5,18) | 15,11 (2,30) | 11,73 (7,45) | Tab. 3-7 — tese 81 (PDF 108) |
| CaCl₂ | Com CaCl₂ | 10 | 13,13 (5,18) | 15,11 (2,30) | 11,73 (7,45) | Tab. 3-8 — tese 83 (PDF 110) |
| CaCl₂ | Sem CaCl₂ | 10 | 12,47 (1,18) | 14,93 (1,97) | 10,73 (3,77) | Tab. 3-8 — tese 83 (PDF 110) |

*Nota (b):* as quatro tabelas têm legenda idêntica ("Tempo Vebe (s) | Resistência à compressão (MPa) 7 dias | 28 dias | Módulo de Elasticidade aos 28 dias (GPa)") e **nenhuma delas declara o que significam os parênteses**; só as Tab. 4-2 e 4-3 dizem "Coeficiente de variação em % entre parênteses". As células foram conferidas palavra por palavra na posição do PDF (não só na extração linear).

### Resultados narrativos (não tabelados)
| Valor | Condição | Página tese (PDF) |
|---|---|---|
| Vee-Bee = **37 s** para a/mc 0,30 **sem** SP, com surgimento de vazios | mistura a/mc 0,30 sem aditivo | tese 82 (PDF 109) |
| Teor mínimo de SP = **0,5%** (incrementos de 0,1% em massa de ligantes) | mistura a/mc 0,30 | tese 82 (PDF 109) |
| fc 28 d = **11,95 ± 0,37 MPa** (cura seca) e **12,74 ± 0,37 MPa** (cura úmida) | mesma formulação, dois tipos de cura | tese 84 (PDF 111) |
| Diferença "inferior a 1 MPa aos 28 dias" entre com e sem CaCl₂ | comparação Tab. 3-8 | tese 83 (PDF 110) |
| Redução de densidade ≈ **10,5%** entre BCB-15 e BCB-30 | 1910 → 1710 kg/m³ | tese 96 (PDF 123) |
| Vee-Bee: BCB-15 = **11 s**; BCB-30 = **30,5 s** ("quase três vezes superior") | 4.2.1 | tese 94 (PDF 121) |
| Densidades de referência da literatura: **1425 a 1940 kg/m³** (substituição total do graúdo por vegetal) | comparação com a Fig. 4-8 | tese 96 (PDF 123) |

### Tab. 4-1 — Consumo de materiais dos BCB (kg/m³) (tese 88, PDF 115)
| BCB | Bambu | Cimento | Metacaulim | Cinza volante | Areia | Ahidr | Acomp | SP |
|---|---|---|---|---|---|---|---|---|
| BCB-15 | 81,15 | 479,28 | 239,64 | 79,88 | 798,80 | 239,64 | 46,58 | 5,99 |
| BCB-20 | 108,20 | 451,09 | 225,54 | 75,18 | 751,82 | 225,54 | 62,11 | 5,64 |
| BCB-25 | 135,25 | 422,90 | 211,45 | 70,48 | 704,83 | 211,45 | 77,63 | 5,29 |
| BCB-30 | 162,30 | 394,70 | 197,35 | 65,78 | 657,84 | 197,35 | 93,16 | 4,93 |

*Nota (c):* na Tab. 4-1 o metacaulim é **30,0% do total de materiais cimentícios** (C + Mk + CV) e não 30% do cimento. Conferência própria: BCB-25 → 422,90 + 211,45 + 70,48 = 704,83 kg/m³ e 211,45/704,83 = 30,0%. A frase de p. 73 ("teor de metacaulinita foi mantido fixo em 30% da massa dos materiais cimentícios", tese 73, PDF 100) está de acordo com a tabela; o que muda é o denominador, que não é o cimento. Idem para a areia (ar/mc = 704,83/704,83 = 1,0) em todos os BCB. A cinza volante, por sua vez, é 10,0% do total de materiais cimentícios em todos os BCB (79,88/799,00 = 10,0%), o que corresponde a **10% de substituição do cimento**, coerente com a conclusão de p. 85 (ver nota (f)).
*Nota (d):* a relação bambu/volume da Tab. 4-1 é coerente com a massa específica aparente medida das partículas (0,54 g/cm³): 25% × 540 kg/m³ = 135,0 kg/m³ vs. 135,25 kg/m³ tabelado; 15% → 81,0 vs. 81,15; 30% → 162,0 vs. 162,30 (conferência própria, não está na tese).

### Tab. 4-2 — Densidade aparente (tese 96, PDF 123)
| BCB | Densidade aparente (kg/m³) |
|---|---|
| BCB-15 | 1910 (1,37) |
| BCB-20 | 1820 (1,66) |
| BCB-25 | 1740 (0,80) |
| BCB-30 | 1710 (0,79) |

Legenda da tabela: "Coeficiente de variação em % entre parênteses".

### Números de literatura citados no recorte (revisão 2.3–2.4)
| Valor | Contexto | Página tese (PDF) |
|---|---|---|
| média **440 kg/m³** de cimento, faixa **340–550 kg/m³** | bioconcretos com bioagregados graúdos (revisão) | tese 36 (PDF 63) |
| rel. água/cimento **0,36 a 0,50** | bioconcretos com bambu graúdo (Fig. 2-23) | tese 34 (PDF 61) |
| densidade **694 a 1390 kg/m³** | bioconcretos com bambu (Fig. 2-28), contra limite RILEM (1978) ≤ 1800 kg/m³ | tese 43 (PDF 70) |
| + **38,3%** e + **42,5%** de absorção | misturas com 40% e 50% vs. 30% de bambu (Andreola, 2021) | tese 44 (PDF 71) |
| perda pós-pico **7%** (madeira) a **22%** (casca de arroz e bambu) | Santos et al. (2017) | tese 46 (PDF 73) |
| **21%** e **45%** menor resistência | bioconcreto de bambu e de casca de arroz vs. madeira | tese 46 (PDF 73) |
| **1050–1390 kg/m³** e fc **2,25–21,05 MPa** | Tab. 2-2, agregado miúdo de bambu (Andreola 2017/2019, Silva 2019) | tese 47 (PDF 74) |
| densidade do bambu **até +83% (732 kg/m³)**; absorção **até −97,8%** | partículas com argamassa epóxi (Wang et al., 2024) | tese 48 (PDF 75) |
| ν entre **0,1 e 0,2**; NBR 6118 (2023): ν = 0,2 para σ < 0,5fc | coeficiente de Poisson em bioconcretos (revisão) | tese 48–49 (PDF 75–76) |
| BLC: flexão **62,6–128,4 MPa**, E **10–22 GPa**; glulam 40–80 MPa / 12–18 GPa; LVL 54,2–71,7 MPa / 11–15 GPa | Tab. 2-4 | tese 60 (PDF 87) |

---

## 4. Trechos literais

1. "A principal dificuldade para redução do impacto ambiental da produção dos bioconcretos permanece sendo o consumo de ligantes, seja o cimento Portland ou cal hidratada, responsáveis por uma elevada taxa de emissão de gases do efeito estufa (Caldas et al., 2021b; Siqueira et al., 2022)." (tese 36, PDF 63)

2. "Ao analisar os estudos mais recentes acerca da dosagem de bioconcretos contendo bioagregados graúdos observa-se que a média de consumo de cimento deste material é de 440 kg/m³, variando entre 340 e 550 kg/m³, quando da substituição parcial da briga por partículas vegetais." (tese 36, PDF 63 — sic: "briga")

3. "A pesquisa concentra-se na formulação de uma composição que assegure moldabilidade adequada e desempenho mecânico mínimo compatível com aplicações estruturais, aspecto essencial para viabilizar o uso da biomassa de bambu nesse contexto." (tese 63, PDF 90)

4. "No caso da presente pesquisa, optou-se por esse tratamento com água quente em razão da elevada quantidade de extrativos presente nos bambus recebidos, os quais eram provenientes de colheita recente e ainda em estágio jovem de desenvolvimento." (tese 66, PDF 93)

5. "Vale destacar que, embora o valor de resistência obtido ainda não atinja o patamar de 15 MPa aos 28 dias, estabelecido como referência mínima para aplicação estrutural, esta formulação representa o melhor equilíbrio entre desempenho e viabilidade de processamento, sendo passível de futuras otimizações em etapas posteriores da dosagem." (tese 79, PDF 106)

6. "Com a adição de 0,5% de superplastificante, a mistura com relação água/ligantes de 0,30 apresentou excelente trabalhabilidade e o melhor desempenho mecânico entre as composições analisadas, atingindo resistência à compressão de 15,11 MPa aos 28 dias e módulo de elasticidade de 11,73 GPa." (tese 82, PDF 109)

7. "Em termos de resistência, a diferença entre as médias foi inferior a 1 MPa aos 28 dias, com variação dentro da faixa esperada de dispersão dos resultados." (tese 83, PDF 110)

8. "Aos 28 dias, os corpos de prova submetidos à cura seca apresentaram resistência média à compressão de 11,95 ± 0,37 MPa, enquanto os submetidos à cura úmida atingiram 12,74 ± 0,37 MPa, diferença considerada não significativa para fins práticos." (tese 84, PDF 111)

9. "Trata-se de uma investigação inédita voltada ao desenvolvimento de compósitos com potencial de aplicação estrutural, empregando biomassa de bambu em substituição total ao agregado graúdo convencional." (tese 86, PDF 113)

10. "Após testes incrementais de 0,05%, definiu-se que a dosagem ideal para todas as formulações seria de 0,75%, valor mantido constante para todas as misturas ao longo dos experimentos, a fim de eliminar a influência do aditivo sobre os demais parâmetros avaliados." (tese 87, PDF 114)

11. "No contexto da presente pesquisa, é importante destacar que a água absorvida pelos bioagregados foi previamente considerada na dosagem, sendo incorporada ao total de água de hidratação da mistura. Com isso, acredita-se que a absorção inicial de água pelos bioagregados exerceu influência secundária na redução da trabalhabilidade." (tese 95, PDF 122)

12. "Vale ressaltar que, a utilização de diferentes tipos de agregados vegetais e a alteração da dosagem da matriz, além do processo de adensamento, influencia de maneira significativa na densidade final do material. Assim, as comparações devem ser feitas com cautela e analisando as misturas que mais se aproximam da analisada." (tese 96, PDF 123)

13. "Percebe-se a lacuna no quesito do desenvolvimento de bioconcretos com bambu quando da substituição total de agregados graúdos convencionais por partículas de bambu provenientes de outros setores." (tese 61, PDF 88 — conclusão da revisão)

14. "Dentre os principais benefícios associados à utilização dos bioconcretos, destacam-se o bom desempenho térmico e acústico, o controle hígrico e a resistência ao fogo (Abdellatef et al., 2020; Bruijn, De e Johansson, 2013; Chen et al., 2020; Netinger Grubeša et al., 2018;Netinger Grubeša et al., 2018; Sá, 2022)." (tese 30, PDF 57 — sic: referência repetida no original)

---

## 5. O que o autor conclui

**Cap. 3 — matriz cimentícia (tese 84–85, PDF 111–112).** Cinco conclusões explícitas:
- "A substituição parcial de 40% do cimento por materiais pozolânicos (30% de metacaulinita e 10% de cinza volante) resultou na melhor combinação entre trabalhabilidade, moldabilidade e desempenho mecânico" (tese 84, PDF 111). *Nota (f):* a formulação adotada é **60/30/10** (Tab. 3-5), ou seja, cimento 60% + metacaulinita 30% + cinza 10%; a substituição de cimento é, portanto, **40%** e a cinza volante entra com **10% do total de materiais cimentícios**. A frase, lida literalmente, pode ser interpretada como "metacaulinita 30% + cinza 10% *sobre a massa de cimento*", o que daria 70% de substituição — não é o que as tabelas mostram. A formulação 40/30/30, que tem 60% de substituição, deu o pior desempenho (7,56 MPa).
- Areia/mc **1,0** como a mais adequada (tese 84, PDF 111).
- a/mc **0,30 + 0,5% de SP** como a de maior desempenho, "com excelente trabalhabilidade sob vibração" (tese 84–85, PDF 111–112).
- CaCl₂ **sem efeito significativo**; descartado para reduzir insumos (tese 85, PDF 112).
- Cura seca **similar** à úmida; adotada por praticidade, menor consumo de água e compatibilidade com a umidade interna promovida pelas partículas (tese 85, PDF 112).

**Cap. 4 (até onde o recorte alcança).**
- Vee-Bee cresce com o teor de bambu: 11 s (BCB-15) → 30,5 s (BCB-30), atribuído a porosidade, rugosidade e forma irregular dos bioagregados (aumento do atrito interno) e à menor quantidade de pasta disponível para lubrificar as partículas; mas "todas as formulações foram moldadas sem dificuldade sob vibração mecânica" e a BCB-30 resultou em superfície homogênea e lisa, sem vazios visíveis (tese 94–95, PDF 121–122).
- Densidade cai de 1910 para 1710 kg/m³ (≈ 10,5%), atribuída à menor massa específica e maior porosidade do bambu; considerada "compatível com a classificação de concreto leve" e coerente com a literatura (1425–1940 kg/m³) (tese 96, PDF 123).
- A seção longitudinal dos CPs endurecidos mostrou distribuição homogênea das partículas, "sem indícios de segregação" (análise visual) (tese 97, PDF 124 — imediatamente fora do recorte, citada só para fechar a 4.2.2.1).

**Revisão (2.5 — tese 61–62, PDF 88–89).** O capítulo fecha as lacunas que o próprio trabalho diz atacar: não há modelo numérico de vigas mistas que combine tipos de concreto e tipos de conexão; falta desenvolvimento de bioconcretos com **substituição total** do graúdo por partículas de bambu **residuais**; e não existem estudos de vigas mistas com peças laminadas sobre bioconcreto de agregado vegetal. No texto sobre bioconcretos (2.3.6), afirma que "a maioria das formulações desenvolvidas visa aplicações não estruturais" e que este trabalho busca "aplicações estruturais mínimas, utilizando exclusivamente partículas graúdas de bambu oriundas de resíduos industriais, como substituição total dos agregados convencionais" (tese 50, PDF 77).

---

## 6. Limites que o próprio autor declara

- A matriz 60/30/10 **não atinge** a referência de 15 MPa aos 28 dias (11,04 MPa): o autor o diz explicitamente (tese 79, PDF 106). Só a formulação a/mc 0,30 + SP chega a 15,11 MPa (tese 82, PDF 109).
- O tratamento de imersão em água quente foi escolhido por causa da elevada quantidade de extrativos de bambus jovens/recentes — ou seja, é justificado pelo material específico recebido, não é conclusão genérica (tese 66, PDF 93).
- O ensaio de capilaridade foi estendido de 48 h (protocolo) para 170 h "pelo fato de que não existem muitos estudos antecedentes de comportamento de absorção por capilaridade de bioconcretos contendo 100% dos agregados graúdos convencionais substituídos por partículas de bambu" (tese 89, PDF 116) — o autor reconhece que **não há referência comparável**.
- Comparação de densidade com a literatura deve ser feita "com cautela" porque agregado, dosagem e adensamento mudam o resultado (tese 96, PDF 123).
- Na revisão, o autor declara que **os estudos da literatura** usam proporções fixas de água/cimento e areia e cura por imersão, o que restringe a compreensão dos efeitos de dosagem (tese 35, PDF 62) — é a justificativa das etapas de dosagem do Cap. 3, e simultaneamente uma limitação do campo.
- Sobre a origem das partículas: "independentemente da espécie de bambu ou método de cultivo, gerou uma distribuição significativa de tamanhos, influenciada principalmente pelas diferenças entre espécies e pelo grau de maturidade dos colmos" (tese 68, PDF 95) — o próprio autor atribui a dispersão dimensional ao fato de o material vir de subprodutos de vários setores, sem controle de espécie.

---

## 7. O que o texto NÃO mede (leitura própria, com as provas)

1. **Não declara a espécie do bambu** usado nas partículas. Diz só o fornecedor (Bambu Ambiental, Duque de Caxias/RJ) e que o material vem de "subprodutos oriundos de diferentes setores industriais" (tese 65 e 68, PDF 92 e 95). A ausência de espécie impede comparar diretamente com a literatura, que a tese discute por espécie (p. ex., Fan et al. 2012, p. 40, PDF 67).
2. **Não mede a compatibilidade química** (calorimetria, DRX, teor de extrativos antes/depois do tratamento) nas suas próprias misturas. Todo o 2.3.4 (tese 39–42, PDF 66–69) é revisão de terceiros; o trabalho trata as partículas por imersão a 80 °C sem medir o que saiu (o texto nem informa a redução de extrativos obtida, ao contrário dos estudos citados, que reportam "80% dos extrativos em apenas uma hora", tese 41, PDF 68).
3. **Não mede o teor de CaCl₂ usado** na Tab. 3-8. A tabela compara "Com CaCl₂" e "Sem CaCl₂" sem percentual; a Tab. 3-3 não tem coluna de CaCl₂. Portanto **não se sabe a dosagem de acelerador** que foi descartada (tese 74 e 83, PDF 101 e 110).
4. **Não mede a significância estatística** de nenhuma diferença. As comparações ("não significativa", "diferença inferior a 1 MPa", "variação dentro da faixa esperada de dispersão") são feitas sobre médias e CV, sem teste; **não há n nem desvio-padrão tabulados** nas Tab. 3-5 a 3-8 (só médias e um valor entre parênteses não legendado). Corrobora: as Tab. 3-3 e 3-8 repetem exatamente os mesmos valores de fc (13,13 / 15,11 / 11,73) para "a/mc 0,30 + 0,5% SP", "Com CaCl₂" e, na cura seca, 11,95 MPa — três contextos, mesmos números.
5. **Não mede retração, fluência, módulo de ruptura, tenacidade ou energia de fratura** no Cap. 3–4 até 96 (nem por flexão 3 pontos, cujo método é descrito mas cujo resultado está fora do recorte). Também não mede **porosimetria/MEV** dos bioconcretos — a explicação da queda de densidade e do aumento de Vee-Bee é atribuída (porosidade, rugosidade, atrito), não observada.
6. **Não mede durabilidade**: nenhuma ciclagem, carbonatação, ataque biológico ou de fungos, lixiviação. A revisão reconhece a carência (p. ex., "poucos estudos avaliam o efeito dos tratamentos físicos ou químicos na redução da absorção de água", tese 45, PDF 72), e o trabalho não a preenche até aqui.
7. **Não mede o desempenho térmico e acústico**, que a própria introdução de 2.3.1 lista entre os benefícios dos bioconcretos: "Dentre os principais benefícios associados à utilização dos bioconcretos, destacam-se o bom desempenho térmico e acústico, o controle hígrico e a resistência ao fogo" (tese 30, PDF 57). Nenhum desses quatro atributos é medido no recorte.
8. **Não mede a dimensão máxima característica nem o módulo de finura da areia**, embora o texto diga que foram "determinados" a partir da Fig. 3-8 (tese 72, PDF 99) — os valores não são escritos, e a Fig. 3-8 é gráfica.
9. **Não mede a estabilidade dimensional das partículas** (inchamento por absorção) nem a água de compensação efetivamente absorvida: a água de compensação é dosada pela absorção de 57,43% (tese 69, PDF 96) e o texto assume que essa água "exerceu influência secundária" no Vee-Bee (tese 95, PDF 122), mas não há medição de absorção cinética nem de água livre na pasta.

---

### Notas de fidelidade sobre a extração
- **Tese 36, PDF 63:** o texto extraído traz, entre os parágrafos sobre consumo de cimento e sobre materiais cimentícios suplementares, uma passagem ("A cinza volante é um subproduto da combustão do carvão mineral…") que, no PDF, está **após** o parágrafo de Caldas et al. A ordem foi recomposta pela posição das palavras no PDF; o conteúdo está integral e não houve perda, mas a sequência lograda na extração linear é diferente da impressa.
- **Tese 46, PDF 73:** o texto extraído **omite** as Figuras 2-29/2-30, mas o PDF renderizado mostra ambas; a frase "Em comparação, a resistência do bioconcreto de bambu e de casca de arroz foi, respectivamente, 21% e 45% menor…" termina **sem ponto final** no PDF impresso.
- **Tese 79, PDF 106:** o cabeçalho da Tab. 3-5 e a linha "40/30/30" estão intercalados na extração linear; a tabela foi reconstruída pela geometria (linhas de y = 185, 210, 234 pt) e conferida por render.
- **Tese 80, PDF 107:** a extração trouxe a Tab. 3-6 com a primeira linha fora de ordem; conferida palavra a palavra no PDF (Areia/mc 0,5 → 16 s; 10,17; 11,42; 7,70).
- **Tese 61, PDF 88:** a extração truncou a frase no meio ("Até o momento, os estudos disp"; o PDF traz "…os estudos disponíveis têm se concentrado na incorporação de partículas cúbicas de bambu, que diferem em granulometria e geometria das partículas obtidas a partir de resíduos de bambu").
- **Tese 68, PDF 95:** o texto extraído omite o início do parágrafo pós-Figura 3-6 ("A utilização de subprodutos oriundos de diferentes setores industriais…"); a leitura visual confirma que **não há** menção a fornecedor ou região nesse trecho (o fornecedor está na tese 65).
- **Tese 77/79, PDF 104/106:** os cabeçalhos "3.1.2.2 Resistência à Compressão Uniaxial…" e "3.2 Resultados e discussões" existem no PDF e estavam ausentes da extração; foram recuperados pela fonte/negrito (Times New Roman Bold 14 pt).
- **Trechos em negrito não marcados na extração** (tese 61–62 e 74, PDF 88–89 e 101; conferidos no PDF com `pymupdf`, `flags & 8`).
- **Erros impressos no próprio PDF** (transcritos literalmente, sem correção minha): "Figura 3-1 – Fluxograma das atividades do **capítulo 2**" na figura do Cap. 3 (tese 64, PDF 91) e "Figura 4-1 – Fluxograma das atividades do **capítulo 3**" na figura do Cap. 4 (tese 87, PDF 114) — as legendas também aparecem trocadas na Lista de Figuras (p. ix, PDF 18); "florescência de raios-X" por fluorescência (tese 70, PDF 97); "substituição parcial da **briga**" por brita (tese 36, PDF 63); "**Shimatdzu** AGX" (tese 93, PDF 120); "incorporção" (tese 41, PDF 68); "rios" (por "reios") na citação truncada de p. 59 (PDF 86). O fluxograma da Fig. 4-1 apenas lista BCB-15 a BCB-30, sem valores numéricos (conferido em render).
