---
schema: NOTA_DE_TRABALHO_V1
tipo_documental: sintese-critica
titulo: "Nota R4 — alinhamento da redação ao achado de 1980, à edição brasileira de 2004 e ao manual IStructE 2025"
frente: BAMBU-PASSIVO-AMBIENTAL
gaveta: bambu-passivo-ambiental
estado_documental: em-revisao-documental
homologacao_automatica: false
data: 2026-12-23
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana; ajustes de redacao conferidos nas fontes custodiadas em R3"
---

# Nota R4 — alinhamento da redação

## 1. O que mudou e por quê

O estado da arte R2 entrou na `main` (PR #472) antes de dois achados da rodada R3 (PR #473): o
capítulo de 1980 lido na íntegra e a situação da edição brasileira do manual. Esta rodada alinha a
prosa, a linha do tempo, o mapa de confiança, a agenda e as referências, sem mudar as notas R3.

### 1.1 A advertência sanitária e a provisão pública começam em 1980, não em 1981

- `estado-da-arte-passivo-bambu.md`: síntese executiva; linha do tempo (1980 passa de B a D; 1981
  registra a retomada); mapa de confiança (linha "Histórico até 1980", "Responsabilidade
  pública/rural", "Destinação na literatura institucional", "Adaptação em extensão rural"); agenda
  histórica (IDRC 1980 sai das pendências); referências.
- `LEITURA_estado-da-arte-passivo-ambiental.md`: títulos e texto das seções 1 e 2 passam a
  1980–1981; citadas duas passagens de Liese 1980, p. 172 ("componentes venenosos ... precauções
  higiênicas ... difíceis de observar"; "gratuitamente, ... como contribuição do governo ao
  bem-estar do povo"); nota de que nem 1980 nem 1981 trazem orientação de destinação; seção 3 com o
  parágrafo novo sobre a §A5.7.3 do manual IStructE 2025 (p. 63); limites ajustados (1980 lido;
  1959, 1963, 1968, 1985 e 1987 pendentes).

### 1.2 Edição brasileira do manual: maio de 2004, Instituto do Bambu (INBAMBU)

- A linha "2003–2005 / tradução de data a precisar" vira "2004 (1ª edição eletrônica, maio)"; o
  expediente (p. 28) nomeia os tradutores/adaptadores e o Instituto do Bambu como iniciativa; a ONG
  de Maceió figura com o CNPJ 05.478.561/0001-14, baixado em 20/06/2025. Referência da LEITURA (nº
  14) e do estado da arte atualizadas. A edição original da EBF segue indicada como de 2003.

### 1.3 Manual IStructE 2025 já no corpo da LEITURA

- Nova linha 2025 na linha do tempo (D) e referência nº 26 da LEITURA; menção à citação do
  Compendium (A5.10) e da nota TGN03 da Arup (A5.11).

## 2. Matriz e HTML

- `MATRIZ_CONTINUIDADE_LOTE0_20261223.csv`: H1980 (B→D; entrada 165–172; hash do capítulo), H2025I
  (P→D; A5.7.3, p. 63; hash do manual), H2019 (hash do PDF), sem mudança de contagem (36 linhas).
- HTML da edição de leitura regerado pelo gerador da gaveta: 13 seções, 33 links externos, 7 checks
  verdes; `validate_frontmatter`: 0 erros.
- `PENDENCIAS_AQUISICAO_R3_20261223.json` segue como o snapshot das pendências; não foi renomeado.

## 3. O que permanece pendente

FAO-EPTA 1106 (1959); Liese & Grover (1961); Liese (1963, 1968, 1985, 1987); Compendium (2003)
integral; volume IDRC integral; INBAR (2022) (captura truncada); BamCraft (2012); Arup TGN03 (2018);
van der Lugt & King (2019); Bamboo U (página 403); Liese/Gutiérrez/González (2002); Kaminski et al.
(2022); ficha própria de Liese 2019, de Liese 1980 e do manual IStructE.

## 4. Correções do parecer sobre a PR #475

Aplicadas na mesma branch:

- **Manual IStructE, §A5.4 (pp. 59–60) incluído** no estado da arte (linha do tempo, mapa de
  confiança), na LEITURA (nova seção 9, com as etapas: subprodutos do tratamento, poeira e aparas,
  lixiviação, limites à reciclagem e compostagem, queima só em incinerador aprovado, risco de
  combustível doméstico em projetos humanitários e países de renda baixa e média) e na matriz
  (H2025I). Ficha científica integral criada:
  [`ficha-istructe-2025-manual-iso22156.md`](ficha-istructe-2025-manual-iso22156.md).
- **"Norma de engenharia" corrigido**: o documento é manual de orientação para aplicar a ISO
  22156:2021, não a norma; retirada a expressão do título de seção e da prosa.
- **2025 reposicionado**: a discussão saiu da seção 3 (1994–2003) e virou a nova seção 9 da LEITURA;
  as duas seguintes passaram a 10 e 11.
- **CNPJ do INBAMBU fora da narrativa científica**: removido do estado da arte, da LEITURA, das
  referências e da peça do Almanakê; a informação fica na seção 7 da NOTA_R3 (registro institucional).
- **WBO**: consulta de 23/12/2026 à página pública do certificado (3 categorias de acreditação —
  facilitador US$ 100, instituição de formação US$ 300, instituição acadêmica US$ 500 — e US$ 5 por
  certificado de aluno, com número de série verificável); sem currículo ou padrão de competências por
  área. Anúncio do curso de Sumatra (6–11/04/2026) nomeia facilitação de Munir Vahanvati e Gilbert
  Anton Murrer e palestra de Jörg Stamm; a página do workshop confirma edições em 2025 e 2026 e
  anuncia 2027 (19–24/04). Materiais, rubricas e provas de avaliação seguem pendentes.

## 5. Correções do parecer de reavaliação (2026-12-24)

- **Vínculo autoral**: corrigida a frase que atribuía a S. Kaminski e L.-F. Lopez a autoria do caso
  filipino de 2022 (Kouyoumji, Heisel e Lopez). O elo é só L.-F. Lopez; S. Kaminski é autor da nota
  técnica da Arup (TGN03, 2018), citada como A5.11. Corrigido na ficha do manual e na LEITURA.
- **Paginação**: a seção A5.4.2 está na p. 59 impressa (PDF p. 70), não na 60. Corrigido na ficha
  (texto e tabela).

## 6. WBO — aprofundamento de 2026-12-24

- **Sumatra 2025** (7–12 jul. 2025, Orangutan Haven; Giant Grass e Orangutan Haven): ementa lista
  «Bamboo Treatment – learn preservation methods for durability and weather resistance»; equipe
  Munir Vahanvati, Gilbert Anton Murrer e Andi Gurusinga; convidado Jörg Stamm.
- **Sumatra 2026** (6–11 abr. 2026): a página do Orangutan Haven (17–20/04/2026) registra o
  reconhecimento oficial como *World Bamboo Certified Training* e descreve o currículo como «Sustainable
  Sourcing: … application of treatment methods» + «Advanced Engineering: … geometry» + builds; público
  das Filipinas, Áustria, Alemanha e França; confirma retorno em 2027.
- **Veneza 2026** (8–12 jul. 2026, Bamboo Architecture Company e VERAS, WBO-certificado): sessões com
  «bamboo treatment, structural logic, assembly techniques».
- Nenhum desses anúncios publica ementa detalhada, substância, gestión de resíduo ou critério de avaliação
  do tratamento; permanece pendente material de curso e rubrica.
