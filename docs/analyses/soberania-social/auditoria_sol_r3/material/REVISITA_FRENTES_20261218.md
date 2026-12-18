---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
titulo: "Revisita das frentes abertas e dos últimos estados da arte citados no documento de soberania social"
data_revisao: 2026-12-18
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
---

# Revisita das frentes citadas (18/12/2026)

## Por que existe esta nota

O estado da arte da SOBERANIA-SOCIAL cita o estado atual de seis gavetas que têm
frente própria. Este documento registra, na data de hoje, o que cada uma dessas seis
gavetas tem publicado em `main` e até onde vai o seu estado da arte. O que está abaixo é
situação medida no repositório, não juízo sobre a qualidade de cada gaveta.

## O que foi medido

Leitura de `git ls-tree` e `git log` em `origin/main`, por gaveta citada em
`auditoria_sol_r1/MANIFESTO_FONTES_SOL.json`:

| gaveta | fichas .md na main | última criação de conteúdo | estado da arte |
|---|---|---|---|
| reforma-agraria-agrofloresta | 126 | 2026-12-18 (`31b6f140`, HTML) | sim, título «o que 53 leituras medem», revisão 17/12/2026; 54 fichas, 53 com página conferida, 1 leitura bloqueada declarada, 17 referências sem custódia, 44 obras citadas |
| bioeconomia-amazonica | 20 | 2026-12-12 (`cca00be8`, 2 fichas herdadas) | sim, PT/EN/ES, revisão de 2026-08-01, 11 fichas conferidas |
| politica-habitacional | 15 | 2026-08-30 (`892199c3`, onda A) | não tem arquivo de estado da arte; 9 fichas homologadas-documentalmente, 5 em revisão |
| percecao-social | 9 | 2026-08-04 (`f6306e07`, sigilo) | não tem arquivo de estado da arte; 2 conformadas, 7 em revisão |
| avaliacao-pos-ocupacao | 5 | 2026-08-04 (`f6306e07`, sigilo) | não tem arquivo de estado da arte; todas em revisão |
| grandes-obras-amazonia | 4 | 2026-08-04 (`f6306e07`, sigilo) | não tem arquivo de estado da arte; todas em revisão |

## O que isso significa para a leitura da SOBERANIA-SOCIAL

- Duas das seis gavetas (reforma agrária e bioeconomia) têm estado da arte escrito e
  atualizado; das outras quatro, nenhuma tem estado da arte publicado em `main`, e as
  fichas são a única superfície disponível.
- O estado da arte de reforma agrária viveu, na semana de 12/12 a 18/12, oito rodadas de
  acatamento de auditoria (r1 a r7), todas anteriores ao arquivo HTML de leitura. O que a
  SOBERANIA-SOCIAL cita dessa gaveta é, portanto, uma das versões que ainda está subindo
  no próprio eixo; a referência de página deve ser rechecada depois que o eixo fechar.
- A gaveta de bioeconomia tem estado da arte em três línguas, e a data de revisão no front
  matter (2026-08-01) é anterior à última entrada de fichas (2026-12-12); a entrada não
  regerou o texto.
- Frente é unidade de governança; gaveta não é. As seis acima são dirigidas por frentes
  separadas. Esta nota não abre, não fecha nem atribui trabalho a nenhuma delas.

## O que não foi medido

- Quantas fichas de cada gaveta efetivamente têm binário custodiado no Drive. A
  conferência de custódia de 18/12 cobriu apenas os binários da SOBERANIA-SOCIAL.
- Se os estados da arte das gavetas citam, da SOBERANIA-SOCIAL, as mesmas páginas que a
  SOBERANIA-SOCIAL usa; a conferência cruzada de página é de cada eixo, e não desta nota.
