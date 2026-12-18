---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Brief Teco — pacote Sol R3, T2"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-18
---

# BRIEF — auditoria interna (Teco/Luna), rodada T2 do pacote Sol R3 (consultoria editorial do Release 2)

Você audita o **pacote** que vai ao auditor externo (Sol) na rodada R3, da frente SOBERANIA-SOCIAL.
A T1 deu `CORRIGIR_ANTES_PACOTE` com dois achados — e cinco itens em que não conseguiu conferir por
limite do ambiente. O pacote foi corrigido e esta cópia é nova.

Cópia congelada, sem `.git` e sem remoto — não rode `git fetch`; histórico é limite declarado. O que
fecha o pacote é o `sha256` dos arquivos.

## O que mudou desde a T1

1. **A1 (dois arquivos que o brief citava e não estavam no pacote)** — agora existem em
   `auditoria_sol_r3/material/`: `CONFERENCIA_DE_CUSTODIA_20261218.md`,
   `REVISITA_FRENTES_20261218.md` (cópias do que está em `docs/analyses/soberania-social/`), e
   também `MANIFESTO_FONTES_SOL.json` (cópia de `auditoria_sol_r1/`). O brief e o índice passaram a
   apontar `material/...` com prefixo. O manifesto da R3 tem `total_material` = 48 (eram 45) e lista
   os 48 com bytes e sha256.
2. **O que continua NÃO disponível como material**: o corpo da PR (não há `PR_BODY.md` nesta cópia;
   não se confere aqui) e o histórico Git (`git log`). As linhas do mapa que diziam "`git log` em
   `origin/main`" foram reescritas para "`material/REVISITA_FRENTES_20261218.md`" e "na cópia
   congelada". Não há mais comando `git` no mapa.
3. **T2 (T1 não rodou o gerador)**: o gerador grava a saída no diretório dele e aceita um segundo
   argumento (caminho de saída). Para você poder conferir sem escrever no pacote, rode-o com a
   saída num arquivo temporário: `python3
   /caminho/repo-cong/docs/analyses/soberania-social/auditoria_sol_r3/material/gerar_html_estado_da_arte_soberania.py
   /caminho/repo-cong/docs/analyses/soberania-social/auditoria_sol_r3/material/PUBLICADO_prosa.md
   /tmp/gerado.html` (ele lê `CUSTODIA_E_CITACAO_EIXO.json` ao lado do próprio script; o 2º
   argumento é o destino). O sha256 do `/tmp/gerado.html` tem de ser `a3a47e1fb01e021f…` (o mesmo
   do PUBLICADO_leitura.html). Se quiser, confira que o pacote não foi alterado pelos hashes.
4. `PR_BODY.md` **não** existe nesta cópia e não é exigido; a "Ordem de leitura" é conferida no
   `INDICE_R3.md` (que aponta os mesmos caminhos, com prefixo `material/`).
5. No T3, a conferência de títulos/datas do mapa pode ser feita pelos arquivos da cópia
   (`docs/analyses/*/estado-da-arte*.md` e `ESTADO_DA_ARTE_ESTRUTURAL_V7.md` etc.) — está tudo aqui.

## Objetos (nesta cópia nova)

| arquivo | bytes | sha256 (completo) |
|---|---|---|
| `docs/analyses/soberania-social/auditoria_sol_r3/MANIFESTO_AUDITORIA_SOL_R3.json` | 10.742 | `ac9fe0b7c36b549acebd1543a87dd67b9cc0778eb40e3347173ea865f1804df5` |
| `docs/analyses/soberania-social/auditoria_sol_r3/BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md` | 13.533 | `72274fc1ca3ad9912535ebdd689f373c9da9cb3ea76e009ed247d8a999914f1b` |
| `docs/analyses/soberania-social/auditoria_sol_r3/INDICE_R3.md` | 3.707 | `83b5c7f9712becc22332caba33eb26041f630eed1d1a26ca80c68252ff9c5038` |
| `docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V12.md` (objeto) | 78.602 | `50c6d06da444e693db8ccc65618230d96af4ffcf6ddbaf7f6899e502faf1f7c0` |
| `.../auditoria_sol_r3/material/PUBLICADO_prosa.md` | 78.602 | `50c6d06da444e693db8ccc65618230d96af4ffcf6ddbaf7f6899e502faf1f7c0` |
| `.../auditoria_sol_r3/material/PUBLICADO_leitura.html` | 88.075 | `a3a47e1fb01e021fbfc81df68596bb638a7bf6474c9b31ce28000dd55a3070cc` |

