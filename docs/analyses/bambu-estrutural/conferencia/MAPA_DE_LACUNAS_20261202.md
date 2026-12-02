---
tipo_documental: sintese-critica
titulo: "Mapa de lacunas: o que as 9 obras de Ghavami fecham no estado da arte, e o que continua aberto"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
identificador: "mapa de lacunas do corpus estrutural — versão 1"
declaracao_ia: "mapa montado a partir das fichas conferidas por script; cada fechamento aponta ficha e página"
---

# Para que serve este mapa

O estado da arte está em espera, por decisão sua, até o corpo estar definido. **Este mapa é a definição do
corpo**: para cada lacuna que o texto atual declara, ele diz se ela fechou, com que obra e em que página —
e o que a obra não autoriza concluir.

Regra de leitura: **"fechada" quer dizer que existe medição com página.** Não quer dizer que o assunto está
esgotado, e quase nunca quer dizer que existe valor de projeto.

## As lacunas, uma por uma

### 1. Flambagem de colmo inteiro — FECHADA

- **Antes:** o texto dizia que nenhuma das 23 obras tratava flambagem de colmo; o único número era Euler.
- **Agora:** Sánchez Cruz 2002 mede. CP-2 (L = 1800 mm): **20,097 kN** medidos contra Euler de **19,19 kN** e
  Southwell de 18,73 kN — dentro de 7% (Tabela 4.6.1, p. 98; p. 100–102). Imperfeição inicial δ₀ = **3,5 mm**
  medida em quatro eixos (p. 92, 98).
- **O que a obra não autoriza:** chamar o ajuste de lei. No CP-1, mesmo comprimento, mediu **16,022 kN**
  contra 10,75 kN de Southwell (p. 104) — a coerência do CP-2 não se repete, e o expoente experimental é
  **−0,78** com R² 0,98 (p. 110–111), não o −2 de Euler. E não há valor característico em página alguma.
- **Residual:** flambagem de trecho não basal e influência quantificada do nó ficam declaradas em aberto
  pela própria autora (p. 120, 122).

### 2. Tenacidade e fratura — FECHADA, com correção de rumo

- **Antes:** nenhuma ficha do acervo media tenacidade.
- **Agora:** Rusinque 2009 mede K_IC e K_IIC. **K_IIC = 2,12 ± 0,15 MPa·m^0,5**, G_IIC = 0,45 kJ/m²
  (p. 60, 62).
- **Correção que a obra impõe:** **não existe "K_IC do bambu".** A fissura desvia para a faixa de lignina e
  corre paralela às fibras: "o corpo-de-prova não apresenta uma fratura caracterizada pelo modo I" (p. 55), e
  a conclusão generaliza falha por modo II e delaminação em todos os casos (p. 62). A lignina da interface
  tem "resistência … da ordem de 4 MPa" (p. 54).
- **Residual:** 2 corpos de prova por comprimento, sem valor característico, sem umidade de referência.

### 3. Torção — FECHADA (e é a única medida do corpus)

- **Agora:** Kravtsova 2011. Colmo inteiro, seção fechada: **445, 530 e 800 kN·mm**, com giro de 5,6° a 7,0°
  (p. 83, 86, 89). A fissura longitudinal retira **70–75%** do torque (colmo 2: 530→158; colmo 3: 800→198) e
  o giro sobe 1,7×. G₁₃ = **1148 MPa** (p. 90).
- **O que não autoriza:** tratar G₁₃ como constante de material — é média de 4 valores em 3 corpos de prova
  de um colmo, sem COV e sem umidade. E não há τ de torção nem critério de ruptura definido (p. 63).
- **Residual:** flexo-torção combinada não foi ensaiada.

### 4. Propriedades dinâmicas — FECHADA

- **Agora:** Rosa 2005. Amortecimento em balanço: **1,518%** (*Dendrocalamus giganteus*), **1,322%**
  (*Phyllostachys aurea*), **0,989%** (*Guadua angustifolia*) contra **0,332% do aço** e 0,899% do alumínio na
  mesma geometria (Tabela 4.6–4.7, p. 70). Módulo dinâmico 8,28 / 9,87 / 10,81 GPa contra estático 7,19 /
  10,84 / 11,54 (p. 67, 71), razão E_d/E_f de 0,91 a 1,15.
