---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Parecer Teco — versão 6 do estado da arte estrutural (rodada 2, pós-acatamento, esforço high)"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
auditor: "Teco (codex exec, gpt-6-luna, esforço high)"
data_auditoria: 2026-12-17
responsavel_curadoria: Fabio Takwara
fonte_primaria: "ESTADO_DA_ARTE_ESTRUTURAL_V6.md pós-acatamento da rodada 1; 88 fichas; 72 textos extraídos Advances"
---

# PARECER TECO — v6 do estado da arte (rodada 2, pós-acatamento)
AUDITORIA: ESTADO_DA_ARTE_ESTRUTURAL_V6.md, pós-acatamento da rodada 1  
MODELO: gpt-6-luna (esforço high)  
DATA: 2026-12-17

## Veredito
VEREDITO: REPROVADO

A nova redação corrigiu a maior parte dos seis achados, mas atribui ao painel resultados de compressão dos anéis de bambu — erro de sujeito que altera a conclusão sobre durabilidade.

## Verificação dos reparos (A01–A06)

| # | Reparo fecha? | Defeito novo? | Observação |
|---|---|---|---|
| A01 | Sim, na aritmética | Não identificado | 54 linhas → 53 obras distintas; 53 − 5 já fichadas = 48. O manifesto lista cinco DOI/fichas em `duplicidades_evitadas`, incluindo Fabiani 2023. A lista bruta de triagem não está neste material, então não pude reconstituir de forma independente as 54 linhas nem a ocorrência dupla. |
| A02 | Sim | Não | 52 + 48 = 100 obras com marca de fidelidade; as categorias declaradas somam 52 e 48, respectivamente. As duas externas não custodiadas estão separadas. |
| A03 | Sim | Não | “Comparações pontuais entre espécies, não transferência entre elas” é compatível com Rivera-Segura (comparação no mesmo sítio, p. 6 e 8) e Vasconcelos (vigas de três espécies, pp. 7, 11–12): comparação não valida transferência de valores. |
| A04 | Sim | Não | “Densidade” com g/cm³ nomeia corretamente a grandeza. A fonte de Sarmah usa *densities* e esses valores em g cm⁻³ (pp. 4–5). |
| A05 | Sim, quanto ao escopo | Sim, menor | “Dentro deste corpus” corrige a sugestão de lacuna global. A frase acrescenta que Vengala & Rao relata ensaio em escala real, mas a referência está marcada como resumo lido, sem fonte custodiada nem página indicada. Ver B03. |
| A06 | Parcialmente | Não identificado | A remoção do bloco de histórico da auditoria e das expressões algébricas torna a prosa mais acessível. Ainda aparecem “marca de fidelidade” e “verificação de fidelidade” na nota de leitura; ver B04. |

## Achados (novos)

### B01 — Compressão dos anéis atribuída ao painel-sanduíche
- Gravidade: maior
- Tipo: SUJEITO
- Onde: “Indústria, processo e obra construída: o que o lote novo mede” e “O que o lote novo acrescenta à lacuna de durabilidade”.
- O texto diz: “Painéis-sanduíche [...] caem de 5,7 GPa / 76,0 MPa para 2,8 GPa / 29,1 MPa após 30 dias” e depois que “o painel [...] perde até 78 % da rigidez e da resistência”.
- A ficha diz: Os valores 5,7 GPa / 76,0 MPa e 2,8 GPa / 29,1 MPa são propriedades de **compressão dos anéis de bambu**, não do painel (Tabela 5, p. 6). A ficha distingue esses resultados dos ensaios de flexão dos painéis (Tabela 7, p. 8).
- A fonte diz: “Table 5 illustrates the compressive properties of the bamboo rings”; a redução de até 78% se refere ao bambu não tratado após 30 dias a 100% RH (pp. 4 e 6). Para painéis compactos, a Tabela 7 mostra carga máxima de 2.228 ± 114 N após 8 dias e 100% RH e 1.112 ± 218 N após 30 dias e 100% RH, além de módulo de flexão de 3,5 ± 0,2 e 2,7 ± 0,4 GPa, respectivamente (p. 8). A própria discussão adverte que a queda da resistência à compressão dos anéis não corresponde necessariamente à queda do desempenho à flexão dos painéis (p. 10).
- Por que é defeito: A redação troca o sujeito medido e transporta para o painel a redução de 78% dos anéis, embora a fonte separe explicitamente os dois ensaios.
- Correção proposta: Apresentar os valores 5,7 → 2,8 GPa e 76,0 → 29,1 MPa como compressão dos anéis; descrever separadamente o desempenho dos painéis com os resultados da Tabela 7, sob as condições de exposição correspondentes.

