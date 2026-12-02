---
tipo_documental: ficha-academica
historico: false
estado_documental: em-revisao-documental
fonte_primaria: "PDF integral conferido (11 páginas)"
titulo: "Capacidade de ligação em bambu determinada pelas prescrições de 'ensaio completo de ligação' da ISO 22156 — original: \"Bamboo joint capacity determined by ISO 22156 'complete joint testing' provisions\""
autores:
  - Harries, Kent A.
  - Rogers, Chase
  - Brancaccio, Matthew
ano: 2022
instituicao: "University of Pittsburgh, Civil and Environmental Engineering (EUA) — publicado em Advances in Bamboo Science (Elsevier), v. 1, art. 100003"
tipo: artigo
doi: 10.1016/j.bamboo.2022.100003
licenca: CC BY-NC-ND 4.0 (declarada na p. 1)
palavras_chave:
  - ligacoes-em-bambu
  - iso-22156
  - ensaio-completo-de-ligacao
  - fish-mouth
  - valores-caracteristicos
  - guadua-angustifolia
data_revisao: 2026-12-01
responsavel_curadoria: Fabio Takwara
fonte_lida: "fontes-documentais/bambu-estrutural-lote2-20261201/original/bamboo-joint-capacity-determined-by-iso-22156-comple-2022-advances-in-.pdf"
hash_sha256: "c6ff68a54fea4456732e7a43de610e6f675e0c20c1ec3ab274a47459dba2c8bf"
fonte_bytes: 6005336
pacote_fonte_privado: "fontes-documentais/bambu-estrutural-lote2-20261201"
hash_verificado_em: "2026-12-01"
declaracao_ia: "produção assistida por inteligência artificial; conferência na fonte e responsabilidade de homologação são humanas"
---

> **Síntese:** A obra mede: ensaia 20 ligações "boca de peixe" (fish mouth) parafusadas, em *Guadua
> angustifolia* colombiana tratada com bórax, sob protocolo cíclico reverso ISO 16670, com 40
> envoltórias carga-deslocamento (positiva e negativa por corpo de prova). O objetivo declarado não é
> caracterizar a ligação, mas **demonstrar passo a passo** o processo de "ensaio completo de ligação"
> que a ISO 22156 §10.2 permite como via de obtenção direta da capacidade de projeto. A capacidade
> última média medida foi F_max = 1428 N (COV 0,29) e a capacidade característica derivada (5º
> percentil, 75% de confiança, k = 1,834 para n = 40) foi 693 N — **razão característica/medida de
> 0,49** (p. 8, Tabela 3; p. 9, Tabela 4). No escoamento a razão cai a **0,14** (115 N contra 831 N
> medidos). Os autores atribuem o resultado à variabilidade elevada do sistema e concluem que a
> geometria boca de peixe é inadequada para cargas transversais no plano, não que o método normativo
> seja inseguro.

# Ficha: Harries, Rogers & Brancaccio (2022) — capacidade de ligação pela ISO 22156

## 1. Dados gerais

| Campo | Dado |
|---|---|
| **Autor** | Kent A. Harries (autor correspondente, kharries@pitt.edu), Chase Rogers, Matthew Brancaccio |
| **Instituição** | University of Pittsburgh, Department of Civil and Environmental Engineering (EUA); veículo: *Advances in Bamboo Science*, v. 1 (2022), art. 100003, Elsevier |
| **Ano** | 2022 (recebido 17/08/2022; revisado 15/10/2022; aceito 18/10/2022) |
| **Tipo** | Artigo em periódico (open access, CC BY-NC-ND) |
| **Páginas** | 11 (PDF), paginação impressa 1–11 coincidente com a do PDF |
| **Idioma** | Inglês |
| **DOI** | 10.1016/j.bamboo.2022.100003 (p. 1) |

## 2. Estrutura e organização

O texto é um artigo metodológico em seis seções. A §1 (Introdução, p. 1–2) situa a lacuna — há pouca
pesquisa em ligações de bambu, muitas ad hoc, raramente com amostra estatisticamente significativa — e
apresenta a classificação de ligações em seis grupos (Fig. 1) adotada pela ISO 22156. A §2 (Objetivo,
p. 2) declara explicitamente que "The results of the test program are secondary to demonstrating the
complete joint testing process". A §3 (p. 2–4) é o núcleo normativo: transcreve a §10.2 da ISO 22156,
encadeia as normas de ensaio e de tratamento estatístico (ISO 16670, ISO/TR 21141, ISO 12122-5/-6) e
define F_max, F_u, K_e, K_p, F_y, ductilidade e valor característico, com as equações 1 e 2. A §4
(p. 4–8) é o programa experimental: material, corpos de prova, montagem, redução de dados, curvas
envoltórias, normalização por geometria (Eqs. 4–7). A §5 (p. 8–10) faz o tratamento estatístico
(Anderson-Darling, Grubbs), apresenta os valores característicos e discute o desempenho da ligação e os
limites do método. A §6 (p. 10) conclui. Referências na p. 11.

