---
tipo_documental: instrumento-de-pesquisa
titulo: "Leitura integral delegada — C5_conexao.md (Siqueira 2025)"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
identificador: "insumo de leitura da ficha siqueira-2025-vigas-blc-bioconcreto"
declaracao_ia: "relatorio produzido por leitor delegado; cada numero foi reconferido por mim contra o PDF antes de entrar na ficha"
---

# C5 — Conexão BLC–bioconcreto (push-out) e definição da geometria da viga pelo modelo numérico

**Obra:** SIQUEIRA, Thaís Pinto Lôbo. *Desenvolvimento de vigas compósitas de bambu laminado colado–bioconcreto de bambu: experimentação e modelagem*. Tese (Doutorado) — COPPE/UFRJ, novembro de 2025. 236 p.
**Faixa lida:** páginas 141–166 do PDF (tese p. 114–139), integralmente.
**Deslocamento de numeração:** PDF p. N = tese p. N−27 (confirmado em todas as páginas da faixa; ex.: PDF p. 168 traz "141").
**Atenção de escopo:** a faixa pedida (141–166) **não contém** o push-out. Ela corresponde ao fim do cap. 4 (flexão 3 pontos dos BCBs e otimização de dosagem), ao cap. 5 inteiro (ripas e BLC) e ao início do cap. 6 (p. 141–142 da tese). O push-out está em **PDF p. 168–192 (tese p. 141–165)**; foram lidas essas páginas também (mais PDF p. 206–207) para cumprir o que o briefing pede. Cada item abaixo indica a sua localização real.

---

## 1. Objeto

**1.1 Objeto da faixa 141–166 (o que realmente está lá).**
- Tese p. 114–120 (PDF 141–147): ensaio de tração na flexão 3 pontos dos bioconcretos de bambu (BCB-15, -20, -25, -30), parâmetros do Model Code 2010 (fctm,fl, fctm, resistências residuais, energia de fratura), relação CMOD–flecha e modos de ruptura.
- Tese p. 121–123 (PDF 148–150): otimização de dosagem do BCB-15 (variação de a/mc e areia/mc) e conclusões do capítulo 4.
- Tese p. 124–130 (PDF 151–157): cap. 5 — ripas de *Phyllostachys edulis*, caracterização física, tração direta das ripas, produção do BLC (PVA Cascorez Normal e Extra, 250 g/m², 1,6 MPa, 72 h a frio), flexão 3 pontos para escolha da resina, tração direta de peças de BLC com 2 e 3 ripas.
- Tese p. 131–139 (PDF 158–166): resultados do BLC e conclusões do cap. 5.
- Tese p. 141–142 (PDF 168–169): **início do cap. 6** — programa experimental das vigas mistas e abertura da seção 6.1.1 (push-out).

**1.2 Objeto efetivo do push-out (tese p. 141–165; PDF 168–192).**
Caracterizar mecanicamente duas configurações de conexão entre bambu laminado colado (BLC) e bioconcreto BCB-15, compará-las e gerar os parâmetros constitutivos da interface para o modelo numérico em MATLAB; em seguida, usar o modelo (previamente validado com dados da literatura) para escolher geometria da seção e espaçamento dos conectores da viga mista.

Formulação do autor (tese p. 141, PDF 168): o push-out é "técnica indicada para avaliação de conectores em sistemas mistos", e a etapa "permitiu não apenas comparar configurações construtivas, mas também gerar os parâmetros constitutivos necessários à modelagem numérica".

---

## 2. Métodos

### 2.1 (a) As duas configurações comparadas — geometria, parafuso, entalhe, nº de corpos de prova

| Item | Configuração 1: simplesmente parafusada | Configuração 2: entalhe + parafuso | Fonte |
|---|---|---|---|
| Parafuso | Aço carbono, comprimento total **7,6 cm**, **7,0 cm rosqueado**, diâmetro **5,5 mm**, acabamento **zincado** | mesmo parafuso (idêntico) | tese p. 141–142 (PDF 168–169), Fig. 6-1 |
| Inserção | perpendicular (90°) à face do BLC | 90° em relação à peça, no **centro** do entalhe | tese p. 142 (PDF 169) |
| Profundidade de penetração | **3,2 cm no BLC** e **4,4 cm no bioconcreto** | não declarada para o entalhe+parafuso | tese p. 142 (PDF 169) |
| Entalhe | não há | comprimento **2 cm**, profundidade **1 cm**, largura **igual à do BLC** | tese p. 142 (PDF 169) |
| Corpo de prova | seção central de BLC + duas seções laterais de BCB-15; as três com **200 mm de altura, 80 mm de largura e 40 mm de espessura**; BLC deslocado **50 mm** na face superior | idem | tese p. 142 (PDF 169), Fig. 6-2a |
| Nº de conexões por CP | **4**, simétricas, duas de cada lado, **espaçamento de 5 cm** entre elas | idem | tese p. 142 (PDF 169), Fig. 6-2b,c |
| Nº de corpos de prova | **4 preliminares** (para Fest) + **4 ensaios** de caracterização = 8 | **4 preliminares** + **4 ensaios** = 8 | tese p. 144 (PDF 171) |

