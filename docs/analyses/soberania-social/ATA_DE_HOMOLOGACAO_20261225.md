---
schema: ACERVO_ATA_HOMOLOGACAO_R1
tipo_documental: documento-institucional
titulo: "Ata de homologação — Soberania Social, estado da arte v13 (2026-12-25)"
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: homologado-documentalmente
autoridade: soberano (Fabio Takwara)
data: 2026-12-25
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
homologacao_automatica: false
versao: 1
data_revisao: 2026-12-25
---

# Ata de homologação — gaveta `soberania-social`, estado da arte v13

## 1. O ato

Em **25 de dezembro de 2026**, o soberano **Fabio Takwara** determinou por ordem expressa:
«Homologar». O ato alcança o **estado da arte da frente SOBERANIA-SOCIAL, versão 13** —
aprovado em 20/12/2026 (PR #434, `d4e41845`) e desde então corrigido apenas por acréscimos
dirigidos de auditoria (grafia Takwara e saída do caderno autoral, #494; ressalvas editoriais do
Sol, #521).

Percurso de auditoria registrado:

- **auditoria interna Teco/Luna** da v13: 18 rodadas (R1–R17 «CORRIGIR_ANTES», **R18 OK**,
  2026-12-20) — `auditoria_v13_teco/`;
- **auditoria externa Sol**: R1 (16/12/2026), R3 (consultoria editorial, 18/12/2026), R4
  (20/12/2026, APROVADO COM RESSALVAS, F01–F04 acatados em `auditoria_sol_r4/`);
- **parecer Sol da #494** (releitura e enxugamento): **APROVADO COM RESSALVAS EDITORIAIS**
  (F01–F03, acatados na PR #521, merge `d0a3670c`); o parecer recomendou não abrir nova rodada
  externa.

## 2. O que este ato homologa

**Homologar a ficha homologa o instrumento de leitura; não homologa a fonte no corpus.**

| objeto | estado após este ato |
|---|---|
| `ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md` (83.507 B, sha256 `56aa881356984c31…`) | `homologado-documentalmente` |
| edição de leitura `ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.html` (93.237 B, `a754d41f6efe6fee…`) | homologada como derivado da v13 |
| `ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.zip` (34.708 B, `1c90cf251c68f9b0…`) | idem |
| 53 obras da bibliografia e fontes web (20/12/2026) | **não homologadas** — terceiros, em custódia privada, proveniência por sha256 |
| fichas da gaveta, revisita, pacotes de auditoria e versões anteriores | preservados; nenhum sobrescrito |

A v13 passa a ser a **versão homologada de referência** do eixo; a v12 permanece registrada como
versão anterior de revisão.

## 3. O escopo — e ele é restritivo

O que este ato autoriza: tratar o estado da arte v13 como **homologado documentalmente** para o
fechamento editorial da frente e para a redação derivada (peça do Almanakê Takwara, artigos).

O que este ato **não** autoriza nem valida:

- publicação, depósito Zenodo ou divulgação por conta do ato;
- validação experimental de qualquer resultado (o texto não propõe sistema nem componente);
- homologação das demais gavetas citadas — a porta de entrada distingue as gavetas que têm
  estado da arte das que têm fichas e sínteses parciais;
- alteração da tese, da definição de soberania social, da linhagem ou da bibliografia (53 itens).

Qualquer alteração substantiva posterior à homologação reabre o documento e o devolve a
`em-revisao-documental`.

## 4. Base técnica do ato

- v13 no `main`: PR #434 (`d4e41845`), PR #494 (`49b2bb3f`), PR #521 (`d0a3670c`);
- `auditoria_v13_teco/` (18 pareceres + `AUDITORIA_TECO_V13.md`); `auditoria_sol_r4/PARECER_SOL_R4.md`
  e `auditoria_sol_r4/ACATAMENTO_SOL_R4.md`; pareceres Sol das PRs #494 e #521 registrados no
  próprio histórico das PRs;
- conferência de citações contra os PDFs custodiados (53 obras; bibliografia preservada nas
  duas direções); `MANIFESTO_FONTES_SOL.json` (46 PDFs, sha256);
- HTML e ZIP gerados pelo gerador determinístico da gaveta, sem recurso externo; `Aquara` 0 e
  `caderno` 0 na v13 (`Takwara` 5).

Homologação documental **não** significa revisão por pares, reconhecimento institucional,
validação experimental nem elevação de TRL. A decisão de homologar é do soberano; a
responsabilidade editorial é de Fabio Takwara.
