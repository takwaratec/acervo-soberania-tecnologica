# Manual operacional de acesso remoto R4

Atualização aprovada pelo soberano em 2026-12-26. Procedimento subordinado à Constituição R4 — Release 1 (Arts. 6.1, 11.5, 11.6 e 11.11), em consonância com a aba "Sessões por frente" do manual operacional do Laboratório Editorial. Substitui, para retomadas futuras, as instruções de conexão do retrato dos PRs #538/#542, sem reescrever o inventário medido.

## Organização das sessões

- ConnectBot/SSH é a interface de acesso; uma chave SSH pode autenticar mais de uma conexão. Não criar novas chaves por frente.
- Uma conexão ao Ravi é suficiente para alternar entre GNU Screens dedicadas; não confundir conexão, screen, histórico Codex, worktree, branch e posse.
- Cada frente produtiva mantém seu próprio vínculo repositório ↔ caminho real da worktree ↔ branch ↔ contrato/escopo ↔ screen nominal ↔ sessão Codex. Não reaproveitar a conversa Codex de outra frente.
- Regime inicial: uma sessão permanente de regência e até duas frentes produtivas simultâneas. Liberar uma vaga somente após homologação e liberação regular da frente anterior; ampliação exige decisão expressa e medição de CPU, RAM, disco e quota. Prevalecem limites vigentes mais restritivos do runtime; esta regra não altera slots, claims, leases, contratos ou gates.

## Preflight obrigatório — observar conflito antes de agir

Em modo somente leitura, antes de conectar a uma screen, abrir uma nova sessão ou iniciar escrita:

1. Identificar objeto autorizado e frente, validar registro vivo, runtime, contrato e posse aplicáveis (Art. 6.1). Localizar a worktree real no inventário nativo e registro local atualizado, sem inferir pelo nome da pasta.
2. Em shell externo à screen, listar screens e worktrees nativas. Correlacionar processos Codex (PID, CWD e, quando necessário, árvore de processos), screen e ID local. Ausência de evidência ou erro de acesso não significa frente livre.
3. Confirmar na worktree alvo caminho real, branch, HEAD, alterações locais inclusive não rastreadas, PR e último recibo. Comparar escopos/claims e procurar outro agente atuando na mesma frente, worktree, branch ou escopo de escrita conflitante, inclusive em outro clone.
4. Revalidar imediatamente antes de criar/retomar uma instância que escreva e obter/confirmar posse exclusiva por mecanismo vigente (claim/lease, quando aplicável). Um levantamento de processos não é trava de exclusão.
5. Se houver conflito, sessão/identidade incerta, alteração local sem dono identificado, falta de autoridade ou capacidade insuficiente: **STOP**. Relatar frente, motivo, evidência e responsável; não tomar posse, iniciar, forçar desconexão, modificar worktree ou tentar reconciliação automática.

Modelos de consulta (substituir marcadores por valores verificados; executar um comando por vez):

```sh
screen -ls
git -C "<base-absoluta-confirmada>" worktree list --porcelain
GIT_OPTIONAL_LOCKS=0 git -C "<worktree-absoluta-confirmada>" status --short --branch
lsof -a -c codex -d cwd
```

## Ativar ou retomar após o preflight

| Estado encontrado | Ação |
|---|---|
| Screen Attached | Continuar pelo terminal que já a controla ou consultar o responsável. Não deslocar o operador. |
| Screen Detached e vínculo/posse confirmados | Em shell externo, `screen -r <screen-nominal>`. Se Codex estiver rodando, continuar a instância existente, sem executar resume paralelo. |
| Codex não está ativo, há ID histórico e retomada autorizada | Reusar uma screen livre e identificada ou criar uma única screen nominal se ausente. Em shell da worktree confirmada, `codex resume <ID_LOCAL>`; verificar sintaxe com `codex resume --help` da versão instalada. |
| Frente nova sem histórico recuperável | Depois de autorização específica e posse confirmada, criar uma screen dedicada única e sessão Codex nova na worktree autorizada. Registrar o vínculo no registro local. |
| Estado inconclusivo, conflitante ou bloqueado | STOP. Não criar substituto, não iniciar escrita. |

`Detached` não significa processo encerrado. Não executar `screen -d -r`, `screen -x` ou variantes de tomada automática de controle enquanto outra interface puder estar em uso. Não aninhar screen ou SSH dentro de uma screen. Pressionar Ctrl+A e depois D para deixar a screen em execução e voltar ao shell de acesso; alternar para outra screen somente a partir desse shell.

Se a screen dedicada comprovadamente não existir e a ativação estiver autorizada, crie-a uma única vez e entre na worktree já confirmada, com um comando por etapa:

```sh
screen -S <nome-unico-da-frente>
cd "<worktree-absoluta-confirmada>"
pwd
codex resume <ID_LOCAL>
```

Se a frente for verdadeiramente nova e autorizada, o último comando é `codex`, não `resume`. Se o caminho ou branch divergir, pare antes de chamar Codex.

## Finalização, queda da conexão e pós-reboot

- Ao homologar uma frente, preservar recibo, branch, HEAD, PR, alterações locais remanescentes e ID Codex histórico. Confirmar conclusão contratual, liberação da posse e encerramento do processo antes de aposentar ou migrar uma worktree. Reutilizar, se desejar, somente o apelido/conexão do ConnectBot e a vaga produtiva; a próxima frente tem identidade própria e novo preflight.
- Após perda de SSH, falha do daemon ou reboot, reconectar, executar o preflight e separar retomada de screen de recuperação de histórico Codex. Sem instância ativa e com histórico validado, retomar pelo ID local. Não abrir sessão duplicada por perda de conexão.
- Não usar checkout, reset, stash, clean, prune, move, kill ou encerramento de sessão como resolução automática de conflito. Não migrar worktree temporária enquanto houver qualquer processo ativo.
- Caminhos completos, PIDs e IDs de sessão ficam no registro local autorizado. No GitHub, somente procedimento e recibos sem dados operacionais reservados.

A incorporação deste procedimento não cria sessões, não muda direitos de escrita nem substitui autorização para cada ativação. A continuidade reduz risco de sobrescrita por verificação e posse exclusiva; não é garantia absoluta contra falhas externas.
