---
titulo: "Parecer Teco R1 — auditoria adversarial do corpus bambu estrutural"
tipo_documental: laudo-ou-certificado-de-ensaio
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
alvo_auditado: "995b20fda6084f2d9ca3dab64524fcec4bee5e8a"
auditor: "Teco (codex exec, gpt-6-luna, esforço medium)"
veredito: NAO_APTO
pontos_abertos: 4
data_auditoria: 2026-11-30
responsavel_curadoria: Fabio Takwara
fonte_primaria: "clone limpo do remoto, branch hermes/bambu-leitura-integral-r1"
---
# Rodada 1 — auditoria adversarial Teco sobre o corpus bambu estrutural

- **Alvo auditado:** `995b20fda6084f2d9ca3dab64524fcec4bee5e8a` (branch `hermes/bambu-leitura-integral-r1`)
- **Auditor:** Teco (`codex exec --model gpt-6-luna`, esforço medium), clone limpo do remoto, sandbox leitura
- **Data:** 2026-11-30 · **Veredito:** `NAO_APTO` · **Pontos abertos:** 4
- **Log completo:** 84.485 b (`LOG.jsonl` em `/tmp/teco-bambu-estrutural-r1/`, fora do repositório)

## Parecer (bloco final, transcrito sem edição)

```
HEAD_AUDITADO=995b20fda6084f2d9ca3dab64524fcec4bee5e8a
VEREDITO=NAO_APTO
PONTOS_ABERTOS=4
POR_PONTO:
  P1: fechado — O JSON contém 56 IDs únicos e os 56 arquivos correspondentes existem. O `ls` pedido
      retorna 82 porque a gaveta também contém documentos que não são fichas deste corpus; esses 26
      arquivos extras não estão registrados como itens auditados.
  P2: aberto — A regra de contagem depende de decisões pouco especificadas... Minha recontagem
      exploratória em seis fichas divergiu dos registros do JSON; como a regra não está formalizada
      o suficiente para reproduzir essas contagens, os totais publicados não ficam sustentados.
  P3: aberto — O registro contém 69 achados, não 16. O brief distingue 16 achados materiais de
      achados menores, mas não explicita um critério reproduzível para separar os grupos. Também há
      classes no JSON que não aparecem na taxonomia resumida do brief (`AUSENTE_NA_FONTE`, `UNIDADE`).
  P4: aberto — Não consegui procurar novos erros de conteúdo contra a fonte, pois os PDFs não estão
      no clone. ... foram listadas 56 fichas no registro, mas nenhum mapa que ligue as 56 ao conjunto
      completo de fichas da gaveta por critério de inclusão: o número 56/56 prova cobertura do
      registro, não por si só cobertura de todo o corpus elegível.
  P5: fechado — ... a fidelidade das emendas fica NÃO MEDIDA, não confirmada; pelo limite declarado,
      isso não é motivo isolado para reprovação.
  P6: aberto — O caminho `ops/command-center/task-results/BAMBU-SCIENCE/` não existe neste checkout.
CONFERI_POR_CONTA:
  git rev-parse HEAD → 995b20fd…; git diff --stat 392d3f31...HEAD → 19 arquivos;
  ls docs/analyses/bambu-estrutural/*.md | wc -l → 82; 56 IDs únicos, 56 arquivos, 26 extras;
  JSON → 19 FIEL, 27 FIEL_COM_RESSALVA, 10 DIVERGE, 69 achados; shasum -c → 2 OK;
  parser HTML → 56 artigos, 142 tabelas, 7 seções.
NAO_MEDIDO:
  PDFs originais ausentes: correspondência literal das citações, correção das classificações e
  vereditos, existência de erros não registrados, fidelidade das emendas à fonte. Números de CI.
DEFEITO_DO_PEDIDO:
  O brief manda confrontar 56/56 com `ls .../*.md`, mas a gaveta contém documentos além das fichas;
  usar 82 como denominador seria incorreto. O diretório de herança citado não está no objeto
  auditado. E o bloco de saída não define o que marcar em VEREDITO.
```

## Acatamento

### P3 — acatado, e o defeito é maior que o relatado

O auditor contou 69 achados no registro e 16 na seção 3, e tem razão de cobrar o critério. A causa raiz é
minha: os JSONs de conferência classificam por `gravidade` (`material` / `menor`), mas eu publiquei a
taxonomia resumida do dossiê com as classes de `tipo`, que são outro eixo. Os dois eixos existem e são
distintos — gravidade responde "quanto pesa", tipo responde "o que é". O dossiê somava tipos de fichas
com achado material e os apresentava como se fossem todos os tipos do registro.

Corrigido no gerador: a seção 4 publica agora **os dois eixos com o denominador explícito** (16 materiais
+ 53 menores = 69 registros), e a seção 3 declara que mostra só os materiais.

Também acatado: `AUSENTE_NA_FONTE` (5) e `UNIDADE` (2) existem no registro e não estavam na lista
publicada. Entraram.

### P4 — acatado (metade corrigível)

Existe um dado que eu tinha e não publiquei: `scharfenberg-2020-dissertacao` e `gauss-2023-tratamentos`
estão na raiz da gaveta e **não estão na conferência**. A conferência é 56 de um conjunto elegível que o
script mede como 82 arquivos na raiz — dos quais 26 são documentos de gaveta (estado da arte, mapas,
inventários, agenda, normas), não fichas de obra.

Corrigido: o critério de inclusão passou a ser **gerado por script** (`scripts/CRITERIO_INCLUSAO.json`) e
publicado com as quatro listas (elegíveis, registradas, registrada-sem-arquivo, arquivo-sem-registro). As
duas fichas pendentes ficam **nomeadas** como pendência, não diluídas em "56/56".

A segunda metade do P4 — "procure erros que eu não registrei" — é **NÃO MEDIDA** por construção: sem os
PDFs no clone, ele não pode. Isso é limite declarado, e ele reconheceu (P5). Não vou dramatizar como
reprovação: a pergunta continua aberta e o único jeito de fechá-la é uma rodada com os originais, ou
leitura minha com marcação de auditoria.

### P2 — acatado como defeito de reprodutibilidade, não de número

Ele diz que recontou seis fichas e divergiu, mas não diz quais nem quanto. Publiquei a régua por extenso
(sentença >3 palavras, fora de tabela/título/lista; `\d+([.,]\d+)?`; unidade com barra) e os três scripts
estão custodiados ao lado do dossiê. Quem quiser recontar roda o mesmo gerador; quem usar outra régua
chega a outro número e **nenhum dos dois é mentira** — mas só um é o publicado.

O que **não** acato é tratar divergência de régua como número errado. Se ele recontar com a régua
publicada e divergir, é achado material e eu corrijo o número.

### P1, P5 — fechados por ele

### P6 — não acatado como defeito do objeto

`ops/command-center/task-results/BAMBU-SCIENCE/` vive no repositório de governança
(`TakwaraTec-Laboratorio-Editorial`), não no acervo. O brief citou o caminho sem dizer em qual repositório
ele está. É defeito **do pedido** — e ele mesmo o listou em `DEFEITO_DO_PEDIDO`. A varredura de
anterioridade não foi feita e continua pendente.

## Defeito do pedido, contra mim

- Denominação ambígua do P3 (16 vs 69) — gerei o mal-entendido ao publicar a taxonomia por um eixo e o
  total pelo outro.
- Caminho de herança sem repositório declarado.
- `APTO_COM_RESSALVA` na escala sem dizer o que marcar em VEREDITO quando há ponto acionável.

## Pendências que esta rodada nomeia

1. Ler os dois originais das fichas pendentes (`scharfenberg-2020`, `gauss-2023`) ou declará-las fora do
   escopo por decisão do soberano.
2. Rodada 2 com os PDFs disponíveis ao auditor — o único caminho para medir fidelidade e cobertura real.
3. Varredura de anterioridade no repositório de governança (P6).
4. Recontagem com a régua publicada (P2) — se divergir, corrigir o número.
