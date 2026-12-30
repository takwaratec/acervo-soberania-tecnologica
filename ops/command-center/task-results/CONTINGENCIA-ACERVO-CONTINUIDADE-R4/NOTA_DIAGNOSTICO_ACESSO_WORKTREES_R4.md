# Nota de diagnóstico — acesso às worktrees

## Evidência coletada

Nas duas bases reais, `git worktree list --porcelain` e `git rev-parse` retornaram:

```text
fatal: Unable to read current working directory: Operation not permitted
```

O mesmo resultado ocorreu com execução elevada. Em contraste, `ls`, `stat` e `python os.getcwd()` leram o diretório, e os diretórios observados têm modo POSIX `755`, pertencem ao usuário local e não exibem flag de filesystem no `ls -ldeO`.

## Conclusão limitada

O fato demonstrado é uma restrição do contexto/binário Git ao acessar a árvore `Documents/GitHub` nesta execução. Não há evidência suficiente para atribuir o erro a chmod, ACL, flag de imutabilidade ou corrupção de marcador. Também não é seguro afirmar que a proteção macOS seja a única causa: o erro é compatível com sandbox/TCC aplicado ao processo.

## Intervenção mínima necessária

Em uma sessão Terminal/iTerm do Mac Ravi, ou em um runtime Codex ao qual FABIO conceda acesso explícito à pasta `Documents/GitHub`, executar:

```sh
git -C /Users/fabiotakwara/Documents/GitHub/acervo-soberania-tecnologica worktree list --porcelain
git -C /Users/fabiotakwara/Documents/GitHub/TakwaraTec-Acervo-Web worktree list --porcelain
```

Não executar `chmod -R`, não remover proteção de segurança, não apagar marcadores e não migrar worktrees em execução. Depois da leitura nativa, correlacionar cada entrada com `git status`, branch remoto, PR e screen/Codex.

## Dados não confirmados nesta rodada

Para os 67 marcadores: HEAD, branch efetiva, divergência, diff local, PR individual, sessão Codex recuperável, processo ativo e ponto de retomada permanecem `NAO_VERIFICADO`. O levantamento nominal e os caminhos absolutos foram preservados no registro reservado.