Sobre o nº de corpos de prova, literal (tese p. 144; PDF 171): "foram realizados quatro ensaios preliminares, para cada tipo de conexão estudada, para que fosse possível definir a Fest. Com base nesses valores, foram conduzidos mais quatro ensaios por configuração, de acordo com as recomendações normativas para a caracterização mecânica das conexões."

**Observação de fidelidade (não supressão):** a tese diz "Cada corpo de prova continha quatro conexões" e, algumas linhas adiante, "a divisão da carga máxima total resistida pelo corpo de prova pelo número de conectores testados" (tese p. 160; PDF 187). Se o número de conectores mobilizados no cálculo é 4 ou 2 (o patamar inferior do push-out costuma mobilizar apenas uma linha), **não é declarado** nesta faixa. A coluna "Fmáx/4" da Tabela 6-2 é a única evidência do divisor 4.

Inconsistência tipográfica interna, relevante para auditoria: na tese p. 142 (PDF 169) a referência à figura do parafuso aparece como **(Figura 7-3)**, quando a legenda da mesma página é **Figura 6-1**.

### 2.2 (b) Norma e protocolo do push-out

- **Norma:** **EN 26891** (a legenda da Fig. 6-3 cita "EN 26891:1997") — tese p. 143 (PDF 170).
- **Protocolo (não monotônico puro; é cíclico em dois patamares antes do ramo até a falha)**, literal (tese p. 143; PDF 170): carga aplicada até **40% da carga máxima estimada (Fest)**, mantida por **30 s**; reduzida a **10% de Fest**, mantida por mais **30 s**; depois "o carregamento é retomado de forma contínua até a falha do corpo de prova ou até que seja atingido o deslizamento máximo de 15 mm".
- **Velocidade de carregamento:** **0,2 mm/min** (tese p. 143; PDF 170).
- **Definição de Fest:** por conhecimento prévio, cálculos ou ensaios preliminares (exigência da norma, tese p. 143; PDF 170), resolvida com os 4 ensaios preliminares por configuração.
- **Fest obtidas** (tese p. 159; PDF 186): parafusada **24,51 kN** (CV **12,25%**); entalhe+parafuso **31,88 kN** (CV **6,17%**).
- **Extensão além da norma:** os ensaios foram levados além de 15 mm "para observar o modo de falha", mas "todos os dados quantitativos considerados para análise foram avaliados exclusivamente até o deslizamento de 15 mm" (tese p. 160; PDF 187).
- **Equipamento e instrumentação:** prensa Shimadzu AGX, **100 kN**; **dois LVDTs** em lados opostos para o deslizamento relativo (tese p. 144; PDF 171, Fig. 6-4).
- **Parâmetros extraídos** (segundo Van et al., 2020; tese p. 160; PDF 187): carga máxima do CP; carga máxima por conector; deslizamento na carga máxima; rigidezes **Ks0,4, Ks0,6, Ks0,8** calculadas a 0,4Fmáx, 0,6Fmáx e 0,8Fmáx; **Sy** = deslizamento a 0,8Fmáx na **subida** e **Su** = deslizamento a 0,8Fmáx na **descida**; **ductilidade D = Su/Sy**.

---

## 3. Resultados numéricos

### 3.1 (c) Tabela 6-2 — caracterização das conexões (fonte única: **tese p. 161 / PDF 188**)

Coeficiente de variação em % entre parênteses, conforme a própria tabela. Valores copiados sem arredondamento.

