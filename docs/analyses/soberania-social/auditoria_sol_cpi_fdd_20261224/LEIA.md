---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Pacote Sol — CPI das ONGs com recorte do FDD (pós-parecer R1): guia de leitura do auditor"
data_revisao: 2026-12-24
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
---

# Pacote Sol — CPI das ONGs com recorte do FDD (rodada pós-R1)

## Entrada (rodada atual)

- **Manifesto:** `AUDITORIA_SOL_SOBERANIA-SOCIAL_MANIFEST_R1_869ca8dd.json` — descreve o commit
  `869ca8dd8b8381b61406ce2d2ff868fa4351e607` (o último que mudou os bytes do relatório em prosa) e vale só
  para ele.
- **Resposta de hashes:** `AUDITORIA_SOL_SOBERANIA-SOCIAL_HASHES_RESPONSE_R1_869ca8dd.json`, ao lado.
- O manifesto foi publicado **depois** do commit de conteúdo: ele não existe dentro do alvo.

## Rodada anterior (o que o auditor leu)

- Selo **SUPERADO** (byte a byte como auditado): `…_MANIFEST_R1_SUPERADO_981d0454.json` e
  `…_HASHES_RESPONSE_R1_SUPERADO_981d0454.json` — alvo `981d0454e0a7…` (versão 1 do relatório), PR #501.
- **Parecer do Sol R1 (FAIL):** `parecer-sol-r1/PARECER_SOL_R1_TRANSCRICAO.md` — transcrição recebida por
  mensagem (não há `.md` de origem).
- **Acatamento:** `ACATAMENTO_SOL_R1.md` — achado a achado (F01–F10), o que estava errado, o que a verificação
  mostrou, o que mudou.
- **R1 autorizada** pelo soberano em 2026-12-24; correção na versão 2 do relatório.

## Objeto

- `.md` v2 (`RELATORIO_CPI_ONGs_FDD_20261218.md`, sha256 `da88bf88…`) e o derivado
  `RELATORIO_CPI_ONGs_FDD_20261218.html` (sha256 `2e589547…`, regerado pelo gerador da gaveta).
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
  RESSALVA** (ressalva E05 acatada). Pareceres e briefs em `registros/auditoria_teco/`.
- O relatório **não afirma** crime nem desvio: o enquadramento é esvaziamento da função legal do fundo,
  convertido em autorização legal expressa pela LC 211/2024, art. 2º, I; o TCU julgou improcedente a
  representação (Acórdão 4113/2023, 1ª Câmara) e o TRF-3 validou a incorporação. A CPI mediu publicação de
  documento (transparência), não aplicação de recurso. O desfecho do PEAC 60224 é relato do proponente e está
  declarado `NÃO VERIFICADO`.
