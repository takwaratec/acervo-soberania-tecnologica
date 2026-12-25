---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Acatamento do parecer externo Sol R2 — pacote do relatório CPI das ONGs / FDD"
data_revisao: 2026-12-24
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
---

# Acatamento do parecer externo Sol — rodada R2

- **Parecer:** recebido por mensagem em 2026-12-24; transcrito em
  `parecer-sol-r2/PARECER_SOL_R2_TRANSCRICAO.md` (7.693 B, sha256 `51272ba9…`). Não há `.md` de origem.
- **Commit auditado:** `869ca8dd8b8381b61406ce2d2ff868fa4351e607` (v2); head `76eb6322…` (PR #505, mergeada
  em `57dc04e1`).
- **Veredito transcrito como veio:** **DEVOLVIDO PARA ACATAMENTO TERMINAL** — mérito autoral, integridade
  documental e fundamentação quantitativa aprovados; homologação condicionada aos três ajustes.
- **Autorização da rodada:** soberano, 2026-12-24 — "Registre e autorizada r2".

## Achado → verificação → mudança

| ID | Grav. | O que estava errado | O que a verificação mostrou | O que mudou |
|----|-------|---------------------|-----------------------------|-------------|
| R2-F01 | ALTO | RIC 1772/2026 identificado como "a resposta que o acompanha". | O RIC tem 6 pp. e **não há resposta anexa**: os valores (180.334.932,06; 61.795.255,06; 118.539.677,00) estão na justificação do próprio requerimento, pp. 4–5 (p. 5 do PDF). | Texto, glossário e bibliografia: "a **justificação do próprio requerimento** (pp. 4–5)"; "não há resposta anexa no documento disponibilizado". Mantida a distinção destinação indicada × transferência comprovada. |
| R2-F02 | ALTO | Três formulações excediam: "não abre chamamento geral", "fundo que não executa", "um só mecanismo" para os dois regimes. | A v2 já mostrava execução orçamentária (empenho entre ~10% e ~26% da LOA inicial, 2020–2026), chamamentos temáticos em 2023 e regimes de financiamento distintos. | "não abriu chamamento geral no período localizado (o último é de 2020)"; título do PEAC: "fundo de execução baixa"; "arrecadava e empenhava entre ~10% e ~26% da dotação inicial (2020–2026)"; "Os dois corpos… têm em comum um problema de controle… Os regimes são distintos… este texto não demonstra equivalência entre eles". Tese autoral intacta. |
| R2-F03 | MÉD. | TCU (Acórdão 4113/2023) e TRF-3 (incorporação de R$ 3.198.177.688,74) apresentados como fatos, sem fonte intermediária. | No extrato do relatório da CPI, "4113" tem **0 ocorrências**; não há inteiro teor em custódia. | Nos três pontos (série histórica; "limite do conjunto"; "busca externa"): "informação não verificada nesta investigação, sem fonte intermediária localizada no corpus"; lacuna 2 atualizada. |
| Ed1 | — | `valExecutado` tratado como "o pago". | O JSON identifica o campo como "valor executado"; equivalência a pagamento não tem fundamento documental no corpus. | "o campo `valExecutado` ('valor executado')… tratá-lo como pagamento exigiria fundamento documental que este corpus não traz"; glossário Empenho idem. |
| Ed2 | — | "convênios localizados por CNPJ". | O filtro da API é por nome da razão social. | "localizados por nome da razão social — o filtro da API". A armadilha (consulta por CNPJ retorna zero) fica. |
| Ed3 | — | "51 (68%) concluídos ou com contas aprovadas" sem critério. | 42 concluídos + 9 aprovadas + 1 aprovada com ressalvas = 52 (51 sem ressalvas). | Texto e glossário explicitam 42 / 9 / 1 e o critério (51 = sem ressalvas; 52 incluindo o com ressalvas). |

## O que não foi feito

- Não se alterou a tese autoral, não se ampliou o corpus e não se editou o parecer transcrito (histórico).
- O par selado auditado na R2 (`…_MANIFEST_R1_869ca8dd.json` e `…_HASHES_RESPONSE_R1_869ca8dd.json`) e o da
  R1 original (`981d0454`) ficam como `SUPERADO`; o parecer R1 e `ACATAMENTO_SOL_R1.md` permanecem byte a byte
  como histórico.

## Verificação pós-correção

- `RELATORIO_CPI_ONGs_FDD_20261218.md` v3 — sha256 `25ecd538…` (58.388 B); o auditado (v2) foi `da88bf88…`
  (57.049 B).
- `.html` regerado do mesmo `.md` — sha256 `a7731d85…` (70.795 B; 68.557 chars).
- Novo selo, alvo `d4f07851c6b25baa5eef8af9c62cb6849ea18951`:
  `AUDITORIA_SOL_SOBERANIA-SOCIAL_MANIFEST_R1_d4f07851.json` (44.649 B, sha256 `5d61cade…`) +
  `…_HASHES_RESPONSE_R1_d4f07851.json` (17.486 B, selo `f51b1554…`). 53 fontes; R19-A/B/C/D OK.

## Pergunta que o parecer não fez

- Por que a justificação do RIC 1772/2026 não explicita a base do percentual de 25% — se é omissão do próprio
  requerimento ou se a base está na Portaria 1.464/2026, ainda não obtida na íntegra. É a lacuna 1, declarada.