| Parâmetro | Parafusada | Entalhe + Parafuso | Unidade | Página |
|---|---|---|---|---|
| Fmáx | **24,20 (6,57)** | **32,03 (6,45)** | kN | tese 161 / PDF 188 |
| Fmáx/4 | **6,05 (6,57)** | **8,01 (6,45)** | kN | tese 161 / PDF 188 |
| Slip em Fmáx | **9,91 (12,28)** | **5,05 (51,53)** | mm | tese 161 / PDF 188 |
| Ks0,4 | **10,64 (43,89)** | **61,25 (24,47)** | kN/mm | tese 161 / PDF 188 |
| Ks0,6 | **6,60 (29,85)** | **47,48 (20,41)** | kN/mm | tese 161 / PDF 188 |
| Ks0,8 | **4,24 (19,99)** | **40,97 (20,03)** | kN/mm | tese 161 / PDF 188 |
| Sy | **4,73 (25,34)** | **0,64 (19,25)** | mm | tese 161 / PDF 188 |
| Su | **17,97 (15,48)** | **17,32 (30,83)** | mm | tese 161 / PDF 188 |
| D (Su/Sy) | **4,07 (40,40)** | **27,46 (33,51)** | — | tese 161 / PDF 188 |

**Sobre a "carga de escoamento":** a tese **não** reporta carga de escoamento em kN para as conexões. O análogo normativo usado é **Sy** (deslizamento a 0,8Fmáx na subida, em mm) — não é carga. Carga de escoamento: **não confirmado** nesta faixa (assim como em todo o cap. 6 consultado).

**Sobre desvio-padrão:** a tese publica **coeficiente de variação (%)**, não desvio-padrão absoluto. Desvio em kN/mm, kN ou mm para as conexões: **não confirmado**.

### 3.2 Comparações relativas afirmadas no texto (tese p. 162–163; PDF 189–190)

| Afirmação | Valor | Página |
|---|---|---|
| Aumento de Fmáx do entalhe+parafuso sobre a parafusada | **32%** (texto); 32,03 vs 24,20 kN | tese 162 / PDF 189 |
| Redução do slip em Fmáx | **aproximadamente 49%** (5,05 vs 9,91 mm) | tese 162 / PDF 189 |
| Rigidez a 0,4Fmáx: entalhe vs parafusada | **61,25 vs 10,64 kN/mm** | tese 162 / PDF 189 |
| Ganho de referência na literatura (Wang et al., 2021) | "aumentos de até 3,5 vezes na rigidez" | tese 162 / PDF 189 |
| Ganho em estudo de referência (Cvetković et al., 2023) | "aproximadamente 5%" | tese 162 / PDF 189 |
| Ductilidade | **27,46** (entalhe+parafuso) vs **4,07** (parafusada) | tese 162–163 / PDF 189–190 |
| Fest preliminar | 24,51 kN (CV 12,25%) vs 31,88 kN (CV 6,17%) | tese 159 / PDF 186 |

Os percentuais (32%, 49%) são afirmações do autor; não recalculei nem corrigi. Nota aritmética de auditoria: 32,03/24,20 − 1 = 32,4% e (9,91−5,05)/9,91 = 49,0% — compatíveis com o texto.

### 3.3 (f) Modelo numérico — parâmetros de conexão e espaçamento

**Lei constitutiva da interface** (tese p. 148–149; PDF 175–176, Eq. 23): **trilinear tensão × deslizamento**, com cinco parâmetros — rigidez elástica inicial **kel**, deslizamento no limite elástico **sel**, tensão de cisalhamento máxima **τmax**, deslizamento no pico **sp** e deslizamento último **su**. Para conexões frágeis "como entalhes, considera-se **su = sel**".

**Tabela 6-5 — Valores representativos do comportamento da conexão entalhe + parafuso** (fonte: **tese p. 180 / PDF 207**):

| Dados de entrada | Espaçamento 275 mm | Espaçamento 250 mm |
|---|---|---|
| Deformação última (mm/mm) | **13** | **13** |
| Τmáx | **0,71** | **1,42** |

Observações de fidelidade sobre esta tabela:
- A unidade de **Τmáx não é declarada** na tabela nem no texto adjacente → unidade **não confirmada** (por coerência com a Eq. 23 seria tensão de cisalhamento por unidade de comprimento de interface, mas a tese não o escreve).
- O rótulo diz "Deformação última (mm/mm)" e o valor é **13** — numérico incompatível com a unidade impressa; a tese não explica. Registro literal, sem correção.
- A Tabela 6-5 **não traz kel, sel nem sp**. Valores de **kel** usados no modelo: **não confirmados** em nenhuma página consultada (168–192, 205–207).
- O texto diz que os parâmetros foram "definidos a partir dos valores experimentais obtidos nos ensaios de push-out, porém **ajustados** para atender a lei constitutiva adotada no modelo" (tese p. 180; PDF 207) — ou seja, o modelo **não** usa diretamente a rigidez medida a 0,4Fmáx (61,25 kN/mm) como kel.

