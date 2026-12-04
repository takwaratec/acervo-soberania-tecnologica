# EMENDA AO BRIEF — correção de uma frase que ficou falsa

**Não reescrevi o `BRIEF.md`.** O brief é o documento que você auditou e cita sha256; corrigi-lo no lugar
apagaria o objeto da rodada anterior. Esta emenda vale como retificação, com o endereço exato do que mudou.

## O que ficou falso

`BRIEF.md`, seção **A1. Rousseau 1762**, afirmava:

> «a de 04/12 é superconjunto e acrescenta o front matter de custódia»

**É falso. Você apontou e estava certo.** A versão de 04/12 também troca uma âncora: `l.236` → `l.290`. Não é
superconjunto puro.

## A frase correta

> «a de 04/12 tem o mesmo conjunto de âncoras (792 números distintos, medidos contra o extrato) e corrige uma
> delas: o pacto que proíbe ao Soberano onerar um súdito mais que outro está em l.290 («le Souverain n'est
> jamais en droit de charger un sujet plus qu'un autre»), não em l.236, que trata do engajamento tácito de
> obediência. Além disso, acrescenta o front matter de custódia.»

## Por que isso não muda a conclusão, e por que eu não peço que você acredite

A canonicidade do Rousseau **não** se apoia na minha palavra sobre o extrato: ela se apoia no fato de que os
dois lados citam o mesmo conjunto de números. O que a troca muda é que uma das âncoras da versão de 03/12
estava errada — a favor de 04/12, não contra.

O extrato do Rousseau (`ROUSSEAU-1762.json`, 652 blocos) **não está neste pacote**, e eu não vou fingir que
está. Se você quiser medir a troca, ela é verificável do lado de fora com dois números — mas o parecer pode
registrar `NAO_VERIFICAVEL` sem que isso seja falha sua.

## O que mais a emenda corrige no brief

- **`matéria`**: o brief dizia que `material/` não trazia o arquivo publicado das fichas. Nesta rodada traz
  (`PUBLICADO_<slug>.md`).
- **`ESCOPO_DA_PR.md`**: passou a estar em `material/`. Antes não estava, e o achado 10 da primeira rodada
  foi cobrado com razão.
- **instrumento**: a cópia em `material/portao_custodia_e_citacao.py` era a versão **anterior** ao
  endurecimento — defeito meu de empacotamento, e a razão do `FURO_8 = NAO_RESOLVIDO` da rodada de
  conferência. Agora o sha256 do arquivo em `material/` é idêntico ao do arquivo publicado no repositório, e há
  um verificador de pacote (`conferir_pacote.py`) cuja única função é falhar quando uma cópia divergir do
  original ou quando um arquivo citado não existe no pacote.