### B02 — Divergência da fonte sobre a tensão radial de Manggapis não aparece no texto
- Gravidade: menor
- Tipo: VALOR
- Onde: “O que o lote novo acrescenta sobre o colmo como elemento”; “o material foi caracterizado nas três direções”.
- O texto diz: “σ33 = 21,93 MPa”.
- A ficha diz: A narrativa da fonte registra 21,92 MPa, enquanto as Tabelas 7 e 10 registram 21,93 MPa (p. 7 e p. 10); a ficha documenta a divergência e a média calculada de 21,93 MPa.
- A fonte diz: O parágrafo de compressão dá 21,92 MPa para σ33; as tabelas dão 21,93 MPa (p. 7).
- Por que é defeito: A nota de leitura promete mostrar lado a lado as divergências internas da fonte; aqui a peça usa só um dos valores.
- Correção proposta: Indicar “21,92 MPa no texto; 21,93 MPa nas tabelas” ou explicitar que o valor transcrito é o tabulado.

### B03 — Alegação externa sem localizador de página
- Gravidade: menor
- Tipo: PAGINA
- Onde: “O desempenho sísmico: o teste final, ensaiado uma vez”.
- O texto diz: “fora do corpus ao menos um sistema em escala real já foi ensaiado”.
- A ficha diz: Não há ficha custodiada para Vengala & Rao; a bibliografia registra “resumo lido; fonte não custodiada”.
- A fonte diz: Nenhum texto extraído está disponível neste material para conferir página, sujeito e condição do ensaio.
- Por que é defeito: A ressalva de leitura incompleta está presente, mas a afirmação específica sobre escala real não tem localizador verificável no material auditado.
- Correção proposta: Atribuir explicitamente a informação ao resumo (“segundo o resumo de Vengala & Rao, 2020”) ou suspender a afirmação até conferir a fonte integral.

### B04 — Vocabulário de auditoria ainda aparece na nota de leitura
- Gravidade: menor
- Tipo: ESTILO
- Onde: Nota de leitura e “Como o lote novo foi lido”.
- O texto diz: “marcação de fidelidade de cada obra” e “verificação de fidelidade”.
- A ficha diz: N/A — é terminologia editorial da peça, não uma afirmação de fonte.
- A fonte diz: N/A.
- Por que é defeito: Para o público declarado, “fidelidade” não explica por si só o que foi conferido; a explicação do vínculo entre ficha e página vem depois.
- Correção proposta: Preferir “conferência entre a ficha e a fonte” e explicar em linguagem direta o que significa a marca apresentada na bibliografia.

## Amostra numérica

| Seção | Conferidas | Fecharam | Não fecharam |
|---|---:|---:|---:|
| Como o lote novo foi lido / Aritmética de entrada | 5 grupos de contagem | 5 | 0 |
| O colmo: geometria, maturidade e fração de fibra | 6 grupos de dados | 6 | 0 |
| O lote novo acrescenta sobre o colmo como elemento | 8 grupos de dados | 7 | 1 |
| O lote novo mede / O que o lote novo não fecha — umidade e painel | 2 atribuições de resultado | 0 | 2 |

As conferências abaixo cruzaram peça, ficha e, para as obras Advances, o texto com marcador `=== p. N ===`.

