---
schema: ACERVO_INSTRUMENTO_PESQUISA_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
titulo: "Conflito de registro — frente CALCULADORA"
data_revisao: 2026-11-28
---

# Conflito de registro — a frente CÁLCULADORA já existe, com outro repositório e outro escopo

**Data:** 28/11/2026 · **Estado:** apuração de época — **superada pela decisão A do soberano no mesmo dia**

> **Nota de leitura (28/11/2026, posterior a este documento).** O soberano decidiu a **saída A**:
> frente nova `CUPULAS-GEODESICAS`, `CALCULADORA` intocada. A frente foi aberta e publicada no
> ledger `r4-claims`, e o corpus foi escrito em `docs/analyses/cupulas-geodesicas/`.
>
> **O que esta nota NÃO pode deixar implícito:** a entrada da gaveta no `GAVETAS_R4.json` está
> publicada **numa branch** (`hermes/cupulas-geodesicas-catalogo-20261128-r1`), **não na `main`**,
> porque o merge exige autorização do soberano. Quem rodar o validador de escopo a partir de um
> checkout de `main` **não verá** `cupulas-geodesicas` e o escopo será **recusado como gaveta
> inexistente**. A gaveta existe; o catálogo é que ainda não foi promovido.
>
> Este documento **não é reescrito**: ele registra o estado em que a decisão foi tomada, e é a prova
> de que havia um bloqueio real. O item **C2** abaixo é o único que descreve condição já resolvida.
**Motivo:** antes de abrir frente/gaveta, o protocolo exige ler o registro. O registro tem conflito.

---

## 1. O que o registro declara hoje

`MAPA_DE_FRENTES_R4.json`, entrada `CALCULADORA`:

```
id:           CALCULADORA
nome:         "Calculadora de Domos — reparo e aprimoramento"
escopo:       "aplicativo de cálculo de domos geodésicos: geometria, quantitativos,
               consumo de cabo, PU vegetal, PU expansivo e conectores; coerência entre
               interface e backend"
nao_faz:      "não publica número que não reproduz; não altera memorial nem proposta;
               não inventa coeficiente sem fonte"
repo:         Resck/Takwara-Tech          ← repositório DIFERENTE
write_scope:  overrides/**, docs/**, Chatbot_Takwara/backend-api/**
prioridade:   P2
bootstrap:    CONSOME_NAO_ELABORA
```

E ela também está em `REGISTRO_FRENTES.json` (portal), com declaração em
`portal/declaracoes/CALCULADORA.json` — **arquivo que não existe no `origin/main`** (a entrada aponta
para uma declaração ausente).

## 2. O que a aponta para o material de hoje

O contrato `CALC-CALCULADORA-DOMOS-SEGMENTO-20261118-R1`, no ledger, declara
`repository: takwaratec/TakwaraTec-Acervo-Web` e `front: CALCULADORA`.
Ou seja: **o material desta semana foi escrito sob o rótulo `CALCULADORA`, num terceiro repositório**
que não é nem o do mapa (`Resck/Takwara-Tech`) nem o do acervo.

## 3. Três conflitos, e cada um bloqueia um passo diferente

| # | conflito | efeito |
|---|---|---|
| **C1** | `CALCULADORA` já tem dono (`Resck/Takwara-Tech`) e escopo declarado (`overrides/`, `docs/`, `Chatbot_Takwara/backend-api/`) | abrir gaveta do acervo sob o mesmo nome **duplica dono**; o gate A9.2 recusa sobreposição |
| **C2** | o catálogo de gavetas `GAVETAS_R4.json` **não tinha** `cupulas-geodesicas` no momento desta apuração | o runner **recusaria** o escopo `docs/analyses/cupulas-geodesicas` até a gaveta entrar no catálogo. **RESOLVIDO em 28/11:** a gaveta foi declarada em `GAVETAS_DECLARADAS_SEM_CONTEUDO_MEDIDO` e o escopo passou a ser aceito — este item descreve o estado de antes, preservado como registro |
| **C3** | a frente que hoje se chama `CALCULADORA` no contrato é, na prática, **outro objeto**: cálculo de geometria e quantitativos x corpus científico de cúpulas | nome de frente descrevendo dois objetos é exatamente o defeito que o protocolo bane |