## 3. Problema e perguntas de pesquisa

O problema é operacional e normativo: a ISO 22156 (2021) recém-promulgada exige que a maioria das
ligações seja qualificada por ensaio completo de ligação (§10.2) ou por capacidades de componente
corroboradas experimentalmente (§10.3), mas a norma **não** oferece receita operacional de como
executar e reduzir esse ensaio. A pergunta implícita é: como se percorre, do corpo de prova ao valor
característico de projeto, o caminho prescrito pela §10.2 — e o que acontece com a capacidade de
projeto quando a variabilidade do bambu entra na conta estatística?

## 4. Referencial teórico

Baseia-se em três pilares: (a) a classificação de ligações por mecanismo de transferência de força,
proposta por Janssen (2000) e refinada por Widyowijatnoko (2012) e Widyowijatnoko & Harries (2019),
adotada pela ISO 22156 (p. 1); (b) o corpo normativo ISO de ensaio e estatística — ISO 22156:2021,
ISO 16670:2003 (cíclico reverso quase-estático), ISO 6891 (determinação de v_c), ISO/TR 21141:2022
(envoltórias, F_y, F_u, ductilidade), ISO 12122-1/-5/-6 (valores característicos), ASTM D2915-17
(abordagem não paramétrica), BS EN 14358:2016 (Eq. 2, aproximação de k), ISO 19624:2018 (classificação
de colmos), ISO 22157:2019 (propriedades do material); (c) estatística aplicada do NIST/SEMATECH
(2012) para Anderson-Darling, Grubbs e t-test não pareado.

## 5. Metodologia

- **Espécie e origem:** *Guadua angustifolia* (grafada na fonte como "Guadua Angustofolia" [sic]),
  seca e tratada com bórax, originária da Colômbia; corpos de prova retirados de colmos de 6 m, de um
  lote de 300 m lineares selecionados de um lote maior que 4000 m (p. 4).
- **Propriedades do material (ISO 22157, Tabela 1, p. 5):** umidade MC = 11,4% (COV 0,02); densidade
  ρ₁₂ = 757 kg/m³; f_c = 43,0 MPa (COV 0,27); E_c = 7390 MPa; f_v = 11,0 MPa; f_c90,NS = 9,9 MPa;
  E_m90 = 1240 MPa. n = 20 para MC e ρ; n = 7 para f_c, E_c, f_v; n = 6 para f_c90 e E_m90.
- **Umidade:** medida ao longo de todo o programa, 11,4% ± 0,2%, em laboratório climatizado a 22 °C e
  55% UR (p. 4).
- **Corpo de prova:** ligação boca de peixe (fish mouth) parafusada, momento no plano. Colmo "coluna"
  vertical de 1321 mm (COV 0,004) com o bocal no meio-altura; colmo "viga" horizontal cantilever de
  ~800 mm, com bocal cortado por serra-copo de 88,9 mm ou 76,2 mm e profundidade de corte de 150 mm
  (bocal em operação única); fixação por olhal de aço de 9,5 mm × 200 mm passante por furos de
  12,7 mm, com arruelas laminadas de 50 mm (p. 4).
- **Geometria medida (Tabela 2, p. 6):** D de 58 a 100 mm, t de 6,5 a 19,2 mm, D/t médio = 8,8
  (COV 0,18); médias de D_col = 88,0 mm (COV 0,08), t_col = 10,9 mm (COV 0,26), D_beam = 70,5 mm
  (COV 0,09), t_beam = 8,0 mm (COV 0,15), L_beam = 523 mm (COV 0,05), L_bolt = 81,4 mm
  (COV 0,18).
- **Pré-esforço:** torque de aperto do olhal medido por torquímetro calibrado, média 24,2 Nm
  (COV 0,22), equivalente a força de tração de ~8500 N (μ = 0,3, sem lubrificação) e pré-compressão de
  5,5 N/mm² (COV 0,29) na viga (p. 4).
