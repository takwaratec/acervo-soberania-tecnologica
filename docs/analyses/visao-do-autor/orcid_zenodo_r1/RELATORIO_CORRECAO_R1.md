---
schema: ACERVO_RELATORIO_CORRECAO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Relatório de correção — ORCID canônico e DOIs de versão do index.md (ORCID-ZENODO-R1, R1)"
gaveta: visao-do-autor
frente: ORCID-ZENODO-R1
ano: 2026
data_revisao: 2026-12-19
responsavel_curadoria: Fabio F. Resck
---

# Relatório de correção — ORCID canônico e DOIs de versão (R1)

Frente ORCID-ZENODO-R1, aberta por ordem do soberano em 19/12/2026. Objeto: a camada pública
`docs/analyses/visao-do-autor/**`. Insumo: parecer do auditor externo Sol sobre o PR #411.

## 1. Decisão que fundamenta a correção

O soberano decidiu, em 19/12/2026, que o **ORCID canônico é `0000-0001-8815-3885`** (criado em
18/02/2019; 19 depósitos Zenodo de 2026) e que o perfil 0009…2583 (criado em
29/09/2025; 3 obras, 3 palavras-chave, 2 URLs) será aposentado. A unificação é ato manual do
soberano (preencher o 8815 e usar *Remove a duplicate record* no 0009); este relatório só
corrige os documentos.

## 2. O que foi corrigido

- **19 arquivos** de `docs/analyses/visao-do-autor/`: 53 ocorrências do ORCID anterior (0009…2583)
  substituídas por `0000-0001-8815-3885` — 8 cadernos/anexo (pt e en; front matter e corpo),
  `anais-da-pesquisa-2018-2024.md` (front matter `orcid_autor` e linha do autor),
  `leitura-anais-pesquisa-2018-2024.md` (linha 25) e o derivado `LEITURA_anais-pesquisa-2018-2024.html`.
- **`index.md`**: DOIs do Caderno 1 e do Caderno 4 atualizados para a versão corrente:
  - Caderno 1: `10.5281/zenodo.21738428` (v1.1) → `10.5281/zenodo.21778046` (v1.2);
  - Caderno 4: `10.5281/zenodo.21738559` (v1.2) → `10.5281/zenodo.21780878` (v1.4).

Conferência no Zenodo (19/12/2026): os dois pares são versões do mesmo concept DOI
(21514735 e 21515209), com a autoria já sob o ORCID 8815 nas versões antigas e 0009 nas duas
últimas. Os demais DOIs do índice correspondem à versão corrente e ficaram inalterados:
Caderno 2 = 21514977 (v1.2); Caderno 3 = 21738550 (v1.1); Caderno 5 = 21515383; Caderno 6 =
21515443; Caderno 7 = 21515567; Anexo 1 = 21515657.

## 3. O que NÃO foi alterado

- `docs/analyses/visao-do-autor/auditoria_sol_r1/**` (pacote selado do PR #411) — não tocado.
- Outras gavetas, outra frente, o perfil ORCID e os registros do Zenodo — não tocados.
- Nenhuma versão nova de registro Zenodo foi criada.

## 4. Verificação

- `grep -rnE '0009[-]0002' docs/analyses/visao-do-autor/` na árvore do commit → **0 ocorrências** (o ORCID antigo só aparece mascarado neste relatório, como 0009…2583).
- Gate de escopo: `python3 scripts/check_escopo_do_diff.py --base origin/main --frente ORCID-ZENODO-R1 --registro governanca/frentes --eliminacoes governanca/ELIMINACOES.json --ref HEAD` → `VEREDITO=PASS`.

## 5. Pendências (ato do soberano, fora desta frente)

1. 8815: palavra-chave, URLs e as 3 obras (`10.5281/zenodo.17253772`, `17229601`, `17225868`).
2. 8815 → Account settings → *Remove a duplicate record* → credenciais do 0009.
3. Zenodo: 6 registros ainda com o criador 0009…2583 (5 da conta 1560974; o
   17253772 é da conta 1421070) — trocar para 8815 quando o soberano autorizar.


## 6. Revisão após o parecer (attempt 3)

O parecer do CODEX_LUNA_MEDIUM sobre o commit `c8339f41` reprovou dois pontos: (a) este
relatório citava o ORCID antigo completo (4 ocorrências), quebrando o critério de grep zero;
(b) o índice ainda rotulava o Caderno 4 como v1.1. Ambos foram corrigidos neste commit; o
ORCID antigo passou a ser citado mascarado (0009…2583) e o rótulo virou v1.4.
