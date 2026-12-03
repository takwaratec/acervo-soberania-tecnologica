---
tipo_documental: ficha-cientifica
titulo: Design of Rocket Stove with Computational Fluid Dynamics (CFD) Simulation
autores: Yotam Stefanditya; Felicia Maya Puspita Anastasya Kusbagyo; Agus Kurniawan; Bayu Prabandono
ano: 2023
doi: 10.2991/978-94-6463-284-2_3
estado_documental: em-revisao-documental
fonte_primaria: "PDF integral conferido"
data_revisao: 2026-11-30
responsavel_curadoria: Fabio Takwara
fonte_lida: "_privado/fontes-academicas/2023-stefanditya-rocket-stove-cfd/original.pdf"
hash_sha256: "3160d068bd398431ca2c32b8723f0c5e812a9e3cf4c7b9e716e6bf8155abef12"
fonte_bytes: 536506
pacote_fonte_privado: "fontes-academicas/2023-stefanditya-rocket-stove-cfd/original.pdf"
hash_verificado_em: "2026-11-28"
declaracao_ia: "produção assistida por inteligência artificial; conferência na fonte e responsabilidade de homologação são humanas"

---

# Projeto de fogão foguete avaliado por simulação CFD

> **Síntese:** O estudo redesenha um fogão foguete comercial acrescentando 30 mm de fibra cerâmica ao redor da câmara de combustão e alterando a saia da panela. Uma simulação CFD (dinâmica dos fluidos computacional) estimou aumento da temperatura sob a panela de 374,91 °C para 452,94 °C. A única hipótese declarada é que a combustão foi representada como uma corrente de ar quente a 700 °C (p. 16; PDF p. 5); **não se declaram malha, modelo de turbulência, critério de convergência nem validação experimental** em nenhuma das oito páginas. O resultado é computacional e não equivale a eficiência térmica.

## 1. Dados gerais