**Como o espaçamento foi definido** (tese p. 152–153; PDF 179–180):
- Vão livre fixado em **1300 mm** em todas as análises.
- Sete simulações representativas (Tabela 6-1, p. 153 / PDF 180), com espaçamentos de conectores de **150, 200 ou 250 mm** e Fmáx de 32 a 136 kN:

| | Sim. 01 | Sim. 02 | Sim. 03 | Sim. 04 | Sim. 05 | Sim. 06 | Sim. 07 |
|---|---|---|---|---|---|---|---|
| Largura bioconcreto (mm) | 100 | 135 | 90 | 90 | 90 | 100 | **110** |
| Altura bioconcreto (mm) | 40 | 50 | 50 | 50 | 50 | 50 | **60** |
| Largura BLC (mm) | 40 | 40 | 40 | 40 | 90 | 50 | **50** |
| Altura BLC (mm) | 70 | 60 | 65 | 65 | 40 | 100 | **70** |
| Espaçamento conexões (mm) | 200 | 200 | 200 | 150 | 200 | 250 | **250** |
| Fmáx (kN) | 58 | 90 | 90 | 71 | 32 | 107 | **136** |

A Simulação 07 foi adotada: Fmáx de **136 kN** com **menor consumo de materiais** (tese p. 153; PDF 180). Resultado: **seção T** — bioconcreto 110 × 60 mm sobre BLC 50 × 70 mm, conectores a cada **250 mm**, vão livre 1,30 m, comprimento total 1,50 m (tese p. 165–166; PDF 192–193). O comprimento de 1,50 m foi limitado pela prensa de colagem (tese p. 165; PDF 192).

**Tratamento do conector de extremidade no modelo** (tese p. 180; PDF 207): como o modelo só considera o trecho entre apoios, o primeiro conector tem influência de 150 mm (apoio→eixo) + 125 mm (meio espaçamento) = **275 mm**, contra **125 mm** de cada lado para os intermediários — daí as duas colunas da Tabela 6-5 (275 mm e 250 mm).

**Validação do modelo ajustado** (tese p. 180; PDF 207): carga máxima experimental média **19,23 kN** vs modelo **20,0 kN**; flecha máxima **48,80 mm** experimental vs **48,52 mm** numérica; rigidez inicial **1,96 kN/mm** experimental vs **1,72 kN/mm** numérica.

---

## 4. Trechos literais

1. > "Para ambas as configurações foi empregado o mesmo parafuso de aço carbono, que apresenta comprimento total de 7,6 cm, sendo 7,0 cm rosqueado e diâmetro de 5,5 mm com acabamento superficial zincado" — tese p. 141–142 (PDF 168–169).

2. > "Na conexão simplesmente parafusada, os parafusos foram inseridos perpendicularmente (90°) à face do BLC, com profundidade de penetração de 3,2 cm no bambu laminado colado e 4,4 cm no bioconcreto. Por sua vez, a conexão entalhe + parafuso consistiu em um entalhe com 2 cm de comprimento, 1 cm de profundidade e largura igual à do BLC, no centro do qual foi inserido um parafuso também a 90° em relação à peça." — tese p. 142 (PDF 169).

3. > "Segundo a norma EN 26891, o carregamento no ensaio de push-out deve seguir um procedimento específico, ilustrado na Figura 6-3. Neste procedimento, inicialmente a carga é aplicada até 40% da carga máxima estimada (Fest), sendo mantida por 30 segundos." — tese p. 143 (PDF 170).

4. > "Após essa etapa, o carregamento é retomado de forma contínua até a falha do corpo de prova ou até que seja atingido o deslizamento máximo de 15 mm. A velocidade de carregamento adotada nos ensaios foi de 0,2 mm/min." — tese p. 143 (PDF 170).

5. > "A carga máxima suportada pela conexão entalhe + parafuso foi de 32,03 kN, representando um aumento de 32% em relação à conexão parafusada (24,20 kN)." — tese p. 162 (PDF 189).

