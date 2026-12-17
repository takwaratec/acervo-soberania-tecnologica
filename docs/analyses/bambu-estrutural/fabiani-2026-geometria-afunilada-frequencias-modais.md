---
tipo_documental: ficha-academica
historico: false
estado_documental: em-revisao-documental
fonte_primaria: "PDF integral conferido (11 páginas)"
titulo: "Influência da geometria afunilada nas frequências modais de pórticos de bambu"
titulo_original: "Influence of tapered geometry on modal frequencies of bamboo frames"
autores:
  - Fabiani, Marco
  - Tombari, Alessandro
  - Biondi, Samuele
ano: 2026
instituicao: "Università degli Studi G. d'Annunzio di Chieti-Pescara, Departamento de Engenharia e Geologia, Pescara, Itália; University of Exeter, Departamento de Engenharia, Exeter, Reino Unido; veículo: Advances in Bamboo Science, v. 15, art. 100235 (Elsevier)"
tipo: artigo
doi: 10.1016/j.bamboo.2026.100235
licenca: "CC BY 4.0, declarada na p. 1"
palavras_chave:
  - bambu-estrutural
  - analise-modal
  - frequencias-naturais
  - viga-afunilada
  - iso-22156
data_revisao: 2026-12-17
responsavel_curadoria: Fabio Takwara
fonte_lida: "fontes-documentais/advance-bamboo-science-collection/Vol15/Influence-of-tapered-geometry-on-modal-frequencies-_2026_Advances-in-Bamboo-.pdf"
hash_sha256: "61d2c71ca462d793a447494070aadda56040753758a8128b53eb6212747fe89a"
fonte_bytes: 4882288
declaracao_ia: "produção assistida por inteligência artificial; conferência na fonte e responsabilidade de homologação são humanas"
---

> **Síntese:** Estudo analítico e numérico (sem ensaio) do erro que se comete ao substituir um colmo afunilado de seção circular vazada pelo colmo uniforme equivalente da ISO 22156:2021 no cálculo de frequências modais.
> Em 4 condições de contorno (viga e pórtico) e 3 espessuras relativas de parede, o erro máximo chega a **55,30 %** no 1º modo do cantilever (CF, cin = 0), enquanto nas vigas fica abaixo de 10 % e em CC não passa de 5,45 % (Tabela 4, p. 6; p. 10).
> A conclusão é condicionada: o modelo equivalente serve para vigas, e para pórticos só quando cex = cin; nos demais casos o colmo deve ser modelado explicitamente (p. 9).
> A obra **não mede nada**: não há ensaio, não informa E nem densidade, não apresenta frequência em Hz e não valida experimentalmente o modelo (p. 3, p. 10).

# Ficha: Fabiani, Tombari & Biondi (2026) — geometria afunilada e frequências modais de pórticos de bambu

## 1. Dados gerais

| Campo | Dado |
|---|---|
| **Autor** | Marco Fabiani; Alessandro Tombari (autor correspondente, a.tombari@exeter.ac.uk); Samuele Biondi |
| **Instituição** | Università degli Studi G. d'Annunzio di Chieti-Pescara, Departamento de Engenharia e Geologia, Pescara, Itália; University of Exeter, Departamento de Engenharia, Exeter, Reino Unido; veículo: *Advances in Bamboo Science* 15 (2026) 100235 |
| **Ano** | 2026 (volume 15; recebido em 23/10/2025; aceito em 28/2/2026; disponível on-line em 1/3/2026) |
| **Tipo** | artigo (open access, CC BY 4.0) |
| **Páginas** | 11 páginas de PDF; paginação impressa 1–11 coincidente com a do PDF |
| **Idioma** | inglês |
| **DOI** | 10.1016/j.bamboo.2026.100235 (p. 1) |

## 2. Estrutura e organização

Onze páginas em formato IMRaD com seções numeradas em decimal: introdução (p. 1–2); estratégias de modelagem (p. 2–4), com formulação analítica do colmo afunilado (2.1), duas estratégias numéricas discretizadas (2.2) e o modelo uniforme equivalente da ISO 22156 (2.3); impacto da geometria afunilada nas frequências modais (p. 4–9), com comparação dos métodos numéricos (3.1), influência dos afunilamentos externo e interno (3.2), da razão espessura de parede/raio interno (3.3), da massa concentrada no topo (3.4) e dos membros de múltiplos colmos (3.5); implicações para as normas ISO e para a prática (p. 9); considerações finais (p. 9–10). Declarações, agradecimentos, disponibilidade de dados e referências (p. 11).

