---
schema: ACERVO_NOTA_DE_FRENTE_R1
tipo_documental: instrumento-de-pesquisa
titulo: "BAMBU-TRATAMENTO — registro da assunção pelo executor, conferência de custódia e pedido de auditoria externa (24/12/2026)"
gaveta: bambu-tratamento
frente: BAMBU-TRATAMENTO
ano: 2026
data_revisao: 2026-12-24
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "nota escrita com assistência de IA; as contagens e hashes estão em MEDICAO_CUSTODIA_20261224.json, medido por script no mesmo commit"
---

# BAMBU-TRATAMENTO — registro da assunção, custódia conferida e auditoria externa pedida

Esta nota registra três coisas, e só estas: quem assumiu a frente, o que a
conferência de custódia mediu, e qual auditoria foi pedida. Ela não homologa ficha,
não altera `estado_documental` de nada e não autoriza merge.

## 1. Assunção

O soberano, em 23/12/2026, declarou a transferência de executor da frente e nomeou o
executor novo por áudio; o handoff está em
`HANDOFF_EXECUTOR_20261223.md` (commit `8e4fc72a`), e o ledger `r4-claims` registra a
nomeação em `frentes_abertas/BAMBU-TRATAMENTO.json` (commits `8b2f665c` e
`a01402fb`, espelho na main `cfa20a36`). Em 24/12/2026 o executor indicado assume
esta frente como regente e executor local, sob o mesmo protocolo
(hermes-agent + opencode-go/deepseek-v4.1-flash), sem alteração de `write_scope` e
sem contrato admitido.

Escopo de escrita desta frente, como declarado no ledger: `docs/analyses/bambu-tratamento/**`,
`docs/analyses/bambu-tratamento-sustentavel/**`, `docs/analyses/boro/**`,
`docs/analyses/cobre/**`, `_privado/governanca-operacional/extracoes/boro/**` e
`_privado/governanca-operacional/extracoes/cobre/**`. Nenhum caminho de outra frente
entra nesta nota.

## 2. Estado medido

Todas as contagens, hashes e listas citadas abaixo estão em
[`MEDICAO_CUSTODIA_20261224.json`](MEDICAO_CUSTODIA_20261224.json), medido por script
contra o commit declarado no próprio arquivo e contra o Drive por `rclone lsjson --hash`.
Os números não são digitados nesta nota: quem confere lê o JSON e reconta.

- a gaveta `bambu-tratamento` tem arquivos versionados (inclusive este) e ficha
  acadêmica, norma, ficha técnica de produto, manual, laudo, síntese e instrumento,
  na partição por `tipo_documental` do JSON;
- as três gavetas irmãs (`bambu-tratamento-sustentavel`, `boro`, `cobre`) estão
  medidas no mesmo JSON, porque foram herdadas nesta frente (ato de 28/11);
- entre 20/12 e 23/12 o único commit da frente é o próprio handoff; o commit de 24/12
  não altera ficha nem estado documental — acrescenta só os arquivos deste registro
  (medição, nota, instrumento e brief).

## 3. Custódia — caminhos declarados

**No Drive (remoto `gdrive-pessoal-rw`, base `TakwaraTec_Acervo/00_CUSTODIA_R4/`):**

| pasta | papel |
|---|---|
| `tratamentos-bambu` | lote consolidado da frente (MANIFESTO.json, 3 emendas e MANIFESTO_SHA256.txt) |
| `boomes-bambu-20261219` | lote Boomes.eco (recibo próprio; 10 fichas desta gaveta e 3 de pu-vegetal) |
| `tratamentos-bambu-20261208` | lote anterior (fontes/) — histórico |
| `tratamentos-liese-20261207` | lote Liese — histórico |
| `boro-20261218` | lote da gaveta boro (recibo próprio) |

**No repositório (versionado):** `docs/analyses/bambu-tratamento/` (fichas, peça,
apêndices e instrumentos) e o espelho das frentes em `governanca/frentes/`.

**Privado local (gitignored, não entra no repositório):**
`_privado/fontes-documentais/…` e `_privado/governanca-operacional/extracoes/{boro,cobre}/…`.

## 4. O que a conferência de custódia encontrou

1. **Lote consolidado `tratamentos-bambu`:** MANIFESTO.json confere objeto a objeto
   com o hash do provedor (contagem no JSON); não há objeto ausente nem divergente.
   Três emendas e o MANIFESTO_SHA256.txt estão na mesma pasta.
2. **Fichas com `hash_sha256` no front matter:** parte está nas duas pastas principais
   (`tratamentos-bambu` e `boomes-bambu-20261219`); parte **não está** em nenhuma
   delas. São documentos das gavetas herdadas (`boro`, `cobre`, `fichas-normas`) cuja
   fonte está em outro lote do Drive ou só local. A lista nominal está no campo
   `hash_fora_das_duas_pastas_detalhe` do JSON, com a fonte declarada pela própria
   ficha (campo `fonte_lida` / `pacote_fonte_privado`), sem conferência contra o Drive
   nesta rodada — **é pendência declarada, não defeito deste registro**.
3. **Documentos sem `hash_sha256` no front matter:** são instrumentos de pesquisa,
   índices, pareceres, acatamentos e as vinte normas oficiais cujo texto integral
   não foi custodiado por esta frente — a quebra por tipo está no JSON.
4. **A conferência anterior** (`CONFERENCIA_CUSTODIA_FRENTES_20261218.md`) descrevia
   uma situação em que pu-vegetal e tratamentos-naturais apareciam com lacuna; essa
   conferência não é reescrita, e o que vale para esta frente é o JSON de hoje.

## 5. Auditoria externa — o que se pede

O pedido é **um só** e o objeto está fechado:

- manifesto: `AUDITORIA_SOL_BAMBU-TRATAMENTO_MANIFEST_R1.json`, nesta gaveta;
- instrumento: [`INSTRUMENTO_DE_AUDITORIA_20261224.md`](INSTRUMENTO_DE_AUDITORIA_20261224.md);
- ponteiro da frente em `ops/command-center/auditoria-atual/BAMBU-TRATAMENTO.json`
  (repositório de governança), com `manifest_branch`, `manifest_commit` e
  `sha256_do_manifesto`.

O auditor não é convidado a julgar a ciência das fichas (nenhuma foi lida por ele):
pede-se que confira **o registro e a custódia** — se o manifesto cobre o que diz
cobrir, se os hashes batem, se o caminho de custódia declarado é o que existe, e se a
nota afirma mais do que o medido.

## 6. Auditoria interna Teco

Rodada R1 despachada em 24/12/2026 sob `auditoria_interna_teco/BRIEF_R1_20261224.md`,
com o escopo de confrontar as fontes custodiadas com as gavetas herdadas (o que ficou
fora do corpus herdado) e dizer se há busca externa que complemente a atualização.
O parecer entra em `auditoria_interna_teco/PARECER_R1_20261224.md` quando retornar, e
o acatamento fica no mesmo diretório.

## 7. Limite

`estado_documental: em-revisao-documental` continua valendo para a gaveta inteira.
Hash não é homologação; parecer de auditor não é homologação; este registro não
publica, não homologa e não altera nada do que descreve.
