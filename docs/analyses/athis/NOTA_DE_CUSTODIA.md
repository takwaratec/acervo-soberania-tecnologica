---
tipo_documental: documento-institucional
estado_documental: em-revisao-documental
titulo: "Nota de custódia — os três números do lote"
gaveta: his-athis
data_revisao: 2026-12-12
responsavel_curadoria: HIS-ATHIS
declaracao_ia: texto produzido com assistência de inteligência artificial, sob curadoria e responsabilidade do autor
---

# NOTA_DE_CUSTODIA — os três números do lote

Esta nota existe para fechar uma pendência que o merge da PR 259 deixou declarada em commit, e ela responde a uma pergunta só. O texto diz 53, a PR diz 116, o manifesto lista 116. O que é cada um.

## Os três números, com o que cada um mede

**53 é o que o texto cita.** São as obras que o estado da arte usa como fonte de afirmação. O número é do autor do texto e não descreve o lote.

**116 é o que está custodiado.** São os binários distintos do eixo que estavam na árvore de trabalho e subiram para o destino canônico, um por `sha256`. Esse número é maior que 53 porque a gaveta foi conferida inteira e o texto usa parte dela. Conferir inteiro e citar parte é o procedimento, não um erro de contagem.

**111 é o que a custódia entrega em nome de obra.** Dos 116 objetos, 111 nomes de arquivo são distintos. Cinco estão custodiados duas vezes, com `sha256` diferentes, porque são edições ou digitalizações diferentes do mesmo trabalho, e o nome repetido é o nome do trabalho e não do arquivo. A duplicação está preservada de propósito, porque descartar uma edição é decisão de curadoria, não efeito colateral de sincronização.

## A relação entre eles, em uma frase

O texto cita 53 das 116 obras custodiadas, e as 116 incluem cinco pares que são o mesmo trabalho em arquivos diferentes, o que dá 111 nomes distintos.

## O que esta nota não faz

Ela não diz que as 116 foram lidas. Não foram. Ela não diz que as 53 citadas têm ficha pronta no repositório, porque sete não têm, e isso está declarado no pedido de auditoria. Ela apenas declara a aritmética, para que nenhum leitor externo precise deduzi-la.
