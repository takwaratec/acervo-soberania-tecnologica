---
tipo_documental: instrumento-de-pesquisa
titulo: "Leitura integral delegada — C6_vigas.md (Siqueira 2025)"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
identificador: "insumo de leitura da ficha siqueira-2025-vigas-blc-bioconcreto"
declaracao_ia: "relatorio produzido por leitor delegado; cada numero foi reconferido por mim contra o PDF antes de entrar na ficha"
---

# Cap. 6.2.3 — Flexão a quatro pontos das vigas mistas BLC–bioconcreto

**Obra:** SIQUEIRA, Thaís Pinto Lôbo. *Desenvolvimento de vigas compósitas de bambu laminado colado–bioconcreto de bambu: experimentação e modelagem*. Tese (Doutorado) — COPPE/UFRJ, novembro de 2025. 236 p.
**Fonte lida:** PDF de 236 páginas (`/tmp/siqueira.pdf`). Páginas do PDF lidas: **167 a 215** (páginas da tese 140 a 188), leitura integral do texto extraído. O capítulo pedido (6.2.3) ocupa **PDF 194–213 = tese 167–186**, com desdobramento nas conclusões do capítulo (PDF 214–215 = tese 187–188) e no capítulo 7 (PDF 216–217 = tese 189–190).
**Mapeamento:** página da tese = página do PDF − 27. Toda citação traz as duas.

---

## 1. Objeto

Avaliar, experimentalmente e numericamente, o desempenho sob flexão a quatro pontos de vigas mistas compostas por uma camada inferior de bambu laminado colado (BLC) e uma camada superior de bioconcreto de bambu (BCB-15), unidas por conexão **entalhe + parafuso**, com foco em: modo de ruptura, grau de ação compósita, deslizamento relativo na interface, validação do modelo numérico em MATLAB e potencial de desconstrução/reutilização (economia circular, DfD).

Pergunta declarada do capítulo: "Um dos principais desafios técnicos desse sistema está na concepção e caracterização das conexões entre os dois materiais, essenciais para assegurar a eficiência da ação compósita e o adequado desempenho estrutural das vigas." (tese 141 / PDF 168).

---

## 2. Métodos

### 2.1 (a) Programa de vigas mistas — quantas e de que configuração

- **Quatro vigas** (V1, V2, V3 e V4), todas de **uma única configuração** — não há variação de vão, seção ou espaçamento de conectores entre elas; a variável é apenas a posição/extensão da delaminação do BLC observada no ensaio. Texto: "o ensaio de flexão em quatro pontos … para as quatro vigas mistas ensaiadas" (tese 167 / PDF 194); "As quatro vigas foram moldadas simultaneamente a partir de uma única mistura de BCB-15." (tese 155 / PDF 182).
- **Comprimento total:** 1,50 m; **vão livre (entre apoios): 1,30 m** (tese 152 / PDF 179; tese 165 / PDF 192). Apoios posicionados a 100 mm das extremidades (tese 180 / PDF 207). O comprimento de 1,50 m foi limite operacional da prensa usada na colagem das ripas de BLC (tese 165 / PDF 192).
- **Seção transversal em T:** bioconcreto 110 mm de largura × 60 mm de altura; BLC 50 mm de largura × 70 mm de altura (tese 165 / PDF 192; Tabela 6-1, Simulação 07, tese 153 / PDF 180).
- **Conectores:** **cinco conjuntos entalhe + parafuso**, espaçados regularmente a **250 mm** ao longo do comprimento (tese 155 / PDF 182). Parafuso de aço carbono 7,6 cm total (7,0 cm rosqueado), Ø 5,5 mm, zincado (tese 141–142 / PDF 168–169). Entalhe com 2 cm de comprimento, 1 cm de profundidade e largura igual à do BLC (tese 142 / PDF 169).
- **Configuração escolhida por modelagem prévia:** Tabela 6-1 (tese 153 / PDF 180) traz sete simulações a 1.300 mm de vão com Fmáx simulada de 32 kN a 136 kN; a Simulação 07 (110×60 BCB + 50×70 BLC, conectores a 250 mm) foi a adotada (Fmáx simulada 136 kN — valor de simulação, não de ensaio).
- **BLC:** ripas de 3 cm de altura, 4 mm de espessura, 1,55 m de comprimento; três camadas sobrepostas coladas com PU a 250 g/m² e pressão de 1,6 MPa; cura mínima 24 h; entalhes fresados em CNC (modelo WK 1313) nas quatro vigas (tese 154–155 / PDF 181–182). **Três camadas de treze ripas** por viga (tese 179 / PDF 206).
- **Bioconcreto:** BCB-15, fôrma de madeira 110 × 60 × 1500 mm, moldagem em duas camadas compactadas em mesa vibratória, desforma em 24 h, cura a seco em ambiente interno, ensaio aos 28 dias (tese 155–156 / PDF 182–183).

