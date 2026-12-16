# Conferencia bidirecional da bibliografia — v12 (2026-12-08)

Instrumento: `conferir_bibliografia_v12.py` (por sobrenome + ano; aceita edicao antiga citada pelo ano da 1a edicao entre colchetes; citacao de dois autores casa pelo primeiro).

Saida medida:
- 55 entradas numeradas `[1]` a `[55]`; o encerramento diz «cinquenta e cinco obras».
- 50 chaves (autor, ano) distintas no corpo, 109 ocorrencias de citacao entre parenteses.
- Direcao A: **0 entradas sem citacao** no corpo. As duas que o teste estrito de ano nao casava sao:
  - [10] DICTIONARY OF CANADIAN BIOGRAPHY: citado no corpo como «(DICTIONARY OF CANADIAN BIOGRAPHY, verbete Kondiaronk)», sem ano; a entrada tem ano de acesso 2026. A convencao para obra de referencia e «verbete», aceita.
  - [30] MONTAIGNE: entrada «Londres, 1685 [1580]», corpo «(MONTAIGNE, 1580, ensaio 30)». Citacao pela 1a edicao declarada em colchetes, aceita.
- Direcao B: **0 citacoes autor-ano sem entrada**. Citacoes de dois autores (GRAEBER; WENGROW, SIMOES; LEDER, GARREFA; VILLA, OTONI; VILLA, WOOD JR.; MORAIS, RANGEL; FORMOSO, ARRIADA et al., BARROS; HOMMA, CERQUEIRA; BUENO) casam pela primeira autora da entrada.
- Dela Bandera 2023 [9], Maricato 2011 [27] e Ribeiro 2014 [41] existem na bibliografia citados no corpo por titulo sem ano («*Teoria do Brasil* (2014)»); conferido: o sobrenome "Ribeiro" esta no corpo; os demais, nao — **nao ha citacao com ano de [9] e [27]** (ver pendencia abaixo).


## Retificacao (mesma data, apos a rodada 2)

A conferencia final da v12 encontrou **3 entradas sem citacao autor-ano no corpo**: [9] DELA BANDERA 2023, [27]
MARICATO 2011 e [41] RIBEIRO 2014 (esta citada por titulo, sem autor-ano). Corrigido no mesmo commit:

- [9] e [27] foram **removidas** da bibliografia (nao eram usadas no corpo; a tese que lhes corresponderia esta
  sustentada por outras obras ja citadas, Dela Bandera 2025 e Maricato 2000/2003).
- [39] RIBEIRO 2014 (era [41] antes da remocao das duas entradas acima) ficou, e a citacao do corpo passou a `*Teoria do Brasil* (RIBEIRO, 2014)`.
- Bibliografia: 55 -> **53** entradas; o encerramento passou a dizer «cinquenta e tres obras».

Conferencia final: 53 entradas, 0 entradas sem sobrenome no corpo, 0 citacoes autor-ano sem entrada.