- **Número de repetições:** 20 corpos de prova (S1–S20), gerando 40 envoltórias (positiva e negativa),
  tratadas como amostra única após t-test não pareado (p = 0,68 para F_max; 0,83 para F_y; 0,19 para
  K_e) (p. 7).
- **Protocolo de ensaio:** ISO 16670, cíclico reverso quase-estático; v_c = 30 mm definido por ensaios
  monotônicos prévios à ruptura com a mesma geometria (ISO 6891); ciclos únicos a 0,0125/0,025/0,05/
  0,075/0,10 v_c para "shakedown", depois três ciclos completos a 0,2; 0,4; 0,6; 0,8; 1,0; 1,2; 1,4 e
  1,6 v_c (p. 6). Carga aplicada a L_beam ≈ 610 mm da face posterior da coluna, com deslocamento
  medido no ponto de contraflexão (p. 5).
- **Máquina:** atuador servo-hidráulico de 225 kN; célula de carga e LVDT interno no ponto de aplicação
  (p. 4–5). Extremos da coluna restringidos axial e rotationalmente em altura efetiva de 1321 mm.
- **Redução de dados:** envoltórias pelo pico do primeiro ciclo de cada amplitude; K_e secante entre
  0,1F_max e 0,4F_max (método da Fig. 4d); F_y por interseção das retas K_e e K_p (método da Fig. 5a);
  μ = v_u/v_y; F_u em 0,8F_max ou, na ausência de queda, no deslocamento-limite L/15 = 610/15 = 41 mm
  (p. 7; p. 6).
- **Não informa:** idade do colmo; teor de umidade de equilíbrio de referência normativa (apenas o
  medido); diâmetro/norma do aço do olhal e da porca; número de nós entre bocal e extremidade;
  procedência exata do lote (apenas "Colombia").

## 6. Principais achados

> Os itens abaixo são afirmações da fonte, não validações da curadoria.

- **A ISO 22156 §10.2 admite que a capacidade de projeto de uma ligação seja obtida diretamente por ensaio completo, exigindo que o corpo de prova tenha a mesma geometria, ferragem e classe de material da ligação real** — literal: "Design properties shall be established based on full-scale complete joint assemblages having the same geometry, fastener elements and details, and connected member properties and/or grades as the joint being designed. Tests shall be carried out in accordance with ISO 16670 and joint properties determined in accordance with ISO/TR 21141." (p. 2)
- **Para ligações que resistem a momento, a norma exige que os colmos sejam carregados nos pontos de contraflexão, sob pena de a razão momento-cortante do ensaio não representar a da estrutura** — literal: "joint assemblies designed to resist moments shall be tested in assemblies for which the connected bamboo members are loaded at their points of contraflexure." (p. 2)
- **A capacidade última média medida nos 40 ensaios foi de 1428 N, com coeficiente de variação de 0,29** — células da Tabela 3: "average" da coluna F_max = 1428 e "COV" = 0.29 (p. 8), correspondendo a M_max = 807 Nm (COV 0,28) e rigidez elástica K_e = 99 N/mm (COV 0,46) (p. 9, Tabela 4).
- **O valor característico de projeto derivado pela ISO 12122-5 é 693 N — 48,5% da capacidade média medida —, com k = 1,834 para n = 40** — literal: "For 5th percentile characteristic strength given at 75% confidence for a sample size n = 40, k = 1.834 (ASTM D2915 and/or Eq. 2)." (p. 9); e "693 calculated from Mmax / 393" Nm (p. 9, Tabela 4). A razão característica/medida é, portanto, **693/1428 = 0,49** no estado último e **393/807 = 0,49** em momento.
- **No escoamento o colapso estatístico é bem mais severo: F_y característico de 115 N contra 831 N medidos, razão de 0,14** — literal: "115 calculated from My", com a célula correspondente de M_y em 65 Nm (p. 9, Tabela 4); COV de 0,48 para F_y e 0,47 para M_y na mesma tabela; razão **115/831 = 0,14** (Nm: 65/469 = 0,14).
- **A ductilidade média foi de 5,6 (COV 0,64), acima do mínimo normativo de 2,0 exigido para ligações que resistem a momento, mas o menor exemplar ficou exatamente no limite** — literal: "Joints in moment-resisting connections should have μ ≥2.0" (p. 3); células da Tabela 3: "average" da coluna μ = 5.6 e "COV" = 0.64 (p. 8), com mínimo individual μ = 2,0
  no S20 positivo.
