---
tipo_documental: ficha-academica
historico: false
estado_documental: em-revisao-documental
fonte_primaria: "PDF integral conferido (6 páginas)"
titulo: "Avaliação do desempenho sísmico de uma estrutura de pórtico de bambu de vários andares"
titulo_original: "Seismic performance assessment of a multi-story bamboo frame structure"
autores:
  - Zhao, Jian-Chen
  - Qiu, Hong-Xing
ano: 2023
instituicao: "Southeast University, Key Laboratory of Concrete and Prestressed Concrete Structures of the Ministry of Education, Nanjing, Jiangsu, China; veículo: Advances in Bamboo Science, v. 2, art. 100011 (Elsevier)"
tipo: artigo
doi: 10.1016/j.bamboo.2022.100011
licenca: "CC BY-NC-ND 4.0, declarada na p. 1"
palavras_chave:
  - bamboo-materials
  - multi-storey-bamboo-frame
  - dynamic-analysis
  - laminated-bamboo
  - seismic-performance
data_revisao: 2026-12-17
responsavel_curadoria: Fabio Takwara
fonte_lida: "fontes-documentais/advance-bamboo-science-collection/Vol2/Seismic-performance-assessment-of-a-multi-story-bamb_2023_Advances-in-Bamboo.pdf"
hash_sha256: "ba5854cef9995c356bbcfce921f84c3a865b3f9d6122741021bc9349daeaef1d"
fonte_bytes: 1223190
declaracao_ia: "produção assistida por inteligência artificial; conferência na fonte e responsabilidade de homologação são humanas"
---

> **Síntese:** Artigo numérico (6 p.) que modela em OpenSEES um pórtico de bambu laminado (LB) de 3 andares e 3 vãos, com ligação viga–coluna de chapa de aço em T e amortecedores rotacionais de comprimento zero com o material Pinching 4, calibrado a partir de um ensaio de Leng e colaboradores.
> Com 20 acelerogramas PEER em três intensidades (PGA 0,07 g, 0,1 g e 0,4 g), o deslocamento relativo entre andares (IDR) máximo é **0,74 % a 0,07 g** e **2,57 % a 0,4 g**, abaixo dos limites adotados de 1 %, 2 % e 3 % (IO, LS, CP) (p. 4).
> O período fundamental é de **0,67 s**, com razão de amortecimento de 0,03 (p. 3); o IDR máximo ocorre no segundo pavimento e a distribuição em altura do IDR-RMS é aproximadamente uniforme (p. 5).
> A obra **não realiza nenhum ensaio** — as propriedades do LB são apenas tabeladas (p. 3) e a calibração da ligação vem de ensaio de terceiros (p. 3); não mede resistência, módulo nem densidade.
> Só há análise sísmica de um único pórtico plano, sem fator de comportamento, fragilidade ou verificação experimental do pórtico completo.

# Ficha: Zhao & Qiu (2023) — desempenho sísmico de pórtico de bambu laminado

## 1. Dados gerais

| Campo | Dado |
|---|---|
| **Autor** | Jian-Chen Zhao; Hong-Xing Qiu (autor correspondente, qhx101000854@163.com) |
| **Instituição** | Southeast University, Key Laboratory of Concrete and Prestressed Concrete Structures of the Ministry of Education, Nanjing, Jiangsu, China |
| **Ano** | 2023 (volume 2; recebido em 21/8/2022; aceito em 5/12/2022; © 2022) |
| **Tipo** | artigo (open access, CC BY-NC-ND 4.0) |
| **Páginas** | 6 páginas de PDF; paginação impressa 1–6 coincidente com a do PDF |
| **Idioma** | inglês |
| **DOI** | 10.1016/j.bamboo.2022.100011 (p. 1) |

## 2. Estrutura e organização

Seis páginas em formato de artigo de análise numérica: introdução (p. 1–2), com estado da arte de conexões e de modelos de plasticidade concentrada; "2. Configurations of the bamboo frame" (p. 2), com o edifício-tipo, dimensões e Tabela 1 (propriedades do material); "3. Nonlinear model and calibration" (p. 2–3), com o modelo em OpenSEES, os parâmetros do Pinching 4 e a calibração contra ensaio de terceiros (Tabela 2, p. 4); "4. Nonlinear dynamic analysis" (p. 3–5), com os 20 registros sísmicos (Tabela 3, p. 4), os níveis de desempenho (Tabela 4, p. 4) e os resultados de IDR (Figs. 6 e 7, p. 5); conclusões (p. 5); declarações e referências (p. 5–6). O texto é predominantemente descritivo do modelo; os resultados numéricos de resposta estão em gráficos, não em tabelas.

