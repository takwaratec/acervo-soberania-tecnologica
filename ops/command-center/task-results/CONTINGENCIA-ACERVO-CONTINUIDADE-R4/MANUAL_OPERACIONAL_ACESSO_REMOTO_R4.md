# Manual operacional de acesso remoto R4

## Acesso e retomada

1. Conecte ao Mac Ravi por ConnectBot usando a conta já autorizada, sem registrar credenciais em arquivos ou comandos persistentes.
2. A partir do terminal externo à screen, execute `screen -ls` e reutilize a sessão nominal existente. Não crie uma screen duplicada para a mesma frente.
3. Retome a screen com `screen -d -r <screen-nominal>`; isso não é o mesmo que recuperar o histórico do Codex.
4. Dentro da worktree preservada, confirme `pwd`, `git status --short --branch`, branch e ponto de retomada antes de iniciar o agente ou escrever.
5. Use `codex resume <ID_LOCAL>` somente quando o ID estiver no registro local da frente.

Exemplo sem valores sensíveis:

```sh
ssh -t <usuario>@<mac-ravi> 'screen -ls'
ssh -t <usuario>@<mac-ravi> 'screen -d -r <screen-nominal>'
ssh -t <usuario>@<mac-ravi> 'cd <worktree> && pwd && git status --short --branch'
codex resume <id-codex-local>
```

## Sem daemon e pós-reboot

Se o ConnectBot já está dentro do Mac, não execute SSH adicional. Use `screen -d -r` a partir de um terminal externo à sessão. Sem daemon, a continuidade depende da screen preservada e do registro Codex existente. Após reboot: reconectar, listar screens, confirmar a worktree efetiva, usar `screen -d -r` quando ela existir e, separadamente, `codex resume <ID>` para o histórico. Não iniciar processamento indiscriminado, não fazer logout, reset, merge ou exclusão.

## Regime de execução

Começar com duas frentes: Bambu Plástico e uma frente escolhida por contrato, PR e recursos medidos. A terceira frente é condicional a quota, CPU e disco e requer autorização expressa. As demais ficam em fila sob demanda.

## Segurança documental

IDs exatos de sessão, caminhos absolutos, marcadores `.git`, processos e detalhes de recuperação ficam somente no registro local autorizado. Este manual não contém tokens, chaves, credenciais, arquivos de autenticação ou configuração privada de rede.

## Limite desta rodada

Este manual foi atualizado como parte do complemento do PR #538. Nenhuma screen nova foi criada, nenhum processo foi interrompido e o STOP permanece antes do merge e da ativação de novas frentes.
