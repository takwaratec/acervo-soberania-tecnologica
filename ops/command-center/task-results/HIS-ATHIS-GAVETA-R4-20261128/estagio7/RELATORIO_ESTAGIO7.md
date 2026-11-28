# Estágio 7 — primeira passagem do motor R38 sobre as 50 obras

**Lote:** `lote_motor` (18.176 unidades) · **Commit:** ver `MANIFESTO_GAVETA.txt`

## Resultado do motor

```
ESTADO=FAIL  READINESS=NAO_READY  UNIDADES=18176
G1: 0    G2: 0    G3: 14761    G4: 0    G5: 3291
G6: 0    G7: 0    G8: 0    G9: 0
```

**O que passa limpo:** estrutura (G1), vocabulário de papel (G2), rótulo estatístico (G4), span contra
âncora (G6), página (G7), decisão explícita (G8) e integridade do índice (G9) — **zero achados** em
18.176 unidades. Ou seja: a unidade é rastreável à página e ao bloco, e não mente sobre a própria forma.

**O que reprova:** G3 e G5 — o conteúdo numérico.

| Achado | Ocorrências |
|---|---|
| `VALOR_SEM_VARIAVEL` | 8,393 |
| `VALOR_SEM_UNIDADE` | 5,912 |
| `SEM_DENOMINADOR` | 3,291 |
| `NUMERO_NAO_DECLARADO` | 456 |

Unidades atingidas: **9,240 de 18,176** (51%), em **todas as 50 obras**.

## Por que isso é o retrato correto, e não um defeito a esconder

O emissor **não decide sentido** — é a regra que impede "a espécie floresce" onde a fonte diz "colmos
podem ser colhidos". Ele preenche span, página, região, texto e valores tipados; e marca `REVISAR` /
`UNKNOWN` em tudo que exige leitura. Variável e denominador **são leitura**: dizer que "394" é número
de famílias, de unidades ou de laudos exige o parágrafo inteiro e o contexto da obra. Portanto o FAIL
não é falha do motor: é a medida exata do trabalho que falta.

As 9,240 unidades exigem leitura integral para receber variável, unidade de medida e
denominador. As outras 8,936 já passam — não têm número material ou já vêm
tipadas.

## Defeito técnico encontrado e corrigido no caminho

O emissor **travava** em parágrafo de folha de aprovação: sequências de 40+ underscores/em-dashes
disparam backtracking catastrófico (medido: >4 s sem terminar em 444 caracteres; com a sequência
colapsada, 0,00 s). O montador agora colapsa runs de pontuação antes de emitir e **declara a
transformação** em cada unidade (`saneamento`). Unidades saneadas: **194** de 18.176.

## Próximo passo

Leitura delegada por obra — 50 subagentes, um por obra, com bloco de saída obrigatório: variável,
unidade, denominador e papel para cada unidade numérica, com página. Depois: meu gate sobre o agregado,
fichas, e auditoria Teco.