### 2.2 (b) Ensaio de flexão a quatro pontos

- **Local:** Laboratório de Estruturas e Materiais da COPPE (LABEST) (tese 156 / PDF 183).
- **Pórtico** com célula de carga **MTS, capacidade máxima 500 kN** (tese 157 / PDF 184).
- **Arranjo:** flexão em quatro pontos clássica, carga simétrica por **viga metálica de distribuição** (tese 157 / PDF 184). As distâncias exatas do arranjo (terços do vão etc.) estão **apenas nas Figuras 6-13/6-14** (esquemas com unidades em mm) e **não estão em texto** — não confirmado numericamente por texto.
- **Velocidade de carregamento: 1 mm/min** (tese 157 / PDF 184).
- **Instrumentação — 6 LVDTs:**
  - 4 LVDTs **verticais** (curso até 100 mm): dois sob os pontos de aplicação da carga na viga de distribuição, orientados para cima; um no centro do vão, para cima; um no lado oposto, no centro do vão, para baixo (para captar assimetrias) (tese 157–158 / PDF 184–185).
  - 2 LVDTs **horizontais** (curso até 50 mm) para medir o **deslizamento relativo (slip)** BLC–bioconcreto, **próximo aos apoios**: cada LVDT fixado na superfície do BLC e a placa de referência colada à **face inferior** da camada de bioconcreto (tese 158 / PDF 185; Figura 6-15).
  - Todos os LVDTs verticais fixados em **gaiola metálica independente presa à viga** (tese 158 / PDF 185).
- **Preparação:** regularização da região de carga com gesso de secagem rápida e nivelamento verificado com nível de bolha (tese 159 / PDF 186).

---

## 3. Resultados numéricos

### 3.1 Comportamento global e rigidez (tese 167–168 / PDF 194–195)

| Valor | Condição | Página (tese / PDF) |
|---|---|---|
| 7,98 ± 0,59 kN | Carga média de transição elástico → não linear (média das 4 vigas) | 167 / 194 |
| 4,08 ± 0,47 mm | Flecha média nesse ponto de transição | 167 / 194 |
| 1,78 kN/mm (V1) a 2,14 kN/mm (V4) | Faixa de rigidez inicial das vigas | 167 / 194 |
| ~8,2 kN (V1, V2) e ~7,7 kN (V3, V4) | Limite de linearidade da Fase I | 168 / 195 |
| 4,38 mm e 3,77 mm | Flechas médias na Fase I (V1–V2 e V3–V4, respectivamente) | 168 / 195 |
| 40% a 50% da carga máxima | Início da fissuração do bioconcreto (Fase II) | 169 / 196 |
| 11,6 kN a 12,75 kN | Faixa da 2ª mudança de inclinação (início da Fase III) | 169 / 196 |

### 3.2 (c) Cargas de ruptura e flechas no meio do vão

| Valor | Condição | Página (tese / PDF) |
|---|---|---|
| **19,23 kN** (média de V1 e V2) | Força máxima | 167 / 194 |
| **48,80 mm** | Flecha correspondente (V1 e V2) | 167 / 194 |
| **15,03 kN** (média de V3 e V4) | Força máxima | 167 / 194 |
| **26,99 mm** | Flecha correspondente (V3 e V4) | 167 / 194 |
| "em torno de 19 kN" | Capacidade última do conjunto (cap. 7) | 190 / 217 |

