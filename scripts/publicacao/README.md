# Publicação científica — infraestrutura mínima ORCID–Zenodo–DataCite (R4)

Frente: `ORCID-ZENODO-R1` · Contrato: ver `r4-claims` (`ORCID-ZENODO-R1-PUBLICACAO-CIENTIFICA-MINIMA-R4-20261229-R1`).

CLI Python (somente biblioteca padrão) para inventário, preparação, validação, dry-run,
depósito (rascunho), publicação e reconciliação. **Não** cria servidor, banco, painel ou agente;
**não** usa automação de navegador; **não** guarda segredo em arquivo, log, recibo ou argumento.

## Princípios de operação

1. **Preparação não é publicação.** `inventariar`, `preparar`, `validar` e `simular` são
   somente leitura/offline. `depositar` cria **rascunho privado** e nunca publica. `publicar` é
   comando separado, com autorização própria e credencial própria.
2. **Privilégio mínimo por papel.** Três papéis distintos: leitura, depósito e publicação. O CLI
   exige `--servico-keychain-publicacao` diferente de `--servico-keychain-deposito`. Tokens vivem
   no Keychain do macOS; jamais no repositório, no `.env` do projeto, em argumentos ou recibos.
   (Hoje a conta 1560974 tem dois tokens vivos; a separação de itens por papel é a evolução
   recomendada — nada foi revogado.)
3. **Autorização vinculada ao objeto.** Toda operação de escrita exige arquivo de autorização
   com `objeto`, `versao`, `payload_sha256` (hash canônico do payload do manifesto),
   `autorizada_por=FABIO_SOBERANO` e o `ato` literal. Mudou um byte do manifesto, muda o hash e
   a autorização deixa de valer. `publicar` exige também `deposito_id`.
4. **Dry-run puro.** `simular` não chama a rede de escrita e não grava arquivo: imprime o plano no stdout. Recibos só são gravados pelos comandos que executam consulta/operação real.
5. **Sem duplicidade.** Antes de criar rascunho o CLI verifica (a) estado local por chave de
   idempotência e (b) registros remotos do próprio usuário por título+versão ou URL de
   proveniência. Falha de conexão depois do POST deixa o estado em `INCERTO`; a retomada
   (`--retomar`) reconcilia com o remoto e **não** repete o POST.
5. **Recibos não sensíveis e proveniência no GitHub.** Cada operação grava JSON em
   `scripts/publicacao/recibos/` (sem token, sem e-mail, sem segredo; `_scrub` remove chaves
   sensíveis). O commit desses recibos é a proveniência no GitHub.
6. **Limites reais das APIs.** ORCID Public API só lê; escrita em perfil ORCID é ato do titular
   na interface (Member API é institucional). A entrada automática de obras no ORCID é feita pelo
   **DataCite Auto-Update**, habilitado uma vez pelo titular em DataCite Profiles/Commons com o
   ORCID canônico `0000-0001-8815-3885`. O CLI verifica o efeito (`reconciliar`, `integracao`) e
   nunca promete o que a API não faz.

## Uso

```bash
cd <raiz do acervo>

# 1) inventário somente leitura (recibo não sensível)
python3 scripts/publicacao/publicacao.py inventariar \
  --usar-token-leitura --servico-keychain-leitura zenodo-codex --conta-keychain fabiotakwara \
  --saida INVENTARIO_ORCID_ZENODO_R1_20261229.json

# 2) estado da integração DataCite–ORCID
python3 scripts/publicacao/publicacao.py integracao --usar-token-leitura --servico-keychain-leitura zenodo-codex --conta-keychain fabiotakwara --saida INTEGRACAO_DATACITE_ORCID_20261229.json

# 3) preparar o payload canônico e o hash
python3 scripts/publicacao/publicacao.py preparar --manifesto manifesto.json --saida payload.json

# 4) validar (offline) e simular (dry-run; não faz escrita)
python3 scripts/publicacao/publicacao.py validar --manifesto manifesto.json
python3 scripts/publicacao/publicacao.py simular --manifesto manifesto.json --autorizacao autorizacao-deposito.json

# 5) depósito (rascunho privado; exige autorização + credencial de depósito)
python3 scripts/publicacao/publicacao.py depositar --manifesto manifesto.json \
  --autorizacao autorizacao-deposito.json \
  --servico-keychain-deposito <item-deposito> --conta-keychain fabiotakwara

# 6) publicação (gate separado; credencial própria)
python3 scripts/publicacao/publicacao.py publicar --manifesto manifesto.json \
  --autorizacao autorizacao-publicacao.json --deposito <id> \
  --servico-keychain-publicacao <item-publicacao> \
  --servico-keychain-deposito <item-deposito> --conta-keychain fabiotakwara

# 7) reconciliação pós-publicação (Zenodo público + DataCite + ORCID)
python3 scripts/publicacao/publicacao.py reconciliar --doi <doi> --manifesto manifesto.json
```

Testes (stub local; nenhuma chamada a serviço externo):

```bash
python3 -W ignore -m unittest discover -s scripts/publicacao/tests -v
```

## Manifesto (`TAKWARATEC_PUBLICACAO_MANIFESTO_R1`)