O corpo é quase todo equações e tabelas: Tabelas 1 a 3 (frequências adimensionais dos três primeiros modos por método, p. 5), Tabelas 4 a 6 (λt, λu e erro percentual por condição de contorno, p. 6), Tabela 7 (membros de múltiplos colmos, p. 9), Tabelas 8 e 9 (modos superiores, p. 10); sete figuras (esquema do colmo, discretização, condições de contorno, mapas de contorno de erro, erro × s, erro × massa de topo).

## 3. Problema e perguntas de pesquisa

A prática corrente modela colmos com seção uniforme (média ou mínima), o que a própria ISO 22156:2021 admite para análise estática; a obra pergunta quanto essa simplificação erra em análise dinâmica. O objetivo declarado é avaliar "the impact of taper geometry on the modal frequencies of bamboo beam systems, including floors and decks, where vibration serviceability is critical, and frames, which influence the dynamic and seismic performance of the entire structure" (p. 2), e delimitar "the limiting cases in which the simplified approach could still be applied to the dynamic design of full-culm bamboo structures" (p. 1). O risco apontado é que "This practice can result in a non-conservative design in the case of dynamic response" (p. 1).

## 4. Referencial teórico

Curto e normativo. A base é a ISO 22156:2021, que aceita seção média ou mínima para o cálculo estático e recomenda considerar a variação de rigidez quando se determina o período — "when determining the period of bamboo structures, variations in stiffness of the connections and members shall be considered" (p. 2) —, e a ISO 19624:2018, que limita o afunilamento externo a 0,5 % e o interno a 0,43 % (p. 4, p. 9). A formulação é a viga de Euler-Bernoulli com E e ρ constantes "in accordance with the reference standards" (p. 3).

A literatura citada quantifica o efeito do afunilamento em regime estático: Arce (1993) estima que erro de 1,5 % no momento de inércia reduz 5–15 % da rigidez axial e à flexão; Shikur et al. (2023) apontam superestimação de 8,5 % da capacidade à flexão com afunilamento de 0,5 %; Harries et al. (2016) estimam aumento de pelo menos 50 % na capacidade de flambagem de membros afunilados; Nugroho e Bahtiar (2013) mostram efeito sobre o módulo de ruptura (p. 2). A variabilidade geométrica é atribuída à espécie, de *Bambusa pervariabilis* (quase constante) a *Phyllostachys edulis* (muito afunilada) (p. 2). Para o contexto sísmico cita Zhao e Qiu (2023), Kaminski et al. (2024) e He et al. (2025) (p. 2).

## 5. Metodologia

| Item | Dado | Página |
|---|---|---|
| **Natureza** | estudo analítico e numérico paramétrico; **sem ensaio experimental** | p. 1, p. 4–5 |
| **Modelo** | viga de seção circular vazada com raio externo e interno variando linearmente; Euler-Bernoulli; E e ρ constantes | p. 2–3 |
| **Seção excluída** | "Cross-section ovality and culm bow are not considered." | p. 2 |
| **Parâmetros normalizados** | cex de 0 a 1; cin de 0 a √s·cex; s = 1,21 / 1,5625 / 1,96, equivalentes a s = 0,1 / 0,25 / 0,4 | p. 4 |
| **Condições de contorno** | viga: apoiada-apoiada (PP) e engastada-engastada (CC); pórtico: engastada-deslizante (CS) e engastada-livre (CF) | p. 4 |
| **Solução analítica** | funções elementares para cex = cin = 0; funções de Bessel para cex = cin > 0 (solução exata, GHM) | p. 3 |
| **Métodos numéricos** | 25 subelementos: massa distribuída (DMM, Eq. 10) e massa concentrada (FEM, via matriz de rigidez e de massa) | p. 3–5 |
| **Verificação numérica** | GHM × DMM × FEM: erro relativo máximo declarado de 0,08 % (ver §9) | p. 5 |
| **Massa de topo** | massa concentrada normalizada m em CS e CF, simulando carga permanente de piso; ensaiada até m ≥ 100 | p. 6–8 |
| **Múltiplos colmos** | nc colmos, com tops e bottoms alternados; Tabelas 7 a 9 | p. 8–9 |
| **Software e dados** | NumPy; scripts e dados em Zenodo (10.5281/zenodo.18841726) | p. 5, p. 11 |
| **Validação experimental** | não realiza; recomenda validar "through experimental testing" | p. 10 |