**Não confirmado:** a tese **não apresenta tabela com carga e flecha de pico viga por viga** (V1, V2, V3, V4 individualmente) no texto de 6.2.3; os valores só aparecem como médias de pares (V1–V2 e V3–V4) e nas curvas das Figuras 6-22/6-23. A variabilidade inter-vigas é atribuída "principalmente à posição e extensão da delaminação na camada de BLC" (tese 167 / PDF 194).

### 3.3 Grau de ação compósita (DCA)

| Valor | Condição | Página (tese / PDF) |
|---|---|---|
| **8,63 kN** (CV 5,47%) | Carga experimental que produz a flecha limite L/300 = **4,33 mm** | 175 / 202; Tabela 6-3 em 176 / 203 |
| 20 kN | Limite teórico **Full Composite** (mesma flecha L/300) | 175 / 202; 176 / 203 |
| 12,3 kN | **EIeff** pelo método γ (Eurocode 5) | 175 / 202; 176 / 203 |
| 8,6 kN | **0,7·EIeff** | 175 / 202; 176 / 203 |
| 6,2 kN | Limite teórico **No Composite** | 175 / 202; 176 / 203 |
| **2,48 mm** (CV 12,87%) | Flecha experimental em F = 5 kN | 176 / 203 |
| 1,09 mm / 1,75 mm / 2,50 mm / 2,19 mm | Flecha em 5 kN para Full Composite / EIeff / 0,7·EIeff / No Composite | 176 / 203 |
| **0,64** | DCA inicial, mantido até ~3,7 mm de flecha | 177 / 204 |
| 0,48 e depois 0,32 | DCA entre 3,7 mm e 4,9 mm de flecha (ELS = 4,33 mm) | 177 / 204 |
| 0,14 | DCA a 6,0 mm de flecha | 177 / 204 |
| 0,00 | DCA a partir de 7,2 mm de flecha (perda completa de ação compósita) | 177 / 204 |

**Eficiência relativa (estimativa derivada, não declarada pela autora):** a tese **não enuncia** um percentual único de eficiência compósita em relação a full/no composite. Os únicos percentuais/números de eficiência comparáveis presentes são: (i) DCA = 0,64 (=64% numa escala 0–1, se assim interpretado pelo leitor — a autora não converte em %); (ii) carga ELS 8,63 kN, entre 6,2 kN (0%) e 20 kN (100%) → posição relativa ≈ 0,184 da faixa, que **não é a mesma definição de DCA** e não deve ser confundida; (iii) referência de literatura: "eficiência global da ação compósita em vigas mistas com madeira costuma variar entre 60% e 70%" (Deresa et al., 2023, apud tese 175 / PDF 202). Qualquer percentual de eficiência além desses é **não confirmado**.

### 3.4 (d) Deslizamento relativo BLC–bioconcreto (tese 181–184 / PDF 208–211)

| Valor | Condição | Página (tese / PDF) |
|---|---|---|
| Comportamento elástico, slip reduzido e relação carga × slip ~linear | Até ≈ 9 kN (Fase I) | 181 / 208 |
| **0,36 mm** (média) | Slip na transição linear → 1ª mudança de rigidez, **vigas V2 e V4** | 183 / 210 |
| **1,03 mm** | Mesmo ponto, **viga V3** | 183 / 210 |
| **2,65 mm** (média) | Slip na 2ª mudança de inclinação, **V2 e V4** | 183 / 210 |
| **11,65 mm** | Mesmo ponto, **viga V3** (máximo registrado) | 183 / 210 |
| Nulo até ≈ 1,33 kN (V2 e V4) | Início do slip (ação compósita perfeita antes disso) | 183 / 210 |
| Nulo até ≈ 0,6 kN (V3) | Início do slip | 183 / 210 |

