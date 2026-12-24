---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Pacote Sol — CPI das ONGs com recorte do FDD: guia de leitura do auditor"
data_revisao: 2026-12-24
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
---

# Pacote Sol — CPI das ONGs com recorte do FDD

## Entrada

- **Manifesto:** `AUDITORIA_SOL_SOBERANIA-SOCIAL_MANIFEST_R1_981d0454.json` — descreve o commit `981d0454…`
  (o último que mudou os bytes do relatório em prosa) e vale só para ele.
- **Resposta de hashes:** `AUDITORIA_SOL_SOBERANIA-SOCIAL_HASHES_RESPONSE_R1_981d0454.json`, ao lado.
- O manifesto foi publicado **depois** do commit de conteúdo (commit de empacotamento): ele não existe dentro
  do alvo. O gerador `scripts/pacote_auditoria/gerar.py` produziu o par; o config está em
  `docs/analyses/soberania-social/pacote_cpi_fdd.json`.

## O que se pede

Ver `pergunta`, `parte_1_perguntas` (Q1–Q6) e `criterios` no manifesto. Em uma linha: as afirmações e os
números do relatório em prosa são sustentados pelas fontes custodiadas, e o que o relatório declara **não
medido** é de fato não medido?

## Objeto

`docs/analyses/soberania-social/RELATORIO_CPI_ONGs_FDD_20261218.md` e o derivado
`RELATORIO_CPI_ONGs_FDD_20261218.html` (gerador da gaveta). Tipo documental `sintese-critica`; estado
`em-revisao-documental`; homologação não automática.

## Material do pacote

- `material/extratos/` — texto da camada de texto de cada fonte primária privada, **por página** (`=== p. N ===`).
  É derivado: o sha256 do PDF está no manifesto, no bloco `fontes`. No relatório da CPI o fólio impresso
  coincide com a página do arquivo.
- `material/dados/` — cópia dos JSON e TXT de evidência citados (execução orçamentária do FDD 2019–2026,
  convênios, Fundo Amazônia, LC 211, captura de seleções).
- Os PDFs e HTMLs originais **não viajam** (custódia privada, sha256 no manifesto).

## Contexto interno

- Auditoria Teco de encerramento em três rodadas: R1 e R2 `CORRIGIR_ANTES` (achados acatados), R3 **APTO COM
  RESSALVA** (ressalva E05 acatada). Pareceres e briefs em `registros/auditoria_teco/`.
- O relatório **não afirma** crime nem desvio: o enquadramento é esvaziamento da função legal do fundo,
  convertido em autorização legal expressa pela LC 211/2024, art. 2º, I; o TCU julgou improcedente a
  representação (Acórdão 4113/2023, 1ª Câmara) e o TRF-3 validou a incorporação. A CPI mediu publicação de
  documento (transparência), não aplicação de recurso. O desfecho do PEAC 60224 é relato do proponente e está
  declarado `NÃO VERIFICADO`.