- **Nenhum corpo de prova foi levado à ruptura física: o critério de ultimate foi o deslocamento-limite L/15 = 41 mm, sem que nenhuma curva caísse 20% abaixo do pico** — literal: "Most tests exhibited 'excessive deflection' (see above) without physically failing, meaning that the ultimate displacement was defined at L/15 = 610/15 = 41 mm (ISO TR 21141)." (p. 6); e "for all specimens this was defined at the L/15 = 41 mm limit with no specimen exhibiting a drop of 20% from its peak load" (p. 7).
- **O modo de ruptura dominante foi flexão do chumbador (parafuso-âncora) e distorção dos furos justos por onde ele passa — comportamento do Grupo 4A —, com um único caso de esmagamento da parede posterior da coluna (Grupo 5)** — literal: "the dominant form of distress in the specimens was bending of the anchor bolt (part 4 shown in Fig. 8b) and distortion of the tight-fitting holes through which this bolt was placed (Group 4 A behaviour shown in Figs. 6 and 1)" (p. 10); o caso de esmagamento: "In one instance (Specimen S4) having a thin-walled column (7.0 mm), the fender washers securing the eyebolt began to crush the back wall of the column culm (Group 5 behaviour)." (p. 10)
- **A ligação descomprime com apenas 15% da carga última, o que explica a rigidez baixa e a rotação excessiva** — literal: "Using average values from this study, decompression is estimated to occur at an applied load of only 0.15Fmax." (p. 10)
- **A tensão extrema de compressão na fibra no pico (36,5 MPa) ficou abaixo da resistência à compressão medida (43 MPa): a ligação não esgota o material, esgota a geometria** — literal: "the extreme compression fibre stress in the beam was approximately 36.5 MPa. This value is sufficient to result in decompression and excessive rotation of the joint (Fig. 13b) but remained below the measured compressive strength of the bamboo: 43 MPa (Table 1)." (p. 10)
- **O valor característico é extremamente sensível ao tamanho da amostra: com os mesmos média e COV, ele zera para n < 10 e sobe 55% (para 101 Nm) se n > 2000** — literal: "In the present experimental programme, assuming the same mean and COV values, the characteristic value of My falls to zero if n < 10. Conversely, if the same parameters arose from a study having n > 2000, the characteristic value of My increases 55% to 101 Nm." (p. 10)
- **Os autores concluem que a variabilidade alta, não o método normativo, produziu parâmetros de projeto baixos, e que a geometria ensaiada é imprópria para carga transversal no plano** — literal: "The tested joint exhibited considerable variation of performance parameters resulting in relatively low characteristic design parameters of yield strength, ultimate strength and rotational stiffness. Ultimately, bolted fish mouth joint geometry is ill-suited to resisting in plane transverse loads." (p. 10)
- **O resultado do ensaio completo só vale para a geometria e os materiais ensaiados, dentro de envelopes dimensionais explícitos** — literal: "Use of results is therefore limited to the specified geometry and materials and should not be extrapolated to systems of different scale or fabricated using different materials." (p. 10); aplicabilidade restrita a "beam culm diameters of 70 ± 6 mm and column diameters of 88 ± 8 mm" e "moment-to-shear ratio is approximately 0.6 m" (p. 10).

## 7. Avaliação crítica

**Potencialidades:** é a demonstração operacional mais completa disponível do caminho §10.2 → ISO 16670 → ISO/TR 21141 → ISO 12122-5, com todas as decisões de redução justificadas (método de K_e, de F_y, critério de F_u, normalização por geometria). O dado de variabilidade (COV 0,29 em F_max; 0,48 em F_y) é diretamente utilizável como ordem de grandeza para quem for dimensionar ligação de bambu por ensaio. A discussão da §5.3 sobre limites de extrapolação é um modelo de redação de escopo.

**Limitações:** (a) a amostra de 20 corpos de prova fica abaixo dos 30 por ensaio por classe que a própria ISO 19624 exige para regras de classificação (p. 3), e o artigo reconhece que 40 envoltórias é pouco para inferência estável; (b) nenhum corpo de prova rompeu fisicamente, de modo que o "modo de ruptura" reportado é o modo de **distorção excessiva**, não de colapso — a capacidade última real da geometria permanece desconhecida; (c) os resultados são secundários ao método, por declaração dos autores, e a discussão de desempenho ocupa apenas 1,5 página; (d) a fonte não informa idade do colmo, classe do aço do olhal, número de nós, nem a distribuição de nós entre corpos de prova — variáveis que a literatura trata como influentes em ligações; (e) a normalização por geometria melhorou o COV em apenas ~11% na rigidez elástica, o que sugere que a fonte dominante de variação não é geométrica e não foi identificada; (f) o ajuste da curva média tem R² = 0,68 (Eq. 3, p. 7), indicando que um polinômio de 4º grau explica só dois terços da variação.

