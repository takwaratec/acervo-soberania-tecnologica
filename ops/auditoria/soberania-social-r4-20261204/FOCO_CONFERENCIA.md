# CONFERÊNCIA — 10 achados da rodada anterior, um por um

## O que você é, e o que mudou desde a sua rodada

Mesma configuração: `read-only`, mesmo diretório, mesmos limites (sem rede, sem repositório, sem disco alheio).

**Não é uma auditoria nova.** Você já auditou este objeto e devolveu `FAIL` com 10 achados. Eu os triei,
corrigi o que era meu e **discordei de um**. Esta rodada é para você conferir se cada achado foi resolvido —
**não reabra o resto**. Se encontrar defeito novo, registre no fim em campo separado, mas a resposta principal
é o estado de cada um dos dez.

O que mudou no pacote, por causa da sua crítica mais justa: **arquivos publicados, não só diffs**. Agora
`material/` traz `PUBLICADO_<slug>.md` das três fichas — o arquivo como a PR o publica —, os diffs de
`mkdocs.yml` e `INVENTARIO_ACERVO.json`, as saídas dos três controles negativos e o instrumento atualizado.
Recalcule os `HASHES.json`: foram todos regerados.

## Responda assim, e só assim

Um bloco por achado:

```
FURO_1 = RESOLVIDO | PARCIAL | NAO_RESOLVIDO
EVIDENCIA = <arquivo:trecho ou medição que sustenta>
```

No fim:

```
ACHADOS_NOVOS = <n>            (campo separado; vazio se nenhum)
VEREDITO_CONFERENCIA = PASS | PARTIAL | FAIL
NAO_PUDE_VER = <...>
```

---

## FURO 1 — hashes e controle negativo · NOTA

Eram 15 objetos; agora são 22. Recalcule todos. Os cinco controles negativos são os mesmos.

## FURO 2 — Rousseau: a troca de âncora · eu CONCORDO que houve, e discordo da conclusão

Você apontou a troca `l.236` por `l.290` e disse que a versão de 04/12 deixa de ser superconjunto. **Você
estava certo sobre o fato e eu corrigi a descrição da PR.** Mas a troca é uma **correção**, não uma perda:
`l.290` diz literalmente «de sorte que le Souverain n'est jamais en droit de charger un sujet plus qu'un
autre, parce qu'alors, l'affaire devenant particuliere, son pouvoir n'est plus compétent» — que é exatamente a
afirmação da ficha («o pacto proíbe ao Soberano onerar um súdito mais que outro»). `l.236` trata do engajamento
tácito de obediência à vontade geral.

**O que conferir:** não recebi cópia do extrato do Rousseau nesta rodada tampouco — e é uma falha do pacote que
eu não consertei, porque o arquivo é grande e o ponto aqui é outro. Declare `NAO_VERIFICAVEL` se preferir; o que
peço é que registre se a **minha frase** deixou de afirmar «superconjunto puro» (veja o corpo da PR em
`material/`, seção «As três fichas»).

## FURO 3 — IPEA · NOTA

Aceitei que a canonicidade do IPEA está apoiada em medição minha, não reproduzida por você. O que conferir: se
o pacote agora **declara** isso, em vez de deixar implícito.

## FURO 4 — Furtado: erro central · BLOQUEIA

Você confirmou. A correção não foi «consertar a versão de 04/12»: ela **não é publicada**. O que a PR publica
está em `material/PUBLICADO_furtado-1959-formacao-economica-do-brasil.md`. Confira que o corpo publicado é o da
`main` (l.376–378 na abertura, «episódio da expansão comercial da Europa») e que a versão de 04/12 não entrou.

## FURO 5 — «corpo correto» excedia a evidência

Corrigi a formulação e **troquei o instrumento**. O escore de 5-gramas que eu usei media semelhança lexical e
não serve para paráfrase; o portão passou a medir o que é conferível: **trecho literal entre aspas tem de estar
na linha citada**. Rode em `material/SAIDA_N1_CANONICA.txt` e `material/SAIDA_N2_CORPO_04-12.txt`:

- corpo publicado: **219 de 588** trechos não localizados
- corpo de 04/12: **537 de 538**

