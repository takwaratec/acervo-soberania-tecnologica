---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Parecer Teco — v13 do estado da arte Soberania Social, rodada R7"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-20
---

VEREDITO: CORRIGIR_ANTES

V1 = PROBLEMA — A abertura declara a destinação ao Almanakê Aquara, nomeia a Lei nº 12.484/2011 e situa o papel do corpus (MD, linhas 27 e 247–251). Mas Morin aparece como “n. 1921”, sem a morte em 29/05/2026 (linha 53). Darcy é apresentado como fundador por designação do autor; a cronologia citada sustenta que planejou a UnB em 1959 e foi seu primeiro reitor em 1961, mas não o confirma como fundador (MD, linha 43; [biografias-dos-autores-fontes.md](docs/analyses/soberania-social/biografias-dos-autores-fontes.md), linha 28).

V2 = PROBLEMA — As passagens novas atribuem à cronologia de Darcy apenas os dados que ela registra, mas a fonte não sustenta “fundador” como confirmação; o texto chama isso de designação do autor (MD, linha 43). A afirmação sobre a morte de Morin também não foi incluída. Os sete saberes estão enumerados na linha 53, com remissão ao caderno 07, seção 9; não encontrei citação nova numerada nem alteração na bibliografia, que termina no item 53 (linha 431).

V3 = OK — Os hashes dos três artefatos coincidem com os valores do brief. Gereei o HTML a partir do MD com `gerar_html_estado_da_arte_soberania.py`; a saída teve SHA-256 `9bc46630e3199f8f6af6a9121bde0276c5b246fcfb68ec60373fbd365daa5cde` e comparou byte a byte com o HTML publicado. Não encontrei referência a recurso externo carregado no HTML. O índice aponta v13 como corrente e v12 como versão anterior ([index.md](docs/analyses/soberania-social/index.md), linhas 18–19).

V4 = OK — A bibliografia permanece com 53 itens (MD, linhas 333–431), e o índice mantém a v12. A abertura apresenta a destinação e a tese, com a linhagem intelectual nomeada no argumento (MD, linhas 23, 27 e 29); a distinção entre síntese interpretativa e tese autoral aparece na linha 21.

V5 = OK — Nas passagens novas, não localizei travessão. As qualificações de autoria aparecem junto aos nomes na identificação de Darcy e Morin (MD, linhas 43 e 53), e o texto declara que o leitor não precisa ser especialista (linha 33). Não identifiquei excesso de dois-pontos nessas passagens.

## ACHADOS NOVOS

- [ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md](docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md:43), linha 43 — A redação não confirma Darcy Ribeiro como fundador com base na fonte citada. O texto diz “O autor o designa como fundador”; o verbete custodiado registra planejamento da UnB em 1959 e primeiro reitor em 1961, mas não registra a fundação.
- [ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md](docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md:53), linha 53 — Morin aparece como “n. 1921”, sem a data de morte pedida no brief. O pedido de inclusão biográfica não foi atendido.

## NAO_CONSEGUI_CONFERIR

- Não conferi a afirmação externa de que Morin morreu em 29/05/2026: as fontes de identidade indicadas na cópia não documentam a morte. O que pude verificar é que essa informação está ausente da v13.
- Não conferi histórico de Git, remoto ou custódia no Drive, conforme o limite declarado para esta cópia.
- Não conferi as 53 citações antigas por página, conforme o escopo do pedido.

## LIMITE_ACEITO_POR_CORTESIA

- Aceitei sem confirmar a custódia no Drive e o histórico anterior da frente.
- Aceitei a referência à Lei nº 12.484/2011 “sem o decreto” como registro do estado da arte da frente BAMBU-POLITICA; não auditei essa frente nem sua fonte nesta rodada.
- Aceitei “fundador” apenas como declaração autoral presente no texto; isso não satisfaz o pedido de confirmação sustentada pelo verbete citado.