- **Onde ocorreu o máximo:** na **viga V3**, porque a delaminação se deu "entre a primeira e a segunda camada do BLC, **exatamente na camada instrumentada pelo LVDT**" (tese 182 / PDF 209; Figura 6-33b, tese 183 / PDF 210). Máximo quantificado: **11,65 mm** na 2ª mudança de inclinação (tese 183 / PDF 210).
- V2: delaminação entre 2ª e 3ª camada → slips menores; V4: delaminação parcial que **não atingiu os apoios** → "deslocamentos relativos significativamente menores" (tese 182 / PDF 209).
- **V1 foi descartada** da análise de slip: "Os dados da viga V1, por apresentarem ruído excessivo, não foram considerados na análise." (tese 184 / PDF 211).
- Comportamento: slip acelerado não linear nas extremidades; "em todas as vigas, a deflexão global evoluiu mais rapidamente do que o deslizamento relativo registrado na região dos apoios" (tese 183 / PDF 210).
- Advertência metodológica da autora: os primeiros registros de slip "não devem ser interpretados como indício de deslizamento estrutural" — decorrem da diferença de rigidez entre BCB e BLC (tese 181 / PDF 208).

### 3.5 (e) Modo de ruptura

Sequência em **quatro fases** (tese 168–170 / PDF 195–197):
1. **Fase I — elástico com ação compósita plena**, sem dano ou deslizamento visível.
2. **Fase II — fissuração do bioconcreto**, sobretudo próximo aos pontos de carga (40–50% de Fmáx).
3. **Fase III — delaminação progressiva do BLC + descolamento da interface**: início do descolamento entre a base do bioconcreto e o fundo do entalhe; depois o afastamento se propaga ao longo da viga entre conectores; delaminação entre camadas do BLC; aumento da demanda nos conectores.
4. **Fase IV — ruptura final**: delaminação completa do BLC → redistribuição súbita de tração aos conectores → **falha dos conectores por ruptura ou arrancamento**.

Por viga (tese 172–174 / PDF 199–201):
- **V1 e V2:** descolamento **entre a 2ª e a 3ª camada** do BLC (região tracionada inferior); após a descolagem total, **ruptura dos conectores por tração**. Suportaram maior carga/flecha (19,23 kN / 48,80 mm em média).
- **V3:** delaminação **entre a 1ª e a 2ª camada** (região mais crítica, maior perda de seção tracionada); **arrancamento completo dos parafusos**, sem que estes atingissem resistência máxima ou deformação significativa → **carga última menor** (média 15,03 kN / 26,99 mm com V4).
- **V4:** descolamento entre 1ª e 2ª camada, mas **majoritariamente na região central** (momento máximo), com extremidades ainda coladas → **ruptura localizada das ripas de bambu** nos limites da região descolada (uma das poucas vigas com ruptura de fibra; apenas V4, restrita às regiões sob os pontos de carga, tese 172 / PDF 199). Manteve integridade após o pico, "sem colapso imediato", por não haver dano significativo nas conexões próximas ao descolamento (pouca dissipação por escorregamento) (tese 173–174 / PDF 200–201).

**Cisalhamento?** No ensaio de vigas a falha **não** é descrita como cisalhamento: é delaminação adesiva do BLC + descolamento de interface + falha de conector. O modo **cisalhamento do concreto (CSF)** aparece apenas no ensaio de push-out da conexão entalhe + parafuso (tese 163 / PDF 190) — não no ensaio de flexão das vigas.
**Esmagamento do bioconcreto?** Não é relatado como modo de falha observado nas vigas; o modelo numérico monitora esmagamento (εc ≥ εcu), ruptura do bambu (εt ≥ εfalha) e falha da conexão (s ≥ su) (tese 151 / PDF 178), mas o modo dominante observado em ensaio foi a delaminação do BLC seguida de falha dos conectores.

### 3.6 (f) Validação do modelo numérico

