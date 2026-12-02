---
tipo_documental: instrumento-de-pesquisa
titulo: "Decisões aplicadas ao corpus em 2026-12-02: uma eliminação, duas baixas de contagem, duas mudanças de gaveta"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
identificador: "aplicação das decisões (1)(2)(3) autorizadas pelo soberano em 2026-12-02"
declaracao_ia: "execução mecânica das decisões autorizadas; nenhuma decisão nova foi tomada neste documento"
---

# O que foi executado, com rastro

Autorização do soberano, 2026-12-02: *"aprovo o plano, pode continuar com 1, 2 e 3"*.

## (1) Eliminação — 1 ficha

| ficha | sha256 do arquivo removido | motivo |
|---|---|---|
| `ficha-rocket-stove-cfd` | `eea7604ba76f2fc49bb66ee7fa86f6be16b1244d05c405e1b25dd484586debb9` | a fonte (*Design of Rocket Stove with CFD Simulation*, Stefanditya 2023) não trata de bambu: **zero ocorrência** de "bamboo"/"bambu" nos 14.142 caracteres extraídos. Objeto: fogão a lenha com CFD. |

Registrado em `ELIMINACOES.json`, com sha256 e base da decisão. O PDF permanece custodiado em
`_privado/fontes-academicas/2023-stefanditya-rocket-stove-cfd/original.pdf` — **eliminar a ficha não é
eliminar a fonte**; o arquivo continua no acervo como documento de combustão, apenas sem ficha na gaveta
estrutural.

## (2) Baixa de contagem — 2 registros

Deixam de contar como ficha de obra. Continuam no repositório, com classe declarada.

| ficha | classe | por quê |
|---|---|---|
| `inbar-bru-v6n2-2025` | `registro-documental` | boletim institucional do INBAR; §6 é avaliação de valor documental, não achado |
| `gauss-2023-tratamentos-bambu-palestra` | `material-didatico` | apresentação de palestra; organiza vocabulário, sem resultados próprios |

Ambas receberam `classe_documental` e `fora_da_contagem_de_obra: true` no frontmatter.

## (3) Mudança de gaveta — 2 fichas

| ficha | de | para | por quê |
|---|---|---|---|
| `pandoli-ghavami-sa-2023-microrreator-bambu` | bambu-estrutural | **bambu-materiais** | patente de síntese de nanopartículas com suporte de bambu |
| `ficha-liu-2015-pb-moso-fitorremediacao` | bambu-estrutural | **bambu-materiais** | fitorremediação de chumbo por Moso |

A mudança está declarada **no frontmatter** (`gaveta`, `nota_de_gaveta`); os arquivos continuam na pasta
`docs/analyses/bambu-estrutural/` até o remanejamento físico, que é o item (4) e ainda **não** foi autorizado.

## O corpus depois das três decisões

```
86 fichas auditadas
 −1 eliminada (rocket stove)
 = 85 arquivos de ficha no repositório

dessas 85:
  2 são registro (boletim, palestra) e não contam como obra
 82 contam como ficha de obra
 −2 mudaram de gaveta (contam em bambu-materiais)
 = 80 fichas de obra no eixo estrutural
```

Fidelidade dentro dos 85: **28 PASS · 54 REVISÃO · 3 inconclusivos** (os dois registros e uma ficha sem §6
mensurável). **Zero FAIL aberto.**

## O que continua pendente

- **Item (4), as 25 fora de tema:** a lista foi sinalizada, e **nenhuma** foi remanejada. Aguarda sua
  autorização em bloco.
- **Os §6 opinativos:** 54 fichas em revisão, das quais 34 estruturais. O padrão é o mesmo — §6 escrito como
  julgamento da curadoria ou como método, em vez de achado com página e número. É trabalho de redação.
- **O remanejamento físico** dos dois arquivos para a pasta de bambu-materiais, se você quiser que a árvore
  reflita o frontmatter.