**Consequência:** não posso abrir frente nem escopo enquanto o soberano não decidir qual frente é dona
da gaveta `cupulas-geodesicas`. Abrir por conta própria seria criar a quarta porta de autoridade.

## 4. O que eu já medi e não bloqueia

| item | estado |
|---|---|
| worktree nova a partir de `origin/main` (`a34d427`) | **feita** — `hermes/cupulas-geodesicas-corpus-20261128-r1`, isolada, sem tocar no cobre |
| relatório de corpus | **entregue** em `docs/cupulas-geodesicas/00-relatorio-de-corpus.md` (commit `2a05127`, branch publicada) |
| prefixo `CALCULADORA` no conjunto fechado | **existe** — mas com o escopo do app, não do corpus |
| runner e catálogo | localizados no worktree `r4-transicao-20261102-r1`; catálogo vigente lido |

**Nota sobre a árvore:** o relatório foi escrito em `docs/cupulas-geodesicas/` **antes** de o catálogo
ser conferido. Pelo `validar_gaveta`, o escopo correto para o acervo é `docs/analyses/<gaveta>/`. Se o
soberano confirmar a gaveta, o caminho tem de **migrar** para `docs/analyses/cupulas-geodesicas/` no
mesmo ato em que a gaveta entra no catálogo — três coisas juntas, senão o gate recusa o escopo certo.

## 5. As duas saídas, com o custo de cada uma

### Saída A — frente nova, nome novo: `CUPULAS-GEODESICAS`

- Abre frente própria com `repo: takwaratec/acervo-soberania-tecnologica` e escopo
  `docs/analyses/cupulas-geodesicas` + `_privado/governanca-operacional/extracoes/cupulas-geodesicas`.
- `CALCULADORA` continua sendo o app (`Resck/Takwara-Tech`) — **sem alteração**, sem emenda, sem dono duplicado.
- Exige **emenda de um valor** no conjunto fechado de prefixos (entra `CUPULAS-GEODESICAS`), declarada
  no mesmo ato, com a linha antes e depois.
- Exige entrada da gaveta no `GAVETAS_R4.json` na lista `GAVETAS_DECLARADAS_SEM_CONTEUDO_MEDIDO`
  (a gaveta ainda não tem conteúdo publicado).
- **Custo:** uma emenda de registro + uma entrada de catálogo + migrar o relatório de pasta.

### Saída B — reusar `CALCULADORA` e ampliar o escopo dela

- Emenda o `write_scope` de `CALCULADORA` para incluir `docs/analyses/cupulas-geodesicas/**` e troca o
  `repo` para o acervo — ou mantém dois repos, que o protocolo desaconselha explicitamente.
- **Custo:** altera frente existente (que é de outro repo e outro propósito), e "cálculo de domos" passa
  a significar também "corpus científico de cúpulas" — nome que descreve dois objetos.
- **Não recomendo.** O protocolo diz que frente nomeada pela ferramenta vira duplicata da frente que
  trata o objeto.

---

## 6. Dois pedidos de decisão, e um alerta sobre a árvore errada

1. **Qual saída.** Recomendo a **A**: frente nova `CUPULAS-GEODESICAS`, `CALCULADORA` intocada.
2. **Confirmação do nome da gaveta em disco:** `docs/analyses/cupulas-geodesicas` (slug) com o rótulo
   humano **"Cúpulas Geodésicas"** no NAV. O slug é o que o gate compara; o rótulo é o que o leitor vê.

**Alerta operacional, e é meu erro:** o commit da apuração de migração (`8d58185f`) foi gravado no
worktree `_worktrees/r4-transicao-20261102-r1`, que é uma worktree do **Laboratório-Editorial** e está
numa branch de outra frente (`hermes/gaveta-soberania-social-catalogo-r1`). A apuração é documento de
trabalho e não contaminou nada versionado de outra frente, mas **o lugar estava errado**. Pergunto se o
senhor quer que eu o mova para o repositório de governança correto (`ops/command-center/task-results/`
do Laboratório, em branch própria) antes de qualquer outra ação.

Nada mais será escrito até a decisão. O que já existe de escrito está publicado na branch
`hermes/cupulas-geodesicas-corpus-20261128-r1` do acervo, e é só o relatório.
