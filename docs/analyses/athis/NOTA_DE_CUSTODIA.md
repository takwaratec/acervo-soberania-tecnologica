---
tipo_documental: documento-institucional
estado_documental: em-revisao-documental
titulo: "Nota de custódia — os três números do lote"
gaveta: his-athis
data_revisao: 2026-12-13
responsavel_curadoria: HIS-ATHIS
declaracao_ia: texto produzido com assistência de inteligência artificial, sob curadoria e responsabilidade do autor
---

# NOTA_DE_CUSTODIA — os três números do lote

Esta nota responde a uma pergunta só, e ela já apareceu em forma de erro. Uma versão anterior deste texto dizia citar 53 obras, e a contagem independente encontrou 23. Os três números seguem existindo, e nenhum deles é 53.

## Os três números, com o que cada um mede

**23 é o que o texto cita.** São os trabalhos que o estado da arte usa como fonte de afirmação, contados por autor e ano.

**116 é o que está custodiado.** São os binários distintos do eixo, um por `sha256`, no destino canônico. O número é maior que 23 porque a gaveta foi conferida inteira e o texto usa parte dela. Conferir inteiro e citar parte é o procedimento, não um erro de contagem.

**111 é o que a custódia entrega em nome de obra.** Dos 116 objetos, 111 nomes de arquivo são distintos. Cinco nomes aparecem duas vezes, com `sha256` diferentes, e a duplicação está preservada de propósito, porque descartar uma edição é decisão de curadoria e não efeito colateral de sincronização.

## Uma correção que a conferência obrigou

Cinco desses pares não eram duas edições do mesmo trabalho. Em cada um, um dos arquivos carregava o nome do outro, e a folha de rosto dizia outra obra. Os binários foram preservados, com os mesmos bytes e o mesmo `sha256`, e receberam o nome que a folha de rosto sustenta. O registro de cada correção, com nome anterior e nome atual, está no bloco `identidades_corrigidas` do manifesto de custódia.

Os objetos renomeados são a dissertação de Kurt Bergan sobre o Conjunto Pedro I, de 2005, o texto de Rute Imanishi Rodrigues sobre cidadania e habitação social, a pesquisa de satisfação dos beneficiários do programa federal, a monografia de João Batista Mendes da Silva Júnior sobre os Cariris Velhos, de 2023, e a tese de Ricardo Arendt Stiebler Couto sobre geoprocessamento no Sol Nascente.

## A relação entre eles, em uma frase

O texto cita 23 das 116 obras custodiadas, e as 116 incluem cinco pares que são o mesmo nome em arquivos diferentes, o que dá 111 nomes distintos.

## O que esta nota não faz

Ela não diz que as 116 foram lidas. Não foram. Ela não diz que as obras citadas têm ficha pronta no repositório, porque parte delas tem ficha em outra gaveta e parte não tem. Ela declara a aritmética, para que nenhum leitor externo precise deduzi-la.