- **Antes do ajuste (tese 178 / PDF 205):** o modelo **superestimou a rigidez** na fase elástica e após o início da degradação; "as flechas experimentais foram significativamente superiores às calculadas numericamente". Carga máxima prevista aproximou-se das vigas V1 e V2.
- **Ajustes aplicados (tese 179 / PDF 206; Tabela 6-4 em tese 179 / PDF 206):**
  - BCB-15: resistência à compressão 28 d **24 MPa**, deformação última **0,010** (mantidos do ensaio).
  - BLC: módulo de elasticidade **2.900 MPa**, deformação última **0,0052** — obtidos após **redução de 25% no módulo** e **58% na deformação última**.
  - Conexão (Tabela 6-5, tese 180 / PDF 207): deformação última **13 mm**; τmáx **0,71** (espaçamento 275 mm) e **1,42** (espaçamento 250 mm). Unidade de τmáx não apareceu no texto extraído — **não confirmado** (provavelmente MPa, verificação na tabela original necessária).
- **Após o ajuste (tese 180 / PDF 207):**

| Valor | Condição | Página (tese / PDF) |
|---|---|---|
| **19,23 kN** (experimental) vs **20,0 kN** (modelo) | Carga máxima média → desvio **+0,77 kN ≈ +4,0%** (derivado) | 180 / 207 |
| **48,80 mm** (experimental) vs **48,52 mm** (modelo) | Flecha máxima → desvio **−0,28 mm ≈ −0,57%** (derivado) | 180 / 207 |
| **1,96 kN/mm** (experimental) vs **1,72 kN/mm** (modelo) | Rigidez inicial → desvio **−0,24 kN/mm ≈ −12,2%** (derivado) | 180 / 207 |

- **Desvios percentuais:** a tese **não declara** percentuais de desvio; os valores acima em % são **cálculo derivado deste relatório** a partir dos números citados (memo: (20,0−19,23)/19,23 = 4,00%; (48,52−48,80)/48,80 = −0,57%; (1,72−1,96)/1,96 = −12,24%). A autora apenas qualifica como "praticamente coincidente" e "próxima".
- **Concordância qualitativa:** o modelo capturou o mecanismo de falha predominante (delaminação entre camadas do BLC) (tese 180 / PDF 207).
- **Validação anterior à tese:** o modelo já havia sido validado contra dados de literatura (vigas madeira–concreto e bambu–concreto) em termos de rigidez global, flecha central, carga máxima e modo de ruptura (Siqueira et al., 2025) (tese 151 / PDF 178). Os números dessa validação com literatura **não constam nas páginas lidas** — não confirmado.

### 3.7 (g) Desconstrução e reutilização (tese 184–186 / PDF 211–213)

O que **mediu/avaliou**: inspeção pós-ensaio da desmontabilidade, separação dos materiais, estado das camadas de BLC, dos entalhes e do bioconcreto; trituração e classificação granulométrica do bioconcreto. **Não há medição quantitativa** (sem ensaio de resistência pós-reciclagem, sem taxa de recuperação em %). **Não confirmado** qualquer indicador numérico de reaproveitamento.
O que **encontrou**:
- "potencial de desconstrução parcial relevante" — o sistema não foi projetado integralmente para desmontagem (tese 184 / PDF 211).
- Camadas de BLC com delaminação parcial foram separadas individualmente; as com colagem íntegra permaneceram unidas (tese 185 / PDF 212).
- **V1, V2 e V3:** sem danos significativos nas ripas → **reutilização direta** das camadas (formato original ou nova colagem).
- **Região dos entalhes preservada**, sem degradação significativa; remoção dos parafusos e do bioconcreto das cavidades permitiu **reaproveitar os entalhes** com novos conectores (tese 185 / PDF 212).
- **V4:** camadas superiores reaproveitáveis; **camada inferior não recuperável** estruturalmente (ruptura de ripas) → reutilização **como matéria-prima**: ripas trituradas para uso como partículas vegetais em novos bioconcretos (tese 186 / PDF 213).
- **Bioconcreto:** "o elemento mais comprometido após o ensaio, apresentando fissuração extensiva e perda de integridade estrutural"; fragmentos triturados e classificados por faixas granulométricas para uso como **bioagregado reciclado** (tese 186 / PDF 213).
- Níveis do ciclo: "reuso direto, remanufatura parcial e reciclagem de materiais" (tese 186 / PDF 213).

---

## 4. Trechos literais

1. "A força máxima média registrada foi de 19,23 kN para V1 e V2, com flecha de 48,80 mm. Já para V3 e V4, a força máxima foi consideravelmente inferior, com média de 15,03 kN e flecha de 26,99 mm." (tese 167 / PDF 194)

