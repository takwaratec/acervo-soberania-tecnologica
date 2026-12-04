---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Repasse do Release 1 à revisão documental: 56 fichas, e o que isso muda"
fonte_primaria: "decisão do soberano de 2026-12-04; medição do front matter das 197 fichas do eixo"
data_revisao: 2026-12-04
responsavel_curadoria: Fabio Takwara
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
---

# Repasse do Release 1 à revisão documental

Decisão do soberano: **tudo o que está homologado no Release 1 passa a `em-revisao-documental`**, é
reprocessado pela R4, e a custódia de tudo o que for citado é obrigatória. Nada se apaga.

## 1. O que foi medido antes

Estado das 197 fichas do eixo, antes do repasse:

| estado | quantas |
|---|---|
| em-revisao-documental | 141 |
| **homologado-documentalmente** | **31** |
| edicao-publica-conformada (legado) | 16 |
| curado (legado) | 9 |

**56 fichas** declaravam estado de conclusão. Elas são o objeto do repasse.

## 2. O que foi feito, e o que não foi

Foi feito o mínimo que a decisão exige e que não destrói rastro:

- `estado_documental` passou a `em-revisao-documental` nas 56;
- o estado anterior ficou preservado em **`estado_anterior`**, com os legados mapeados
  (`edicao-publica-conformada` e `curado` → `homologado-documentalmente`);
- entrou um campo **`repasse_r4`** nomeando a decisão e a data;
- **nada foi apagado**, e nenhuma ficha perdeu o histórico de que já esteve homologada.

Resultado medido: **197 de 197 fichas do eixo em `em-revisao-documental`**, zero em estado de
conclusão.

## 3. O que o repasse significa na prática

`em-revisao-documental` não é «arquivo morto»: é o estado em que a ficha **não pode ser citada como
conferida** até passar de novo pela régua. Consequências diretas:

1. **Nenhuma ficha do eixo sustenta afirmação pública** até o reprocessamento. Foi por isso que o
   estado da arte v4 pôde ser escrito com 12 obras: eram as únicas com prova de página.
2. **Toda citação que entrar no texto a partir daqui exige custódia.** Não há exceção por estado
   anterior nem por prestígio da obra.
3. **A homologação de ontem não vale hoje.** Quem lê a ficha vê `estado_anterior:
   homologado-documentalmente` e entende que houve conclusão que foi revista — não que nunca houve.

## 4. O que falta para o reprocessamento, medido

O reprocessamento pela R4 exige, por ficha: binário em custódia, extração ancorada, ficha nova pela
régua, e página de original conferida. O que já se sabe do conjunto:

| item | situação medida |
|---|---|
| fichas com binário casado por texto | **106** de 197 |
| fichas com binário em custódia privada e sem OCR | 1 (Pessoa 1997, 380 p. de imagem) |
| fichas sem binário e em regime de referência | 9 |
| binários do eixo sem ficha | 77 (411 MB) |

Ou seja: **106 fichas podem entrar no reprocessamento hoje**; 10 não podem; e há 77 obras em disco
que ainda não têm ficha e entram na fila depois.

## 5. O que foi adquirido nesta rodada

Cinco documentos, todos em acesso aberto, com sha256, em
`_privado/fontes-academicas/lote-mqtf-20261204/`:

- Cruz e Carvalho **2025**, *Acordos de compensação tecnológica e industrial no Exército* (24 p.),
  DOI `10.56238/revgeov16n5-102` — duas pesquisadoras do consórcio;
- Ferko **2025**, *Desafios e oportunidades para desenvolvimento sustentável* (18 p.),
  DOI `10.18227/2237-8057rarr.v17i1.8470`;
- Carvalho **2020**, *Em busca de uma nova tecnologia de gestão* (20 p.),
  DOI `10.36882/2525-4812.2020v6i14p43-61`;
- *Sustentabilidade e tecnologia na Amazônia* **2023** (17 p.), DOI `10.24857/rgsa.v17n1-020`;
- **Unicef**, *Violência contra crianças e adolescentes na Amazônia Legal (2021-2023)* (64 p.) —
  a fonte que corrige os números do DIAG_009.

## 6. Os números do dossiê MQTF: dois não existem, um foi retorcido

Registro completo em `NUMEROS_DIAG009_CONFERIDOS.md`. Em resumo:

- **4,3%** — não localizado no Atlas da Violência 2024 nem no Unicef. **Sem fonte, sai do texto.**
- **36,8%** — existe no Unicef p. 30, mas é **taxa por 100 mil** numa tabela, não percentual acima da
  média. Os percentuais verdadeiros são **24,1%** (geral) e **33,4%** (10 a 14 anos).
- **80%** — formulação de imprensa (El País, 2020) citando pesquisa da **OIT de 2004**. Se for usado,
  é citação encadeada, com ano declarado.

O que entra no lugar, com página: 141,3 por 100 mil (Unicef p. 30); 24,1%, 26,7%, 42,7% e 33,4%
(Unicef p. 30); 166,5 contra 136,8 por 100 mil em faixa de fronteira (Unicef pp. 7 e 35); 12.477
mulheres vítimas de violência sexual notificada no Brasil em 2022, 8,9% (Atlas 2024, p. 48).

## 7. O que fica aberto

- **Os estudos do Jordão, Juruá e Rio Branco nunca foram digitalizados** (palavras do soberano). Não
  há o que adquirir: o regime é leitura humana de documento físico, quando e se ele for localizado.
- **Dois artigos das pesquisadoras do consórcio** (Cruz 2008, Araújo s/ ACV) não têm DOI na ficha e a
  busca por autor devolve homônimos. Precisam do identificador para serem adquiridos.
- **As 56 fichas repassadas** só saem de `em-revisao-documental` quando forem reprocessadas — e o
  reprocessamento é trabalho de rodada própria, com o binário na mão.