## 8. O que esta obra não autoriza afirmar

- **Não** autoriza dizer que a ISO 22156 "prevê" capacidade de ligação por fórmula: a norma não prescreve capacidade para ligações genéricas — ela remete a ensaio completo (§10.2) ou a capacidade de componente corroborada (§10.3), e só fixa requisitos para alguns tipos consagrados (§10.10–§10.12) (p. 2).
- **Não** autoriza extrapolar 1428 N, 693 N ou 99 N/mm para outra geometria, outro diâmetro, outra espécie ou outra classe de material — os próprios autores fecham o escopo em D_beam = 70 ± 6 mm, D_col = 88 ± 8 mm, torque 24 ± 4 Nm e razão M/V ≈ 0,6 m (p. 10).
- **Não** autoriza tratar 0,49 como "coeficiente de segurança da norma": é a razão entre o 5º percentil (75% de confiança) e a **média** dos ensaios de um sistema específico, não o fator de segurança de projeto, que embute ainda os coeficientes parciais da norma.
- **Não** autoriza afirmar que a ligação boca de peixe "rompeu" ou que sua capacidade última foi atingida — nenhum corpo de prova foi levado à ruptura (p. 6, p. 10).
- **Não** autoriza generalizar sobre ligações de bambu em geral: uma única geometria, uma única espécie, um único lote de material, um único laboratório.
- **Não** mede fluência, durabilidade, comportamento ao fogo, nem desempenho sísmico de pórtico — apenas a resposta cíclica quase-estática de uma ligação isolada.

## 9. Divergências internas e em relação ao corpus

1. **Vão nominal × vão medido.** O texto afirma que a viga permite "a nominal test span of 610 mm" (p. 4) e que a carga é aplicada "at a location Lbeam, nominally 610 mm, from the back face of the column" (p. 5); a Tabela 2 (p. 6), porém, registra média de L_beam = 523 mm (COV 0,05), e a §5.1 usa "(Lbeam + 0.5Dcol) = 567 mm, the average value from all tests" (p. 9). O limite de deslocamento, por sua vez, é calculado com 610 mm: "L/15 = 610/15 = 41 mm" (p. 6). Ou seja: o braço de momento efetivo é 567 mm, mas o critério de falha usa 610 mm. A curadoria registra a discrepância sem corrigi-la; o efeito é conservador no deslocamento-limite (41 mm seria 36 mm se calculado sobre 567 mm).
2. **Parâmetros do S2: texto × tabela.** A §4.4 (p. 7) reporta para o S2: K_e = 220 N/mm, K_p = 14 N/mm, F_y = 1522 N, v_y = 6,90 mm, v_0,4Fmax = 3,54 mm; a Tabela 3 (p. 8), para o ciclo negativo do S2, registra K_e = 223 N/mm, K_p = 12,9 N/mm, F_y = 1540 N, v_y = 7,0 mm, v_0,4Fmax = 3,50 mm. As diferenças são pequenas e compatíveis com arredondamento, mas os dois conjuntos não coincidem.
3. **Amostra normativa.** O texto cita que a ISO 16670 "recommends a minimum of six replicate specimens" (p. 3) e que a ISO 19624 exige "30 specimens per test per grade" (p. 3); o estudo usa 20 corpos de prova e trata 40 envoltórias como amostra única (p. 7) — decisão justificada pelo t-test (p = 0,68/0,83/0,19), mas que duplica observações não independentes do mesmo corpo de prova.
4. **Em relação ao corpus:** a FICHAS do lote 2 está vazia nesta data, de modo que não há ficha par do núcleo para confronto; nenhuma contradição com outra ficha pôde ser verificada.

## 10. Citação pronta

> HARRIES, Kent A.; ROGERS, Chase; BRANCACCIO, Matthew. **Bamboo joint capacity determined by ISO 22156 'complete joint testing' provisions**. 2022. Artigo, *Advances in Bamboo Science*, v. 1, art. 100003, Elsevier / University of Pittsburgh. p. 9. DOI: 10.1016/j.bamboo.2022.100003.
