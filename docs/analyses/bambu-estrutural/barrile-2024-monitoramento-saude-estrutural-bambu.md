---
tipo_documental: ficha-academica
historico: false
estado_documental: em-revisao-documental
fonte_primaria: "PDF integral conferido (9 páginas)"
titulo: "Estruturas de bambu: métodos e aplicações inovadores para monitoramento da saúde estrutural e divulgação"
titulo_original: "Bamboo structures: Innovative methods and applications for structural health monitoring and dissemination"
autores:
  - Barrile, Vincenzo
  - Genovese, Emanuela
ano: 2024
instituicao: "Department of Civil Engineering, Energy, Environment and Materials (DICEAM), Mediterranea University of Reggio Calabria, Itália; publicada em Advances in Bamboo Science, v. 7, art. 100079 (Elsevier)"
tipo: artigo
doi: 10.1016/j.bamboo.2024.100079
licenca: "CC BY-NC 4.0, declarada na p. 1"
palavras_chave:
  - bambu
  - construcao-em-bambu
  - structure-from-motion
  - yolo
  - realidade-virtual
data_revisao: 2026-12-17
responsavel_curadoria: Fabio Takwara
fonte_lida: "fontes-documentais/advance-bamboo-science-collection/Vol7/Bamboo-structures--Innovative-methods-and-applications-fo_2024_Advances-in-B.pdf"
hash_sha256: "dcd022bf5ea84c01d1c444f515282ac1fe67f89f63c6c3b7d007800b42e1cdac"
fonte_bytes: 4432634
declaracao_ia: "produção assistida por inteligência artificial; conferência na fonte e responsabilidade de homologação são humanas"
---

> **Síntese:** Artigo de 9 p. de levantamento e monitoramento de uma cobertura espacial de **Glubam e aço** de 12 m × 3,6 m na entrada da Zhejiang University (Hangzhou, China), erigida em 2017, com 2 × 8 pirâmides de base 1200 mm × 1200 mm.
> O levantamento foi feito com drone DJI Mavic 2 Pro: **459 fotos, 2,5 GB, 30 min**, GSD de 0,5 cm/pixel; a nuvem de pontos tem **3 milhões de pontos (6 h)** e a malha **952.634 pontos e 1.867.241 triângulos (1,2 h)** (p. 4, p. 6).
> A detecção de parafusos deteriorados usa **YOLOv5s6** (200 camadas, lote 32), com duas classes, "deteriorated" e "not deteriorated" (p. 5, p. 7), integrada a um app de realidade virtual/aumentada/mista em Unity + HoloLens 2 (p. 5–6).
> A obra **não mede nenhuma propriedade mecânica do bambu**: os 12 MPa de cisalhamento citados são literatura (p. 2); não há mAP, precisão nem recall do detector.

# Ficha: Barrile & Genovese (2024) — monitoramento de estruturas de bambu (Glubam) por drone e visão computacional

## 1. Dados gerais

| Campo | Dado |
|---|---|
| **Autor** | Vincenzo Barrile (correspondente, vincenzo.barrile@unirc.it); Emanuela Genovese |
| **Instituição** | Department of Civil Engineering, Energy, Environment and Materials (DICEAM), Mediterranea University of Reggio Calabria, Via Zehender (loc. Feo di Vito), Reggio Calabria, Itália |
| **Ano** | 2024 (disponível on-line em 18/04/2024; edição especial "Future uses of bamboo") |
| **Tipo** | artigo (open access, CC BY-NC 4.0) |
| **Páginas** | 9 páginas de PDF; paginação impressa coincidente com a do PDF |
| **Idioma** | inglês |
| **DOI** | 10.1016/j.bamboo.2024.100079 (p. 1) |

## 2. Estrutura e organização

Introdução longa (p. 1–4) cobrindo propriedades e durabilidade do bambu, Glubam e LBT, normas, juntas, degradação, UAV/Structure from Motion, aprendizado de máquina e realidade virtual; Materiais e métodos (p. 4–6) com a área (Zhejiang University, Hangzhou), descrição da estrutura, tabela do drone, plano de voo, pré-processamento em KNIME, treino do YOLOv5s6 e construção do app em Unity/HoloLens 2; Resultados (p. 6–7) com nuvem, malha, modelo CAD, comparação temporal por detecção de bordas e detecção por YOLO; Discussão (p. 7–8); Conclusão (p. 8); declarações e referências (p. 8–9).

Oito figuras e uma tabela (Tabela 1, características do Mavic 2 Pro, p. 4). Não há tabela de resultados: os números estão no texto.

## 3. Problema e perguntas de pesquisa

A durabilidade é apresentada como o obstáculo à adoção do bambu (p. 1); a proposta é testar um fluxo de trabalho que una levantamento por drone, modelo 3D, detecção automática de bolsas/parafusos deteriorados e um app imersivo para divulgação: "the article focused on the monitoring of a structure made of bamboo and on the testing of an innovative system to identify the structural critical issues present, in the context of a FISR project" (p. 1). O objeto é uma estrutura de Glubam e aço, não o colmo.

## 4. Referencial teórico

