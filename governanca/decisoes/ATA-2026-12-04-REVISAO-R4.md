# Ata de decisão — política de revisão do Acervo pela régua R4

| campo | valor |
|---|---|
| `ata_id` | `ATA-2026-12-04-REVISAO-R4` |
| `data` | 2026-12-04 |
| `autoridade` | Fabio Takwara — soberano |
| `registrou` | Hermes, regente MTCC/R4 |
| `estado` | VIGENTE |
| `base` | `origin/main` `75200a01` |

## 1. O ato

Fica estabelecido que **todo o acervo do Release 1 será revisto pela régua R4**, porque o Release 1 não
passou por essa régua.

Consequência direta e declarada pelo soberano: **reabrir ficha homologada é política permanente da R4**,
não caso isolado. O estado `homologado-documentalmente` deixa de ser terminal no acervo: expressa que a
ficha foi conferida por uma régua **anterior** à R4, e não que ela está dispensada da R4.

## 2. Palavra do soberano

Transcrição literal da decisão, 2026-12-04:

> "reabrir ficha homologada é política permanente da R4, já que o release 1 não passou pela nossa régua
> da R4 e, portanto, todo o acervo terá que ser revisto."

Complemento, sobre a custódia (mesma data, decisão anterior, registrada na seção 3):

> "custodia obrigatoria de tudo que for citado"

## 3. Os dois atos que esta ata substitui como registro

Antes desta ata, as duas decisões existiam **apenas** como campo de front matter dentro de fichas de uma
branch de frente (`repasse_r4`), e `grep` na `main` por `2026-12-04` ou por "custódia obrigatória" devolvia
zero arquivos. Registro que só existe dentro do objeto que ele governa não é registro: é anotação.

A partir desta ata:

1. **Revisão integral pela R4** — toda ficha do acervo é matéria da R4, inclusive as homologadas.
2. **Custódia obrigatória de tudo que for citado** — afirmação que entra em texto do acervo só se sustenta
   em fonte custodiada; o que não tem binário conferido não é citado como medição (ver
   `.hermes/skills/research/estado-da-arte-de-gaveta`, Regra 5e, e `ESTADOS: NAO_CUSTODIADO`).

## 4. Retrato medido do acervo na data

Medido por script sobre `origin/main` `75200a01`, lendo `estado_documental` de cada `.md` em
`docs/analyses/` (577 arquivos; 574 declaram estado):

| estado declarado | fichas | situação sob esta ata |
|---|---|---|
| `homologado-documentalmente` (canônico) | 47 | reabertas — matéria da R4 |
| legados que o validador já mapeia para homologado | 54 | reabertos — mesma matéria |
| **equivalente a homologado** | **101** | **reabertas** |
| `em-revisao-documental` | 439 | já sob revisão |
| `protegido-privado` | 20 | fora do fluxo público; R4 quando aberto |
| `historico` | 14 | não reaberto por esta ata |

Legados contados (o validador `scripts/validate_frontmatter.py` os traduz em aviso): `edicao-publica-conformada`
16, `publicado-no-zenodo` 16, `curado` 10, `edicao-revisada-para-acervo` 9, `revisado-com-fonte-integral` 1,
`publicado-no-acervo` 1, `depositado-no-zenodo` 1.

**Portanto: 101 fichas passam a ter `homologado-documentalmente` como estado de origem, não de destino.**
O campo `estado_anterior` registra de onde cada uma saiu — o destino só se alcança por reavaliação R4.

## 5. O que isto NÃO autoriza

- **Não** autoriza apagar ou reescrever ficha em bloco: reabrir é mudar estado e reavaliar, não refazer.
- **Não** revoga homologação anterior como se ela fosse erro: a régua anterior era outra, e a ficha que
  passou por ela passou pelo que havia. O `estado_anterior` preserva esse fato.
- **Não** dispõe sobre o conteúdo de nenhuma ficha: cada reavaliação é ato da frente dona da gaveta,
  medida pelo gate de escopo.
- **Não** cria exceção ao gate: ficha reaberta em gaveta sem frente dona continua sem dono, e isso é
  pendência de registro, não autorização implícita.

## 6. Como a reabertura se registra

Front matter de cada ficha reaberta:

```yaml
estado_documental: em-revisao-documental
estado_anterior: homologado-documentalmente
repasse_r4: "Release 1 -> revisao documental, decisao do soberano em 2026-12-04; custodia obrigatoria de tudo que for citado"
```

`repasse_r4` deixa de ser a única memória do ato — passa a ser **referência** a esta ata. A autoridade é o
arquivo `governanca/decisoes/ATA-2026-12-04-REVISAO-R4.md`, não o campo.

### Pendência conhecida, declarada

Nos 117 arquivos modificados pela reabertura na branch de cúpulas, 31 declaram
`repasse_r4: "Release 1 -> revisao documental..."` — redação da etapa intermediária, que não nomeia esta
ata. A próxima frente que tocar essas fichas atualiza o campo para a forma da seção 6. Não é erro de
registro; é referência a completar, e fica declarada aqui para não virar silêncio.

## 7. Procedência

- Decisão do soberano em áudio, 2026-12-04, transcrita na seção 2.
- Medição de estado: script sobre `origin/main` `75200a01`; contagem por `estado_documental` no front matter.
- Ata redigida pela regência; **a autoridade é de quem decidiu**, e a ata não substitui a palavra dele —
  registra-a.
