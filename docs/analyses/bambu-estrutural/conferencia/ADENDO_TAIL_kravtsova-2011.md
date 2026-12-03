---
tipo_documental: ficha-academica
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ficha_principal: "kravtsova-2011-torcao-flexao-moso"
identificador: "adendo de cauda da ficha kravtsova-2011"
url_fonte: "_privado/fontes-academicas/puc-rio-orientados-ghavami-20261202/integral/kravtsova-2011-torcao-flexao-moso.pdf"
titulo: "Adendo de cauda — Kravtsova 2011, páginas 114-141"
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
declaracao_ia: "adendo com assistência de IA sobre leitura das páginas indicadas"
---

# O que a cauda do arquivo entrega

Leitura das pp. 114-141 do arquivo hoje custodiado (141 páginas, sha256 `c3a7e481862f83b5a48337d3e636ce6106a62f003d3eb2bca9b5b16f517b4a2a`, 14.149.526 bytes). Este adendo complementa — não substitui — a ficha `kravtsova-2011-torcao-flexao-moso.md`.

A cauda tem quatro peças: as 26 referências (pp. 114-116), o Anexo A com as características físicas dos três colmos (pp. 117-118), o Anexo B com uma única figura de filtragem de sinal (p. 119) e o Anexo C, 22 páginas de exposição da teoria de Vlasov para hastes de parede delgada (pp. 120-141).

O que muda na leitura da obra é isto: o Anexo A entrega diâmetro externo e espessura de parede de cada colmo — exatamente o dado que faltava para recomputar o momento de inércia que o Capítulo 3 usa no cálculo de G13 (pp. 43-45). E o Anexo C mostra que a fórmula que a obra atribui a Vlasov e efetivamente aplica (p. 44) é uma das expressões do anexo (p. 134), mas **não** é o momento setorial de inércia que o mesmo anexo desenvolve (p. 138). O Anexo B não acrescenta dado geométrico: é uma figura só, "Limpeza dos dados de ruído, utilizando filtro FIR em MatLab (colmo 2, seção fechada, ensaio de torção, ângulo de giro versus tempo)" (p. 119).

Nota de leitura: a camada de texto do PDF perde os símbolos gregos (θ, ξ, η, α, ω, σ, δ) e as expressões C-47 a C-49 saem em branco. As fórmulas transcritas aqui foram lidas na página renderizada e, onde possível, conferidas por aritmética — o que está conferido vem marcado como tal.

## 1. Anexo A — geometria dos três colmos (pp. 117-118)

**Como as tabelas estão impressas.** Cada uma é uma grade de 13 linhas. A coluna da esquerda é uma pilha de rótulo + valor global (o valor cai na linha imediatamente abaixo do rótulo); as colunas da direita trazem as leituras, agrupadas por seção. Transcrição literal da primeira coluna da Tabela A.1, que serve de padrão para as outras duas: "Espessura da parede, mm" com "8,70" abaixo; "Esbeltez diamentral" com "0,8069"; "Razão Dm/ Esp m" com "9,36"; "Distância entre nós,cm" com "31,33"; "Diâmetro ex,mm" com "90,08" (p. 117). Nas Tabelas A.2 e A.3 o mesmo bloco traz, respectivamente, "10,25 / 0,7978 / 8,89 / 21,77 / 101,405" (p. 117) e "9,47 / 0,8011 / 9,06 / 26,12 / 95,225" (p. 118). O cabeçalho de seções aparece impresso na linha do rótulo "Esbeltez diamentral": "No 1 / No 2 / No 3" na Tabela A.1, "No 1 / No 2 / No 3 / No 4" nas Tabelas A.2 e A.3 (pp. 117-118).

**Conferência aritmética (feita nesta revisão, não na obra).** As três razões fecham com as médias impressas, e é isso que fixa a leitura da grade:

