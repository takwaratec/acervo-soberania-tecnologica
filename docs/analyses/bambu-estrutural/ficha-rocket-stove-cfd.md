---
tipo_documental: ficha-cientifica
titulo: Design of Rocket Stove with Computational Fluid Dynamics (CFD) Simulation
autores: Yotam Stefanditya; Felicia Maya Puspita Anastasya Kusbagyo; Agus Kurniawan; Bayu Prabandono
ano: 2023
doi: 10.2991/978-94-6463-284-2_3
estado_documental: em-revisao-documental
fonte_primaria: "PDF integral conferido"
data_revisao: 2026-07-13
responsavel_curadoria: Fabio Takwara
fonte_lida: "_privado/fontes-academicas/2023-stefanditya-rocket-stove-cfd/original.pdf"
hash_sha256: "3160d068bd398431ca2c32b8723f0c5e812a9e3cf4c7b9e716e6bf8155abef12"
fonte_bytes: 536506
pacote_fonte_privado: "fontes-academicas/2023-stefanditya-rocket-stove-cfd/original.pdf"
hash_verificado_em: "2026-11-28"
declaracao_ia: "produção assistida por inteligência artificial; conferência na fonte e responsabilidade de homologação são humanas"

---

# Projeto de fogão foguete avaliado por simulação CFD

> **Síntese:** O estudo redesenha um fogão foguete comercial adicionando 30 mm de fibra cerâmica ao redor da câmara de combustão e modificando a saia da panela. Uma simulação CFD simplificada estimou aumento da temperatura sob a panela de 374,91 °C para 452,94 °C. O resultado é computacional: não há protótipo comparativo, teste de eficiência térmica, consumo de combustível ou medição de emissões.

## 1. Dados gerais

| Campo | Dado |
|---|---|
| **Título original** | Design of Rocket Stove with Computational Fluid Dynamics (CFD) Simulation |
| **Autores** | Yotam Stefanditya; Felicia Maya Puspita Anastasya Kusbagyo; Agus Kurniawan; Bayu Prabandono |
| **Evento** | 4th Borobudur International Symposium on Science and Technology 2022 (BIS-STE 2022) |
| **Série** | *Advances in Engineering Research*, v. 225 |
| **Páginas** | 12–19 |
| **Publicação** | 9 nov. 2023 |
| **DOI** | [10.2991/978-94-6463-284-2_3](https://doi.org/10.2991/978-94-6463-284-2_3) |
| **ISBN/ISSN** | ISBN 978-94-6463-284-2 (impresso); ISSN 2352-5401 — da série AISR, **não impresso no artigo** |
| **Instituição** | Polytechnic ATMI Surakarta, Indonésia |
| **Fonte analisada** | PDF integral original em inglês |

## 2. Estrutura e organização

O texto contém introdução, método, resultados e discussão, conclusão e referências. A metodologia é dividida em especificação do fogão, desenvolvimento de produto e simulação CFD. Figuras apresentam o modelo 3D, condições de contorno e distribuição térmica.

## 3. Problema e perguntas de pesquisa

Os autores observam que muitos fogões foguete reproduzem a geometria em L ou J sem aplicar sistematicamente princípios de projeto de fogões a lenha.

Pergunta central: a inclusão de isolamento e o ajuste da saia da panela aumentam, em simulação, a transferência de calor do fogão para a região sob o recipiente?

## 4. Referencial teórico

O estudo combina princípios de fogões melhorados a biomassa, desenho sistemático de produtos de Pahl e Beitz e dinâmica dos fluidos computacional. O referencial diferencia forma geométrica de desempenho térmico e destaca isolamento, caminho dos gases e folga da saia da panela.

## 5. Metodologia

| Elemento | Procedimento |
|---|---|
| **Base** | Fogão comercial em aço de 2,3 mm, aproximadamente 3 kg e 30 × 28 × 60 cm |
| **Projeto** | Clarificação da tarefa, projeto conceitual e projeto de incorporação |
| **Modificação** | Fibra cerâmica com 30 mm ao redor da câmara e revisão da saia da panela |
| **Software** | SOLIDWORKS Flow Simulation |
| **Simplificação** | Combustão representada como corrente de ar quente |
| **Fonte térmica** | 700 °C |
| **Entrada** | Ar a 0,3 m/s e 30 °C |
| **Saída** | Pressão ambiente de 101.325 Pa e 30 °C |
| **Comparação** | Modelo comercial versus modelo modificado; temperaturas em cinco seções |

## 6. Principais achados

| Posição | Antes | Depois |
|---|---:|---:|
| Área de combustão | 493,06 °C | 525,68 °C |
| Chaminé inferior | 411,48 °C | 468,61 °C |
| Chaminé central | 408,35 °C | 469,13 °C |
| Chaminé superior | 417,82 °C | 476,25 °C |
| Sob a panela | 374,91 °C | 452,94 °C |

Os autores atribuem a maior retenção e condução de calor ao isolamento cerâmico e ao ajuste da saia. O artigo declara melhoria de desempenho de até 11,15%, mas essa métrica deriva da simulação e não equivale a eficiência térmica medida em ensaio de cocção.

## 7. Avaliação crítica

### Contribuições

- Aplica método explícito de desenvolvimento de produto.
- Registra dimensões, materiais e condições de contorno suficientes para orientar replicação computacional.
- Mostra a importância do isolamento e da interface entre chaminé e panela.

### Limitações

- A combustão real foi substituída por fluxo de ar quente a temperatura prescrita.
- Não há validação do modelo contra protótipo ou dados experimentais.
- Não mede eficiência térmica, tempo de fervura, consumo, CO, material particulado ou segurança do usuário.
- O estudo compara apenas duas geometrias, sem análise de sensibilidade ou incerteza.
- Fibra cerâmica não é material automaticamente adequado a qualquer contexto comunitário; instalação e exposição ocupacional exigem avaliação própria.

## 8. O que esta obra não autoriza concluir

- **Não autoriza desempenho medido.** A fonte é simulação (CFD): modelo computacional não é ensaio, e
  não há validação experimental no documento.
- **Não autoriza eficiência de combustão nem emissão real** — só o que o modelo calculou, com as
  hipóteses de malha e turbulência declaradas.
- **Não autoriza transpor para outro combustível, outra geometria ou outra escala.**
- **Não autoriza avaliar risco à saúde do usuário** — emissão modelada não é exposição medida.

## 9. Inserção no estado da arte

O estudo é pertinente ao eixo de bioenergia e fornos ecológicos como referência de projeto e simulação. Ele complementa fichas de fornos e pirólise ao oferecer um procedimento de CFD, mas permanece em nível computacional. Para projetos Takwara, pode orientar hipóteses de geometria e isolamento que precisarão ser validadas em bancada com protocolos de eficiência e emissões.

**Referência ABNT:** STEFANDITYA, Yotam et al. Design of Rocket Stove with Computational Fluid Dynamics (CFD) Simulation. In: BOROBUDUR INTERNATIONAL SYMPOSIUM ON SCIENCE AND TECHNOLOGY, 4., 2022. *Proceedings [...]*. Atlantis Press, 2023. p. 12–19. DOI: [10.2991/978-94-6463-284-2_3](https://doi.org/10.2991/978-94-6463-284-2_3).

> Ficha estruturada pelo protocolo de oito seções adotado pelo Acervo, com revisão humana e conferência da fonte integral. Conteúdo extraído do PDF integral; elaboração em 13/07/2026.
