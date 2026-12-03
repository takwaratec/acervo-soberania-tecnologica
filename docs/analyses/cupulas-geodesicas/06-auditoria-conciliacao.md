---
schema: ACERVO_RELATORIO_AUDITORIA_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
titulo: "Auditoria de conciliação — corpo, ponteiros e registros"
data_revisao: 2026-11-28
---

# Auditoria de conciliação — veredito `DIVERGENTE`

**Auditor:** Teco (`codex exec --sandbox read-only`)
**Brief:** `~/.hermes/cache/scratch/brief_teco_conciliacao.txt`
**Log:** `parecer_teco_conciliacao.log` (1,5 MB)
**Alvos:** 14 — **3 CONFIRMADO · 6 PARCIAL · 4 DIVERGENTE · 1 NÃO VERIFICÁVEL**

**Veredito global:** `DIVERGENTE`. E o resultado da regra das três camadas é **`NÃO SEI`** quanto à
autorização governada do trabalho.

---

## 1. O achado que rebaixa tudo: **não existe contrato**

`CUPULAS-GEODESICAS` **não tem contrato no ledger**. Verifiquei por dois caminhos:

- `git grep -l CUPULAS-GEODESICAS origin/r4-claims` devolve **um único arquivo** —
  `frentes_abertas/CUPULAS-GEODESICAS.json`. Nenhum `queue/`, nenhum `contratos/`.
- a frente está em `estado: EM_SEMENTE`, e o runner só a promove a `ABERTA` **dentro de um `submit`
  válido** (`r4_runner.py:908`).

**As três camadas de autoridade:**

| camada | estado |
|---|---|
| **registro declara** | presente — frente e escopo no blob publicado |
| **runtime aponta** | presente, mas **para um ledger antigo** (ver §2) |
| **contrato assinado autoriza** | **ausente** |

**Resultado: `NÃO SEI`.** O corpus foi produzido sob frente aberta e **sem contrato R4 registrado**.
Isso não é detalhe de forma: pelo próprio desenho do sistema, nenhum artefato desta gaveta está
autorizado por contrato, e nenhum pode ser homologado até que exista.

## 2. O ponteiro de runtime está selado num ledger antigo

Os dois `sha256` declarados **batem** com os arquivos em disco (`record_sha256` e
`ledger_registry_sha256` — recalculei). Mas o conteúdo aponta para o commit `9ffa9c78`:

| | runtime | `origin/main` hoje |
|---|---|---|
| contratos no ledger | **83** | **85** |
| sha256 do ledger | `dbacefef…` | `7cd04120…` |
| distância | — | **13 commits** |

**Consequência:** o ponteiro é **internamente íntegro e externamente defasado**. Um leitor que
confie nele vê um ledger sem dois contratos que já foram admitidos. Não repinei — a regra é que
divergência entre camadas se **relata**, não se conserta por conta própria.

## 3. O catálogo de gavetas está publicado numa **branch**, não na `main`

`cupulas-geodesicas` está em `GAVETAS_DECLARADAS_SEM_CONTEUDO_MEDIDO` na branch
`hermes/cupulas-geodesicas-catalogo-20261128-r1`. **Na `origin/main` não existe.**

E o runner lê o catálogo **relativo ao próprio arquivo** (`Path(__file__).parent.parent`). Portanto:
**quem rodar o validador a partir de `main` recusa o escopo desta frente como gaveta inexistente.**
O gate que eu apresentei como "vivo" estava vivo **na branch** — e isso não estava escrito em lugar
nenhum do corpus. **Corrigido** no README e no `01`.

## 4. O manifesto de frentes espelhadas está 4 commits atrás

`governanca/frentes/MANIFESTO.json` declara `origem_commit: a7996591`; `origin/r4-claims` está em
`d5c81cb4`. Nesse intervalo mudaram **BAMBU-SCIENCE, BORO, COBRE** e entrou **CUPULAS-GEODESICAS** —
**o espelho não inclui a frente nova**. O gate A9 do acervo está lendo um registro velho.

## 5. O que o auditor NÃO conseguiu medir — e por que ele está certo