- (D − 2t)/D = 72,68/90,08 = **0,8068** para o colmo 1 (impresso 0,8069); 80,905/101,405 = **0,7978** (impresso 0,7978); 76,285/95,225 = **0,8011** (impresso 0,8011).
- (D − t)/t = 81,38/8,70 = **9,354** (impresso 9,36); 91,155/10,25 = **8,893** (impresso 8,89); 85,755/9,47 = **9,055** (impresso 9,06).
- A média das seções 2 e 3 da distância entre nós, (32,2625 + 30,4)/2 = **31,331**, reproduz o global 31,33; nos colmos 2 e 3 o global é a média das seções 2 a 4 — (22,775 + 21,85 + 20,675)/3 = 21,767 (impresso 21,77) e (27,3 + 26,275 + 24,775)/3 = 26,117 (impresso 26,12). Ou seja: o global da distância entre nós exclui sempre a seção No 1, e os blocos de quatro leituras por seção são distâncias entre nós, não esbeltez.

### Tabela A.1 — Características físicas de colmo 1 (p. 117)

Espessura da parede, mm — 4 leituras por linha, média na última coluna:

| linha | leituras | média |
|---|---|---|
| 1 | 8,2 · 8,76 · 8,5 · 8,71 | 8,5425 |
| 2 | 9,26 · 8,93 · 8,83 · 8,4 | 8,855 |

Distância entre nós, cm — 4 leituras por seção, média na linha de baixo:

| seção | leituras | média |
|---|---|---|
| No 1 | 25,35 · 24,6 · 24,7 · 25 | 24,9125 |
| No 2 | 32,25 · 32,4 · 32,2 · 32,2 | 32,2625 |
| No 3 | 30,1 · 30,4 · 30,6 · 30,5 | 30,4 |

Diâmetro externo, mm — 2 leituras por linha, média na última coluna:

| linha | leituras | média |
|---|---|---|
| 1 | 89,87 · 94,62 | 92,245 |
| 2 | 85,81 · 90,02 | 87,915 |

Valores globais (coluna 1): espessura 8,70 mm · esbeltez diametral 0,8069 · razão Dm/Esp m 9,36 · distância entre nós 31,33 cm · diâmetro externo 90,08 mm.

### Tabela A.2 — Características físicas de colmo 2 (p. 117)

Espessura da parede, mm:

| linha | leituras | média |
|---|---|---|
| 1 | 9,46 · 9,1 · 9,14 · 9,61 | 9,3275 |
| 2 | 10,9 · 11,49 · 11,04 · 11,28 | 11,1775 |

Distância entre nós, cm:

| seção | leituras | média |
|---|---|---|
| No 1 | 18,4 · 18,7 · 19,4 · 19 | 18,875 |
| No 2 | 24,1 · 22,7 · 22,6 · 22,7 | 22,775 |
| No 3 | 21,4 · 22,1 · 22 · 21,9 | 21,85 |
| No 4 | 21,1 · 20,5 · 20,5 · 20,6 | 20,675 |

Diâmetro externo, mm:

| linha | leituras | média |
|---|---|---|
| 1 | 100,3 · 109,88 | 105,09 |
| 2 | 93,82 · 101,62 | 97,72 |

Valores globais (coluna 1): espessura 10,25 mm · esbeltez diametral 0,7978 · razão Dm/Esp m 8,89 · distância entre nós 21,77 cm · diâmetro externo 101,405 mm.

### Tabela A.3 — Características físicas de colmo 3 (p. 118)

Espessura da parede, mm:

| linha | leituras | média |
|---|---|---|
| 1 | 9,05 · 9,24 · 8,66 · 8,86 | 8,95 |
| 2 | 10,16 · 9,51 · 10,37 · 9,91 | 9,9875 |

Distância entre nós, cm:

| seção | leituras | média |
|---|---|---|
| No 1 | 16,4 · 16 · 15,8 · 16,4 | 16,15 |
| No 2 | 27,3 · 27,5 · 27,2 · 27,2 | 27,3 |
| No 3 | 26,2 · 26,1 · 26,4 · 26,4 | 26,275 |
| No 4 | 24,5 · 25,2 · 24,8 · 24,6 | 24,775 |

Diâmetro externo, mm:

| linha | leituras | média |
|---|---|---|
| 1 | 93,63 · 102,05 | 97,84 |
| 2 | 90,34 · 94,88 | 92,61 |

