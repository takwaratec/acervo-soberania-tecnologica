---
tipo_documental: instrumento-de-pesquisa
titulo: "Rodada de ampliação do corpus estrutural: as 23 obras não sustentam um estado da arte internacional"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-01
responsavel_curadoria: Fabio Takwara
substitui_versao: "não substitui o plano de gaveta; é rodada de ampliação do núcleo"
declaracao_ia: "planejamento e inventário produzidos com assistência de IA; cada medida foi executada por script sobre o disco"
---

# Rodada de ampliação: o que a gaveta tem hoje, o que a casa tem no disco, e o que falta comprar

## A pergunta de pesquisa

**O núcleo de 23 obras sustenta as afirmações que o estado da arte faz sobre o comportamento estrutural
do bambu, ou ele mede apenas o que uma amostra pequena e concentrada em três países mediu?**

Esta rodada não reescreve o texto. Ela mede se o texto tem lastro.

## O que motivou a rodada

O soberano apontou três coisas, e as três se confirmam no disco:

1. **23 obras é pouco para um estado da arte.** A própria skill da gaveta exige ≥20 fichas — o mínimo,
   não o suficiente para uma publicação que vai ser criticada.
2. **A Colômbia está sub-representada.** É o país com maior produção técnica sobre *Guadua angustifolia*
   e aparece no texto em uma única obra (Gutiérrez 2014) e numa norma citada de segunda mão.
3. **Ghavami não está no texto.** É o autor que fundou a pesquisa de bambu estrutural no Brasil (PUC-Rio),
   e o corpus do estado da arte não o cita.

## O que o disco tem — medido, não estimado

Varredura por `mdfind` no disco inteiro, filtrando por nome:

```
1.801 ... PDFs com "bambu|bamboo|guadua|bambus" no nome
  437 ... únicos que não repetem as 58 originais da rodada 1
  120 ... Advances in Bamboo Science (Elsevier), coletados em ago/2026
```

Classificação pelo nome do arquivo (grosseira, para triagem):

```
ESTRUTURAL .... 1.112    TRATAMENTO .... 89    OUTRO .... 600
```

Dentro dos 437 únicos, a peneira por conteúdo (abertura do PDF, 15 primeiras páginas) deu
**22 obras candidatas de estrutura** e, entre elas, **19 com texto vivo** (3 foram descartadas: um
link morto de 1 página, um duplicado byte a byte e um terceiro artefato sem corpo).

### Lote A — já custodiado nesta rodada

Copiado para `_privado/fontes-documentais/bambu-estrutural-lote2-20261201/original/`, com sha256 conferido
na cópia e manifesto próprio (`MANIFESTO_LOTE2.json`):

**1.148 páginas em 19 obras.** As colombianas e as normas:

- `1981-colombia-construccion-con-bambu-hidalgo-lopez.pdf` — 87 p. **Hidalgo López, o livro fundador**
- `2004-botero-manual-bambu-indus.pdf` — 92 p. **Botero, industrialização do bambu (ALADI)**
- `t02-e07-montoya-2006-secagem-guadua.pdf` — 254 p. **Montoya, doutorado em Hamburgo sobre secagem de *Guadua***
- `equador-nec-se-guadua-2017.pdf` — 108 p. **Norma equatoriana NEC-SE-GUADÚA**
- `comparative-mechanical-characterization-of-guadua-angusti-2025-a.pdf` — 8 p. Rincon & Choque, Villavicencio × outras regiões
- `sanchez-vivas-mechanical-properties-of-bamboo.pdf` — 22 p. síntese de valores de resistência e fatores

As normativas internacionais e as revisões de conexão:

- `manual-for-the-design-of-bamboo-structures-to-iso22156.pdf` — 188 p. **INBAR, manual de projeto ISO 22156:2021**
- `kaminski-2016-structural-use-of-bamboo-part2-durability.pdf` — 13 p.
- `bamboo-joint-capacity-determined-by-iso-22156-comple-2022-advanc.pdf` — 11 p.
- `2021-connections-for-bamboo-structures.pdf` — 9 p. (Lao, IOP)
- `2002-bamboo-connections.pdf` — 23 p. (Bambus, Alemanha)

As brasileiras que faltavam:

- `2003-propriedades-bambu-khosrow-ghavami.pdf` — 10 p. **Ghavami & Marinho**
- `2020-estudo-das-propriedades-meca-nicas-do-bambu1.pdf` — 6 p. orientação Ghavami
- `2017-resistencia-mecanica-dos-bambus-com-suma-rio.pdf` — 122 p. (UFMG)
- `2018-bambu-laminado-jose-ricardo.pdf` — 110 p. (Reghin Filho — a mesma obra da ficha 43, agora integral)
- `propriedades-bambu.pdf` — 8 p. Rusch 2019 (a mesma da ficha com `s/p.`)
- `cabos-de-bambu-fundamentac-a-o-e-memorial.pdf` — 48 p. (memorial próprio, autoral — ver limite abaixo)
- `2020-vigas-bambucreto.pdf` — 13 p. (patente BR 102018015711-6)

