---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Brief Teco — pacote Sol R3, T4"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-18
---

# BRIEF — auditoria interna (Teco/Luna), rodada T4 do pacote Sol R3 (consultoria editorial do Release 2)

Você audita o pacote que vai ao Sol (rodada R3, frente SOBERANIA-SOCIAL). A T3 deu
`CORRIGIR_ANTES_PACOTE` com **um** achado: o mapa de contagem no brief não fechava com a cópia.

## O que mudou desde a T3

1. **Achado do mapa (contagem)**: o parágrafo agora declara o escopo de cada número: a medição na
   `main` de 18/12/2026, **antes** do pacote, é de 1.216 arquivos `.md` (31 gavetas + índice da
   raiz); a cópia congelada tem esses 1.216 mais os 47 `.md` do pacote R3, e quem conta em cima da
   cópia acha 1.263 (o texto agora diz isso). As contagens por `tipo_documental` foram refeitas
   sobre a `main` antes do pacote: 329 `ficha-cientifica`, 278 `ficha-academica`, **214**
   `instrumento-de-pesquisa` (eram 213), 62 `estado-da-arte`, 51 `laudo-ou-certificado-de-ensaio`,
   46 `sintese-critica`, 40 `norma-ou-regulamento`, 30 `documento-institucional`, 24 `indice`.
2. **T2 fechou na T3** (gerador reproduziu `a3a47e1f…` e `material/` ficou intacto); T1, T4, T5,
   T6 e T7 fecharam na T3. Esta rodada reaudita **tudo** (aprovação não se herda), com atenção ao
   mapa.

Cópia congelada, sem `.git`; histórico é limite declarado.

## Objetos (nesta cópia)

| arquivo | bytes | sha256 (completo) |
|---|---|---|
| `docs/analyses/soberania-social/auditoria_sol_r3/BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md` | 14.034 | `249156a23d64a7d62b4032cbdbee547512072b9def5b8db2aae8d9ec1ba8322b` |
| `docs/analyses/soberania-social/auditoria_sol_r3/INDICE_R3.md` | 3.504 | `139d6573a62a1449e6ebaf630e162d65d8ae5071aa4da9f426d2f8e0ed207d93` |
| `docs/analyses/soberania-social/auditoria_sol_r3/MANIFESTO_AUDITORIA_SOL_R3.json` | 10.742 | `ac9fe0b7c36b549acebd1543a87dd67b9cc0778eb40e3347173ea865f1804df5` |
| `docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V12.md` (objeto) | 78.602 | `50c6d06da444e693db8ccc65618230d96af4ffcf6ddbaf7f6899e502faf1f7c0` |
| `.../auditoria_sol_r3/material/PUBLICADO_prosa.md` | 78.602 | `50c6d06da444e693db8ccc65618230d96af4ffcf6ddbaf7f6899e502faf1f7c0` |
| `.../auditoria_sol_r3/material/PUBLICADO_leitura.html` | 88.075 | `a3a47e1fb01e021fbfc81df68596bb638a7bf6474c9b31ce28000dd55a3070cc` |

## Os itens (vocabulário fechado: `OK | PROBLEMA`, uma linha por item)

```
T1 = OK | PROBLEMA — o MANIFESTO confere com os arquivos: objeto, derivado e todos os 48 de material_de_consulta em sha256 e bytes; `total_material` = len(lista); sem arquivo fora da lista nem lista fora do disco.
T2 = OK | PROBLEMA — objeto e v12 iguais (50c6d06d…, 78.602 B); HTML 88.075 B a3a47e1f…; o gerador, gravando `../saida_gerador_T4.html` (diretório pai, gravável), reproduz a3a47e1f…; `material/` não muda depois.
T3 = OK | PROBLEMA — o BRIEF responde ao pedido (consultoria editorial do corpus do Release 2 com a soberania social como um dos eixos; P1–P5 com critério); o Mapa declara o escopo de cada contagem: 1.216 .md na main antes do pacote, 1.263 na cópia (1.216 + 47 do pacote), e as contagens por tipo_documental conferem com a cópia menos o pacote; títulos e datas citados existem; `fundamentos` consistente; nenhuma instrução exige `git log`.
T4 = OK | PROBLEMA — o INDICE aponta só caminhos existentes, sem prefixo duplicado; prefixos de hash batem; tamanhos conferem; a linha do tempo (R1/R2) confere com as rodadas anteriores na cópia.
T5 = OK | PROBLEMA — material: 48 entradas, 41 fichas, gerador, nota de Montaigne, CONFERENCIA, REVISITA e MANIFESTO_FONTES_SOL idênticos às cópias da gaveta; nenhum PDF; o alvo do link da v12 existe em material/.
T6 = OK | PROBLEMA — consultoria editorial, não reauditoria; auditor externo não decide estado de frente; parecer não é homologação.
T7 = OK | PROBLEMA — frente, rodada e data coerentes.
```

## O que NÃO julgar

- Estilo e prosa da v12; custódia no Drive (sem remote); citações por página.

## Formato do parecer

1. `VEREDITO: OK | CORRIGIR_ANTES_PACOTE` na primeira linha.
2. Uma linha por item `T1..T7`, com a evidência (comando/arquivo/linha).
3. **ACHADOS NOVOS** — só o que você provou.
4. **NAO_CONSEGUI_CONFERIR** — o que tentou e não achou.
5. **LIMITE_ACEITO_POR_CORTESIA** — o que aceitou sem confirmar, com essas palavras.

Não escreva o parecer em arquivo: devolva-o inteiro na sua mensagem final.
