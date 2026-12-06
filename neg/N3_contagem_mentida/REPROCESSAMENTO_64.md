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


## Segunda etapa: as fichas sem âncora de página

Trinta e uma fichas não tinham **nenhuma** referência de página. Tentei recuperar âncora por casamento
de citação literal (60+ caracteres normalizados) contra o texto do próprio PDF. O resultado separou o
conjunto em dois, e nenhum dos dois é «pronto»:

**Sete recuperaram âncora de verdade** — 294 citações localizadas no binário, com página:

| ficha | âncoras |
|---|---|
| Furtado 1959, *Formação Econômica do Brasil* | **284** |
| Rousseau 1762, *Du contrat social* | 3 |
| Promovendo a soberania alimentar | 2 |
| Agroecologia e soberania alimentar (PDS Mário Lago) | 2 |
| Cardoso e Lopes 2022 (ATHIS) | 1 |
| Chaves, Monzoni e Artuso 2019 (Belo Monte) | 1 |
| Lobo et al. 2018 (varal produtivo) | 1 |

A ficha do Furtado é o caso extremo: 284 citações conferidas página a página no binário. Ela deixa de
ser «síntese» e passa a ser **extrato ancorado** — o melhor regime que existe, e o único que permite
citar 284 passagens com página.

**Vinte e duas não têm âncora** e passam a `sintese-sem-ancora`. Delas, **doze afirmavam «PDF integral
conferido»** — o que é contraditório com não citar página nenhuma. A `fonte_primaria` delas foi reescrita
para o que é factualmente verdadeiro: *binário em custódia; leitura sem anotação de página*. Não é
acusação de leitura falsa: é o registro de que a leitura, se houve, não deixou rastro verificável. Sem
rastro, não há paridade de citação.

## O estado final das 64

| regime | fichas | o que permite |
|---|---|---|
| `pagina-de-original` | **39** | citar com página conferida |
| `sintese-sem-ancora` | **22** | citar como referência, **nunca** com página |
| `referencia-bibliografica` | **2** | atribuir, sem número |
| `custodia-parcial` | **1** | citar só as páginas em custódia |

**63 das 64 com sha256** no front matter (a que falta é justamente uma das duas sem binário).
**20 com `offset_paginacao` declarado** e conferido contra o total do PDF. **7 com âncora verificada**,
somando **294 citações localizadas** no binário. Antes desta rodada, nenhuma das 64 tinha sha, 31 não
tinham página e nenhuma tinha offset declarado.

## O portão que passou a impedir a volta do defeito

Três checagens novas, todas com controle negativo reprovando e restauração voltando a PASS:

1. **Regime que afirma custódia exige `arquivo_caminho`** — declarar `pagina-de-original` sem apontar o
   arquivo é exatamente o defeito que esta rodada corrigiu.
2. **Página citada acima do total do PDF exige `offset_paginacao`**, e o offset tem de **fechar a
   aritmética**: `offset < página <= offset + total`. Aceitar a mera presença do campo deixaria passar
   `offset: 999` num livro de 80 páginas — atalho que produz PASS.
3. **Páginas de outras obras citadas dentro da ficha** (`paginas_de_terceiros`) e **páginas não
   custodiadas** (`paginas_nao_custodiadas`, só em regime `custodia-parcial`) saem da conta, mas
   precisam estar **nomeadas** — não basta não olhar para elas.

E a medição passou a considerar **só o corpo** da ficha: no front matter, «p. 589-610» é a faixa do
periódico e «p. 194» pode ser a página da licença. Metadado não é citação.

## O que ainda falta, sem enfeite

1. **As 22 sem âncora precisam de leitura ancorada** — abrir o PDF e marcar a página de cada afirmação.
   Não há atalho: inferir página por proximidade é como se inventa citação.
2. **As 39 com página precisam de conferência por token**, página a página. A faixa já foi conferida; o
   conteúdo de cada página, não.
3. **Uma ficha continua em custódia parcial** (Rolnik e Costa 2007): as páginas 28 a 31 da entrevista
   não estão no binário, e as afirmações que dependem delas estão marcadas com **†**. Para citá-las com
   página, é preciso o exemplar completo.
4. **Duas sem binário** (Nascimento 2018, Siliprandi 2009) seguem em `referencia-bibliografica`.

## Registro

`CUSTODIA_64.json` — as 64, com regime, caminho, sha256, páginas, nota e o motivo da correção onde
houve. É o documento que a auditoria confere: para cada ficha, o arquivo, o hash e o que mudou.
