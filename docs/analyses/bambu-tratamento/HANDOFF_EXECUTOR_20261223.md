---
schema: ACERVO_HANDOFF_R1
tipo_documental: instrumento-de-pesquisa
titulo: "Handoff do novo executor de BAMBU-TRATAMENTO — ligação com BAMBU-PASSIVO-AMBIENTAL (23/12/2026)"
estado_documental: em-revisao-documental
gaveta: bambu-tratamento
frente: BAMBU-TRATAMENTO
data_revisao: 2026-12-23
responsavel_curadoria: Fabio F. Resck
declaracao_ia: "handoff montado com assistência de IA a partir do ledger r4-claims 660d8c4d e da main e1eeed2a; não é homologação"
---

# HANDOFF — novo executor de BAMBU-TRATAMENTO (23/12/2026)

**De:** executor atual (HERMES_OPENCODE) · **Para:** novo executor da frente BAMBU-TRATAMENTO
(mesmo protocolo: Hermes Agent + Open Code + DeepSeek; `opencode-go/deepseek-v4.1-flash`)
**Ordem do soberano (áudio, 2026-12-23):** o novo executor segue no mesmo protocolo, assume
BAMBU-TRATAMENTO e faz a ligação da gestão de resíduos com a nova frente BAMBU-PASSIVO-AMBIENTAL.

> Este handoff é pedido formulado, não ordem de execução. O executor novo mede antes de agir;
> nada aqui substitui o ledger nem autoriza escrita fora do `write_scope` da frente.

## 1. Estado real da frente (medido em 2026-12-23)

- **Ledger `r4-claims`** (TakwaraTec-Laboratorio-Editorial, branch `r4-claims`), commit
  `660d8c4d30182591bb1a92cc11e785dc32341c62`: `frentes_abertas/BAMBU-TRATAMENTO.json`,
  `estado: ABERTA`, `executor: HERMES_OPENCODE (hermes-agent + opencode-go/deepseek-v4.1-flash)`,
  `transferencia_de_executor.status: NOMEACAO_DECLARADA_PELO_SOBERANO_EM_2026-12-23`.
- **Espelho do acervo** (`governanca/frentes/BAMBU-TRATAMENTO.json`): cópia byte a byte do
  ledger (`sha256 1b21e1519f1053b5...`, 7570 B), mergeada na `main` pelo PR #464
  (`e1eeed2a`); `MANIFESTO.json` com `origem_commit 660d8c4d`, `sincronizado_em 2026-12-23`.
- **Write scope (15 caminhos)** — a cerca que decide o que a frente pode escrever:
  `_privado/governanca-operacional/extracoes/boro/**`,
  `_privado/governanca-operacional/extracoes/cobre/**`,
  `docs/analyses/bambu-tratamento-sustentavel/**`, `docs/analyses/bambu-tratamento/**`,
  `docs/analyses/boro/**`, `docs/analyses/cobre/**` e nove scripts nominais de cobre.
  Caminho fora daí reprova A9.2/A9.3 no CI; a emenda é de quem declara o escopo (REGENCIA/soberano).
- **Gaveta `docs/analyses/bambu-tratamento/`**: 152 arquivos versionados na `main` — o estado da arte
  (`estado-da-arte-tratamento-bambu.md`, v13), prévia e leitura HTML, apêndices, acatamentos
  TECO/SOL, normas, fichas, manifestos de lote. O índice é o `README.md` da gaveta.
  175 arquivos contados no README em 19/12 incluem a irmã `bambu-tratamento-sustentavel` (4 fichas).
- **Registro histórico:** `BORO` e `COBRE` são `ABSORVIDA` (28/11/2026) e vivem sob esta frente;
  `BAMBU-SCIENCE` foi extinta (20/12/2026, `d67e09f58`). Não reabrir BORO como frente.
- **Origem e histórico:** frente nasceu por cisão em 08/12/2026 (`9a02c871`), herdando BORO/COBRE
  e a gaveta de tratamento que era de BAMBU-SCIENCE; partição de 12/12/2026 separou o tratamento
  sustentável (`bambu-tratamento-sustentavel/**`).

## 2. O que a frente já produziu (não refazer; conferir)