Valores globais (coluna 1): espessura 9,47 mm · esbeltez diametral 0,8011 · razão Dm/Esp m 9,06 · distância entre nós 26,12 cm · diâmetro externo 95,225 mm.

Observação de transcrição: na Tabela A.3 a média da primeira linha de espessura está impressa como "8,95", não "8,9525"; é a única média do anexo que aparece arredondada a duas casas.

### O que sai dessas tabelas

Recomputação desta revisão, com as fórmulas da própria obra — seção fechada pela expressão 3-5, "J = π·(r2⁴ − r1⁴)/2", com r2 e r1 raios externo e interno (p. 44); seção aberta pela expressão 3-8, "J = R³·δ(α − sinα·cosα)" com α = 180° (pp. 44-45), R = raio médio da parede = (D − t)/2:

| colmo | D (mm) | t (mm) | R médio (mm) | t/D | J fechada (3-5), mm⁴ | J aberta (3-8, α=π), mm⁴ |
|---|---|---|---|---|---|---|
| 1 | 90,08 | 8,70 | 40,69 | 0,0966 | 3,72 × 10⁶ | 1,84 × 10⁶ |
| 2 | 101,405 | 10,25 | 45,58 | 0,1011 | 6,17 × 10⁶ | 3,05 × 10⁶ |
| 3 | 95,225 | 9,47 | 42,88 | 0,0994 | 4,75 × 10⁶ | 2,35 × 10⁶ |

Três consequências verificáveis:

1. **A hipótese de parede delgada da própria obra fica no limite.** A obra exige "δ/d ≤ 0,1" e "d/l ≤ 0,1" (p. 44, expressões 3-6 e 3-7; idênticas a C-1 e C-2, p. 120). Pelos números do Anexo A, t/D vale 0,0966 / 0,1011 / 0,0994 — o colmo 2 **excede** o critério. E a relação L/d dos corpos de prova "varia entre 9,5 e 10,5" (p. 103), isto é, d/l entre 0,095 e 0,105 — também cruzando o limite.
2. **A passagem de fechada para aberta reduz J a cerca de metade, não a ordens de grandeza.** Pela expressão 3-8 com α = π, J = πR³δ, que é 0,49 do J da expressão 3-5 nos três colmos.
3. **A expressão 3-8 não é a constante de torção de uma seção aberta de parede delgada.** Para o anel fendido, J_t = (1/3)·(2πR)·t³ dá 5,6 × 10⁴ / 1,03 × 10⁵ / 7,6 × 10⁴ mm⁴, isto é, 33 / 30 / 31 vezes menos que o valor de 3-8. O que 3-8 calcula é o momento de inércia de área do arco (ver "O que a obra usa de fato nos cálculos", adiante).

## 2. Anexo C — a teoria que sustenta o ensaio (pp. 120-141)

**O que a obra importa de Vlasov.** Uma única fonte: "[24] VLASOV V. Z. Thin-walled elastic rods..." (p. 116). Todas as dezoito figuras do anexo são creditadas a ela — "Figura C.1 - Exemplos das hastes com paredes delgadas [24]" até "Figura C.18 - O sector k da seção transversal [24]" (pp. 121-140). O aparato importado é o completo da teoria de flexo-torção de hastes de parede delgada: superfície média, geratriz e guia (p. 121); hipótese de perfil indeformável e de distorção nula da superfície média (p. 122); deplanação e bimomento (pp. 122-123); área setorial, centro de torção e centro de flexão (pp. 126-135); e o momento setorial de inércia (pp. 138-141).

O corte de classe está na abertura: "Em mecânica estrutural as esquemas de cálculo principais se dividem em 3 grupos: 1) os corpos sólidos; 2) placas e cascas; 3) hastes e sistema de hastes. Esta última classe inclui hastes com paredes delgadas, que deveriam compor a própria classe devido às várias diferenças entre hastes de seção fechada e de seção aberta" (p. 120). O critério é quantitativo: "t/d ≤ 0,1" (C-1) e "d/l ≤ 0,1" (C-2), "Por exemplo, a espessura t e muito menor do que diâmetro d, e o último e muito menor do que comprimento l" (p. 120).

