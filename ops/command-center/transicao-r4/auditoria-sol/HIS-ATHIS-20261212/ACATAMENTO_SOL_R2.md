# ACATAMENTO_SOL_R2 — resposta ao parecer externo (REPROVADO, F01 a F06)

Auditor: Sol (externo), rodada R2.1, parecer de 20/12/2026 sobre a PR #454 (HEAD `22397cfe`), veredito
REPROVADO com devolucao pontual de conteudo. Objeto: `docs/analyses/athis/estado-da-arte.md` (edicao de 20/12,
sha256 `4ff34ba3…`, depois da correcao `33b2bd83…`).

Tudo foi conferido contra os PDFs custodiados antes de acatar. Nenhum furo foi refutado.

## Triage

| furo | conferido em | o que a fonte diz | acatamento e mudanca |
|---|---|---|---|
| F01 — propostas concluidas x obras entregues | Cardoso e Lopes, 2022, PDF p. 9 | "foram contratadas 978 propostas… Destas, apenas 18% foram concluidas" — nao ha 176 absoluto nem "cada grupo de cinco" | "cento e setenta e seis concluidas" e a frase do grupo de cinco sairam; ficam "978 propostas contratadas, das quais dezoito por cento foram concluidas", com a nota de que proposta concluida nao e casa entregue e que as propostas abrangiam projeto, obra, regularizacao fundiaria e trabalho social |
| F02 — interpretacao contra lacuna declarada | md 179, 193, 221; e o proprio texto declara que ninguem soma o custo | a frase "pagou a reforma tres vezes" nao e medida; a causalidade "porque ninguem perguntou" e leitura | "porque ninguem perguntou a familia como ela ia viver ali" virou "que a ausencia de consulta seja a causa e leitura deste texto, e nao resultado dos estudos"; a conta das tres reformas virou hipotese declarada ("se essa conta fosse feita, e nenhum estudo do conjunto a fez") |
| F03 — Bastos, 2023 | PDF p. 159 (12 de 31), p. 165 (9 de 13 arquitetos), p. 173 nota 42 (5,84% apos excluir 8 familias fora dos perimetros) | as duas particularidades existem | o texto passa a registrar os dois denominadores (12 de 31 profissionais; 9 de 13 arquitetos) e que o 5,84% exclui oito familias de fora dos perimetros dos nucleos |
| F04 — normas de bambu | ABNT NBR 16828-1:2020, 16828-2:2020 e 17043:2023 (existem; citadas pela frente BAMBU-ESTRUTURAL) | existe norma tecnica de bambu estrutural; "sem regulamentacao nao ha especificacao" era falso | a frase distingue regulamentacao da politica, normalizacao tecnica do material e especificacao de produto: as tres NBR entram nomeadas e na lista das fontes do bambu; falta o decreto e a especificacao de uso em habitacao e de componente (brise) |
| F05 — curriculo e catedra | LDB (art. 53 da autonomia; nao menciona bambu); CNCT 4a ed. zero; frente EDUCACAO-CATEDRA | "nao ha catedra nem disciplina no pais" era afirmacao nacional sem levantamento | o texto cuida em separar o que esta medido (LDB, zero no CNCT) do que exige levantamento exaustivo (disciplinas), registra a autonomia curricular do art. 53 e mantem a conclusao sobre o curso experimental pela SETEC |
| F06 — declaracao metodologica | front matter linha 14 vs 336 | `declaracao_ia` dizia "a partir da leitura integral das obras citadas" e a secao "O que este texto leu, e o que nao leu" diz que a leitura integral nao foi feita | `declaracao_ia` passou a "a partir das obras citadas e da conferencia de pagina de cada chamada" — os dois lugares agora dizem o mesmo |

## Mais

- Inversao dos campos `objeto_sha256`/`objeto_bytes` no manifesto R2 (achado de forma do Sol): corrigida (`objeto_sha256`
  e o sha, `objeto_bytes` e o tamanho).
- PDF final da peca: o manifesto registrava a edicao de 17/12; nova edicao gerada em 20/12 (118.989 b, 22 p.),
  subida ao mesmo `drive_id`, com `peca.markdown` e `peca.pdf` atualizados no manifesto de custodia.
- Contagens conferidas e inalteradas: 23 secoes, 26 obras, 27 referencias, 150 grupos, 151 ocorrencias; o md
  continua com 78.050 b e 23 secoes. As tres NBR entraram nas fontes da passagem do bambu, que nao entram na
  contagem das 26 obras ATHIS.