## 3. Problema e perguntas de pesquisa

A questão é se um pórtico de vários andares de bambu laminado com ligações parafusadas de aço em T teria desempenho sísmico aceitável e se um modelo simplificado de plasticidade concentrada no nó reproduziria o comportamento histerético. A hipótese de modelagem é que basta representar a ligação por uma mola rotacional com histerese calibrada, mantendo vigas e colunas elásticas (p. 2). O objetivo final é fornecer evidência para a difusão do bambu engenheirado em áreas sísmicas: "The seismic performance of bamboo buildings needs to be evaluated to further popularize the use of the material in construction projects" (p. 1).

## 4. Referencial teórico

Reúne três frentes. Na parte de material e sistema, descreve os dois produtos engenheirados comercializados na China — laminated bamboo (LB) e bamboo scrimber (BS) — e a fabricação do LB por lamelas secas a 8–12 % de umidade e coladas em seção retangular (p. 1); situa o pórtico na tradição da frame construction de madeira (p. 1). Na parte de ligações, cita conectores com pinos e parafusos (Andreolli et al., 2011; Liu e Yang, 2019; Kharouf et al., 2003) e adota a ligação de chapa de aço em T de Leng et al. (2020) (p. 2). Na parte de modelagem, apoia-se em modelos de plasticidade concentrada usados em concreto, aço e madeira (Khan et al., 2021; Hu et al., 2007; Ogrizovic et al., 2022; Cao et al., 2022) e no material Pinching 4 do OpenSEES (p. 2). A base normativa é chinesa: GB50011–2010 (2016) para o projeto sísmico, GB50005–2017 para estruturas de madeira e GBT51226–2017 para o amortecimento; os estados-limite de desempenho vêm do FEMA356 (2000) e do FEMA273 (1997) (p. 2–4).

## 5. Metodologia

| Item | Dado | Página |
|---|---|---|
| **Edifício** | 3 vãos e 3 andares, sudoeste da China; fortificação sísmica grau 8, classe de sítio II, segundo grupo, GB50011–2010 (2016) | p. 2 |
| **Uso e cargas** | edifício de escritórios; sobrecarga de 0,5 kN/m² no telhado e 2,5 kN/m² nos demais pavimentos | p. 2 |
| **Material** | laminated bamboo (LB) em seções retangulares; Tabela 1: densidade 669 kg/m³, umidade 7,4 %, tração ∥ 105 MPa, compressão ∥ 67,4 MPa, flexão 128,6 MPa, módulo de flexão 13.180 MPa | p. 2–3 |
| **Seções** | coluna 400 × 400 mm; viga 220 × 500 mm | p. 2 |
| **Ligação** | chapa de aço em T e chapa traseira; 6 parafusos de 22 mm no nó viga–coluna e 4 tirantes (split bolts) de 20 mm atravessando a coluna | p. 2 |
| **Modelo numérico** | OpenSEES; elemento force-beam-column com seção de fibras; elemento de comprimento zero com mola rotacional entre viga e coluna; material Pinching 4 | p. 2 |
| **Massas** | 7,6 t atribuídas a cada nó; peso das alvenarias calculado e aplicado, mas as paredes não são modeladas | p. 2 |
| **Calibração** | esqueleto momento–rotação e parâmetros histeréticos ajustados ao ensaio de Leng et al. (2020) por minimização de resíduos em Matlab; Tabela 2 | p. 3, p. 4 |
| **Registros sísmicos** | 20 acelerogramas naturais do banco PEER, compatibilizados com GB50011–2010 (2 % em 50 anos), escalados a PGA 0,4 g e re-modulados a 0,07 g, 0,1 g e 0,4 g (63,2 %, 10 % e 2 % em 50 anos) | p. 3 |
| **Análise modal** | período fundamental 0,67 s; amortecimento inerente 0,03 (GBT51226–2017) | p. 3 |
| **Critério de desempenho** | IDR limite de 1 % (IO), 2 % (LS) e 3 % (CP), conforme FEMA356 e definição para madeira do FEMA273; Tabela 4 | p. 4 |
| **Validação experimental do pórtico** | **não realiza**; apenas a ligação é comparada com um ensaio publicado (Fig. 4) | p. 3 |