A justificativa de abandonar Saint-Venant está em duas páginas: "Essa teoria só permite definir as tensões cisalhantes que surgem nas seções transversais da haste... essas tensões que surgem devido à deplanação da seção podem chegar até os valores muitos grandes e não são consideradas na teoria de Saint-Venant" (p. 120); e "em todas as seções as tensões têm a mesma ordem de grandeza" na haste de parede delgada, ao contrário da viga sólida, em que "as tensões só serão significativas em seções próximas a extremidade livre" (p. 123).

**As duas hipóteses geométricas**, literais (p. 122): "1) A haste com seção aberta e paredes finas considere-se a estrutura, cujo perfil é indeformável no plano da seção transversal. 2) A deformação de deslocamento da superfície média, que caracteriza-se pela alteração do ângulo reto entre os eixos coordenados z = const e s = const, considera-se igual a zero."

**A lei das áreas setoriais** (p. 131): o deslocamento longitudinal é u(z,s) = ζ(z) − ξ′(z)·x(s) − η′(z)·y(s) − θ′(z)·ω(s) (C-26), com ω(s) a área setorial dupla. O texto explica a estrutura: "Os três primeiros termos mostram a lei de Bernoulli-Navier... O último termo da expressão define a parte dos deslocamentos que não segue a lei de Bernoulli-Navier e surge como resultado de torção. Este desvio da lei das seções planas chama-se deplanação setorial de seção" (p. 131). Daí ε = ∂u/∂z (C-27) e a deformação ε(z,s) com o termo −θ″(z)·ω(s) (C-28, p. 132).

**Centro de torção** (pp. 125-126): definido como o centro instantâneo de rotação do perfil, com as coordenadas dadas por C-7 e C-8, e a ressalva que interessa à leitura do ensaio: "A posição do centro de torção é diferente do centro da gravidade da seção porque depende de deformação e como conseqüência da carga externa que provoca esta deformação" (p. 126).

**O caso do arco circular — a seção do colmo.** Com R raio do arco, δ espessura e α a metade do ângulo central (p. 133): J_ωBx = R⁴δ(sinα − α·cosα) (C-32, p. 133); J_y = ∫x²dF = R³δ(α − sinα·cosα) (C-39, p. 134); e a posição do centro de flexão a_y = −2R·(sinα − α·cosα)/(α − sinα·cosα) (C-40, p. 134), com a tabela dos valores (p. 135):

| α | 30° | 60° | 90° | 120° | 150° | 180° |
|---|---|---|---|---|---|---|
| a_y | −1,004R | −1,117R | −1,274R | −1,436R | −1,609R | −2R |

E o parágrafo que descreve exatamente o corpo de prova fissurado, literal: "Caso α = 180° o seja no caso do tubo com paredes delgadas fissurado pela geratriz – o centro de flexão encontra-se na distância de um diâmetro D = 2R do centro geométrico O no lado contrário da fissura (figura C.11)" (p. 135). Segue a consequência de projeto: se a carga não passa pelo centro de flexão, "por exemplo, no caso da ação do peso próprio do tubo", o tubo fica "em condições de resistência composta: de flexão (figura C.11) e de torção (figura C.13) ao mesmo tempo" (pp. 135-136).

**Estado de tensões na seção fendida** (p. 137): "na seção transversal do tubo há três pontos nos quais as tensões de torção são iguais a zero. Estes pontos não estão na mesma reta que significa deplanação da seção. As tensões σω assumem os valores máximos (absolutos) nos pontos E e F (sem contar os pontos da fissura)... No ponto da fissura a tensão σω rompe-se por causa de deslocamento livre das extremidades longitudinais."

