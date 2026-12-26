---
schema: ACERVO_INDICE_R1
gaveta: bambu-carbono
frente: BAMBU-CARBONO
titulo: "Acatamento do parecer externo (Sol) — auditoria de conteúdo da PR #500"
tipo_documental: sintese-critica
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 1
data_revisao: 2026-12-25
---

# Acatamento do parecer externo (Sol) — auditoria de conteúdo (PR #500)

## 0. O que o parecer diz

Parecer do auditor externo (Sol) sobre o pacote R1 (PR #500, alvo `5b9dad40`), **VEREDITO: FAIL — devolvido
para acatamento dirigido**. As duas leituras (técnica e leiga) foram auditadas; o parecer diz que os defeitos
estão na passagem das fichas para a prosa e, em especial, na transformação da leitura técnica em explicação
didática. Foi acatado simultaneamente nas duas versões.

Nenhum furo de custódia: 52/52 PDFs, 104/104 hashes do manifesto × resposta, recorte fecha em 254.

## 1. Achados, um a um

| # | Grav. | O que estava errado | O que a verificação mostrou | O que mudou |
|---|---|---|---|---|
| F01 | ALTO | Conta da equação alométrica: 6 cm → «15 kg»; «dobrar o diâmetro quase triplica a massa» | 6^2,795 ≈ 149,6; × 0,0602 = **9,0 kg**; dobrar multiplica por 2^2,795 = **6,94** | Leiga §Para ler: 6 cm → 9 kg de massa, 4,5 kg C, 17 kg CO₂; «quase sete vezes, e não três» |
| F02 | ALTO | 12.475 colmos/ha → «um colmo a cada oito m²»; 269,58 t → «quatro vezes» um caminhão de 13 t | 10.000/12.475 = **0,80 m²** por colmo; 31.275 → 0,32 m²; 269,58/13 = **20,7 cargas** | Leiga: «um a cada 0,80 m², quase um por metro quadrado, cerca de 8.700 num campo de futebol»; 31.275 → 0,32 m²; «cerca de vinte caminhões» |
| F03 | ALTO | «1 MJ = 1.000 J»; «0,14 Mg/ha/ano = 14 kg» | 1 MJ = **1.000.000 J**; 0,14 Mg = **140 kg** | Leiga: definição corrigida (1 MJ = 1.000.000 J; 1 kJ = 1.000 J) e 0,14 Mg/ha/ano = 140 kg |
| F04 | ALTO | «12 Mg de CO₂/ha/ano é a quarta parte do estoque de 30–50 t C/ha» | Estoque = 110–184 t CO₂/ha; 12 ÷ 110–184 = **6,5 %–11 % ao ano**; e a razão mistura contextos | Leiga: fluxo é 6 a 11 % do estoque, com aviso de que a razão não mede taxa de renovação |
| F05 | ALTO | Sumarga (2025) situado em Uganda; Wondm e Belachew (2026) no Butão | Fichas corretas: 100208 = **Java, Indonésia**; 100227 = **Banja, noroeste da Etiópia** | Técnica e Leiga corrigidas nos dois lugares |
| F06 | ALTO | Autoria de 100029 como «Ogunjobi e Ojo»; «54 %» x «46,5 %»; subsolo «medido»; 59,37 x 56,37 | PDF p. 1: **Adedeji Robert Ojo, Nusirat Aderinsola Sadiku, Nathaniel Oluwaseun Haastrup**; 30,55/56,59 = **54 %**; rizoma estimado em 5 % (p. 3); resumo declara 59,37 t C/ha e as parcelas somam 56,37 | Ficha 100029: autores e citação do resumo; teoria 54 % + divergência preservada. Leituras: nome dos autores corrigido; 54 % e «estimado, não medido»; divergência registrada |
| F07 | ALTO | «mais de 53 espécies em 12 gêneros» sem sujeito (mundo); 13/520 lido como «projeto médio menor»; 6.556 Mg comparado a 12 t CO₂/ha/ano sem unidade | Fonte: **no Nepal**, 53+ espécies/12 gêneros; 13 de 520 são projetos florestais; 0,34 % são reduções anuais totais do registro; a passagem de 6.556 Mg não fecha a unidade química | Técnica e Leiga: sujeito geográfico reposto; denominadores explicitados; a inferência sobre tamanho médio retirada; comparação de 6.556 Mg marcada como sem unidade fechada |
| F08 | ALTO | «nenhuma metodologia de biochar nomeia o bambu» | PARC v1.0, **Anexo 1, A 1.3.5, Module F5: Purpose-Grown Biomass (Track 3 Only)**, p. 104: «Crops cultivated specifically for biochar production (e.g., Miscanthus, Bamboo, Short Rotation Coppice)» — só Track 3, espécie nativa/esterilidade confirmada, terra degradada desde 2020 | Ficha GS: citação e p. 104–105; §4 e §8 corrigidos. Técnica (parte 8) e Leiga: a rota F5 explicitada com salvaguardas |
| F09 | ALTO | Elegibilidade resumida ao H/Corg; limiares Verra e Puro igualados; condicionante petrográfica perdida | Verra VM0044: **≤ 0,7**; Puro.earth: **< 0,70**; PARC: **≤ 0,4** (Track 1) e **≤ 0,5** (Track 2/3), com **0,5–0,7 só via petrografia (R_o ≥ 2 %)** (pp. 11, 21, 46) | Ficha GS já registrava a petrografia; Leiga ganhou os três limiares distintos e a condicionante; Técnica registra que H/Corg é condição de carbonização, não de elegibilidade |
| F10 | ALTO | «meia tonelada de biochar = um crédito»; extrapolação de Ostapiv como remoção | 1 t de biochar com 50 % C ≈ **1,83 t CO₂** brutos; descontam-se fração não permanente, emissões e vazamento. 204.400 t C ≈ 750 mil t CO₂ é equivalência química | Leiga: «meia tonelada» rebaixada a equivalência química, com a lista de descontos; Ostapiv marcado como aritmética bruta, não remoção líquida |
| F11 | ALTO | «sem reuso» x resultado da própria gaveta (Nguyen 2024, 30 ciclos, 90–91 %) | 100105 p. 6 literal: «…remaining at 90–91 % of the initial capacity after 30 cyclic adsorption tests»; é adsorção de **gás (CO₂)**, não de água | Técnica e Leiga: reuso em gás separado do reuso em água; a lacuna restrita a filtro de água |
| F12 | MÉDIO | «não há medição de cinza» | Doan Thi Thao (2026) descreve o método de cinza (p. 2) e dá 6,05 % a 900 °C (p. 4) | Técnica e Leiga: lacuna restrita ao dado **brasileiro**; método e valor citados |
| F13 | MÉDIO | Resíduos de versões: «uma única obra de crédito», «29 fichas», omitir as 3 obras de contexto, «48 obras» com 29 enumeradas | Confirmado nas duas leituras | Técnica: 47 obras científicas + 5 documentos normativos (o EBC é normativo, classificação do parecer R2); 52 fichas; três obras de contexto citadas. Leiga: lista de referências completada com as 19 obras do lote do corpo (29 → 48) |
| F14 | MÉDIO | p-valor definido como «probabilidade de a diferença ter aparecido por acaso»; diferença de biomassa atribuída só à inclinação | Definição precisa é condicional: P(dados tão extremos \| H0). A comparação de Wondm e Belachew é observacional | Técnica e Leiga: definição condicional; Leiga: «associada à inclinação, não demonstrada como causada só por ela» |
| — | — | Consistência do recorte: 4 descartadas = 3 médias + 1 forte (100024) | JSON: 100024 é `novo-A`; as fichadas são **9 fortes + 10 médias** | `RECORTE_BAMBU-CARBONO_R4.md` e `index.md` corrigidos |
| — | — | Achado próprio: fragmento de edição «**1 MICROGRAMA? não**» na linha 29 da leiga | Confirmado no arquivo | Removido |

## 2. O que ficou preservado (O_QUE_ESTA_CORRETO do parecer)

Modelo de Sumarga e R² 0,94; poderes caloríficos de Baur; demonstração de Ostapiv (305,22 → 79,19 g);
BET 537 m²/g a 800 °C e 412 m²/g a 900 °C (Doan Thi Thao); bambu expresso na VM0047; distinção entre selo
EBC e crédito de carbono; registro de divergências internas das fontes.

## 3. Selagem e versão

- As duas leituras sobem para `versao: 2`, `data_revisao: 2026-12-25`; HTML regenerado por `gerar_leitura_carbono.py`
  (checks verdes em ambos: 11 partes / 10 seções, 0 links externos).
- Fichas 100029 e GS atualizadas no mesmo commit; nenhuma mudou de `em-revisao-documental`.
- O pacote R1 selado (PR #500, alvo `5b9dad40`) **não foi reescrito**: esta correção é um diff novo na `main`.
  Se o auditor quiser reauditar conteúdo, o alvo é o commit desta PR.

## 4. Rodada interna (Teco, leitura apenas)

O parecer interno, lido depois desta correção, achou nove resíduos; todos acatados no mesmo diff:
6.556 Mg sem comparação com a média global (F07); 204.400 t como «carbono fixo projetado», não «removidas e estocadas» (F10);
p-valor explicitamente condicional ao teste e a H₀ (F14); «uma única obra» marcado como estado antes do recorte R4 (F13);
ficha GS com 0,5–0,7 só por petrografia na síntese (F09); ficha 100029 com «t C/ha ÷ t/ha de biomassa seca» (F06);
«só por ser íngreme» retirado (a queda é associada à inclinação); «lote único» relativizado (Técnica §9); rótulo
«nenhuma obra com 'cinza' no título» (F12).

## 5. Limite

Não houve nova busca bibliográfica nem reconstrução da gaveta, por instrução do parecer. A ficha de GS precisa de
conferência humana na página 104 (anexo fora do corpo principal); foi transcrita da extração `_texto` do PDF
custodiado, com conferência direta no PDF feita neste acatamento (p. 104 do PDF).