- Fritz: 90 colmos italianos de *Phyllostachys edulis*; diâmetros base 5,88–9,50 cm e topo 3,92–6,43 cm, conforme eixo/diâmetro informado; redução média 7,6 %/m no eixo y e 7,35 %/m no eixo z (pp. 5–6; fonte, pp. 5–6).
- Cerrón-Oyague: 60% das tiras analisadas de *Dendrocalamus asper* classificadas como imaturas pelo critério histológico (p. 5; fonte, p. 5).
- Sarmah: densidade 1,47 g/cm³ na seção externa sem nó e 0,652 g/cm³ na seção interna sem nó; tração de fibrila 11,3 MPa na seção externa com nó e 3,89 MPa na interna sem nó (pp. 4–5; fonte, pp. 4–5).
- Inzunza-Aragón: 53,5 MPa em compressão última e 115,9 MPa em flexão última; módulos de compressão de 1.474,4 MPa pela equação da norma e 1.162,7 MPa pela curva; flexão de 25,82 GPa e 20,56 GPa, respectivamente (pp. 6–7; fonte, pp. 6–7).
- Manggapis: capacidades últimas de 35,04 kN para a coluna 50 × 50 × 300 mm e 4,06 kN para 25 × 25 × 600 mm (p. 10; fonte, p. 10). Densidade média de 743,33 kg/m³ (p. 6; fonte, p. 6). Para σ33, a fonte diverge entre 21,92 e 21,93 MPa (p. 7; fonte, p. 7), não exposto na peça.
- Goonewardena: compressão de 91,7 MPa para corpos de 20 × 20 mm e 67,4 MPa para 140 × 140 mm; valores reanalisados de estudos terceiros, não ensaios próprios da revisão (p. 3; fonte, p. 3).
- Fabiani: erro de 55,30% no primeiro modo, para cantilever com afunilamento externo e cavidade interna reta, em estudo analítico-numérico sem ensaio (Tabela 4, p. 6; fonte, p. 6).
- Hindman: razão média de 2,64:1 para resistência do nó frente ao entrenó em flexão perpendicular; 32,7 MPa de tração no nó contra 12,1 MPa no entrenó (p. 6; fonte, p. 6).
- Thakur: resistência à compressão verde de 48,80, 46,06, 34,45 e 31,41 N/mm² para quatro espécies; umidade média de 26,45% a 85,55% (pp. 5, 8–10; fonte, pp. 8–10).
- Rivera-Segura: na base, *D. asper* tem MOE/MOR de 10.023,0/71,10 MPa; o maior MOE citado, 31.173,3 MPa, é da variedade South no topo (p. 6; fonte, p. 6).
- Zhao: IDR máximo de 0,74% a 0,07 g e 2,57% a 0,4 g, em modelo numérico de pórtico; não é ensaio de estrutura (pp. 3–4; fonte, p. 4).
- Napolitano: os valores de 5,7/76,0 e 2,8/29,1 pertencem aos anéis sob compressão, não aos painéis (fonte, pp. 4, 6). No painel compacto, a carga máxima é 2.228 ± 114 N após 8 dias a 100% RH e 1.112 ± 218 N após 30 dias a 100% RH (Tabela 7, p. 8). A peça atribui aos painéis os valores e a queda de até 78% dos anéis; não fecha.

## Contagem por tipo
SUJEITO 1 · VALOR 1 · PAGINA 1 · ESTILO 1

## O_QUE_ESTA_RODADA_NAO_PROVA
- A lista bruta de triagem não está no material; o manifesto identifica o DOI repetido de Fabiani 2023, mas não permite reconstituir de forma independente as 54 linhas.
- A fonte integral de Vengala & Rao não está custodiada; a alegação sísmica externa foi conferida apenas quanto ao registro bibliográfico e à ressalva de resumo lido.
- A amostragem numérica dirigida não constitui reauditoria linha a linha das 100 obras citadas nem das 88 fichas existentes.

## PAGINAS_LIDAS da peça
16 de 41 seções de segundo nível: “Como o lote novo foi lido”; “O colmo: geometria, maturidade e fração de fibra”; “O que o lote novo acrescenta sobre o colmo como elemento”; “Aderência: onde a ligação bambu-concreto realmente rompe”; “O desempenho sísmico: o teste final, ensaiado uma vez”; “Sísmico e dinâmico: o que o lote novo abre”; “Indústria, processo e obra construída: o que o lote novo mede”; “A base normativa e o que o lote novo acrescenta”; “O que estas obras juntas revelam”; “O que o lote novo não fecha”; “O que fazer com isso”; “O que a auditoria externa achou fora do corpus”; “Aritmética de entrada do lote novo”; “G. Preservação, durabilidade e ciclo de vida”; “Referências”; “Lacunas de referência declaradas”.