2. "Observou-se uma variabilidade significativa nos resultados das vigas, associada principalmente à posição e extensão da delaminação na camada de BLC, que influenciou diretamente o desempenho mecânico global de cada viga." (tese 167 / PDF 194)

3. "Já a viga V3 teve delaminação entre a primeira e a segunda camada (Figura 6-33b), exatamente na camada instrumentada pelo LVDT, o que explica a maior magnitude de deslizamento registrada." (tese 182 / PDF 209)

4. "Já na segunda mudança de inclinação da curva força x flecha, os deslizamentos médios alcançaram 2,65 mm em V2 e V4 e 11,65 mm em V3, confirmando a influência determinante da delaminação na evolução do comportamento." (tese 183 / PDF 210)

5. "Os dados da viga V1, por apresentarem ruído excessivo, não foram considerados na análise." (tese 184 / PDF 211)

6. "A carga média que produz tal deslocamento, identificada nas curvas experimentais, foi de 8,63 kN, valor intermediário entre os limites teóricos de rigidez plena (Full Composite, 20 kN) e ausência de interação (No Composite, 6,2 kN)." (tese 175 / PDF 202)

7. "Inicialmente, o DCA manteve-se em torno de 0,64, até aproximadamente 3,7 mm de deslocamento. […] a 6,0 mm o DCA atingiu apenas 0,14, chegando a 0,00 a partir de 7,2 mm de deflexão, caracterizando a perda completa da ação compósita." (texto contínuo na tese 177 / PDF 204; elipse marca omissão de trecho intermediário)

8. "Os valores obtidos evidenciam essa proximidade: a carga máxima experimental média foi de 19,23 kN, enquanto o modelo previu 20,0 kN; a flecha máxima estimada foi de 48,52 mm, praticamente coincidente com a experimental (48,80 mm); e a rigidez inicial numérica (1,72 kN/mm) mostrou-se próxima à observada em ensaio (1,96 kN/mm)." (tese 180 / PDF 207)

9. "Assim, após sucessivas simulações, admitiu-se a redução de 25% no módulo de elasticidade e de 58% na deformação última, valores mais compatíveis com o desempenho real do BLC observado experimentalmente (Tabela 6-4)." (tese 179 / PDF 206)

10. "A camada de bioconcreto, por sua vez, foi o elemento mais comprometido após o ensaio, apresentando fissuração extensiva e perda de integridade estrutural." (tese 186 / PDF 213)

11. "O processo de desconstrução indicou um cenário de DfD parcial, com significativo potencial de reaproveitamento dos materiais constituintes: as camadas de BLC foram em grande parte reutilizáveis, inclusive com preservação dos entalhes e possibilidade de recolagem". (tese 187 / PDF 214)

12. "Aqui, a falha dos conectores ocorreu como consequência direta da perda de continuidade do BLC e do comprometimento prévio do bioconcreto, e não como gatilho inicial da ruptura global." (frase que atravessa a quebra de página — tese 170–171 / PDF 197–198)

13. "A velocidade de carregamento foi fixada em 1 mm/min, de forma a garantir a aplicação estável e controlada dos esforços e a adequada aquisição dos dados durante todo o ensaio." (tese 157 / PDF 184)

14. "Para monitoramento das deformações verticais e do escorregamento relativo entre as camadas de BLC e bioconcreto, foram utilizados seis transdutores de deslocamento linear (LVDTs)." (tese 157 / PDF 184)

> Total: **14 trechos literais** com página da tese e do PDF.

---

## 5. Conclusões (conforme a autora)

