---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Leitura ancorada das 22: o que a abertura dos PDFs provou, e os 14 erros que ela encontrou"
fonte_primaria: "leitura página a página do binário de cada ficha, contra o que a ficha afirma"
data_revisao: 2026-12-04
responsavel_curadoria: Fabio Takwara
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
---

# Leitura ancorada: as 22 fichas

As 22 fichas em `sintese-sem-ancora` foram abertas uma a uma, contra o binário. O resultado não foi o
que eu esperava: o conteúdo das fichas resistiu, e o que caiu foram os **metadados**.

## Estado final do conjunto

| regime | fichas | o que passou a permitir |
|---|---|---|
| `pagina-de-original` | **17** | citar com página conferida no original |
| `custodia-parcial` | **3** | citar só a parte que o binário prova |
| `linha-de-extrato` | **1** | citar por linha (Rousseau) |
| `referencia-bibliografica` | **1** | atribuir, sem número |
| **total** | **22** | — |

Das 64 do eixo, o estado agora é: **55** `pagina-de-original`, **5** `custodia-parcial`, **3**
`referencia-bibliografica`, **1** `linha-de-extrato`. **63 com sha256**, **29 com âncora verificada**,
**683 âncoras** localizadas, **25 com offset de paginação declarado**.

## Os 14 erros que a leitura encontrou

Nenhum era erro de interpretação da obra. Todos eram erro de **registro do documento** — o tipo de erro
que ninguém pega lendo o texto, só abrindo a folha de rosto, a ficha catalográfica e os agradecimentos.

**Binários trocados (3)**
1. «O Povo Brasileiro» apontava para um artigo da *Novos Estudos* sobre o PT, de André Singer. O original
   recuperado tem 477 páginas.
2. «A pecuária e os SAFs no Projeto RECA» apontava para o artigo de Brienza Júnior et al. (2009), outra
   obra. A tese não existe no disco → `referencia-bibliografica`.
3. **Rousseau 1755** apontava para um artigo de Célia Abele (2024) *sobre* Rousseau e Graeber & Wengrow.
   Corrigido para o `Discours` de 1755 (348 p.) e para a transcrição de onde saem as linhas.

**Ano errado, que contaminou o nome do arquivo (1)**
4. Siliprandi: o pé da p. 116 traz a referência do próprio resumo — **v. 4, n. 3, p. 114-116, 2009**. A
   ficha dizia 2011, e o slug dizia 2011, propagando o erro para o estado da arte, o mapa de evidências,
   o índice da gaveta, o `CUSTODIA_64`, o `RASTREIO_EIXO_SOCIAL` e o `mkdocs.yml`. Renomeado e 15
   arquivos de referência atualizados.

**Natureza errada do documento (1)**
5. Ferreira 2023: a ficha chamava de **tese**; o termo de aprovação da p. 4 diz «obtenção do grau de
   Mestre». É **dissertação**. O título também estava abreviado.

**Campo declarado como ausente que existia (1)**
6. Otoni & Villa 2024: «Fomento: não informado». A p. 15 declara CNPq (Bolsa Produtividade nº
   311624/2021-9) e CAPES.

**Página citada que não existe no biário (1)**
7. Rangel 2020: «licença CC BY declarada na p. 194» num PDF de 23 páginas. A licença está na p. 23.

**Offset de paginação não declarado (3)**
8. Ludmila Correia: offset de 2 (o sumário declara a Introdução na p. 15; ela começa na p. 17 do PDF).
9. Petrone: offset de 2 (a p. 4 do PDF imprime 6).
10. Ribeiro 2014: offset de 20 — conferido em duas âncoras independentes (p. 27 imprime 7; p. 40
    imprime 20).
11. Santos 2001: **sem offset constante** — a p. 9 do PDF é a p. 18 do livro. As citações passaram a usar
    a página do PDF, com isso declarado no campo.

**Erro de digitação da fonte, preservado (1)**
12. Ribeiro 1999 (resenha): o original escreve «padrão **perférico**». A ficha grafava «periférico» sem
    sinalizar. Agora vem com `[sic]` e página.

**Dado de campo omitido que existia (2)**
13. Tomé-Açu: 274 questionários preenchidos (um por propriedade), 198 aproveitados, 76 descartados por
    incompletos (p. 2) — o dado que sustenta a amostra.
14. Thielke: o questionário tinha 35 perguntas sobre o assentamento antigo e 41 sobre o novo conjunto
    (p. 34).

## O que não foi promovido, e por quê

**Os três perfis acadêmicos** (Letícia, Ludmila, Sonaira) ficaram em `custodia-parcial`. O binário de cada
um é **um artigo ou uma tese da pessoa**: prova autoria, afiliação e recorte da pesquisa — não prova
doutorado, cargo docente, conselho profissional nem coordenação de laboratório. Cada ficha agora diz, no
corpo e no campo, qual metade tem lastro.

**O Ecovida** entrou em `custodia-parcial` pelo mesmo motivo: a ficha é de origem **web**, sem binário
próprio. O Caderno de Formação de 2004 (48 p.) documenta o sistema de certificação participativa e o
selo, mas não os números atuais de núcleos e grupos.

## O método que funcionou, e o que ensinou

Localizar cada número, nome e conceito da ficha **dentro do PDF**, pela página. Quando o número aparece
onde a ficha diz, a ficha está ancorada. Quando não aparece, há duas causas — paráfrase ou binário errado —
e a segunda é grave: foi assim que os três binários trocados apareceram.

**Zero resultado é o detector.** Uma ficha que não acha nada no próprio PDF quase sempre aponta para
outra obra.

## O que continua sem solução

- **Pessoa 1997**: 380 páginas de imagem, sem camada de texto. OCR não autorizado. Segue
  `custodia-sem-ocr`.
- **Três fichas em `referencia-bibliografica`** sem binário: Nascimento 2018, Siliprandi 2009 (a tese),
  RECA/USP. Para citar com página, é preciso o exemplar.
- **O binário do Siliprandi 2009 (a tese) não está no disco** — apenas o resumo de 2009 está ancorado.