## 6. Principais achados

> Os itens abaixo são afirmações da fonte, não validações da curadoria. Os erros são percentuais sobre a frequência, definidos na Eq. (19).

- **O erro máximo é de 55,30 % no 1º modo do cantilever (CF)**, com cex = 1, cin = 0 e s = 1,21: λt = 3,895 contra λu = 2,605 (Tabela 4, p. 6). Literal: "Significant errors up to 55% were observed on the first modal frequency of the cantilever beam. On the other hand, for highly constrained beams, the maximum error was lower than 6%" (p. 10).
- **Nas condições tipo viga o erro fica abaixo de 10 %**: no 1º modo, 9,662 % em PP e 5,450 % em CC, com cex = 1, cin = 0 (Tabela 4, p. 6); literal: "Non-negligible errors were observed for the frame-like cases (CS and CF), where a maximum error of approximately 55% was reached, while errors below 10% were found under the beam-like (PP and CC) conditions" (p. 5).
- **O erro cresce com o afunilamento externo**: "For all the examined structural configurations, the maximum normalized error occurred for the normalized external taper ratio cex = 1" (p. 6).
- **No 1º modo, o erro é maior para cavidades internas retas (cin baixo)**; nos modos superiores o padrão é não monotônico nas condições tipo viga: "the highest error on the first mode was generally observed for low values of cin, corresponding to flatter internal cavities" (p. 6).
- **Parede fina aumenta o erro**: os maiores desvios aparecem em s = 1,21 (razão diâmetro externo/espessura > 10), e os menores em s = 1,96, exceto em PP nos modos superiores; para cin = cex o erro independe de s — "for cin = cex the errors remained independent of s for all cases" (p. 6).
- **A massa concentrada no topo reduz o erro**: em CS com m = 1 há "a 90% reduction in the initial error of the first natural frequency" (p. 8); para m ≥ 100 "no significant variations were observed" e o erro converge para um limite devido à diferença de rigidez entre os modelos (p. 8).
- **Em membros de múltiplos colmos com tops e bottoms alternados o erro não passa de 15 %**: "the percentage error er never exceeded 15% under any condition for the analyzed modes", com máximo em cin = 0,75 cex (p. 9). Em colmos idênticos o erro independe da quantidade de colmos (p. 10).
- **Os autores propõem seis recomendações normativas** (p. 9): revisar a ISO 22156:2021 para incluir a variação de massa ao longo do colmo, não só a de rigidez; relaxar ou remover os limites de afunilamento da ISO 19624:2018 (0,5 % externo, 0,43 % interno); introduzir os parâmetros normalizados cex, cin e s nas duas normas; alocar colmos com cex > 0,5 a sistemas de viga; evitar em pórticos colmos com cavidade interna reta (cin < 0,1) e cex > 0,35; e usar o modelo equivalente só para vigas ou, em pórticos, quando cex = cin.
- **A conclusão é condicionada ao escopo**: "the constant-section element of equivalent diameter, used for static design, can also be effectively employed for determining the fundamental period of bamboo structures", "particularly within the range of parameters identified above" (p. 10); as recomendações "are intended solely for use within the scope of dynamic design" e não consideram o projeto estático (p. 9).
- **O modelo foi implementado em NumPy e é reproduzível** — "they could be reproduced in any other computational environment, including Excel, MATLAB or Mathematica" (p. 5); dados e scripts em Zenodo (p. 11).

### 6.1 Erros por condição de contorno no 1º modo (cex = 1, s = 1,21, cin = 0)

| Condição | λt | λu | Erro (%) |
|---|---|---|---|
| PP (viga) | 4,167 | 4,364 | 9,662 |
| CC (viga) | 6,398 | 6,570 | 5,450 |
| CS (pórtico) | 4,138 | 3,285 | 36,96 |
| CF (pórtico) | 3,895 | 2,605 | 55,30 |

Fonte: Tabela 4 (p. 6). Valores transcritos com vírgula decimal.

## 7. Avaliação crítica

**Aderência à gaveta bambu-estrutural:** alta — o objeto é o comportamento dinâmico de colmos e pórticos de bambu inteiro e a validade da ISO 22156 para projeto sísmico, ainda que por via analítica e sem ensaio.

**Potencialidades:** preenche uma lacuna específica do projeto dinâmico — a norma permite média ou mínimo da seção, e a obra mostra em que faixa isso é aceitável e em que faixa não é, com um critério numérico explícito (erro em % por condição de contorno). A formulação analítica é fechada em dois casos (prismático e cex = cin) e permite verificar discretizações. A Tabela 4 é diretamente utilizável como limite de aplicabilidade: 55,30 % é grandeza que quem fecha modelo dinâmico precisa conhecer. Dados e scripts públicos (p. 11).

