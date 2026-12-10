---
schema: ACERVO_ACATAMENTO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Acatamento da rodada R6 — Teco sobre 92d2f87d: ciclo fechado, APTO_COM_RESSALVA sem ponto acionável"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
alvo_auditado: "92d2f87dbc0eb589a2ea6dded3e96882f10a3f7c"
veredito_do_auditor: APTO_COM_RESSALVA
pontos_abertos_declarados: 0
data: 2026-12-10
---

# Acatamento — Teco R6, e o fecho do ciclo

## O parecer

`VERDICT=APTO_COM_RESSALVA`, `PONTOS_ABERTOS=0`. O auditor confirmou o caso do solo fechado por duas mutações independentes — premissa alterada mantendo o percentual, e percentual alterado mantendo as premissas, as duas com exit 1 —, confirmou que **não sobrou nenhum outro caso em que o verificador procura string em vez de conferir valor**, e confirmou que o cabeçalho agora descreve o que o código faz.

O único item restante é limite declarado, e ele está escrito no cabeçalho do próprio script: o vocabulário numérico não distingue um número inventado de outro legítimo com o mesmo valor.

**Limite declarado não é pendência de conserto.** É o que a peça entrega ao auditor externo com o nome certo.

## O ciclo, seis rodadas

| Rodada | Achado | Desfecho |
|---|---|---|
| R1 | conta da piscina por mil; negativa de campo falsa; gate cego; 6 citações órfãs; Peru 19% | acatado e corrigido |
| R2 | cobre 22.500 L onde a conta dá 111; Rusch subdeclarado; régua do arsênio | acatado e corrigido |
| R3 | volume final ≠ água acrescentada; verificador parcial | acatado e corrigido |
| R4 | premissas codificadas, não lidas do texto | acatado e corrigido |
| R5 | percentual do solo procurado como string, não conferido | acatado e corrigido |
| R6 | nenhum acionável | **APTO_COM_RESSALVA** |

Cada rodada achou algo mais raso que a anterior. Isso é o sinal de fechamento: o que resta são limites de instrumento, e limite se declara.

## O que o ciclo ensinou, e fica registrado

**Três defeitos de conta, todos de unidade, todos na mesma seção.** Piscina por caixa d'água, volume de piscina por litro de efluente, volume final por água acrescentada. Nenhum era erro de multiplicação: eram erros de **o que a grandeza mede**. A regra que fica: nomear a grandeza antes de calcular.

**Uma negativa que já tinha sido apontada e não foi acatada.** O parecer anterior da frente classificou "durabilidade em campo não existe" como sustentada com excesso; a v5 ignorou e a R1 reencontrou. Acatamento registrado é o que impede o mesmo defeito de voltar — e ele voltou porque não foi escrito.

**Um instrumento que mentia sobre si mesmo, duas vezes.** Primeiro o auto-teste aceitava qualquer vermelho; depois o verificador de contas dizia ler premissas do texto e as tinha codificadas. Em ambos os casos o defeito não estava no que o instrumento media, mas no que ele **afirmava** medir. Cabeçalho de instrumento é afirmação testável, e cada frase dele precisa de um caso de mutação que a derrube.

## Estado

`em-revisao-documental`, `homologacao_automatica: false`. Nenhuma ficha homologada. Hash não é homologação, parecer de auditor interno não é homologação, e este documento não autoriza merge.