**Limite declarado:** três dessas 19 são normativas ou manuais (ISO 22156, NEC-SE-GUADÚA, manual INBAR) e
entram como **fonte de regra**, não como medição — não podem ser contadas como evidência de desempenho.
Uma é **memorial autoral** (cabos de bambu) e não entra no estado da arte como literatura: material autoral
tem gaveta própria.

## O que o disco NÃO tem — e o tamanho do buraco

A varredura por conteúdo não encontrou uma única obra de **Takeuchi** (a referência japonesa de conexões e
treliças de bambu), de **Duran** (Colômbia, concreto com bambu), de **Villegas** (treliças planas, Colômbia —
o único arquivo com esse nome no disco é um link morto de 1 página) nem de **Luna** (comportamento sísmico).
Também não há o **NSR-10** colombiano em texto: só a norma equatoriana e a peruana.

Ou seja: o buraco colombiano não se fecha com o que está na casa. Fecha-se em parte — Hidalgo, Botero,
Montoya, Rincon — e a outra parte tem de ser adquirida.

## As rodadas

### Rodada 1 — Fichar o lote A (19 obras, 1.148 páginas) · prioridade máxima

- **Ataca:** a ausência de Colômbia e de Ghavami no núcleo.
- **Fontes:** já custodiadas em `bambu-estrutural-lote2-20261201/original/`.
- **Mede:** leitura integral → ficha no padrão da gaveta (literal entre aspas, página por afirmação, limites).
- **Critério de fracasso:** se ao menos 4 das 19 não produzirem nenhuma afirmação estrutural com página —
  a peneira por nome estava errada e o lote precisa ser refeito antes de escalar.
- **O que NÃO entrega:** as 3 normativas entram como regra, não como medição; o memorial autoral sai do
  estado da arte.

### Rodada 2 — Comprar o que a casa não tem · depende do soberano

- **Takeuchi** (Japão, conexões e treliças), **Duran** (Colômbia, concreto com bambu),
  **Villegas** (treliças planas, Colômbia), **NSR-10** título E.
- **Mede:** existência em rota aberta (repositório institucional colombiano, ResearchGate, SciELO) antes de
  qualquer compra.
- **Critério de fracasso:** nenhuma das quatro em rota aberta → a rodada entrega a lista do que comprar, com
  preço, e a decisão volta ao soberano.
- **O que NÃO entrega:** não promete fechar a lacuna sísmica; a Colômbia tem literatura sísmica que não está
  em língua inglesa e não é indexada nas bases que usamos.

### Rodada 3 — Advancing Bamboo Science: 120 artigos, filtrar por estrutura

- **Ataca:** o medo declarado de crítica por insuficiência de provas.
- **Fontes:** os 120 PDFs já no disco (`ScienceDirect_articles_19Aug2026_23-07-45.724/Vol*`).
- **Mede:** quantos dos 120 medem estrutura de verdade (pelo resumo, não pelo título) e quantos acrescentam
  um dado que o núcleo atual não tem.
- **Critério de fracasso:** se menos de 15 dos 120 forem estruturais, a coleção é de tema geral e não serve
  para ampliar esta gaveta — o resultado é um número, não uma promessa.

## Ordem e por quê

1. **Fichar o que já está pago.** Custo de aquisição zero, ganho imediato de 19 obras.
2. **Filtrar os 120.** Também já está no disco.
3. **Comprar.** Só depois, e só o que as duas primeiras não cobriram.

## Resultado esperado, se as rodadas fecharem

- núcleo de **23 → cerca de 38 fichas** sem gasto de aquisição;
- **Colômbia** passa de 1 para **5 ou 6 obras** no núcleo, incluindo o livro fundador de Hidalgo;
- **Ghavami** entra com duas obras;
- o texto ganha o que hoje lhe falta para resistir à crítica: **norma internacional de projeto** (ISO 22156)
  e **norma nacional andina** (NEC-SE-GUADÚA), que hoje são citadas de segunda mão.

## O que esta rodada NÃO autoriza

- **Ler como endosso o que for fichado.** Ficha nova não vira afirmação no estado da arte sem passar pelo
  gate de fidelidade e por auditoria independente.
- **Somar as 19 ao texto sem reescrever.** O texto foi escrito sobre 23 obras; com 38, os pesos mudam e as
  seções de lacuna podem deixar de valer — inclusive a frase mais forte hoje disponível (5 × 15 MPa).
- **Publicar antes de custódia, ficha e auditoria.**