6. > "A rigidez da conexão entalhe + parafuso, medida a 0,4Fmáx, foi de 61,25 kN/mm, em contraste com 10,64 kN/mm para a conexão parafusada." — tese p. 162 (PDF 189).

7. > "O modo de fratura predominante nas conexões do tipo entalhe + parafuso foi do tipo cisalhamento do concreto (Concrete Shear Failure - CSF), caracterizado pelo cisalhamento do BCB na região de contato com o entalhe" — tese p. 163 (PDF 190).

8. > "Observou-se, em vez disso, uma deformação plástica significativa nos parafusos, tanto na camada de bioconcreto quanto na seção de bambu laminado colado, evidenciada pela rotação dos conectores, que originalmente estavam posicionados perpendicularmente à face do BLC" — tese p. 164 (PDF 191).

9. **Frase de escolha final** — > "Portanto, com os dados de rigidez, resistência e ductilidade obtidos, o sistema entalhe + parafuso demonstrou desempenho mecânico superior. Em função desse desempenho, esse tipo de conexão foi escolhido para ser adotada nas vigas mistas da presente pesquisa, maximizando a eficiência da interface entre o bambu laminado colado e o bioconcreto." — tese p. 165 (PDF 192).

10. > "O modelo indicou como ideal um espaçamento entre conectores de 250 mm, distribuídos ao longo do vão (Figura 6-21)." — tese p. 166 (PDF 193).

11. > "Essa redução evidencia maior eficiência na transmissão de esforços e está alinhada com os resultados obtidos por Jiang e Crocetti (2019), que também observaram menor deslizamento em sistemas com entalhes em sistemas de vigas mistas CLT-concreto." — tese p. 162 (PDF 189).

12. > "Embora a norma EN 26891 recomende a interrupção dos ensaios ao atingir um deslizamento relativo de 15 mm entre os componentes da conexão, os testes foram estendidos além desse limite com o objetivo de observar o modo de falha das conexões. No entanto, todos os dados quantitativos considerados para análise foram avaliados exclusivamente até o deslizamento de 15 mm" — tese p. 160 (PDF 187).

*(12 trechos; mínimo pedido: 8.)*

---

## 5. Conclusões

**(e) Por que o entalhe + parafuso venceu, nas palavras do próprio autor** — a justificativa é **composta**, não uma única frase:

- **Rigidez inicial:** as conexões entalhadas "apresentaram maior rigidez inicial, evidenciada pela inclinação mais acentuada das curvas no início do carregamento, o que indica maior eficiência na restrição ao deslizamento relativo entre o BLC e o bioconcreto" (tese p. 162; PDF 189).
- **Mecanismo contrastante:** o comportamento "está de acordo com os mecanismos de transferência de carga apresentados por Dias (2005) por e Zhang et al. (2021), ao contrário das conexões apenas parafusadas, que **dependem da resistência à extração do conector**" (tese p. 162; PDF 189).
- **Ductilidade pela definição da norma:** a diferença é atribuída "à elevada rigidez inicial das conexões entalhe + parafuso (**Sy reduzido**) e à sua capacidade de manter resistência mesmo após o pico de carga, resultando em maiores valores de **Su**" (tese p. 162–163; PDF 189–190). Nas parafusadas, "a menor diferença entre Su e Sy resulta em menor ductilidade segundo essa definição formal da norma" (tese p. 163; PDF 190).
- **Síntese:** "com os dados de rigidez, resistência e ductilidade obtidos, o sistema entalhe + parafuso demonstrou desempenho mecânico superior" (tese p. 165; PDF 192).
- **Conclusão geral da tese:** "O sistema de conexão entalhe + parafuso mostrou-se mais eficiente do que a conexão apenas parafusada, garantindo maior resistência, rigidez e ductilidade" (tese p. 190; PDF 217 — fora da faixa, citado como fechamento).

**Nuance importante:** a ductilidade D = Su/Sy de 27,46 é inflada pela definição (Su medido em deslizamento de 17,32 mm, próximo do corte em 15 mm — valor que excede o próprio limite de 15 mm declarado como critério de análise, tese p. 160–161; PDF 187–188). O autor não discute essa tensão entre o critério de 15 mm e o Su de 17,32 mm (entalhe) e 17,97 mm (parafusada).

---

## 6. Limites declarados