## 6. Principais achados

> Os itens abaixo são afirmações da fonte, não validações da curadoria.

- **O IDR máximo é 0,74 % (0,07 g) e 2,57 % (0,4 g)** — literal: "the maximum value of the IDR of the structure under minor earthquakes (0.07 g) is 0.74%, and the maximum value of the IDR of the structure under severe earthquakes (0.4 g) is 2.57%" (p. 4). Os dois valores ficam abaixo dos limites de 1 % (IO) e 3 % (CP) da Tabela 4 (p. 4), e a máxima em 0,4 g supera o limite LS de 2 %.
- **Todos os 20 registros ficam abaixo do valor-alvo** — literal: "the maximum IDRs of the structure are less than the target value under all the selected 20 ground motion excitations" (p. 4).
- **O modelo de Pinching 4 reproduz o efeito de pinçamento e a degradação do nó** — literal: "The finite element simulation results and test results were comparable" (p. 3); e, nas conclusões, "could simulate the hysteretic behaviour of the bamboo beam-column joint reasonably and could reflect the pinching effect and degradation characteristics" (p. 5).
- **O pinçamento limita a dissipação de energia nos sismos fortes** — literal: "the ability of structures to dissipate energy in large earthquakes is limited" (p. 4); por isso o IDR máximo sob 0,4 g é o que mais se aproxima do limite (p. 4).
- **O IDR máximo ocorre no segundo pavimento**, provavelmente porque a coluna do pavimento inferior está totalmente restringida na base — literal: "The maximum IDR occurs in the second layer, which is probably due to the bottom column being completely constrained." (p. 5).
- **A distribuição do IDR em altura é aproximadamente uniforme** — literal: "under all the earthquake intensities, the distribution of the IDR-RMS was relatively uniform at different heights, indicating that the structure had a reasonable deformation pattern" (p. 5).
- **O período fundamental é 0,67 s** e o amortecimento adotado é 0,03, por prescrição normativa, não medido (p. 3).
- **A calibração é feita com valores fixos de parâmetros** do Pinching 4 (Tabela 2, p. 4): Dy / Dmax / Df = 2,81 / 3,14 / 4,61; My / Mmax / Mf = 32,4 / 35,8 / 28,7; $rDisp = 0,3; $fFoce = 0,2; $uForce = 0,15; $gE = 10; $gK1–$gKLim todos 0,5; $gD1 / $gD2 / $gD3 / $gD4 / $gDLim = 0,25 / 0,25 / 1 / 1 / 0,5; $dmgType = energy (p. 4).
- **As propriedades mecânicas do LB são de tabela, não medidas pelos autores** — Tabela 1 (p. 3); a fonte não indica a referência primária dos valores.
- **A conclusão recomenda a difusão do sistema** — literal: "The seismic performance of laminated bamboo structures justifies their further popularization and use in earthquake-prone areas." (p. 5).

### 6.1 Propriedades atribuídas ao bambu laminado (Tabela 1, p. 3)

| Propriedade | Valor |
|---|---|
| Densidade | 669 kg/m³ |
| Teor de umidade | 7,4 % |
| Resistência à tração paralela | 105 MPa |
| Resistência à compressão paralela | 67,4 MPa |
| Resistência à flexão | 128,6 MPa |
| Módulo de flexão | 13.180 MPa |

## 7. Avaliação crítica

**Aderência à gaveta bambu-estrutural:** alta — o objeto é o comportamento sísmico de um pórtico estrutural de bambu laminado com ligação parafusada, avaliado por análise dinâmica não linear e estados-limite de desempenho, ainda que sem ensaio próprio.

**Potencialidades:** o método de modelagem é simples e replicável — elementos elásticos de fibra para vigas e colunas e mola rotacional com Pinching 4 no nó — e a calibração é explicitada (Tabela 2, p. 4), o que permite reusar o modelo em outros pórticos. O conjunto de 20 acelerogramas com três níveis de excedência e a verificação por IDR contra limites de IO/LS/CP é a estrutura de avaliação que a gaveta usa para discutir segurança sísmica. O problema da ligação é tratado no lugar certo: o nó concentra a histerese, e os autores mostram que o pinçamento é o fator limitante.