**O momento setorial de inércia** — o que o anexo realmente desenvolve e a obra não usa: ω = R·(a_y·sinφ + R·φ) (C-41, p. 138); J_ω = ∫ω²dF (C-42, p. 138; repetida como C-49, p. 139); a integral fechada em C-43 (p. 138) e, para α = π, C-44 (p. 138). A camada de texto do PDF devolve C-44 quebrada; o coeficiente confere com a integral: com ω = R²(φ − 2·sinφ) e dF = R·δ·dφ, J_ω = R⁵δ·∫(φ − 2sinφ)²dφ entre −π e π = 8,104·R⁵·δ, isto é, J_ω = (2/3)·π·R⁵·δ·(π² − 6) — conferido numericamente nesta revisão. O momento setorial estático da parte cortada vem em C-45 e C-46, "S_ω = R³δ(2cosφ + φ²/2 − 2,93)" (pp. 138-139), com a leitura de que "as tensões tangenciais proporcionais a S_ω, assumem os valores máximos nos dois pontos da seção transversal" (p. 139). As expressões gerais do centro de torção e de J_ω são C-47, C-48 e C-49 (p. 139), e a generalização para espessura variável por setores é C-50 a C-53 (pp. 140-141).

**O que a obra usa de fato nos cálculos.** Pouco, e é verificável página a página. A formulação do Capítulo 3 (pp. 43-45) usa:

- G13 = S·L/J (3-3) e, quando J varia ao longo do comprimento, "G13 = S·(L1/J1 + L2/J2)" (3-4, p. 43) — com J "momento polar da inércia da seção transversal" (p. 43);
- para a seção fechada, J = π·(r2⁴ − r1⁴)/2 (3-5, p. 44);
- para a seção aberta, uma única fórmula, creditada a Vlasov: "Segundo Vlasov (expressão 3-8) a fórmula para cálculo de momento de inércia é a seguinte: J = R³·δ(α − sinα·cosα)" (p. 44), com "R - raio médio da seção, δ - espessura da parede, α – 1/2 do ângulo de curvatura da haste" (p. 44) e "No caso deste trabalho α é igual a 180 graus" (p. 45).

Essa expressão 3-8 é, termo a termo, a expressão **C-39** do Anexo C (p. 134) — onde ela é J_y = ∫x²dF, o momento de inércia de área do arco em relação ao eixo de simetria, não o momento setorial de inércia. Com α = π, 3-8 dá J = πR³δ, que é metade do momento polar geométrico do anel (2πR³δ): é um momento de inércia de área (L⁴), coerente em dimensão com o J que G = TL/(Jθ) pede, mas não é a constante de torção de uma seção aberta de parede delgada, J_t = (1/3)·(2πR)·δ³, ~30 vezes menor (números da seção 1). E J_ω (C-44, p. 138) é outra grandeza ainda — momento setorial, R⁵δ — que a obra enuncia e nunca calcula. Três grandezas distintas; uma só entra no cálculo.

**O que o anexo enuncia e não usa.** Nada do aparato setorial aparece no Capítulo 4: a palavra "setorial" não ocorre no corpo do trabalho (só em pp. 131-141 e na lista de figuras, p. 15), e "bimomento" ocorre uma única vez, na definição (p. 123). Em concreto, ficam sem aplicação aos três colmos: o centro de torção e o centro de flexão (C-47/C-48, p. 139; Tabela C.1, p. 135); o momento setorial de inércia J_ω (C-43/C-44, p. 138; C-49, p. 139); o momento setorial estático S_ω e o diagrama de tensões tangenciais (C-46, p. 139; Figura C.16); a tensão σω e o bimomento (pp. 123, 137); e a generalização para espessura variável (C-50 a C-53, pp. 140-141), que é justamente a que descreveria um colmo com parede não uniforme.

## 3. Referências que agora se podem verificar (pp. 114-116)

São 26 entradas numeradas. As seis que sustentam a torção e a hipótese de seção aberta, com o dado completo como impresso:

