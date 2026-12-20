---
tipo_documental: instrumento-de-pesquisa
gaveta: bambu-exotico-e-nativo
frente: BAMBU-EXOTICO-NATIVO
estado_documental: em-revisao-documental
titulo: "Bambu exótico e nativo — pacote da auditoria externa (Sol), rodada R1"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-16
---

FRENTE=BAMBU-EXOTICO-NATIVO

# Bambu exótico e nativo — pacote da auditoria externa (Sol), rodada R1

PR de encaminhamento ao Sol. O texto está na PR 326; o que esta PR publica é o pacote que o auditor
consome — brief, manifesto, fichas e manifestos das fontes web.

## Objeto

| | |
|---|---|
| arquivo | `docs/analyses/bambu-exotico-e-nativo/estado-da-arte.md` |
| cópia no pacote | `auditoria_sol_r1/material/PUBLICADO_prosa.md` |
| sha256 | `cf9b2102cd049c6a…` |
| bytes | 43.070 |
| escopo | 11 seções, 36 entradas de bibliografia, 7.065 palavras |

## O que o Sol tem de testar

As cinco frases da tese, no `BRIEF_SOL_R1.md`:

1. o país mede o nativo em escala e o exótico invasor em pontos;
2. não há área nacional nem por estado de bambu exótico;
3. a norma federal trata o exótico como nocivo, e a única exceção de uso está no Paraná;
4. existiu plantio comercial de dezenas de milhares de ha no Nordeste, houve RJ do grupo, e há relato de
   continuidade de vendas e destinação a biomassa;
5. o desperdício que a norma não alcança.

## O que esta rodada não prova — declarado no manifesto

- as ~20 fontes de web aberta: 17 arquivos custodiados no Drive (17/17 sha256); conferência de página contra o arquivo custodiado em `material/CONFERENCIA_PAGINA_CUSTODIADA_20261218.json` (29 checagens, 0 divergências); os PDFs não viajam;
- as fichas do eixo têm âncora, trecho e página, não o PDF;
- "cerca de 3 ha" e "cerca de 1 ha" da ESECAE vêm de projeto de extensão, sem método declarado;
- a divergência da planilha federal sobre *P. reticulata* segue declarada e não resolvida.

## Verificação desta PR

- `python3 scripts/validate_frontmatter.py --docs docs/analyses/bambu-exotico-e-nativo` → `Erros: 0`;
- hashes do manifesto reconferidos contra os arquivos do pacote: 30 de 30;
- conferência de página contra os 17 arquivos custodiados: 29 checagens, 28 achadas, 0 divergências (1 ausência esperada) — `material/CONFERENCIA_PAGINA_CUSTODIADA_20261218.json`;
- `objeto_sha256` dentro do manifesto igual ao sha de `PUBLICADO_prosa.md`;
- scope check: medido no commit (ver CI).