- Estado da arte do tratamento químico (v13) com parecer SOL consolidado acatado em 20/12/2026
  (`ACATAMENTO_SOL_PR256_CONSOLIDADO_20261220.md`, commit `94ba406e`, PR #460): F01 Gauss, F03
  cronologia, F04 a pergunta dos quarenta.
- Custódia herdada: `_privado/governanca-operacional/extracoes/boro/**` e `.../cobre/**`;
  Drive `TakwaraTec_Acervo/00_CUSTODIA_R4/tratamentos-bambu` (52 PDFs, 159.554.584 B, 52/52 sha
  conferidos) e lotes posteriores registrados em `correcoes[]` do ledger.
- Fichas e documentos em `em-revisao-documental`: **nada homologado**; homologação é ato humano.
- Estado documental e contagens: medir na `main` vigente antes de citar; números antigos descrevem
  outra gaveta.

## 3. A ligação com BAMBU-PASSIVO-AMBIENTAL (o trabalho novo)

A frente nova recebeu o handoff R2 do soberano e existe **proposta, ainda não admitida**:

- Pedido: `_privado/fontes-documentais/bambu-passivo-ambiental-20261223/PEDIDO_REGISTRO_BAMBU-PASSIVO-AMBIENTAL.json`
  (`front: BAMBU-PASSIVO-AMBIENTAL`, `write_scope` candidato `docs/analyses/bambu-passivo-ambiental/**`
  e `_privado/governanca-operacional/extracoes/bambu-passivo-ambiental/**`, `estado: PROPOSTA_NAO_ADMITIDA`).
- Medição: `r4-claims` tem 40 frentes abertas e **nenhuma** `BAMBU-PASSIVO-AMBIENTAL`;
  `docs/analyses/bambu-passivo-ambiental` ausente em `origin/main`.
- Lote 0 documental custodiado em área privada (14 PDFs novos + 6 reaproveitados, `MANIFESTO_SHA256.txt`,
  `CUSTODIA_LOTE0_20261223.json`, `MATRIZ_CONTINUIDADE_LOTE0_20261223.csv`, `RECIBO_LOTE0_20261223.md`,
  `PENDENCIAS_AQUISICAO_20261223.json`). Nenhuma ficha escrita; nenhum commit.
- **Fronteira (handoff R2, §1.1):** preservação, durabilidade, agente e processo ficam em
  BAMBU-TRATAMENTO; passivo, resíduo, exposição, efluente, pós-uso, ACV de passivos, responsabilidade
  e certificação (inclusive WBO) ficam em BAMBU-PASSIVO-AMBIENTAL. Obras de escopo misto preservam a
  ficha canônica existente e recebem vínculo secundário; a mesma edição e o mesmo hash não podem
  gerar dois registros primários conflitantes. Uma síntese curta em BAMBU-TRATAMENTO remete ao dossiê
  da nova frente.
- **Ato que falta (do soberano/REGENCIA):** admitir a frente BAMBU-PASSIVO-AMBIENTAL no ledger
  (o agente não abre frente sozinho — A9.6). Sem isso, quem quiser escrever a gaveta nova não tem
  cerca; o lote 0 fica em área privada.

## 4. Gates e regras que valem no primeiro commit

- `FRENTE=BAMBU-TRATAMENTO` na primeira linha do corpo da PR (o CI lê o corpo, não o trailer).
- Hook de pré-commit: `git -c frente.ativa=BAMBU-TRATAMENTO ... commit` (o config pode guardar outra frente).
- Medir antes do push: `python3 scripts/check_escopo_do_diff.py --frente BAMBU-TRATAMENTO --staged --registro governanca/frentes --eliminacoes governanca/ELIMINACOES.json`,
  `python3 scripts/validate_frontmatter.py` (Erros: 0), `mkdocs build --strict`.
- PR isolada da frente; merge só com autorização explícita do soberano; nada de `--force`.
- Auditoria: Teco (Codex Luna, read-only, `model_reasoning_effort=medium`) sugere; claim/commit é do executor.
- Worktree isolado a partir de `origin/main` — o checkout principal tem branches de outras frentes.

## 5. Primeiro dia do novo executor (ordem sugerida)

1. Ler `AGENTS.md`, `governanca/frentes/BAMBU-TRATAMENTO.json` e o `README.md` da gaveta; medir `origin/main`.
2. Conferir o ledger `r4-claims` e o espelho (commit `660d8c4d` / `1b21e1519f1053b5...`).
3. Ler o handoff R2 em `_privado/fontes-documentais/bambu-passivo-ambiental-20261223/` e o
   `RECIBO_LOTE0_20261223.md`; confirmar com o soberano o pedido de registro de BAMBU-PASSIVO-AMBIENTAL.
4. Só depois de haver cerca (registro admitido): fichas/matriz/dossiê na gaveta nova; na gaveta de
   tratamento, apenas a síntese de remissão.
5. Devolver recibo curto: `BASE/BRANCH/HEAD`, `RESULTADO`, fontes custodiadas/faltantes, fichas
   novas/revisadas, `BLOQUEIOS/PROXIMO_GATE`.

## 6. Pendências declaradas (não esconder)

- Registo de `BAMBU-PASSIVO-AMBIENTAL` pendente (A9.6).
- `pendencia_declarada` da frente (08/12/2026): lote Drive com 92 objetos, 63 não classificados por
  elemento na p. 1, 0 com creosoto; falta varredura de corpo inteiro e fonte de creosoto.
- Aquisições pendentes do lote 0: D05 INBAR 2022, D09 UNIDO BamCraft, D13/D14 Bamboo U, D25 Kaminski
  2022, D26 van der Lugt & King 2019, W12 Arup 2018, TR22 Compendium, EBF 2003/2005, TR20 e o bloco
  Liese 1959–1987/2004–2015 (ver `PENDENCIAS_AQUISICAO_20261223.json`).
- Homologação de qualquer ficha: pendente (humana).

## 7. Autoria e endereço

- Handoff montado pelo executor atual em 2026-12-23, a partir de: `r4-claims@660d8c4d`, acervo
  `origin/main@e1eeed2a`, `RECIBO_LOTE0_20261223.md` e `PEDIDO_REGISTRO_BAMBU-PASSIVO-AMBIENTAL.json`.
- Frente: **BAMBU-TRATAMENTO**. Frente nova a abrir: **BAMBU-PASSIVO-AMBIENTAL** (pendente).
- Nada neste handoff é homologação; os números são medição datada e devem ser remedidos no dia da execução.