## Os itens (vocabulário fechado: `OK | PROBLEMA`, uma linha por item)

```
T1 = OK | PROBLEMA — o MANIFESTO_AUDITORIA_SOL_R3.json confere com os arquivos: sha256 e bytes do objeto, do derivado e de TODOS os entradas de material_de_consulta listadas; `total_material` = len(lista) = 48; não há arquivo do material fora da lista nem lista fora do disco.
T2 = OK | PROBLEMA — o objeto é a v12: sha256 do PUBLICADO_prosa.md = sha256 da V12.md = 50c6d06d…, 78.602 B; o PUBLICADO_leitura.html (88.075 B, a3a47e1f…) é o mesmo da V12.html; rodar o gerador num diretório temporário reproduz a3a47e1f… e ele NÃO foi escrito dentro do pacote.
T3 = OK | PROBLEMA — o BRIEF responde ao pedido do soberano (consultoria editorial do corpus do Release 2, tendo a soberania social como um dos eixos; o que citar para direcionar o leitor ao acervo); P1–P5 com critério; títulos e datas citados no mapa existem nos arquivos da cópia; contagens por tipo_documental conferem com os .md da cópia; nenhuma instrução exige `git log` nem caminho que não existe na cópia.
T4 = OK | PROBLEMA — o INDICE_R3.md aponta só caminhos que existem (com prefixo material/); os hashes truncados com … batem com o começo do sha256; os tamanhos (78.602, 88.075) conferem; a linha do tempo cita R1 (72.085 / 97eb4c04…) e R2 (76.050 / 59610a72…) — confira contra as rodadas anteriores da cópia (auditoria_sol_r1/ e auditoria_sol_r2/ existem em docs/analyses/soberania-social/).
T5 = OK | PROBLEMA — o material fecha: 48 entradas; 41 fichas; o gerador; a nota de Montaigne; CONFERENCIA_DE_CUSTODIA_20261218.md, REVISITA_FRENTES_20261218.md e MANIFESTO_FONTES_SOL.json presentes em material/ e idênticos em sha256 às cópias em docs/analyses/soberania-social/ (e o manifesto igual ao de auditoria_sol_r1/); não há PDF no pacote; o alvo do link interno da v12 (nota de Montaigne) existe em material/.
T6 = OK | PROBLEMA — o pedido ao Sol continua sendo consultoria editorial (não reauditoria); o auditor externo não determina estado de frente; parecer não é homologação.
T7 = OK | PROBLEMA — frente SOBERANIA-SOCIAL, rodada R3, data 2026-12-18, coerente entre manifesto, brief e índice.
```

## O que NÃO julgar

- Não julgue o estilo do brief nem a prosa da v12.
- Não reconte a custódia no Drive (não há remote; limite declarado).
- Não confira citação por página.
- Não exija `PR_BODY.md`: não existe nesta cópia e a PR não é material do pacote.

## Formato do parecer

1. `VEREDITO: OK | CORRIGIR_ANTES_PACOTE` na primeira linha.
2. Uma linha por item `T1..T7`, com a evidência (comando/arquivo/linha).
3. **ACHADOS NOVOS** — só o que você provou; arquivo, linha, o que está errado, a evidência.
4. **NAO_CONSEGUI_CONFERIR** — o que tentou e não achou, com motivo.
5. **LIMITE_ACEITO_POR_CORTESIA** — o que você aceitou sem confirmar, escrito com essas palavras.

Não escreva o parecer em arquivo: devolva-o inteiro na sua mensagem final.
