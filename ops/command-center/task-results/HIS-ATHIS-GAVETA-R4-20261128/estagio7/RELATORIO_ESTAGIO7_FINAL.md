# Estágio 7 — resultado final do lote numérico (após decisão do soberano)

**Lote:** `lote_motor_v2` · **Commit:** ver `MANIFESTO_GAVETA.txt`

```
ESTADO=REVISAR  READINESS=NAO_READY  UNIDADES=18176
G1: 0  G2: 0  G3: 0  G4: 0  G5: 0  G6: 0  G7: 0  G8: 0  G9: 0
```

**Todos os nove gates em zero.** O estado é `REVISAR` porque 7.744 unidades de prosa não tiveram
papel semântico decidido — nenhuma delas tem número pendente.

## Distribuição das 18.176 unidades

- **ACEITA:** 4,158 — medida tipada com variável e unidade
- **EXCLUIDA:** 6,447 — número que não mede (lei, artigo, página, figura) ou percentual sem universo
- **REVISAR:** 7,571 — prosa sem número tipado; papel semântico não decidido

## Decisão do soberano aplicada nesta rodada

Contagem absoluta ("561 palafitas", "3.000 unidades", "134 dias") **passa a ser aceita como medida
completa** — não se exige universo de uma contagem. Percentual **continua exigindo universo**: as
**145 unidades** que davam fração sem total foram excluídas com motivo, porque "73% de quê?" sem base
não sustenta afirmação. Aceitos com universo declarado: **585** percentuais.

## As duas mudanças de gate, registradas para auditoria

1. `NAO_MEDIDA` com classificação exaustiva por valor (nenhum número fica sem classificação).
2. G5 só julga `PERCENTUAL`; `CONTAGEM` não precisa de denominador.

Ambas estão no commit do motor e no self-test (18 verificações, todas OK).
