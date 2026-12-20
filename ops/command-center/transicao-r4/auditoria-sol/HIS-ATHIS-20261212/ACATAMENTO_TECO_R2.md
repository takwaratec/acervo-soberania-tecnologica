# ACATAMENTO_TECO_R2 — triagem do parecer da esteira local (Teco/Luna) sobre o pacote de auditoria externa de conteúdo

Autoridade: FABIO (soberano) — pedido de 20/12/2026: "rodar a auditoria teco e preparar o pacote para
auditoria externa de conteúdo".
Auditor interno: Teco (Codex, `gpt-6-luna`, `--sandbox read-only`, `model_reasoning_effort=medium`).
Parecer: `PARECER_TECO_ESTEIRA_LOCAL_R2.md` (3.922 b, sha256 `96793c5d…`). Veredito: `RESSALVA`.
Objeto: o pacote do estado da arte de ATHIS no commit de conteúdo `5c31a84fe9…`.

A triagem confere cada achado contra os bytes antes de acatar. Achado que não se reproduz **não se corrige**.

## Achados, um por linha

| id | veredito | o que conferi | valor lido | conclusão |
|---|---|---|---|---|
| T3 | REFUTADO | campo do item de lei no `CONFERENCIA_PAGINAS.json` | o campo é `artigo` (`art. 2º, § 1º`; `art. 2º, caput, e art. 3º`; `art. 2º, § 1º`, itens 35, 146, 148) — não `artigo_lei` | o Teco procurou `artigo_lei`; a identificação existe e é verificável. Falso. |
| T5 | CONFIRMADO (já conhecido) | `versao_dos_aparatos` do manifesto anterior | `GATE_VALOR_POR_PAGINA.json` mede a edição anterior (`3e3c57…`); o manifesto já o rotula | o rótulo existe no manifesto de 12/12. No manifesto R2 o aparato entra rotulado como histórico; não é defeito novo. |
| T6a | CONFIRMADO (RESSALVA) | `estado-da-arte.md:223` | "é a política habitacional mais barata do país por família atendida" sem citação nem comparativo | afirmação categórica sem número comparativo; conserto = qualificar ao que a fonte mede (`3.483`/família em Bastos, 2023, já no parágrafo anterior) ou marcar como leitura do autor. Vai ao manifesto como ressalva declarada; edição própria. |
| T6b | CONFIRMADO (limite do pacote) | `estado-da-arte.md:237,239` | LDB sem a palavra bambu; sem cátedra/disciplina; sem especificação brasileira | estão sob "Fontes citadas na passagem sobre o bambu" (gaveta vizinha, custodiadas fora deste lote) e não têm PDF no pacote. Limite declarado; não é defeito de fonte ATHIS. |
| T7 | CONFIRMADO (RESSALVA) | `estado-da-arte.md:334-336` | "Nota sobre os endereços dos documentos" traz `sha256`, manifesto de custódia, `CONFERENCIA_PAGINAS.json` na peça | a seção é deliberada desde a edição de 14/12 (declara quantas obras estão custodiadas onde). Vai ao manifesto como ressalva; retirar mudaria o MD/hash e é rodada própria. |

## O que foi acatado na hora

Nada alterado nos bytes do objeto nesta rodada: os achados T6a e T7 procedem e são de decisão editorial (mexem no
`.md`, que reabre o HTML derivado, o `peca.markdown` do manifesto de custódia e o `CONFERENCIA_PAGINAS.json`).
Entram no manifesto R2 como `erro_anterior_declarado` (já conhecidos do autor), para que o Sol não gaste a
rodada descobrindo-os e decida se são furo.

## O que fica para decisão do soberano

1. Corrigir T6a (qualificar a frase da p. 223) e T7 (retirar a nota de custódia da peça pública) — edição nova, com
   regeneração do HTML e re-hash da cascata — antes do envio externo, ou enviar com a ressalva declarada.