**O que conferir:** se essa medida sustenta a escolha melhor que a anterior, e se eu **declaro** corretamente
que ela tem falso positivo (aspas compostas, trecho traduzido pelo autor) e por isso não reprova.

## FURO 6 — regime declarado × publicado · BLOQUEIA

Você viu `pagina-de-original` e `ancoras_verificadas: 284` porque eu te dei diff, não o arquivo. Agora está em
`material/PUBLICADO_furtado-1959-formacao-economica-do-brasil.md`. Confira o front matter publicado:
`regime_de_custodia` e `ancoras_verificadas`. E confira se um campo **contradiz** o outro — você levantou a
hipótese, e ela era boa: hoje o regime é `custodia-parcial` porque a ancoragem por linha não fecha.

## FURO 7 — `ancoras_verificadas` e sha truncado

Duas correções: (a) as cinco fichas com 16 hex passam a publicar 64; (b) `nota_de_ancora` diz que é amostra.
**Conferir:** `material/PUBLICADO_rousseau-1762-contrato-social.md` e
`material/PUBLICADO_ipea-atlas-violencia-2024.md` — o `arquivo_sha256` tem 64 caracteres e há campo declarando
o truncamento anterior?

## FURO 8 — o portão não media o que o PASS sugeria · BLOQUEIA

O achado mais importante da sua rodada, e ele estava certo. O que mudou:

1. o portão carrega o `arquivo_extracao` declarado na ficha e confere se **toda linha citada existe** nele;
2. linha fora do extrato é **falha**, salvo se declarada em `linhas_nao_custodiadas` em regime
   `custodia-parcial` — declarar é permitido, esconder não;
3. trecho literal entre aspas é conferido e **reportado**, sem reprovar, com a limitação declarada.

E o que o instrumento passou a encontrar: **1.150 citações de linha do Furtado apontando para l.9171–l.10526
num extrato de 9.170 blocos**, que é contíguo e termina na última página (p. 266). Consequência publicada:
regime rebaixado, 13 parágrafos de 285 marcados com †, faixa declarada. **Nada foi reancorado por estimativa.**

**Controles negativos — confira os três, eles estão em `material/`:**

| id | entrada | esperado | arquivo |
|---|---|---|---|
| N1 | ficha canônica | `rc=0` PASS | `SAIDA_N1_CANONICA.txt` |
| N2 | corpo de 04/12 com o front matter de hoje | `rc=1`, 809 linhas fora do extrato | `SAIDA_N2_CORPO_04-12.txt` |
| N3 | canônica sem `linhas_nao_custodiadas` | `rc=1`, 1.150 linhas fora | `SAIDA_N3_SEM_DECLARACAO.txt` |

**O que conferir:** leia `material/portao_custodia_e_citacao.py` e diga se (a) o instrumento agora mede o que
diz medir; (b) algum caminho novo ficou fail-open; (c) `linhas_nao_custodiadas` virou atalho — ou seja, dá para
declarar 9.171–10.526 e o gate aceitar qualquer coisa. **Este último é o furo que eu mais temo nesta rodada.**

## FURO 9 — rename do Siliprandi · eu CONTRADIGO

`git grep siliprandi-2011` no branch da PR devolve **zero**. Os diffs de `mkdocs.yml` e
`INVENTARIO_ACERVO.json` estão em `material/` para você conferir por conta própria. Se achar resíduo, é
`RESOLVIDO` que cai para `PARCIAL` — e o achado é meu.

## FURO 10 — escopo · PARCIAL declarado

`ESCOPO_DA_PR.md` passou a existir, com contagem por gaveta e a regra de recorte. Mas eu **não fecho** este
achado: medi que **121 dos 158 `.md` não declaram `frente:`** no front matter, então o pertencimento ao eixo se
prova por gaveta e autoria, não pelo registro. Isso está declarado como dívida do corpus, não como conserto.
**Conferir:** se a declaração é honesta e se ela impede alguém de ler a PR como se o escopo estivesse provado.

---

## Permissão explícita, de novo

Se o `linhas_nao_custodiadas` transformou o portão em instrumento fail-open, diga na primeira linha. Se a minha
recusa do furo 9 estiver errada, diga. Se você concluir que a rodada inteira só trocou um `PASS` frouxo por
outro, isso é o parecer — e é o que eu preciso ouvir.