**Limitações:** (i) nenhum ensaio — a validação é deixada para pesquisa futura (p. 10); (ii) E e ρ entram só como símbolos, sem valor de espécie, de modo que os resultados são adimensionais e não permitem calcular frequência em Hz; (iii) a seção é circular vazada perfeita, sem ovalização, curvatura, nós, diafragmas nem variação de E e ρ ao longo do comprimento (p. 1–3); (iv) as conexões, que a própria norma manda considerar, não são modeladas; (v) o erro é reportado em valor absoluto e o desenho não distingue se um erro de 55 % é conservador ou não conservador, o que depende do conteúdo de frequência da carga (p. 10); (vi) a massa de topo é tratada como massa concentrada única, sem rigidez associada; (vii) os limites de cex = 0,25 e de razão espessura são fixados por hipótese, não por amostragem.

## 8. O que esta obra não autoriza afirmar

- **Não autoriza citar módulo de elasticidade nem densidade**: E e ρ são parâmetros simbólicos; a obra não informa um único valor em GPa ou kg/m³ e usa "constant values of the modulus of elasticity and mass density ... in accordance with the reference standards" (p. 3).
- **Não autoriza citar frequências naturais em Hz**: apresenta apenas a frequência adimensional λ e o erro percentual; converter exigiria E, ρ e geometria que a obra não fornece.
- **Não autoriza afirmar validação experimental**: não há ensaio nem comparação com medição; a própria obra pede "experimental testing" (p. 10).
- **Não autoriza transportar os resultados para projeto estático**: a obra declara que o escopo é só dinâmico (p. 9).
- **Não autoriza incluir ovalização, curvatura, nós, diafragmas ou vínculos reais**: todos estão fora do modelo (p. 1–2).
- **Não autoriza generalizar os percentuais para qualquer colmo**: vale para as hipóteses cex ≤ 1, cin ≤ √s·cex, s entre 0,1 e 0,4, quatro condições de contorno ideais (p. 4).
- **Não autoriza tratar o erro de 55 % como conservador ou não conservador**: a obra escolhe reportar o valor absoluto e diz que o impacto "cannot be evaluated a priori" (p. 10).
- **Não autoriza extrair fatores de segurança**: os autores propõem que novos fatores parciais sejam calibrados em trabalho futuro (p. 9–10).

## 9. Divergências internas e em relação ao corpus

1. **Erro numérico declarado de 0,08 % (p. 5) × Tabelas 1–3 (p. 5)**: nas tabelas, o maior desvio entre FEM e GHM é 0,33 % (CS, 3º modo: 11,7770 contra 11,8160) e há 0,30 % em CF no 3º modo (10,8518 contra 10,8846) e 0,19 % em CF no 2º modo (6,72970 contra 6,74253). O 0,08 % não se reproduz com os valores impressos.
2. **Classificação de CC**: a frase da p. 6 trata "the frame-like cases (CC and CS)" e, na mesma frase, "the beam-like conditions (PP and CC)" — CC aparece dos dois lados; nas p. 4 e Figuras 3–4, CC é condição tipo viga e as tipo pórtico são CS e CF.
3. **Extensão da conclusão**: a recomendação da p. 9 restringe o modelo equivalente em pórticos a cex = cin ("for all other cases, each bamboo culm element should be explicitly modelled"), enquanto a conclusão da p. 10 afirma que o elemento de seção constante "can also be effectively employed for determining the fundamental period of bamboo structures"; a ressalva "within the range of parameters identified above" (p. 10) atenua, mas não elimina a diferença de ênfase.
4. **Em relação ao corpus**: a obra cita Fritz e Kraus (2024) e Harries (2025), sem contraposição numérica; não há divergência direta registrável contra as demais fichas desta gaveta.

## 10. Citação pronta

> FABIANI, Marco; TOMBARI, Alessandro; BIONDI, Samuele. **Influence of tapered geometry on modal frequencies of bamboo frames**. Advances in Bamboo Science, v. 15, art. 100235, 2026. DOI: 10.1016/j.bamboo.2026.100235. Artigo, Università degli Studi G. d'Annunzio di Chieti-Pescara (Pescara, Itália) e University of Exeter (Exeter, Reino Unido). p. 1–11.