| Campo | Dado |
|---|---|
| **Título original** | Design of Rocket Stove with Computational Fluid Dynamics (CFD) Simulation |
| **Autores** | Yotam Stefanditya; Felicia Maya Puspita Anastasya Kusbagyo; Agus Kurniawan; Bayu Prabandono (p. 12; PDF p. 1) |
| **Evento** | 4th Borobudur International Symposium on Science and Technology 2022 (BIS-STE 2022) |
| **Série** | *Advances in Engineering Research*, v. 225 |
| **Páginas** | 12–19 (8 páginas de PDF) |
| **Publicação** | 9 nov. 2023 |
| **DOI** | [10.2991/978-94-6463-284-2_3](https://doi.org/10.2991/978-94-6463-284-2_3) |
| **ISBN/ISSN** | ISBN 978-94-6463-284-2 (impresso); ISSN 2352-5401 — da série AISR, **não impresso no artigo** |
| **Instituição** | Polytechnic ATMI Surakarta, Indonésia (dois programas: Manufacturing Design Engineering e Industrial Mechanical Engineering) |
| **Licença** | CC BY-NC 4.0 (p. 19; PDF p. 8) |
| **Fonte analisada** | PDF integral original em inglês |

Ao longo desta ficha, a página impressa vem primeiro e a do PDF depois, porque as duas não coincidem: **p. 12 = PDF p. 1**, deslocamento constante de 11.

## 2. Estrutura e organização

Oito páginas: resumo e introdução (p. 12–13), método (p. 13–14), resultados e discussão (p. 15–17), conclusão e referências (p. 18), licença (p. 19). O método tem três subseções: especificação do fogão (p. 13), etapas de desenvolvimento de produto (p. 14) e simulação CFD (p. 14). O corpo de resultados acompanha a mesma divisão — planejamento (p. 15), projeto conceitual (p. 15), projeto de concretização (p. 16) e simulação (p. 16–17) —, com cinco figuras (fogão original, etapas de projeto, modelo 3D desenvolvido, duas de condições de contorno) e três tabelas (avaliação técnica, avaliação econômica e temperaturas).

## 3. Problema e perguntas de pesquisa

Os autores observam que "a concepção do fogão foguete apenas se adapta em termos de forma, sem levar em conta os princípios de projeto para fogões a lenha" (p. 12). O referencial de projeto adotado é o livro *Design Principles for Wood Burning Cookstoves* (BRYDEN et al., 2006, ref. [4]).

Pergunta central: acrescentar isolamento e corrigir a saia da panela aumenta, em simulação, a temperatura na região sob o recipiente? A pergunta é de projeto e de cálculo, não de desempenho medido.

## 4. Referencial teórico

O estudo combina três corpos de referência: princípios de projeto de fogões a lenha (ref. [4]); o método sistemático de desenvolvimento de produto de Pahl e Beitz, *Engineering Design: A Systematic Approach* (ref. [7], p. 12 e p. 14); e CFD como "método analítico que produz predições quantitativas de fenômenos de escoamento" (p. 13), aplicado com o SOLIDWORKS Flow Simulation.

A introdução fornece dois números de contexto, ambos citados de terceiros e não medidos pelos autores: eficiência térmica de fogões tradicionais "de apenas cerca de 15%" (p. 12, ref. [2]) e participação de 31,23% da poluição do ar atribuída ao uso de fogões a lenha (p. 12, ref. [3]).

## 5. Metodologia

| Elemento | Procedimento | Página |
|---|---|---|
| **Base** | Fogão comercial em aço de 2,3 mm, ~3 kg, ~30 × 28 × 60 cm, com chaminé inclinada como entrada de lenha | p. 13 |
| **Método de projeto** | Pahl & Beitz: clarificação da tarefa, projeto conceitual, projeto de concretização | p. 14 |
| **Diagnóstico** | Aplicação dos princípios de projeto de fogões a lenha ao fogão existente: falta isolamento e o dimensionamento da folga da saia não é considerado | p. 15 |
| **Seleção do isolante** | Avaliação técnica e econômica de três variantes em escala 1–4 | p. 15 |
| **Modificação** | Fibra cerâmica de 30 mm ao redor da parede externa da câmara; redesenho da saia da panela | p. 16 |
| **Software** | SOLIDWORKS Flow Simulation | p. 14 |
| **Hipótese física** | "A simulação CFD foi executada com a hipótese de que o processo de combustão é uma corrente de ar quente" | p. 16 |
| **Fonte térmica** | 700 °C, na base do fogão, acima da grelha, no extremo da lenha | p. 16 |
| **Entrada de ar** | Tiragem natural; 0,3 m/s a 30 °C | p. 16 |
| **Saída** | Pressão ambiente de 101.325 Pa e 30 °C | p. 16 |
| **Comparação** | Modelo existente versus modificado; temperatura em 5 seções | p. 16 |

### 5.1 O que a simulação **não** declara

Esta é a lacuna que a ficha anterior mascarava ao falar em "hipóteses de malha e turbulência declaradas". O artigo não informa, em nenhuma página: tipo e tamanho de malha, número de elementos ou teste de independência de malha; modelo de turbulência (k-ε, k-ω, laminar etc.); critério ou resíduo de convergência; condições de parede e coeficiente de transferência de calor nas paredes; propriedades do gás (massa específica, viscosidade, calor específico) e se variam com a temperatura; e radiação. Também não há estudo de sensibilidade nem estimativa de incerteza. A única hipótese física enunciada é a da corrente de ar quente a 700 °C (p. 16).

Do mesmo modo, a origem dos 700 °C não é rastreável no artigo: o texto diz que a temperatura foi "determinada com base nos resultados da faixa de temperatura no experimento" (p. 16), mas **nenhum experimento é relatado** nas oito páginas.

### 5.2 Seleção do isolante

A avaliação técnica deu empate entre fibra de vidro e fibra cerâmica (13/16 = 0,81 em ambas) contra poliuretano (9/16 = 0,63) (p. 15). A avaliação econômica decidiu: cerâmica 9/12 = 0,75, vidro 7/12 = 0,58, poliuretano 7/12 = 0,58 (p. 15). Ou seja, a fibra cerâmica foi escolhida **pelo custo**, não por superioridade térmica — o único critério em que ela perde é condutividade térmica, onde recebe nota 3 contra 4 da fibra de vidro (p. 15).

A espessura de 30 mm não foi otimizada: foi adotada "ajustando à espessura do material acabado disponível no mercado" (p. 16).

## 6. Principais achados

| Posição | Antes | Depois | Variação |
|---|---:|---:|---:|
| Área de combustão | 493,06 °C | 525,68 °C | +6,6% |
| Chaminé inferior | 411,48 °C | 468,61 °C | +13,9% |
| Chaminé central | 408,35 °C | 469,13 °C | +14,9% |
| Chaminé superior | 417,82 °C | 476,25 °C | +14,0% |
| Sob a panela | 374,91 °C | 452,94 °C | +20,8% |

Fonte: Tabela 3, p. 17. As porcentagens da última coluna são cálculo desta ficha a partir dos valores da tabela; **o artigo não as apresenta assim**.

- O maior ganho relativo ocorre justamente na posição de interesse — sob a panela (p. 17) —, e o menor na câmara de combustão, o que é coerente com a hipótese de que o isolamento reduz perda lateral ao longo do percurso dos gases.
- Os autores atribuem o ganho à retenção de calor pelo isolamento cerâmico e ao ajuste da saia (p. 17), sem separar a contribuição de cada mudança: as duas foram feitas ao mesmo tempo, e não há simulação com apenas uma delas.
- A conclusão afirma que a simulação "mostra que fogões modificados podem aumentar o desempenho do fogão em até 11,15%" (p. 18). **Esse número não é derivado em nenhum ponto do texto** e não corresponde a nenhuma das variações da Tabela 3 (+6,6% a +20,8%).

## 7. Avaliação crítica

### Contribuições

- Aplica um método de desenvolvimento de produto explícito e auditável (Pahl & Beitz), com etapas e critérios de avaliação registrados (p. 14–15).
- Registra a geometria e a massa do fogão de partida, o material e a espessura do isolante e as condições de contorno do modelo (p. 13, p. 16) — o suficiente para reexecutar **o modelo**, não para reproduzir o experimento que não existe.
- Torna visível, ainda que sem aprofundar, que a correção da interface chaminé–panela pode pesar mais que o isolamento no aquecimento sob a panela (p. 17).

### Limitações

- **A combustão não é modelada.** Toda a física da chama — liberação de calor por reação, espécies químicas, fuligem, CO — é substituída por uma corrente de ar a 700 °C (p. 16). O modelo calcula transferência de calor de um fluido inerte, não combustão.
- **Sem malha, sem turbulência, sem convergência declaradas** (§5.1). Sem esses três elementos, um resultado de CFD não é verificável: outro analista não consegue reproduzir o número, e não há como avaliar se a solução está convergida ou depende da discretização.
- **Sem validação.** Não há protótipo, termopar, ensaio de cocção, medida de consumo de lenha, de CO ou de material particulado. A comparação é entre dois modelos computacionais.
- **A alegação de 11,15% (p. 18) não é sustentada pela tabela** e a linha "Temperature changes (%)" da Tabela 3 imprime 53,56% e 64,71% sem que o texto defina o que esses percentuais medem (p. 17). Há, portanto, três conjuntos de números de "melhoria" no artigo — a linha da tabela, a variação por seção e os 11,15% da conclusão — que não fecham entre si.
- **O resumo troca o rótulo da grandeza.** O resumo chama o par 374,91 → 452,94 °C de "temperatura que sai da câmara de combustão" (p. 12), enquanto a Tabela 3 atribui exatamente esses valores à posição "sob a panela" (p. 17). São seções diferentes do fogão; a confusão não é trivial, porque "temperatura de saída da câmara" e "temperatura sob a panela" medem coisas distintas em termos de aproveitamento.
- **Uma só geometria de saia, sem dimensões.** O texto diz que "alteramos o projeto da saia da panela existente" (p. 16), mas não informa folga, altura ou ângulo da nova saia; sem esses dados, a parte possivelmente mais importante da melhoria não é replicável.
- **Fibra cerâmica e exposição ocupacional.** O material foi escolhido por custo (p. 15) e o artigo não discute poeira respirável, instalação, durabilidade sob ciclagem térmica nem descarte — questões que condicionam o uso comunitário.
- **Duas geometrias, sem repetição nem incerteza.** Não há réplicas de simulação, nem análise de sensibilidade ao valor de 700 °C, à velocidade de 0,3 m/s ou à espessura do isolante.

## 8. O que esta obra não autoriza concluir

- **Não autoriza afirmar desempenho medido.** A fonte é simulação; não há ensaio, protótipo nem validação no documento (p. 13–18).
- **Não autoriza afirmar eficiência de combustão nem emissões reais.** O modelo não representa combustão: substitui a chama por ar quente a 700 °C (p. 16) e não calcula CO, material particulado nem excesso de ar. A afirmação anterior de que o resultado valeria "com as hipóteses de malha e turbulência declaradas" foi retirada: essas hipóteses não estão declaradas.
- **Não autoriza o número de 11,15%** como ganho de desempenho: ele não é derivado no texto e não fecha com a Tabela 3 (p. 17–18).
- **Não autoriza transpor para outro combustível, outra geometria, outra escala ou uso em campo** — a temperatura da fonte, a velocidade de entrada e a geometria são fixas e específicas (p. 16).
- **Não autoriza avaliar risco à saúde do usuário**: emissão modelada não é exposição medida, e o artigo não faz nem uma coisa nem outra.

## 9. Inserção no estado da arte

O estudo é pertinente ao eixo de bioenergia e fornos ecológicos como **exemplo de método de projeto** — diagnóstico por princípios de projeto, seleção de alternativa com critério explícito, verificação por CFD — e como lembrete de que a interface panela–chaminé merece tanta atenção quanto o isolamento. Permanece, porém, no plano computacional e sem rastreabilidade numérica suficiente para ser citado como evidência de ganho de eficiência. Para projetos Takwara, serve para levantar hipóteses de geometria e isolamento que precisarão de bancada, com protocolo de eficiência térmica (WBT — *Water Boiling Test*) e medição de emissões.

**Referência ABNT:** STEFANDITYA, Yotam et al. Design of Rocket Stove with Computational Fluid Dynamics (CFD) Simulation. In: BOROBUDUR INTERNATIONAL SYMPOSIUM ON SCIENCE AND TECHNOLOGY, 4., 2022. *Proceedings [...]*. Atlantis Press, 2023. p. 12–19. DOI: [10.2991/978-94-6463-284-2_3](https://doi.org/10.2991/978-94-6463-284-2_3).

> Ficha estruturada pelo protocolo de seções adotado pelo Acervo, com conferência da fonte integral página a página. Conteúdo extraído do PDF integral; reescrita em 30/11/2026.
