---
schema: ACERVO_ACATAMENTO_AUDITORIA_INTERNA
tipo_documental: instrumento-de-pesquisa
titulo: "MERCADO-E-ATORES — acatamento do parecer Teco R1 (25/12/2026)"
frente: MERCADO-E-ATORES
gaveta: mercado-e-atores
ano: 2026
data_revisao: 2026-12-25
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio F. Resck
declaracao_ia: "acatamento escrito pelo executor da frente; nao corrige o parecer nem o reescreve"
---

# Acatamento do parecer Teco R1

Parecer: `auditoria_interna_teco/PARECER_R1_20261225.md` (transcrição do transcript).
Veredito na entrega: **RESSALVA**. Dois achados, dois acatados.

## M1 — a frase "20 declaram frente que não está no registro vivo" incluía BAMBU-POLITICA

**Acatado.** BAMBU-POLITICA está no registro vivo; o que não inclui esta gaveta é o
`write_scope` dela. Corrigi a nota (§2 e §4) e o JSON de medição:

- 13 `.md` declaram `frente: MERCADO-E-ATORES`;
- 5 declaram `frente: BAMBU-POLITICA` (registro vivo, sem escopo nesta gaveta);
- 7 declaram frentes fora do registro vivo — VARREDURA-ATORES (4) e
  VARREDURA-EDITAIS (3).

No JSON, saiu o campo `md_sem_frente_declarada_ou_legada` e entraram
`frentes_no_registro_vivo`, `frentes_fora_do_registro_vivo` e
`nota_frentes_declaradas`.

## B1 — o commit 99109779 não foi relacionado ao blob lido em `origin/r4-claims`

**Acatado com a medição que faltava.** Em 25/12/2026:

```
git -C TakwaraTec-Laboratorio-Editorial rev-parse origin/r4-claims
→ 9910977939e00d560e5867a64f2fe3e0fdba4a7f
git show 99109779:frentes_abertas/MERCADO-E-ATORES.json | shasum -a 256
→ b767ea1d334aeab46e37fb8e76cd1c0f6bb6b34930ecf99414418ab90b7824fc
git show origin/r4-claims:frentes_abertas/MERCADO-E-ATORES.json | shasum -a 256
→ b767ea1d334aeab46e37fb8e76cd1c0f6bb6b34930ecf99414418ab90b7824fc
```

O blob da entrada é o mesmo no commit nomeado, na ponta do ref e no espelho
`governanca/frentes/MERCADO-E-ATORES.json`. A nota §1 passou a citar o sha256 do blob.

## Limites declarados pelo auditor, e como foram medidos fora da rodada

- **Drive não acessado (por regra do brief):** as contagens do canônico e do alterno e
  os hashes do alterno foram medidas por `rclone lsjson`/`rclone hashsum sha256` em
  25/12/2026, registradas em `MEDICAO_CUSTODIA_STATUS_20261225.json` (`drive`), e a
  conferência de 2/2 arquivos pequenos do canônico por hash, 12/12 do alterno por
  hash e 14/14 por tamanho está no campo `sha_conferido`.
- **Validador não reexecutado pelo auditor:** o executor rodou
  `python3 scripts/validate_frontmatter.py --docs docs/analyses/mercado-e-atores --strict`
  no commit desta PR → 26 arquivos .md, 0 erros, 0 avisos, 0 privados em docs/.
- **Commit citado não conferido pelo auditor:** medido acima (B1).
