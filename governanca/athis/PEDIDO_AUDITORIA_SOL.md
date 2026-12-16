# Pedido de auditoria externa — estado da arte de ATHIS

**Para** auditor externo (Sol)
**Objeto** um texto de 15 seções sobre assessoria técnica em habitação de interesse social, o PDF correspondente, e a custódia das obras que o texto cita
**Data** 10 de dezembro de 2026

## O que você recebe

1. O texto-fonte, em `docs/analyses/athis/estado-da-arte.md`, na PR 259, `https://github.com/takwaratec/acervo-soberania-tecnologica/pull/259`, branch `hermes/athis-estado-da-arte-publico-20261210`. O PDF não entra no repositório, porque o check de governança recusa PDF rastreado. Ele está na custódia, em `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/his-athis-gaveta-r4-20261210/peca/estado-da-arte.pdf`, 79.370 bytes, sha256 `f7fa663796e60edc555b5e578815bda036c94212e18c0b8abe169433d164fa97`.
2. O manifesto de custódia em `docs/analyses/athis/MANIFESTO_CUSTODIA.json`, que lista as 116 obras com `sha256`, `bytes` e `drive_id`.
3. Os binários, no Drive, em `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/his-athis-gaveta-r4-20261210/pdf`, um arquivo por obra, nomeado pelo prefixo do `sha256`. O `sha256` local foi conferido contra o do provedor em 116 de 116 objetos.

O texto é público. Ele não traz página, não traz marcação de revisão, não traz nota de método e não traz nenhuma referência a auditoria. Isso é deliberado, e é o primeiro ponto que você deve testar, porque a ausência de aparato é o que permite a um texto afirmar mais do que a fonte sustenta sem que ninguém perceba.

## As quatro afirmações que eu peço que você teste, e não o texto em geral

Auditoria de texto inteiro devolve elogio ou lista difusa. O que serve é você tentar derrubar o que eu afirmo. São estas.

**Primeira, a inversão central.** O texto afirma que a habitação de interesse social brasileira não falha por falta de conhecimento técnico no canteiro, e sim por falta desse conhecimento no projeto e no lote. O número que sustenta isso é uma decomposição por fase em que o índice de projeto fica em 0,636 com pilares e 0,685 sem pilares, o planejamento do canteiro em 0,823 e a execução em 0,914. Refaça essa leitura no estudo de Abreu, Marchiori e Signor e me diga se a ordem se mantém, se os indicadores medem o que eu digo que medem, e se a escala permite comparar as três fases.

**Segunda, a escala do dinheiro.** O texto afirma que oito anos de fomento do conselho profissional somaram 23 milhões de reais, e que a execução federal do período anterior contratou 978 propostas com 18 por cento de conclusão. Verifique os dois números na fonte, verifique se o segundo se refere ao mesmo universo que o primeiro, e me diga se a comparação entre eles é legítima ou se eu estou somando grandezas que não se somam.

**Terceira, o que o texto NÃO afirma.** O texto diz explicitamente que nenhuma fonte mede o contrafactual, que nenhuma mede o custo da inadequação e que nenhuma mede famílias atendidas. Procure uma obra, no conjunto custodiado ou fora dele, que me contradiga. Se existir estudo que mede o custo da inadequação habitacional por família no Brasil, o texto está errado numa seção inteira e eu preciso saber.

**Quarta, a atribuição.** Cada afirmação sobre conteúdo de fonte está atribuída a autor e ano. Verifique se alguma está atribuída a quem não a disse, sobretudo nos pontos em que eu resumo a posição de um autor em uma frase. Atribuição trocada é o defeito que mais aparece neste tipo de texto e o que menos aparece em conferência automática.

## Como responder

Um parecer por afirmação, com veredito em uma palavra por item (`CONFIRMA`, `CONTRADIZ`, `NAO_VERIFICAVEL`), e em cada `CONTRADIZ` o arquivo e a página do binário em que você leu o contrário. Depois do bloco por item, um parágrafo dizendo o que o texto deveria dizer e não diz, se você achar que há algo assim. No começo do parecer, em maiúsculas, se você concluir que o texto não serve ao uso a que se propõe.

Se você encontrar erro meu de leitura, escreva isso na primeira linha sem cerimônia. O texto foi produzido com assistência de inteligência artificial sob curadoria do autor, e a hipótese mais provável de erro é justamente a de quem leu rápido e resumiu bem.

## O que eu não estou pedindo

Não estou pedindo revisão de estilo, de extensão ou de estrutura. Não estou pedindo que você concorde com a tese. Não estou pedindo que você audite as 116 obras, e sim que teste as quatro afirmações acima e que use a custódia para isso.

## O que esta custódia não prova

Ela prova integridade de byte e presença do arquivo. Não prova que a edição é a melhor disponível, não prova que o texto a interpreta bem, e não cobre duas obras que ficaram fora do conjunto por decisão registrada, `scotton-2020-assistencia-tecnica.pdf` e `schallenberger-2023-assistencia-tecnica.pdf`, que estão em quarentena e não são citadas no texto.