**Limitações:** (i) é análise puramente numérica, sem ensaio do pórtico, sem mesa sísmica e sem validação do modelo completo; apenas a ligação é confrontada com um ensaio de terceiros (p. 3); (ii) as propriedades do LB são tabeladas sem referência primária (Tabela 1, p. 3); (iii) um único edifício, um único pórtico plano, um único tipo de ligação; não há parametrização de altura, vão, dimensão de seção nem rigidez de base; (iv) só o IDR é reportado; não há cortante de base, energia dissipada, ductilidade, fator de comportamento nem curva de fragilidade; (v) a calibração usa um ensaio de ligação com dimensões possivelmente diferentes, ajustado por fórmulas da literatura (p. 3); (vi) o amortecimento é valor normativo fixo de 3 %, sem sensibilidade; (vii) não há análise de incerteza dos 20 registros além da média quadrática; (viii) as divergências de PGA entre Tabela 4, texto e legenda das figuras (§9) comprometem a leitura direta das intensidades.

## 8. O que esta obra não autoriza afirmar

- **Não autoriza citar resistência, módulo ou densidade do bambu laminado como medição da obra**: os valores são apenas transcritos na Tabela 1 (p. 3), sem indicação de origem laboratorial própria.
- **Não autoriza afirmar desempenho sísmico comprovado experimentalmente**: não há ensaio do pórtico; a evidência é numérica.
- **Não autoriza citar fator de comportamento, ductilidade ou capacidade de dissipação quantificada**: a obra só reporta IDR e afirma qualitativamente que a dissipação é limitada pelo pinçamento (p. 4).
- **Não autoriza estender a outros sistemas**: os resultados valem para o pórtico de 3 andares e 3 vãos, LB, ligação de chapa em T com 6 parafusos de 22 mm e 4 tirantes de 20 mm, com amortecimento de 0,03.
- **Não autoriza valores para colmo de bambu original**: o material é bambu laminado colado; nada se diz do colmo inteiro.
- **Não autoriza conclusão sobre alvenarias de preenchimento**: as paredes foram excluídas do modelo, apenas seu peso foi aplicado (p. 2).
- **Não autoriza projeto executivo nem verificação de norma brasileira**: a base é a GB50011–2010, sem confronto com ABNT ou ISO.

## 9. Divergências internas e em relação ao corpus

**a) Relação com o corpus:** a obra não mede propriedades de bambu; as propriedades da Tabela 1 não são comparadas com dados experimentais do corpus. Não há confronto numérico direto; o trabalho serve ao eixo de comportamento estrutural e conexões, não ao de caracterização de material.

**b) Divergências internas:**

1. **PGA dos três níveis sísmicos**: o texto fixa "PGAs of 0.07 g, 0.1 g, and 0.4 g" (p. 3); a Tabela 4 (p. 4) traz, para IO/LS/CP, 0,7 g / 0,2 g / 0,4 g; a legenda da Fig. 6 (p. 5) traz 0,07 g / 0,2 g / 0,4 g. Há três conjuntos distintos: o texto e a legenda concordam em 0,07 e 0,4 g, mas divergem no nível intermediário (0,1 g × 0,2 g), e a Tabela 4 erra o primeiro por fator 10 (0,7 g).
2. **Remissão de figura**: o texto diz "Fig. 2 shows the maximum IDR for all storeys" (p. 4), mas o gráfico de IDR máximo é a Fig. 6 (legenda p. 5).
3. **Remissão de figura dos espectros**: o texto diz que os registros estão mostrados "in Fig. 1 in the form of response spectra" (p. 3), mas os espectros de resposta são a Fig. 5 (p. 4).
4. **Grafia do parâmetro**: texto e Tabela 2 registram "$fFoce" (p. 2–3, p. 4), sem impacto numérico.
5. **Parâmetro $gF**: a Tabela 2 lista "$gF1 $gF2 $gF3 $gF4 $gFLim" e apresenta um único valor "0" (p. 4); a fonte não declara se os cinco são iguais a zero.

## 10. Citação pronta

> ZHAO, Jian-Chen; QIU, Hong-Xing. **Seismic performance assessment of a multi-story bamboo frame structure**. Advances in Bamboo Science, v. 2, art. 100011, 2023. DOI: 10.1016/j.bamboo.2022.100011. Artigo, Southeast University (Nanjing, China). p. 1–6.
