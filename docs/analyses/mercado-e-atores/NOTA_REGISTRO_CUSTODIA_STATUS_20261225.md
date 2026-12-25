---
schema: ACERVO_NOTA_DE_FRENTE_R1
tipo_documental: instrumento-de-pesquisa
titulo: "MERCADO-E-ATORES — registro da assunção da frente, custódia conferida e status (25/12/2026)"
gaveta: mercado-e-atores
frente: MERCADO-E-ATORES
ano: 2026
data_revisao: 2026-12-25
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "nota escrita com assistência de IA; as contagens, hashes e listas estão em MEDICAO_CUSTODIA_STATUS_20261225.json, medido por script no mesmo commit"
---

# MERCADO-E-ATORES — registro da assunção, custódia e status

Esta nota registra três coisas, e só estas: a assunção da frente, o que a
conferência de custódia mediu, e o status documental da gaveta. Ela não homologa
ficha, não altera `estado_documental` de nada e não autoriza merge.

## 1. Assunção e registro

Em 25/12/2026 o soberano ordenou: "Assuma a frente mercado e atores. Registro
custódia e status." Nesta data a frente entra no registro vivo `r4-claims` —
`frentes_abertas/MERCADO-E-ATORES.json` (commit `99109779`, 42 → 43 frentes; blob
com sha256 `b767ea1d334aeab46e37fb8e76cd1c0f6bb6b34930ecf99414418ab90b7824fc`, o mesmo
do espelho), com
`write_scope: ["docs/analyses/mercado-e-atores/**"]`, `aberta_por: FABIO_SOBERANO`,
`estado: ABERTA` e executor `HERMES_OPENCODE` (hermes-agent +
opencode-go/deepseek-v4.1-flash). O espelho derivado
`governanca/frentes/MERCADO-E-ATORES.json` entra pela PR própria da REGENCIA (#527).

O eixo não nasce hoje. A frente existiu só no espelho derivado: aberta em 13/12
(commit `d1c2d641`), absorvida por BAMBU-POLITICA em 15/12 (PR #304, escopo zerado,
na esteira do FAIL A9.2 da PR #301) e removida do espelho em 23/12 na sincronização
com o registro vivo (`ELIMINACOES.json`, slug `espelho-legado-mercado-e-atores`,
sha256 `9e9f49c7…`), porque nunca tinha estado em `r4-claims`. O registro vivo vale
como ato de agora; o histórico fica declarado, não reescrito.

O `write_scope` de BAMBU-POLITICA no ledger é só
`docs/analyses/regulamentacao-lei-bambu/**` e nunca incluiu `mercado-e-atores`;
nenhum caminho de outra frente é reivindicado. As notas de fronteira de
BAMBU-PLASTICO e COOPERACAO-BRASIL-CHINA que ainda chamam `mercado-e-atores` de
escopo de BAMBU-POLITICA estão vencidas (emenda da REGENCIA, ato próprio).

## 2. Status medido

Todas as contagens, hashes e listas estão em
[`MEDICAO_CUSTODIA_STATUS_20261225.json`](MEDICAO_CUSTODIA_STATUS_20261225.json),
medido por script contra o commit `9a323e09` de `origin/main`.

- a gaveta tem **28 arquivos** em `origin/main`: 25 `.md` com front matter, o dossiê
  `DOSSIE_MERCADO_E_ATORES_20261214.html` e os dois JSON de auditoria;
- as 25 `.md` passam em `validate_frontmatter.py --strict` (0 erros, 0 avisos) e
  todas estão `em-revisao-documental` — nenhuma homologada;
- por `tipo_documental` das 25: instrumento-de-pesquisa 12, estado-da-arte 5,
  ficha-cientifica 4, sintese-critica 3, indice 1;
- **a regularização R4 está pendente em dois metadados**: nenhuma das 25 `.md` tem
  `hash_sha256` no front matter (0/25); 13 declararam `frente: MERCADO-E-ATORES`;
  5 declararam `BAMBU-POLITICA` (que está no registro vivo, mas cujo `write_scope` não
  inclui esta gaveta); e 7 declaram frentes que não constam do registro vivo —
  VARREDURA-ATORES (4) e VARREDURA-EDITAIS (3). São fichas de rodadas anteriores ao
  registro vivo desta frente; a nota aponta, não reescreve;
- o `index.md` lista 17 entradas e o nav do `mkdocs.yml` tem 19 entradas do eixo.
  Ficam fora dos dois: P1 (`patentes-de-bambu-p1`), P2 (`plastico-de-bambu-p2`), P4
  (`tabocal-em-concessao-florestal-p4`), P5 (`broto-de-bambu-p5`), o dossiê HTML e os
  dois JSON de auditoria; esta nota também não é ligada no `index.md`;
- **auditoria interna**: conselho interno com 11 pareceres,
  `PARECER_CONSELHO_R12` e `PARECER_FINAL_CONSELHO` (14/12/2026), guardados fora do
  repositório; aponta contradições internas e metadados desatualizados (16 × 18
  códigos de comércio; três, quatro ou cinco entidades);
- **auditoria externa**: pacote v1 selado em 15/12/2026 (alvo `117c84a5`, PR #301);
  manifesto `BAMBU-POLITICA-AUDITORIA-EXTERNA-20261214-R1` com `status: ABERTO` e sem
  parecer externo registrado até 25/12/2026;
- P1, P2, P4 e P5 foram publicadas em 15/12/2026 sob BAMBU-POLITICA (PRs #306 e
  #308);
- **contrato**: nenhum contrato de execução admitido até 25/12/2026.

## 3. Custódia — caminhos declarados

**Remoto canônico** (`gdrive-pessoal-rw`, base `TakwaraTec_Acervo/00_CUSTODIA_R4/`):
`comex-bambu-2020-2025` — 14 objetos (12 arquivos EXP/IMP 2020-2025, `NCM.csv` e
`BAMBU_POR_NCM_2020_2025.csv`), 1.536.414.674 bytes. O `REGISTRO_CUSTODIA.json` do
eixo lista 15 objetos; **falta no canônico o `SERIE_BAMBU_2020_2025.json` (10.045 B)**.

**Remoto alterno** (`gdrive-custodia`):
`CustodiaAcervo/mercado-e-atores-sol-20261214` — o lote do pacote de auditoria
externa (editais, PRO-GRUPOS, recortes), 12 objetos, 4.468.170 bytes, com
`MANIFESTO_CUSTODIA.json` na própria pasta; hashes dos 12 iguais ao manifesto em
25/12/2026. Foi montado no alterno em 14/12/2026 porque o canônico estava sem token;
o envio ao canônico é ato pendente, declarado no `MAPA_DE_CUSTODIA_PARA_O_SOL.md`.

**No repositório**: `docs/analyses/mercado-e-atores/` — só texto e HTML; nenhum
PDF ou binário versionado.

**Cópia de trabalho local** (fora do repositório): `CUSTODIA_COMEX/REGISTRO_CUSTODIA.json`
com 15 objetos e 1.536.424.719 bytes; os 15 sha256 conferem no disco local em
25/12/2026.

## 4. O que a conferência encontrou, e é pendência

1. `SERIE_BAMBU_2020_2025.json` existe só em disco local (fora do canônico e do alterno).
2. O lote de 12 objetos do pacote externo está só no remoto alterno, não no canônico.
3. Nenhuma `.md` tem `hash_sha256` no front matter (0/25); 7 declaram frente fora do
   registro vivo (VARREDURA-ATORES 4, VARREDURA-EDITAIS 3) e 5 declaram BAMBU-POLITICA,
   cujo `write_scope` não inclui esta gaveta — regularização de metadados pendente.
4. P1/P2/P4/P5, o dossiê e os dois JSON de auditoria estão fora do `index.md` e do nav.
5. O pacote de auditoria externa está aberto (alvo `117c84a5`, 15/12/2026) e sem parecer.
6. Sem contrato de execução admitido.

Nenhum desses itens foi corrigido nesta nota: registrar não é corrigir.

## 5. Limite

`estado_documental: em-revisao-documental` continua valendo para a gaveta inteira.
Hash não é homologação; este registro não publica, não homologa e não altera nada
do que descreve.