- **O que não autoriza:** usar 1,5% como "amortecimento da estrutura" — é amortecimento de **material**, em
  segmento de 0,33 a 1 m, sem ligação e sem nós contados. E o recorte é só a base do colmo (p. 54).
- **Residual:** nenhum ensaio em mesa vibratória; resposta sísmica segue aberta.

### 5. Ligações — FECHADA para o laminado-concreto, ABERTA para o colmo

- **Agora:** Krause 2009 mede o nó de bambu laminado contraplacado: **~10 kN de tração em oito direções**,
  ruptura frágil por cisalhamento interlaminar tipo 3 (p. 110–112). Padronização por material, não por
  conector: placas 390×390 mm, três nós por placa, resorcinol-formaldeído 200 g/m² (p. 42, 109).
- **O que falhou:** a ponteira em compósito de resíduo "não funcionou conforme o esperado… o que denota falha
  de detalhamento" (p. 107); F_máx 20,29 / 7,44 / 9,18 kN, sem ruptura, por erro geométrico de bucha (3° em
  vez de 6°).
- **O que não mede:** compressão do nó (os ~20 kN são extrapolação, p. 126), momento, cortante combinado,
  cíclico, e o sistema completo nunca foi ensaiado.
- **FECHADA EM 2026-12-02, com medição brasileira de push-out:** Siqueira (2025, COPPE/UFRJ) ensaiou duas
  configurações de ligação BLC–bioconcreto com o **mesmo parafuso** (5,5 mm, 7,6 cm). Parafuso reto: **24,20 kN**,
  rigidez **10,64 kN/mm** a 0,4Fmáx, deslizamento em Fmáx **9,91 mm**, ductilidade 4,07. Entalhe de 2×1 cm com
  parafuso no centro: **32,03 kN**, rigidez **61,25 kN/mm**, deslizamento **5,05 mm**, ductilidade **27,46**
  (Tabela 6-2, tese 161; PDF 188). O ganho não é do conector: é do mecanismo de apoio direto.
  **O que a obra não autoriza:** o deslizamento do entalhe tem **CV de 51,5%** e a tese não deriva valor
  característico; não há cíclico, não há escala real, e o parafuso é único (5,5 mm).
- **Continua aberto:** ligação com pino/parafuso **de colmo** sob norma — **Moreira & Ghavami 2012** (KEM v. 517,
  p. 3–13) é exatamente isso e **não está custodiado** (pago). A Siqueira cobre a ligação do **laminado com
  concreto**, que é outro problema.

### 6. Tratamento térmico — FECHADA, com faixa mais estreita que a literatura

- **Agora:** Azadeh 2018 mede 25 a 225 °C por 3 h e 24 h. Tração não tratada **247,6 MPa**; a 150 °C-24 h cai
  **26%**; a 175 °C a fronteira é declarada: −17% em 3 h e **−58%** em 24 h; a 200 °C-24 h, 46,8 MPa
  (**−82%**); a 225 °C-24 h o material é carvão (p. 181–189, 196).
- **O que isso faz com a prescrição de 120–150 °C/20 min do Hidalgo (1981):** **não refuta e não autoriza** —
  a tese não tem exposição menor que 3 h, e a 150 °C-24 h a tração já perdeu um quarto.
- **Residual:** densidade aparente nunca é calculada; nenhum ensaio biológico, nenhum fogo, nenhum calor sob
  carga; n = 3 por ponto.

### 7. Umidade como variável de primeira ordem — FECHADA

- **Agora:** três obras medem. Navarro: módulo de tração cai **20,5%** a ~4,5% de umidade, 28,4% a 10% e
  **41,5%** a 23% (p. 94); a 85% de umidade a resistência cai para 290 / 188 / 110 MPa (p. 101–104).
  Montoya 2006: umidade de equilíbrio 6,3 / 10,9 / 12,2% em 35 / 65 / 85% UR, e anisotropia de retração
  **0,61**, radial maior que tangencial — o inverso da madeira. Rincon 2025: corpos de prova de 19,91% a
  131,34%, **nenhum a 12%**.
- **Consequência para o texto:** a frase mais forte do estado da arte — 15 MPa na Colômbia, 5 MPa no Peru —
  compara **admissível normativo** com valores em bases de umidade diferentes. Precisa ser refeita.

