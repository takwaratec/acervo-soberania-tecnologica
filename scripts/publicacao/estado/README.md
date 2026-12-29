# estado/

Diretório de estado operacional do CLI `publicacao.py` (chaves de idempotência, estado de
rascunho/publicação, resultados de retomada). Criado automaticamente quando necessário.

- Arquivos daqui **não contêm segredos** (o CLI aplica `_scrub`), mas descrevem operações
  remotas em andamento; só devem ser versionados quando o contrato da operação mandar.
- Um estado `INCERTO`/`INCERTO_PUBLICACAO` indica falha de rede depois do envio: rode
  `depositar --retomar` ou `reconciliar` antes de qualquer nova tentativa.
- Os dois rascunhos Zenodo antigos (18824093 e 18912471) nunca são tocados por este CLI.
