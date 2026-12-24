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