- Comportamento em quatro fases: elástico compósito pleno → fissuração do BCB → delaminação do BLC + amplificação do slip → ruptura final por falha dos conectores (tese 187 / PDF 214).
- A integridade da colagem interna do BLC foi **determinante**: delaminação em camadas inferiores suportou mais carga/deformação; falhas próximas à 1ª camada anteciparam a perda de rigidez e resistência (tese 173 / PDF 200; tese 187 / PDF 214).
- ELS em carga intermediária entre full e no composite; **0,7·EIeff** foi o ajuste mais representativo ⇒ **ação compósita parcial** (tese 187 / PDF 214).
- DCA moderado em serviço (0,64) mas com **degradação acelerada após o ELS** (tese 187 / PDF 214).
- Conectores entalhe + parafuso mantiveram a ação compósita ao resistir ao slip crescente após a perda de aderência (tese 187 / PDF 214).
- Modelo numérico ajustado reproduziu rigidez inicial, capacidade última, deformações máximas e o mecanismo de falha (tese 187 / PDF 214; tese 190 / PDF 217).
- O slip nos apoios é **parâmetro sensível** de integridade da interface (tese 187 / PDF 214).
- Desconstrução: cenário de DfD **parcial**; BLC majoritariamente reutilizável (inclusive entalhes); bioconcreto reciclado como bioagregado (tese 187–188 / PDF 214–215).
- Síntese do cap. 7: "A capacidade última ficou em torno de 19 kN, com ação compósita parcial predominante em regime de serviço" (tese 190 / PDF 217).

---

## 6. Limites declarados pela autora

- Modelo com **leis constitutivas simplificadas**: a curva de Saenz não representa idealmente o bioconcreto (maior deformabilidade real que a lei); o BLC tem ruptura frágil, não elasto-plástica como idealizado (tese 145 / PDF 172; tese 147 / PDF 174; tese 148 / PDF 175).
- Mesmo após o ajuste, o modelo tende a representar sistema mais rígido e "não captura adequadamente a deflexão progressiva associada à delaminação do BLC e à degradação da ligação" (tese 178 / PDF 205).
- Os ajustes do BLC (25% no E, 58% na εu) foram calibrados com dados de corpos de prova de até **três ripas**, enquanto as vigas tinham **três camadas de treze ripas** — extrapolação declarada (tese 179 / PDF 206).
- A formulação teórica (método γ) "não contempla as particularidades do processo de fabricação das vigas, bem como as perdas de desempenho associadas ao procedimento de descolagem das camadas" (tese 176 / PDF 203).
- Os resultados do slip de V1 foram **descartados por ruído** (tese 184 / PDF 211); a análise de slip ficou com 3 vigas.
- Não foi possível observar visualmente o comportamento do parafuso em estágio intermediário (ausência de fissuras visíveis no concreto naquela região) (tese 169 / PDF 196).
- Amostra de **4 vigas em uma única configuração** — sem repetição de configuração alternativa; variabilidade atribuída à delaminação (tese 167 / PDF 194).
- Comprimento limitado a 1,50 m por limitação da prensa (tese 165 / PDF 192).
- Ensaios apenas aos 28 dias, cura a seco, ambiente interno.

---

## 7. O que não mede / não confirma

- **Não mede** deformação local (strain gauges) em BLC ou BCB; apenas flechas (LVDT vertical) e slip (LVDT horizontal).
- **Não mede** a força individual por conector durante o ensaio de viga — a força por conector (Fmáx/4) só existe no push-out (Tabela 6-2).
- **Não mede** slip ao longo do vão: instrumentação apenas **próxima aos apoios**, em um lado (2 LVDTs horizontais).
- **Não mede** carga/flecha de pico viga por viga em tabela; só médias por pares e curvas.
- **Não mede** desempenho mecânico dos materiais reciclados (bioagregado, ripas trituradas): a reciclagem é proposta qualitativa.
- **Não mede** fluência, retração diferencial, durabilidade ou comportamento de longo prazo (sugeridos como trabalhos futuros, tese 191 / PDF 218).
- **Não quantifica** a contribuição isolada da aderência vs. do conector na ação compósita.
- **Não confirma:** percentual único de eficiência compósita declarado pela autora (não existe; ver 3.3); unidade de τmáx na Tabela 6-5 (tese 180 / PDF 207); distâncias exatas do arranjo de carga a quatro pontos (apenas figuras); resultados numéricos da validação com literatura (Siqueira et al., 2025) — citada sem valores; valores individuais por viga de Fmáx/flecha.