Panorama amplo e de revisão: 1250–1500 espécies e 75–107 gêneros (p. 1); bambu laminado (LBT) e Glubam com adesivos e prensagem (p. 1–2); reconhecimento normativo em Colômbia, Peru, Equador e Índia, ICBO (2000) e ISO (2004) (p. 2); resistência máxima entre 3 e 5 anos de crescimento (p. 2); variação da resistência ao longo do colmo e da seção, com ressalva de que "this is not always true" (p. 2); cisalhamento médio de "around 12 MPa for (Greek) bamboo" (p. 2); cinco razões de fragilidade das juntas (p. 2–3); degradação por umidade, insetos e agentes atmosféricos (p. 3); Structure from Motion e Agisoft Metashape (p. 3); YOLO e aprendizado profundo em SHM (p. 3); Unity 3D e Mixed Reality Toolkit (p. 5–6).

## 5. Metodologia

| Item | Dado | Página |
|---|---|---|
| **Estrutura** | cobertura espacial de Glubam e aço, 2017; 12 m × 3,6 m; 2 × 8 pirâmides; base 1200 × 1200 mm; altura 849 mm; planta 2400 × 9600 mm | p. 4 |
| **Local** | entrada da Zhejiang University, Yuhangtang, Hangzhou, China | p. 4 |
| **Drone** | DJI Mavic 2 Pro; sensor Sony FC220, 12,35 MP, imagem 4000 × 3000, lente 28 mm f/2.2, GPS embutido (Tabela 1) | p. 4 |
| **Plano de voo** | GSD de 0,5 cm/pixel; sobreposição horizontal de 80 % e vertical de 20 %; grade de 1 m × 1 m; Pix4D em voo livre | p. 4 |
| **Levantamento** | 459 fotos, 2,5 GB, 30 min | p. 6 |
| **Fotogrametria** | Agisoft Metashape (SfM); nuvem de 3 milhões de pontos em 6 h; malha de 952.634 pontos e 1.867.241 triângulos em 1,2 h | p. 6 |
| **Modelo** | simplificação em Rhinoceros 6 e plugin Mesh2Surface para CAD | p. 6 |
| **Pré-processamento** | KNIME (extensão de processamento de imagem): desfoque gaussiano, correção de cor, segmentação, redimensionamento; detecção de bordas para comparar t e t+1 | p. 5–6 |
| **Detector** | YOLOv5s6, 200 camadas, lote 32 (V100 b32), taxa de aprendizado moderada; treino com imagens do próprio drone e conjuntos públicos; duas classes: "deteriorated" e "not deteriorated" | p. 5, p. 7 |
| **Realidade** | Unity 3D + Mixed Reality Toolkit + Microsoft HoloLens 2; holograma com GPS em raio de 10 km | p. 5–6 |
| **Métricas do detector (mAP, precisão, recall, matriz de confusão)** | **não informa** | p. 5, p. 7 |

## 6. Principais achados

> Os itens abaixo são afirmações da fonte, não validações da curadoria.

- **O levantamento produziu 459 fotos em 30 minutos (2,5 GB)**, com GSD nominal de 0,5 cm/pixel — literal: "During the survey phase of the structure, 459 photos were taken (for a total of 2.5 GB) with a total time spent for the survey of 30 minutes." (p. 6).
- **A nuvem de pontos tem 3 milhões de pontos e levou 6 h; a malha tem 952.634 pontos e 1.867.241 triângulos e levou 1,2 h** — literal: "The generated point cloud contained 3 million points and took 6 hours to complete." (p. 6); "The mesh consisted of 952,634 points and 1867,241 triangles and took 1.2 hours to complete." (p. 6).
- **A estrutura medida é de Glubam e aço, com 2 × 8 pirâmides de base 1200 mm × 1200 mm e 849 mm de altura** — literal: "This structure is composed of 2 ×8 identical square pyramids, with the vertex positioned on the lower curb." (p. 4); "The base of each module is 1200 mm×1200 mm, while the height is 849 mm." (p. 4).
- **A comparação temporal de parafusos usa detecção de bordas entre quadros t e t+1**: a linha branca marca a borda em t e a vermelha em t+1; desvio significativo indica necessidade de análise (p. 6, Fig. 6).
- **O YOLOv5s6 foi treinado para duas classes e marca os parafusos com caixas delimitadoras** — literal: "there are two reference categories applied to the detection of objects: 'deteriorated' and 'not deteriorated'" (p. 7); "Fig. 7 highlights the results obtained on the structure under investigation through the identification of the selected bolts identifiable via the yellow bounding boxes." (p. 7).
- **O app exibe o holograma em um raio de 10 km e permite consulta remota** — literal: "the application allows to view the hologram by aligning the coordinates of the device with those of the structure within a radius of 10 km from it" (p. 6); permite também folha técnica dos materiais e modelo BIM compartilhado (p. 7).
- **O modelo 3D é importado para Unity e associado a scripts via Mixed Reality Toolkit** (p. 5–6), com fases de configuração descritas em lista (p. 6).
- **A obra declara limitações de dependência meteorológica e de comparação temporal** — literal: "the study has its limitations, such as the dependence on weather conditions during drone surveying and potential challenges in the temporal comparison methodology due to facility layout changes over time" (p. 8); e pede "validating 3D models through physical measurements" (p. 8).