**Os `_privado/` não existem no worktree**, porque o repositório os ignora: `_privado` não é
versionado, então não é copiado para worktree novo. Ele só existe no **checkout principal**.

O auditor declarou **`NÃO MEDIDO`** — correto, e é a resposta honesta. Eu medi no checkout principal
e **confirmei**:

| item | medido |
|---|---|
| `A03-S1_Park_2022_Wind_Pressure_Spherical_Domes.pdf` | **existe**, 9.760.777 bytes |
| `A03-S1_Jiang_2022_...pdf` (nome antigo) | **não existe** |
| sha256 do novo | `cb8fcd20809d9ac75ab9d4cc8226b8575e103505b049a608b5a0d5aa145fbd5b` — igual ao declarado |

**Mas o auditor achou uma coisa que eu não havia declarado:** todo o resto do corpus — 917 arquivos,
317 MB, os 12 PDFs, os hashes de ICC e Burleigh, o cabeçalho `05_md/A03-S1.original.md` — **também
está fora do worktree e fora do que qualquer auditor clonado consegue ver.** O corpus afirma números
sobre material que **não acompanha o repositório**. Isso é uma limitação estrutural da custódia, não
um defeito dos documentos — mas nenhum documento dizia isso.

## 6. Contradições internas que o auditor pegou

| onde | o que dizia | estado |
|---|---|---|
| `00` e README | o PDF "se chama `Jiang`" e "renomear é pré-requisito" | **estado anterior** — não marcado como superado |
| `04` | "renomear o PDF de Park" na lista de pendências | idem |
| `03` e `05` | "já foi renomeado" | correto |

Dois documentos descrevendo estágios diferentes **sem marcar qual é o vigente**. Corrigido: `00`,
`README` e `04` agora demarcam explicitamente o estado atual.

## 7. Dois erros meus de brief, que o auditor não deixou passar

1. **"seis documentos"** — são **sete** arquivos `.md` (README + 00–05). Contei o README como
   prefácio, não como documento. É exatamente o tipo de contagem preguiçosa que este pipeline existe
   para pegar.
2. **Caminho do manifesto:** escrevi `acervo/docs/governanca/frentes/MANIFESTO.json`; o caminho real
   é `governanca/frentes/MANIFESTO.json`. O auditor apontou.

## 8. O `git diff origin/main..HEAD` com 214 entradas — e por que não é contaminação

O auditor mediu **207 arquivos fora do escopo** e classificou como "não isolado por escopo". Ele
mesmo ressalvou que o merge-base é antigo e há deriva de branch. A explicação completa:

- merge-base `a34d427` é o ponto em que criei a worktree;
- **a `main` andou 22 commits desde então** (PRs #144, #146, custódia do cobre e do estrutural);
- `git diff origin/main..HEAD` compara a **main nova** com a **minha branch velha**, e toda mudança
  que a main ganhou aparece como se fosse minha;
- **as 7 adições da frente estão todas dentro do escopo** — o auditor confirmou.

**A medição correta é a história própria da branch:**
`git log --name-only --pretty=format: a34d427..HEAD` → só os arquivos da gaveta de cúpulas.
O número de 214 mede o atraso da branch, não contaminação. **Mesmo assim, a branch está atrasada e
precisa de `merge origin/main` antes de qualquer PR** — isso é real e está anotado.

## 9. O que fica aberto, por ordem de gravidade

1. **Contrato da frente** — não existe. Sem ele a autorização é `NÃO SEI`, e nenhuma homologação é
   possível. **É a decisão mais urgente.**
2. **Catálogo em branch** — a gaveta só existe na `main` depois de merge autorizado. Até lá, o
   validador rodado de `main` recusa esta frente.
3. **Ponteiro de runtime 13 commits atrás** — relatado, não repinado. Quem repina é o regente.
4. **Manifesto espelhado 4 commits atrás** — o A9 do acervo lê registro velho.
5. **Branch 22 commits atrás da main** — exige `merge`, não `rebase`.
6. **`_privado/` não acompanha worktree nem clone** — nenhum auditor externo consegue medir o corpus
   herdado. O corpus precisa declarar isso no topo.