- **Modelo constitutivo:** "o bioconcreto utilizado apresenta maior deformabilidade em comparação aos concretos convencionais, o que não é integralmente capturado pela lei constitutiva incorporada no modelo"; o BLC teve "comportamento linear até a ruptura frágil, sem fase significativa de plastificação, o que difere da idealização elasto-plástica adotada" (tese p. 145; PDF 172).
- **Repetido e reforçado:** "o bioconcreto apresentou maior deformabilidade do que a prevista pela lei de Saenz, e o BLC mostrou ruptura frágil após regime linear, sem fase plástica significativa. Tais limitações devem ser consideradas na análise dos resultados numéricos" (tese p. 147; PDF 174).
- **Saenz mantida por inércia do código:** "Embora a curva de Saenz não represente de forma ideal o comportamento específico dos bioconcretos de bambu, optou-se por mantê-la, uma vez que estava integrada ao modelo previamente desenvolvido" (tese p. 148; PDF 175).
- **Concreto à tração:** assumido frágil, com ft = **10%** da resistência à compressão (tese p. 148; PDF 175) — premissa, não medida.
- **Escopo do ajuste do BLC:** "os resultados [de tração] foram restritos a peças com até três ripas coladas, enquanto as vigas mistas produzidas neste estudo continham três camadas de treze ripas" (tese p. 179; PDF 206) — com redução admitida de **25% no módulo** e **58% na deformação última**.
- **Validação do modelo:** feita "com base em estudos experimentais disponíveis na literatura" (tese p. 151; PDF 178), isto é, antes das vigas deste estudo.
- **Limite de transporte de resultados (push-out → viga):** conectores do push-out com espaçamento de 5 cm em CP de 200×80×40 mm; na viga, 250 mm entre conexões em seção T 110×60 / 50×70 mm — geometrias distintas, e a tese não quantifica o efeito dessa diferença sobre τmax.
- **Dados quantitativos do push-out truncados em 15 mm** por adesão à norma, embora os ensaios tenham ido além (tese p. 160; PDF 187).

## 7. O que não mede

- **Carga de escoamento** das conexões: não medida/reportada (só Sy e Su em deslocamento).
- **Desvio-padrão absoluto** de qualquer parâmetro de conexão: só CV (%).
- **kel, sel, sp** efetivamente usados no modelo: não tabelados nesta faixa (só τmax e "deformação última" na Tabela 6-5).
- **Unidade de Τmáx** na Tabela 6-5: não declarada.
- **Profundidade de penetração do parafuso** na configuração entalhe+parafuso: não declarada (só para a parafusada: 3,2 cm BLC / 4,4 cm BCB).
- **Resistência/rigidez do parafuso isolado** (aço carbono 5,5 mm): não ensaiada; a ruptura do parafuso é descrita qualitativamente.
- **Aderência/resistência de interface por aderência** (sem conector): não ensaiada em push-out.
- **Nº de conectores efetivamente mobilizados** no cálculo de Fmáx/4: não declarado.
- **Efeito do espaçamento de 50 mm (push-out) vs 250 mm (viga)** sobre o desempenho da conexão: não avaliado experimentalmente.
- **Fluência, fadiga, durabilidade, umidade cíclica** das conexões: fora do escopo.
- **A taxa de 0,2 mm/min** é declarada, mas a tese não reporta sensibilidade da resposta à velocidade.

---

### Anexo — mapa das páginas lidas

| PDF | Tese | Conteúdo |
|---|---|---|
| 141–147 | 114–120 | Flexão 3 pontos dos BCBs; Tabela 4-7; CMOD×flecha |
| 148–150 | 121–123 | Otimização do BCB-15 (Tabela 4-8); conclusões cap. 4 |
| 151–157 | 124–130 | Ripas, BLC, resinas, metodologia |
| 158–166 | 131–139 | Resultados BLC (Tabelas 5-1 a 5-4); conclusões cap. 5 |
| 168–171 | 141–144 | **Push-out: configurações, geometria, EN 26891, protocolo, Fest** |
| 179–180 | 152–153 | Simulações (proporções e Tabela 6-1) |
| 186–192 | 159–165 | **Fest, Tabela 6-2, discussão, modos de ruptura, escolha** |
| 192–193 | 165–166 | Geometria final (T, 110×60 / 50×70; 250 mm) |
| 206–207 | 179–180 | **Tabela 6-4 (BLC 2900 MPa, εu 0,0052), Tabela 6-5 (τmax), validação** |
| 217 | 190 | Conclusão geral sobre a conexão |