## 7. Avaliação crítica

**Aderência à gaveta bambu-estrutural:** média — trata de estrutura construída em Glubam e da inspeção de juntas metálicas, mas é um trabalho de geodésica e visão computacional: não mede propriedade mecânica, não ensaia corpo de prova e não compara com norma.

**Potencialidades:** o fluxo é replicável e barato em relação a inspeção presencial (drone de consumo, software comercial, pipeline KNIME → Metashape → Unity); os tempos e volumes de processamento são declarados de forma verificável (p. 6); a ideia de comparar quadros t/t+1 com a mesma distância e ângulo de câmera é um método simples para acompanhar afrouxamento de conexões; o app tem dupla função (manutenção e divulgação), o que interessa a quem precisa comunicar estruturas de bambu.

**Limitações:** (i) caso único, de uma coberta, sem repetição em outra estrutura; (ii) nenhuma validação quantitativa do detector — não há mAP, precisão, recall, número de imagens de treino/teste nem matriz de confusão (p. 5, p. 7); (iii) nenhuma validação do modelo 3D contra medição física, o que a própria conclusão admite como trabalho futuro (p. 8); (iv) o alvo da detecção são parafusos de conexão, não o bambu em si — não há detecção de fissura, degradação ou ataque biológico no material; (v) a discussão descreve um "monitoring system" que "integrates sensors" (p. 8) sem que nenhum sensor tenha sido usado no estudo; (vi) o texto tem inconsistência de dimensões da estrutura (ver §9).

## 8. O que esta obra não autoriza afirmar

- **Não autoriza valor de resistência do bambu**: os 12 MPa de cisalhamento são citação de literatura (p. 2), não medição; não há ensaio de compressão, tração, flexão ou cisalhamento.
- **Não autoriza módulo de elasticidade, densidade nem teor de umidade**: nada disso é medido.
- **Não autoriza converter Glubam em bambu natural**: a cobertura é de Glubam (laminado colado) com aço; os resultados não se transferem para colmo.
- **Não autoriza afirmar precisão do detector**: sem mAP, precisão ou recall, não se pode dizer que o YOLO "acerta" uma porcentagem.
- **Não autoriza afirmar monitoramento contínuo com sensores**: o método é campanha de imagens, não instrumentação permanente (p. 8).
- **Não autoriza extrapolar para outras estruturas**: um caso, uma coberta, uma campanha.
- **Não autoriza dizer que o modelo 3D tem erro conhecido**: a acurácia é qualitativa ("Viewing the point cloud and 3D model illustrates the accuracy achieved by the process", p. 8) e a validação por medidas físicas é indicada como pesquisa futura (p. 8).
- **Não autoriza avaliar durabilidade ao longo do tempo**: há apenas um par de quadros t e t+1 (p. 6) e nenhum intervalo entre eles é informado.

## 9. Divergências internas e em relação ao corpus

1. **Dimensões da estrutura**: "consists of a space beam composed of Glubam and steel, with dimensions of 12 m x 3.6 m" (p. 4) × "the in-plane dimensions of this space structure are 2400 mm×9600 mm" (p. 4) — 12 m × 3,6 m contra 2,4 m × 9,6 m, com a mesma contagem de 2 × 8 módulos de 1200 mm de base (que dá 2,4 m × 9,6 m). Os dois conjuntos de valores não descrevem a mesma planta.
2. **Sensores**: a discussão afirma que "The monitoring system integrates sensors and data analytics to continuously evaluate the condition of bamboo structures" (p. 8), mas o método descrito (p. 4–6) emprega apenas fotos de drone, sem sensor embarcado ou instalado.
3. **Data do intervalo t/t+1**: a comparação temporal é apresentada como capacidade do método (p. 6), mas o intervalo entre as duas campanhas não é informado em nenhuma página.
4. **Literatura citada como se fosse da obra**: "the literature reports average shear strength values of around 12 MPa for (Greek) bamboo" (p. 2) — o qualificativo "(Greek)" é ambíguo no original e o valor não é medição dos autores.
5. **Chamada de figura**: "Fig. 3 4. shows a detail of the completed 3D model" (p. 6).
6. **Contagem de pontos**: a nuvem é declarada com "3 million points" e a malha com "952,634 points" (p. 6) — a malha é descrita em pontos e triângulos, critério diferente do da nuvem; a fonte não explica se 952.634 é o número de vértices.
7. Nada a registrar contra o corpus desta leitura: a ficha não foi confrontada com outras obras da gaveta.

## 10. Citação pronta

> BARRILE, Vincenzo; GENOVESE, Emanuela. **Bamboo structures: Innovative methods and applications for structural health monitoring and dissemination**. Advances in Bamboo Science, v. 7, art. 100079, 2024. DOI: 10.1016/j.bamboo.2024.100079. Artigo, Mediterranea University of Reggio Calabria (Itália). p. 1–9.
