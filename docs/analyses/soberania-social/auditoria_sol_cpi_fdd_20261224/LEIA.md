---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Pacote Sol — CPI das ONGs com recorte do FDD (pós-reauditoria R2): guia de leitura do auditor"
data_revisao: 2026-12-24
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
---

# Pacote Sol — CPI das ONGs com recorte do FDD (rodada pós-R2)

## Entrada (rodada atual)

- **Manifesto:** `AUDITORIA_SOL_SOBERANIA-SOCIAL_MANIFEST_R1_d4f07851.json` — descreve o commit
  `d4f07851c6b25baa5eef8af9c62cb6849ea18951` (o último que mudou os bytes do relatório em prosa) e vale só
  para ele.
- **Resposta de hashes:** `AUDITORIA_SOL_SOBERANIA-SOCIAL_HASHES_RESPONSE_R1_d4f07851.json`, ao lado.
- O manifesto foi publicado **depois** do commit de conteúdo: ele não existe dentro do alvo.

## Rodadas anteriores (o que o auditor leu)

- Selos **SUPERADO** (byte a byte como auditados): `…_SUPERADO_869ca8dd` (v2, auditado na R2) e
  `…_SUPERADO_981d0454` (v1, auditado na R1, PR #501); pareceres em `parecer-sol-r1/` e `parecer-sol-r2/`,
  acatamentos em `ACATAMENTO_SOL_R1.md` e `ACATAMENTO_SOL_R2.md`.
- **Parecer Sol R2:** **DEVOLVIDO PARA ACATAMENTO TERMINAL** — R2-F01/F02 (ALTO), R2-F03 (MÉD.) e três ajustes
  editoriais; acatados na versão 3.
- **R1 e R2 autorizadas** pelo soberano em 2026-12-24.

## Objeto

- `.md` v3 (`RELATORIO_CPI_ONGs_FDD_20261218.md`, sha256 `25ecd538…`) e o derivado
  `RELATORIO_CPI_ONGs_FDD_20261218.html` (sha256 `a7731d85…`, regerado pelo gerador da gaveta).
- Tipo documental `sintese-critica`; estado `em-revisao-documental`; homologação não automática.

## Material do pacote

- `material/extratos/` — texto da camada de texto de cada fonte primária privada, **por página**
  (`=== p. N ===`). É derivado: o sha256 do PDF está no manifesto, no bloco `fontes`.
- `material/dados/` — cópia dos JSON e TXT de evidência citados (execução orçamentária do FDD 2019–2026,
  convênios, Fundo Amazônia, LC 211, captura de seleções).
- Os PDFs e HTMLs originais **não viajam** (custódia privada, sha256 no manifesto).
- Os pareceres Teco R1–R3 e briefs estão em `registros/auditoria_teco/`.

## Contexto interno

- Auditoria Teco de encerramento em três rodadas: R1 e R2 `CORRIGIR_ANTES` (achados acatados), R3 **APTO COM
  RESSALVA** (ressalva E05 acatada).
- O relatório **não afirma** crime nem desvio: o enquadramento é esvaziamento da função legal do fundo,
  convertido em autorização legal expressa pela LC 211/2024, art. 2º, I. A CPI mediu publicação de documento
  (transparência), não aplicação de recurso. O desfecho do PEAC 60224 é relato do proponente e está declarado
  `NÃO VERIFICADO`. A menção ao Acórdão 4113/2023 do TCU e à decisão do TRF-3 é **informação não verificada
  nesta investigação** (sem fonte intermediária no corpus).
