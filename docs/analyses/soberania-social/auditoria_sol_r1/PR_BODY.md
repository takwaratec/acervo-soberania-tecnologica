---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Soberania Social — pacote da auditoria externa (Sol), rodada R1"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-17
---

FRENTE=SOBERANIA-SOCIAL

# Soberania Social — pacote da auditoria externa (Sol), rodada R1

PR de encaminhamento ao Sol. O texto está na main; o que esta PR publica é o pacote que o auditor
consome — brief, manifesto, fichas e o mapa das fontes em custódia.

## Objeto

| | |
|---|---|
| arquivo | `docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V12.md` |
| cópia no pacote | `auditoria_sol_r1/material/PUBLICADO_prosa.md` |
| sha256 | `97eb4c0450502a52…` |
| bytes | 72.085 |
| escopo | 13 seções `##`, 53 entradas de bibliografia, ~11,3 mil palavras |

Derivado: `material/PUBLICADO_leitura.html` (81.724 B, sha256 `6ad3d70a5d9207c0…`),
regenerado por `material/gerar_html_estado_da_arte.py` (confere o sha do fonte).

## O que o Sol tem de testar

As seis frases da tese, no `BRIEF_SOL_R1.md`:

1. a desigualdade brasileira é problema com muitas políticas setoriais, sobre uma formação que
   nenhuma foi desenhada para enfrentar;
2. os seis movimentos do argumento (Montaigne, Rousseau, Furtado e Marini, Darcy/Florestan/Milton,
   Freire, o presente medido);
3. síntese interpretativa restrita ao corpus custodiado, não revisão sistemática;
4. a seção que enuncia a definição própria de soberania social;
5. os cargos dos autores, datados, com verbetes biográficos oficiais nomeados;
6. os limites declarados em "O que este corpus não autoriza afirmar".

## O que esta rodada não prova — declarado no manifesto

- os 46 PDFs das fontes vivem em custódia privada (`gdrive-custodia:CustodiaAcervo/soberania-social-auditoria-20261206/pdf/`),
  com sha256 no `MANIFESTO_FONTES_SOL.json`; não viajam no repositório;
- as fichas têm âncora, trecho e página, não o PDF integral;
- cinco dos 46 PDFs do Drive não estão no índice de 41 obras (Arinos 1937, Oswald 1928, Lahontan 1704,
  Dela Bandera 2025 e EC 127/2022): estão listados com sha256, sem ficha própria no índice;
- a auditoria Teco interna fechou `APTO_PARA_LEITURA` na R4; a auditoria externa é esta.

## Verificação desta PR

- `python3 scripts/validate_frontmatter.py --docs docs/analyses/soberania-social` → `Erros: 0`;
- sha256 do objeto no pacote igual ao da gaveta (97eb4c04…);
- sha256 do HTML regenerado igual ao do derivado (6ad3d70a…);
- `MANIFESTO_SHA256.txt` com 47 linhas de material de consulta: conferidas;
- scope check: 1 arquivo DENTRO (a pasta do pacote), FORA=0.
