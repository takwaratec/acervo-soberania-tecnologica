# Estágio 7 — leitura das 9.240 unidades numéricas e recomposição do lote

**Lote:** `lote_motor_v2` · **Commit:** ver `MANIFESTO_GAVETA.txt`

## O que foi feito

O motor reprovou **9.240 das 18.176 unidades** por não saber o que o número mede. Essas unidades
foram distribuídas em **91 partes** de até 124 KB e lidas por subagentes, um por parte, com brief
único (`BRIEF_ANOTACAO.md`) e saída JSONL obrigatória. Depois da leitura, o lote foi recomposto e
submetido de novo ao motor.

## Medição

| Etapa | Número |
|---|---|
| Unidades com achado G3/G5 | 9.240 |
| Partes de leitura | 91 |
| JSONL gravados | 91 |
| Unidades anotadas | **9.240** (cobertura 100%) |
| Problemas de formato na conferência | **0** |
| Declaradas `NAO_MEDIDA` (número que não mede) | 6.166 |
| Admitidas `ACEITA` pela leitura | 3.040 |
| Devolvidas a `REVISAR` (texto não permite decidir) | 34 |

### Motor antes e depois

```
ANTES   G3: 14761   G5: 3291
DEPOIS  G3:     0   G5: 2261   (estado FAIL, bloqueio só em G5)
```

G1, G2, G4, G6, G7, G8 e G9 seguem em zero nas 18.176 unidades.

## O que a recomposição exigiu do motor, e por quê

Duas mudanças, ambas declaradas e visíveis no diff:

1. **Categoria `NAO_MEDIDA`.** Número de lei, de artigo, de página ou de figura não é medida, mas existe
   no texto. Declarar `SEM_NUMERO` fazia o gate reprovar com `NUMERO_NAO_DECLARADO` — e apagar o valor
   para o gate passar seria mentira. A categoria nova exige **classificação exaustiva**: cada número do
   texto tem de estar em `valores_nao_medidos`, um por um. Se sobrar um, a unidade reprova com
   `NUMERO_NAO_CLASSIFICADO`. Nenhum número desaparece por ser declarado irrelevante.
2. **G3 e G5 não julgam unidade não admitida.** Unidade `REVISAR` não entra no corpus — o estado final
   já vira `REVISAR` por causa dela. Exigir tipagem de unidade não admitida só empurraria para inventar
   variável para zerar o gate.

## O que continua aberto: 2.261 unidades

Todas são `ACEITA` com percentual ou contagem **sem universo declarado no texto** — 2.140 contagens e
121 percentuais. A leitura não achou o denominador e não inventou. Consequência: essas unidades não
podem sustentar afirmação proporcional. É limite medido, não pendência de trabalho.

## Distribuição final das 18.176 unidades

- ACEITA: 4,297
- EXCLUIDA (`NAO_MEDIDA`): 6,302
- REVISAR: 7,577
- UNKNOWN: 0

## Rastreabilidade

Cada unidade anotada carrega `origem_anotacao` com o JSONL que a produziu. A lista integral das
`NAO_MEDIDA`, com motivo e trecho, está em `NAO_MEDIDA.json` — é a amostra que a auditoria deve abrir
para verificar se alguma medida de verdade foi declarada como não-medida.
