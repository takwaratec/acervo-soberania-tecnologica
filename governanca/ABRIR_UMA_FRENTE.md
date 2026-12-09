---
tipo_documental: protocolo
estado_documental: em-revisao-documental
responsavel_curadoria: REGENCIA
ultima_revisao: 2026-12-09
---

# ABRIR_UMA_FRENTE.md — o procedimento, no lugar onde o agente procura

Este arquivo existe para uma coisa: quando alguém disser **"abra a frente X"**, o agente que recebe a
ordem não precise de explicação em chat. Ele abre este arquivo, executa, e mostra o resultado.

Escrito para o **agente**, na segunda pessoa. O soberano não precisa ler isto — ele só diz "abre a
frente".

**Regra que resume todas:** frente não se abre por commit. Frente se abre no registro. Enquanto a
frente não existe em `r4-claims/frentes_abertas/<NOME>.json`, qualquer JSON criado em
`governanca/frentes/` é autodeclaração — e é aí que uma frente contamina a outra.

## Antes de começar: você está no repositório certo?

```bash
git -C <raiz> remote -v | head -2          # o remoto tem de ser takwaratec/acervo-soberania-tecnologica
git -C <raiz> config --get core.hooksPath  # tem de ser governanca/hooks — sem isso o hook não roda
```

Se `core.hooksPath` estiver vazio, o hook de recusa por frente **não existe na sua árvore** e o passo
3 deste documento é declaração sua, não recusa do Git. Ative antes de commitar:

```bash
git config core.hooksPath governanca/hooks
```

## Quando o soberano diz "abrir a frente <NOME>"

### Passo 1 — leia o registro vivo, nunca a pasta do repositório

O catálogo que decide se a frente existe é o ref `r4-claims`, não `governanca/frentes/`.

```bash
git fetch -q origin +refs/heads/r4-claims:refs/remotes/origin/r4-claims
git ls-tree -r --name-only origin/r4-claims frentes_abertas/ | sort
```

- Se `<NOME>.json` **está** na lista: a frente já existe. Não crie nada. Vá ao passo 2 e use o
  `write_scope` que está lá.
- Se **não está**: só há duas portas legítimas — o soberano abre no ledger, ou a governança admite por
  ato datado. **Você não cria `governanca/frentes/<NOME>.json` por conta própria.** O gate recusa com
  `FAIL A9.6` e você terá gastado uma rodada para ouvir a regra.

### Passo 2 — leia o escopo que está declarado, e trabalhe só dentro dele

```bash
git show origin/r4-claims:frentes_abertas/<NOME>.json | python3 -m json.tool
```

Olhe `write_scope`. É a sua cerca. Fora dela, o gate recusa — e não é alerta, é recusa.

### Passo 3 — antes do primeiro commit, declare a frente na árvore

```bash
git config frente.ativa <NOME>
```

Uma vez por clone ou worktree. Sem isso o hook `governanca/hooks/pre-commit` sai com erro e o commit
não acontece. A alternativa aceita pelo hook é o trailer `Frente: <NOME>` na mensagem.

Se você trocou de frente na mesma árvore, **troque o valor** — `git config frente.ativa BAMBU-SCIENCE`
deixado de uma rodada anterior foi causa medida de commit no escopo errado.

### Passo 4 — cada frente tem o seu worktree

```bash
git -C <raiz do acervo> worktree add -b hermes/<nome>-<assunto>-<AAAAMMDD> \
    ~/.hermes/cache/scratch/<nome> origin/main
```

Não trabalhe no checkout principal, não trabalhe no worktree de outra frente, e não troque a frente de
um worktree que já tem dono: `A9.3` e a seção A7 de `AGENTS_LOCAL.md` tratam exatamente disso.

### Passo 5 — meça o diff antes de abrir a PR

```bash
python3 scripts/check_escopo_do_diff.py --base origin/main --frente <NOME> \
    --registro governanca/frentes --eliminacoes governanca/ELIMINACOES.json --ref HEAD
```

`VEREDITO=PASS` é o único sinal que vale. `NAO_MEDIDO` **não** é PASS. Meça no commit, não no CI: o CI
usa a régua da própria branch, e branch atrasada mede com régua velha.

Códigos de recusa que você pode encontrar: `A9.1` (escopo é gaveta, não coleção), `A9.2` (escopo de uma
frente não contém o de outra), `A9.3` (worktree próprio), `A9.4` (campo que decide escopo não muda no
commit que usa o escopo), `A9.5` (manifesto do espelho só acompanha como derivação exata), `A9.6`
(frente não se abre sozinha). **Se recusar, não contorne.** Você devolve o `FAIL` com a linha exata e o
soberano decide.

### Passo 6 — abra a PR com a frente no CORPO

```bash
gh pr create --base main --head hermes/<...> --title '<assunto>' --body 'FRENTE=<NOME>

## O que muda
...'
```

O workflow lê `github.event.pull_request.body`. `FRENTE=` em comentário **não é lido por ninguém**, e a
PR sai `NAO_MEDIDO`.

### Passo 7 — merge é do soberano

Nenhum agente mergeia sem autorização explícita. `--admin` nunca é caminho: se o gate recusa, o defeito
está no registro ou na régua, não no gate.

## O que você devolve ao soberano ao terminar a abertura

Não devolva "ok". Devolva o que foi medido:

```
FRENTE=<NOME>
REGISTRO=fonte=origin/r4-claims | presente/ausente | write_scope=<...>
WORKTREE=<caminho> | branch=<...>
HOOK=frente.ativa=<NOME> | core.hooksPath=governanca/hooks
GATE=<VEREDITO> <DENTRO>/<FORA>
PR=<url> | FRENTE= no corpo: sim
```

## Se algo faltar

Ausência não se preenche por invenção e não se contorna por `--admin`. Diga o que faltou, com o
comando que faltou, e pare. Frente aberta sobre registro inventado contamina a próxima — e a próxima é
sempre de outra pessoa.
