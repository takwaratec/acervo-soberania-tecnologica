# Inventário operacional de worktrees R4

Snapshot: 2026-12-26 · complemento do PR #538

## Resultado reconciliado

Foram encontrados 67 marcadores nativos de worktree nos caminhos locais verificados: 55 do `acervo-soberania-tecnologica` e 12 do `TakwaraTec-Acervo-Web`. Destes, 11 do Acervo e 1 da Web estão em diretórios temporários (`/private/tmp`). Os marcadores foram lidos sem abrir corpus científico nem reexecutar auditorias. A lista nominal está no JSON; os caminhos absolutos ficam no registro reservado.

As bases Git reais foram localizadas em `Documents/GitHub`, mas o ambiente desta execução retornou `Operation not permitted` ao tentar ler os diretórios `.git`. `ls`, `stat` e `getcwd` funcionaram, e os diretórios exibem modo POSIX `755`; Git falhou inclusive com execução elevada. Portanto, para cada base/worktree, `HEAD`, branch, divergência remota, diff, PR, sessão Codex e processo ficam `NAO_VERIFICADO`; o marcador nativo e o caminho foram preservados no registro local autorizado. Não foi usado nome de pasta como substituto de estado Git.

## Quadro de controle

| Prioridade | Situação medida | Quantidade | Próximo passo |
|---|---|---:|---|
| P0 | Candidato a risco por estar em diretório temporário, sem confirmação de material exclusivamente local | 12 | validar nativamente após recuperar acesso ao `.git`; não migrar durante execução |
| P1 | PRs remotos abertos aguardando revisão/homologação | 30 | revisão humana e auditoria aplicável; STOP antes do merge |
| P2 | Frente efetivamente declarada em execução | 1 | preservar Bambu Plástico e retomar pela sessão existente |
| P3 | PRs merged no inventário remoto anterior | 501 | não inferir homologação; somente consulta sob demanda |

## Frentes e retomada

- **Bambu Plástico**: frente ativa declarada pelo soberano; worktree temporária preservada; sessão Codex e screen permanecem fora deste documento público. Próximo passo: a partir de um terminal externo à screen, conferir `screen -ls`, usar `screen -d -r <screen-nominal>` e somente então validar a worktree efetiva com `git status --short --branch`. `codex resume <ID>` é recuperação do histórico Codex, não reconexão à screen.
- **Demais frentes**: prontas para retomada sob demanda a partir dos marcadores nativos. Nenhuma nova sessão foi criada e nenhuma frente foi ativada.
- **Web**: 12 marcadores nativos visíveis; não houve escrita nem reprocessamento. O ponto de retomada é a validação nativa do estado e, se houver frente autorizada, o handoff operacional previsto pelo repositório.

## Regime controlado

Propõe-se iniciar com duas frentes simultâneas: Bambu Plástico + uma frente escolhida por contrato/PR e com recursos medidos. Uma terceira somente após medição de quota, CPU e disco e autorização explícita. Esta entrega não ativa nenhuma frente adicional.

## Sessões e ConnectBot

Comandos são modelos; os identificadores reais permanecem no registro local:

```sh
ssh -t <usuario>@<mac-ravi> 'screen -ls'
ssh -t <usuario>@<mac-ravi> 'screen -d -r <screen-nominal>'
ssh -t <usuario>@<mac-ravi> 'cd <worktree-preservada> && git status --short --branch'
codex resume <id-da-sessao-local>
```

Se o ConnectBot já está conectado ao Mac, não execute SSH adicional: use o terminal externo à screen e `screen -d -r`. Não aninhe uma sessão SSH ou screen dentro de outra screen. Após reboot: reconectar, listar screens, validar a worktree nativa e só iniciar algo mediante autorização. Sem daemon, a retomada depende da screen preservada e/ou de um ID Codex existente; não se deve criar instância duplicada.

## Pendências críticas

1. Executar `git worktree list --porcelain` diretamente nas duas bases em Terminal/iTerm ou runtime com acesso concedido à pasta `Documents/GitHub`.
2. Medir branch, HEAD, `git status`, divergência remota e PR de cada marcador; o presente inventário não inventa esses valores.
3. Confirmar quais worktrees temporárias podem ser migradas somente depois que seus processos estiverem parados por decisão do soberano; nenhuma migração foi feita nesta rodada.
4. Auditorias TECO e externas continuam pendentes conforme os ponteiros/manifests de cada frente; nenhum parecer foi alterado.
