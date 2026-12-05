SOBERANIA-SOCIAL: o eixo sai da #188 e ganha PR propria

O QUE ESTA PR ENTREGA
  158 fichas/artefatos das gavetas do eixo + mkdocs.yml + INVENTARIO_ACERVO.json, tirados de
  hermes/cupulas-geodesicas-corpus-20261128-r1, onde eles estavam pendurados por engano na PR das cupulas.
  Tres arquivos de raiz daquele branch NAO entram: sao de outra frente (governanca/frentes/BAMBU-SCIENCE.json,
  governanca/frentes/MANIFESTO.json, scripts/gerar_html_estado_da_arte_cupulas.py).

AS TRES FICHAS QUE EXISTIAM DOS DOIS LADOS
  rousseau-1762-contrato-social: canonica e a de 04/12. As duas tem o mesmo conjunto de ancoras (792 numeros
    de linha) e o mesmo lastro (0,1280); a de 04/12 acrescenta o front matter de custodia.
  ipea-atlas-violencia-2024: canonica e a de 04/12. Mesmo lastro nas duas (0,0055) e a de 04/12 corrige
    prosa minha — "apontou p. 144" vira "apontou a pagina 144", que era o falso positivo que eu mesmo criei.
  furtado-1959-formacao-economica-do-brasil: NENHUMA das duas. O corpo e o da main, que ancora corretamente
    (cobertura 0,109 contra 0,000 da versao de 04/12, que reescreveu os numeros de linha e passou a apontar
    para trechos alheios). O front matter de custodia e o unico acrescimo, com o regime corrigido para
    linha-de-extrato — o corpo cita linha, nao pagina.

GATES
  validate_frontmatter: 612 arquivos, 0 erros, 27 avisos
  check_declaracao_conferencia: 0 sem registro
  mkdocs build --strict: rc=0
  portao_custodia_e_citacao: PASS — 204 fichas do eixo, 0 sem regime apesar de afirmar leitura

FRENTE=SOBERANIA-SOCIAL


## Auditoria externa (Teco/Luna, high) — veredito FAIL, 10 achados

Parecer e acatamento estão em `ops/auditoria/soberania-social-r4-20261204/` (`PARECER.md`, `ACATAMENTO.md`,
`material/`, controles N1/N2/N3). Resultado da triagem: **8 confirmados, 1 confirmado em parte, 1 contradito
na medição**.

O achado que justifica a rodada: o portão exigia a **forma** da citação em `linha-de-extrato` — que existisse
`l. N` e que a contagem batesse — e **nunca comparava com o texto da linha**. Ligada a comparação, apareceram
**1.150 citações de linha do Furtado apontando para l.9171–l.10526 num extrato de 9.170 blocos** que termina na
última página do volume. O `PASS` era lido como prova de correspondência que ele não fazia.

Correções nesta rodada:

- portão agora exige que a linha exista no `arquivo_extracao` declarado; linha fora do extrato é falha, salvo
  se declarada em `linhas_nao_custodiadas` em regime `custodia-parcial` — declarar é permitido, esconder não;
- Furtado: regime rebaixado a `custodia-parcial`, 13 parágrafos de 285 marcados com † no corpo, faixa
  declarada. Nada foi reancorado por estimativa;
- 5 fichas publicavam `arquivo_sha256` com 16 caracteres: agora 64, recalculados, com nota do truncamento;
- `rousseau-1762`: a troca de âncora l.236 → l.290 que a auditoria apontou como perda é **correção** — l.290 diz
  «le Souverain n'est jamais en droit de charger un sujet plus qu'un autre»; l.236 trata do engajamento tácito;
- `ESCOPO_DA_PR.md`: as 12 gavetas, a regra de recorte e a pendência de 121 fichas sem campo `frente:`.

Controles negativos: **N1** canônica `rc=0 PASS` · **N2** corpo de 04/12 `rc=1` (809 linhas fora do extrato;
537 de 538 trechos literais não localizados, contra 219 de 588 do corpo publicado) · **N3** sem
`linhas_nao_custodiadas` `rc=1` (1.150 linhas fora do extrato).

O que o `PASS` **continua** não provando: correspondência de trecho literal é medida e **reportada**, não
imposta — o comparador tem falso positivo conhecido (aspas compostas, tradução do autor). Ler o `PASS` como
«toda citação conferida» está errado, e está escrito no instrumento.