1. **[24]** "VLASOV V. Z. Thin-walled elastic rods. The principles of formation of a general technical theory of shells, v. 2, Publishing of USSR Academy of Sciences. Título original: Тонкостенные упругие стержни. Принципы построения общей технической теории оболочек, 1963." (p. 116) — fonte de todo o Anexo C.
2. **[26]** "MELLO E SOUZA, J. Torção de Perfis Abertos, PUC-Rio e Usiminas, 1975." (p. 116) — é a esta referência, e não a Vlasov, que a obra atribui a citação do princípio de Saint-Venant (p. 123).
3. **[23]** "TIMOSHENKO S. P. Resistência dos materiais, v.1 , Livros técnicos e científicos editora S.A., 1979." (p. 116) — base da fórmula de G13 (p. 43: "De acordo com Timoshenko [23]").
4. **[17]** "MARTINEZ, D. Determinación de valores característicos de resistencia a tensión y torsión en Guadua Angustifolia Kunth. Trabalho de graduação, Universidad Nacional de Colombia, Bogotá, 2009." (p. 115) — único trabalho de torção de bambu citado; o valor dele (712 MPa) é comparado ao G13 medido (p. 91).
5. **[25]** "FELLMOSER, P; BLASS H. J. Influence of Rolling Shear Modulus on Strength and Stiffness of Structural Bonded Timber Elements. International Council for Research and Innovation in Building and Construction, CIB-W18/37-6-5, August, 2004." (p. 116) — usado na discussão de deflexão por cisalhamento (p. 103), o mesmo G que entra na torção.
6. **[13]** "GHAVAMI, K.; MARINHO, A. Propriedades físicas e mecânicas do colmo inteiro do bambu da espécie Guadua angustifólia. Revista Brasileira de Engenharia Agrícola e Ambiental, v.9, p. 107-114, 2005." (p. 115) — par direto do dado do Anexo A, noutra espécie.

Duas notas de verificabilidade: a entrada [24] não traz cidade nem editora, e a [26] não traz série ou local — são as duas que mais faltam para quem for conferir a fonte primária da teoria. A numeração das referências no texto é por colchete e confere com esta lista em todos os casos checados (pp. 43, 44, 103, 120-141).

## 4. O que continua ausente

1. **G13 por ponto e por ensaio.** A obra diz que calculou "para cada ponto e cada ensaio" e que "a discrepância dos valores encontrados foi muito grande, por isso estes dados não foram constados no presente trabalho" (p. 91). Fica só a Tabela 4.5, com um valor por colmo (1242,2 / 1117,5 / 1252 MPa, e 980,8 MPa no segundo ensaio do colmo 2, p. 90).
2. **Nenhuma tabela de J.** O momento de inércia nunca é tabulado por ensaio nem por estágio de fissura; só existe como fórmula (pp. 44-45). Sem o Anexo A, G13 não é recomputável — e mesmo com ele só se recomputa com os valores globais (ver item 4).
3. **Geometria da fissura não medida.** Os quatro estágios são descritos qualitativamente — "fissurado 1 – colmo fissurado no meio entre as diafragmas... fissurado 2 – a fissura foi prolongada até a próxima diafragma... fissurado 3 e fissurado 4 ( prolongação das fissuras até o colmo inteiro fique fissurado)" (p. 51). Não há abertura de fissura em mm, comprimento de fissura medido, nem posição do plano da fissura.
4. **D e t não são dados na mesma seção.** O diâmetro sai de duas linhas de duas leituras e a espessura de duas linhas de quatro leituras, sem rótulo de estação; não há como parear D e t num mesmo anel, nem acompanhar a conicidade. Recomputa-se J com as médias globais, apenas.
5. **Posição dos nós ao longo do comprimento.** O Anexo A dá distância média entre nós por seção (de 16,15 a 32,2625 cm nos três colmos), não a cota de cada nó; logo não se localiza a fissura em relação a diafragma nenhum.
6. **Umidade, massa específica e teor de água por corpo de prova.** Não há tabela; a umidade aparece só como explicação geral da fissuração ("Com perda da sua umidade variacional se fissuram inicialmente entre dois nós", p. 33).
7. **O aparato setorial nunca é aplicado aos colmos.** Não existe, em nenhuma página, um J_ω numérico, uma posição de centro de flexão em mm, ou um diagrama de σω para os três colmos: o Anexo C fecha com as expressões gerais (C-52, C-53, p. 141) e a obra termina sem usá-las. Quem quiser o centro de flexão a D = 2R do centro (p. 135) tem de calculá-lo — e para isso tem agora D e t do Anexo A.

Inventário: 3 tabelas do Anexo A transcritas (103 valores nas grades + 15 valores globais = 118 valores numéricos), 6 referências destacadas de 26, 18 figuras do Anexo C creditadas a [24].
