---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Reprocessamento das 64: oito binários estavam trocados, cinco foram recuperados"
fonte_primaria: "verificação de cada um dos 64 pares ficha-binário contra o texto do PDF (CUSTODIA_64.json)"
data_revisao: 2026-12-04
responsavel_curadoria: Fabio Takwara
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
---

# Reprocessamento das 64 fichas do eixo

Primeira etapa do reprocessamento pela R4: **provar que o binário de cada ficha é a obra que a ficha
declara**. Não é formalidade — foi nesta etapa que apareceu o defeito mais grave do conjunto.

## O resultado

| regime | fichas |
|---|---|
| `pagina-de-original` — binário conferido, com sha256 e páginas | **61** |
| `referencia-bibliografica` — sem binário localizável | **2** |
| `custodia-parcial` — binário com parte das páginas | **1** |

Todas as 61 têm `arquivo_caminho`, `arquivo_sha256` e `arquivo_paginas` no front matter, medidos hoje.
Antes desta rodada, **nenhuma** das 64 tinha sha registrado.

## O defeito: oito fichas apontavam para outra obra

O teste que expôs isso foi o de **binário compartilhado**: seis grupos de fichas apontavam para o mesmo
arquivo. Um arquivo pode servir a duas fichas legítimas — mas não a quatro obras diferentes.

| ficha | o binário era | desfecho |
|---|---|---|
| Florestan Fernandes, *A Revolução Burguesa no Brasil* | a **resenha** do livro de Oliveira (5 p.) | recuperado: **430 p.**, Zahar, 2ª ed. |
| Barros e Monteiro 2022, resenha de *Morte e vida de grandes cidades* | Oliveira 2020, GeoSaberes | recuperado: **16 p.**, Novos Cadernos NAEA v.25 n.1, p. 371-385 |
| *Revista Agriculturas* v.4 n.2 (2007) | Souza et al. 2014, Pirituba/SEPÉ | recuperado: **36 p.**, o número inteiro |
| Lopes et al. 2018, enriquecimento de 500 quintais | os *quintais produtivos* 2024 | recuperado: **12 p.**, RBA v.13, p. 181-192 |
| Petersen et al. 2017, método de análise de agroecossistemas | os *quintais produtivos* 2024 (6 p.) | recuperado: **250 p.** |
| Nascimento et al. 2018, produção agroecológica | os *quintais produtivos* 2024 | **não localizado** no disco |
| Siliprandi 2009, tese | resumo de 3 p. de Siliprandi 2011 | **não localizado**: só existe o resumo |
| Siliprandi 2011, resumo | correto | mantido |

**Cinco recuperados, dois sem binário.** E o sexto problema, mais fino:

- **Petersen 2017** — além do binário trocado, a ficha citava «p. 163» e «p. 294 do PDF» num livro de
  **250 páginas**. O conteúdo existe, mas está em **p. 100** (entrevista semiestruturada, impressa 97) e
  **p. 133** (análise após a primeira etapa, impressa 130). Corrigido, com o motivo registrado.
- **Rolnik e Costa 2007** — a entrevista vai de p. 24 a 31, mas o binário tem só as quatro primeiras
  (24-27). Regime `custodia-parcial`: cita-se o que está em custódia, nada além.

## O que o teste de autor revelou, e o que ele não revela

Verificar se o sobrenome do autor aparece nas dez primeiras páginas pegou 4 fichas — mas **dois eram
falsos positivos**: em *Souza 2014* os autores reais são Schäfer e Gomide (o nome do arquivo está
errado, não o binário), e em *Marini 1973* o PDF é o correto **em espanhol**, com a capa sem texto.

**Falsos positivos que quase viraram erro de auditoria** — todos eram páginas legítimas:

- Marini cita *O Capital* t. III p. 180, *Grundrisse* p. 144, *El Capital* p. 505 — páginas **de Marx**,
  não do próprio Marini;
- *Quintais produtivos* cita «VEZZANI, 2015, p. 674» — outra obra;
- *Souza e Schneider 2022* cita «Furtado, 1973, p. 75» — outra obra;
- o Atlas da Violência traz uma **nota sobre** um erro antigo («apontou p. 144 num documento de 80
  páginas») — a menção não é citação.

A lição, e ela vale para o resto do acervo: **página fora da faixa do PDF não é erro por si; é sinal
para ler o contexto.** Nove dos dezenove casos eram citação de terceiro ou recorte com paginação
própria. Só o Petersen era erro real de referência.

## O que continua aberto nas 64

1. **31 fichas não têm nenhuma âncora de página** — declaram «PDF integral conferido» e não citam
   página nenhuma. Não podem ser citadas no estado da arte até receberem âncora, e o reprocessamento
   delas é leitura, não verificação.
2. **As 33 com âncora somam 2.249 referências de página.** A faixa foi conferida; a conferência por
   token, página a página, é a etapa seguinte e é a que custa tempo.
3. **Duas sem binário** (Nascimento 2018, Siliprandi 2009) e **uma parcial** (Rolnik e Costa 2007)
   ficam fora da citação até a custódia aparecer.

## Registro

`CUSTODIA_64.json` — as 64, com regime, caminho, sha256, páginas, nota e o motivo da correção onde
houve. É o documento que a auditoria confere: para cada ficha, o arquivo, o hash e o que mudou.