```json
{
  "schema": "TAKWARATEC_PUBLICACAO_MANIFESTO_R1",
  "objeto": "ALMANAKE-TAKWARA-VOLUME-1",
  "versao": "1.0",
  "fonte": {"repo": "takwaratec/TakwaraTec-Acervo-Web", "commit": "<sha1 de 40 hex>"},
  "proveniencia": {"url_commit": "https://github.com/takwaratec/TakwaraTec-Acervo-Web/commit/<sha1>"},
  "arquivos": [{"caminho": "caminho/relativo/no/repo.md", "sha256": "<64 hex>", "bytes": 1234}],
  "metadados": {
    "title": "…", "upload_type": "publication", "publication_type": "other",
    "description": "…", "creators": [{"name": "Takwara, Fabio", "affiliation": "…", "orcid": "0000-0001-8815-3885"}],
    "keywords": ["…"], "license": "cc-by-4.0", "language": "por", "version": "1.0",
    "publication_date": "YYYY-MM-DD", "access_right": "open",
    "related_identifiers": [{"identifier": "…", "relation": "isDerivedFrom", "scheme": "url", "resource_type": "other"}]
  }
}
```

Regras duras da validação: campos obrigatórios; ORCID com dígito verificador, canônico presente
e histórico proibido; `version` igual à `versao`; licença/idioma/tipo em listas permitidas; sem
DOI/reserva no manifesto; sem placeholder `10.5281/zenodo.0000000`, sem badge SVG em Markdown de
depósito, sem segredo, e-mail ou caminho local/privado; `sha256` e existência de cada arquivo;
`fonte.commit` sha1 de 40 hex.

Licença CC0: o vocabulário da API Zenodo usa `cc0-1.0`, mas o rascunho/registro retorna o alias
histórico `cc-zero`. O CLI aceita as duas grafias, normaliza para `cc0-1.0` no payload e compara
`cc-zero` e `cc0-1.0` como equivalentes; licença de outra família continua sendo divergência.

Checksums: o Zenodo legado/stub retorna `md5:<hex>`; o Zenodo Sandbox (InvenioRDM) retorna o hex
MD5 puro no campo `checksum`. O CLI aceita as duas formas ao verificar rascunho, upload e registro
público (`extrair_md5`), sem dispensar a conferência de conteúdo.

## Autorização (`TAKWARATEC_AUTORIZACAO_PUBLICACAO_R1`)

```json
{
  "schema": "TAKWARATEC_AUTORIZACAO_PUBLICACAO_R1",
  "acao": "depositar",
  "objeto": "ALMANAKE-TAKWARA-VOLUME-1",
  "versao": "1.0",
  "payload_sha256": "<saída de preparar>",
  "autorizada_por": "FABIO_SOBERANO",
  "ato": "<texto literal da autorização>",
  "em": "2026-12-29",
  "validade_ate": "2027-01-15"
}
```

Para `publicar`, `acao` deve ser `"publicar"` e incluir `"deposito_id": "<id>"`. `validade_ate` é obrigatório (YYYY-MM-DD); autorização vencida ou sem data é recusada.

## Segurança, credenciais e recuperação

- **Keychain**: `security find-generic-password -s <servico> -a <conta> -w` é lido em memória no
  momento da operação; nunca é ecoado. Token com menos de 20 caracteres é recusado como
  placeholder.
- **Transporte**: operações de escrita só aceitam `https`. `http` é aceito apenas em loopback
  com `PUBLICACAO_TEST_MODE=1` (testes).
- **Falha após envio**: estado `INCERTO` em `estado/deposito_<chave>.json` quando a criação
  falhou de forma incerta. Use `--retomar`: o CLI procura registro remoto equivalente
  (título+versão ou URL de proveniência) e reaproveita o rascunho existente; se não houver remoto,
  só então cria novo. Falha no **upload** grava `INCERTO_UPLOAD` com o `deposito_id`; `--retomar`
  relê o rascunho, compara md5 e tamanho de cada arquivo e reaproveita o que já subiu (não duplica),
  reenvia só o que falta ou o que divergir e recusa arquivo inesperado. Para `publicar`: estado
  `INCERTO_PUBLICACAO`; reconcilie (`reconciliar`) antes de qualquer nova tentativa.
- **Conferência antes de publicar**: o gate compara metadados do rascunho com o manifesto e
  confere, arquivo por arquivo, presença, tamanho e md5 remoto contra o arquivo local; divergência
  de conteúdo bloqueia a publicação.
- **Dois rascunhos antigos (18824093 e 18912471)** não são tocados por nenhum comando.
- **Sandbox**: o Zenodo Sandbox existe em `https://sandbox.zenodo.org` (verificado em 29/12/2026,
  HTTP 200). Para testes de escrita nele é preciso conta/token próprios do sandbox; passe
  `--base-url https://sandbox.zenodo.org` e o item de Keychain correspondente. Sem credencial de
  sandbox, os testes de escrita usam o stub local da suíte.
- **DataCite Auto-Update**: habilitar uma vez no DataCite Profiles/Commons com o ORCID 8815
  (login do titular). Dois DOIs já publicados com o ORCID canônico não entram no ORCID enquanto o
  auto-update estiver inativo; DOIs existentes podem ser importados pela interface do DataCite
  Commons. O CLI só mede o estado (`integracao`, `reconciliar`).

## Limites declarados

- Não edita metadados de registro já publicado (caminho oficial: nova versão ou ato do dono na
  interface; API de edição de publicado não foi testada e não é prometida aqui).
- Não define `default_preview` (ação de UI).
- Não altera perfil ORCID, não aposenta ORCID histórico, não mescla contas Zenodo.
- Não publica automaticamente: `depositar` e `publicar` exigem autorização literal e credencial
  própria em cada chamada.