### 8. Base normativa e valor característico — FECHADA como norma, ABERTA como número

- **Agora:** NEC-SE-GUADÚA 2016 fixa 15 MPa de flexão **admissível** com último de 45 MPa na mesma tabela
  (p. 39), e o apêndice tabela 17,16 a 172,70 MPa para a mesma espécie conforme a fonte (p. 106). O manual
  INBAR/IStructE 2025 explicitamente **não** é estados limites: X = x_k·(C_R·C_DF·C_T)/FS, com FS = 2 e 4
  (p. 31–32), e corrige a norma que comenta ("may be unconservative", p. 15).
- **O que continua aberto:** nenhuma das 9 obras de Ghavami entrega valor característico, percentil ou
  coeficiente de minoração. Falta a **norma brasileira** e a **E.100 peruana** em texto.

### 9. Durabilidade — ABERTA

- Nenhuma das 9 mede durabilidade biológica. Kaminski 2016 declara a lacuna e a química disponível; Rodrigues
  2004 mede 50 ciclos e 18 meses **sem os compósitos com CCA**; Azadeh lista durabilidade como pesquisa
  futura (p. 166). **Continua sem quem meça vida útil de bambu tratado em clima brasileiro.**

### 10. Sismo — ABERTA

- Nada nas 9 mede resposta sísmica. A única obra sísmica do núcleo segue sendo o PUMA 2014, que já nasce fora
  do limite de deriva da norma brasileira. Os 98 PDFs da coleção *Advances* têm candidatos (avaliação
  sísmica de prédio multipavos, 2023; cíclico lateral em concreto armado com bambu, 2025) — **não lidos**.

### 11. Custo e industrialização — ABERTA, com um dado novo

- Krause 2009 dá o único custo do corpus: a ponteira gasta **99,084%** da parcela por compressão de paredes
  (p. 107–108). O resto é adjetivo. Nenhuma obra compara custo com aço, madeira ou alvenaria.

### 12. Compósitos cimentícios com bambu — FECHADA para polpa, ABERTA para colmo

- **Agora:** Rodrigues 2004 — a polpa **aumenta** a porosidade em 75,4%; só a CCA de baixo carbono reduz
  (21,39% contra 24,84%, p. 94), e o capítulo 6 mostra que nos compósitos com CCA o patamar de portlandita
  desaparece. Navarro 2011 — aderência 3,12 a 7,19 MPa, ruptura **sempre** na interface revestimento/bambu
  (p. 51).
- **Cuidado de citação:** polpa desfibrada de 1,47 mm **não é** bambu estrutural. Confundir os dois é o erro
  mais comum.

### 13. Lâmina e laminado — FECHADA na física, aberta no produto

- **Agora:** Krause 2015 mede fração de vazios por camada da parede: **27,7% a 46,9%** por microtomografia,
  contra 31,6% a 46,9% pelo método gravimétrico simplificado (Tabela 6, p. 77; Tabela 16, p. 139;
  p. 121–124). O método de estimar vazios por variação de umidade é contribuição que o acervo não tinha.
- **O que não autoriza:** relação quantitativa entre vazios e resistência (a tese reconhece: p. 192); e nada
  de adesão sob umidade, delaminação ou ciclagem.

## O que este mapa obriga a fazer antes de escrever

1. **Refazer o confronto 15 × 5 MPa** com NEC e Rincon na mão, declarando base de umidade.
2. **Corrigir a atribuição de Ghavami 2003** — geometria, não resistência.
3. **Reescrever a seção de ligações** em torno de 10 kN/8 direções, e declarar que a ponteira falhou.
4. **Reescrever a seção de tratamento térmico** com a curva de 175 °C como fronteira.
5. **Retirar a palavra "consenso"** sobre qualquer faixa de temperatura.
6. **Declarar as quatro lacunas que continuam abertas** — durabilidade, sismo, custo e valor característico —
   como lacunas, não como omissões.

## O que ainda falta para o corpo estar completo

- **7 fichas da coleção Advances** com triagem de leitura (98 PDFs custodiados, 0 lidos).
- **Moreira & Ghavami 2012** (ligação com pino) — pago.
- **E.100 peruana** e **NSR-10 colombiana** em texto.
- **Auditoria independente** das 9 fichas novas.
