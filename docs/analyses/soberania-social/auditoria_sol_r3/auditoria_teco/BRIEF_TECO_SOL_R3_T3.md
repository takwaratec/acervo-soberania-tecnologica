---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Brief Teco — pacote Sol R3, T3"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-18
---

# BRIEF — auditoria interna (Teco/Luna), rodada T3 do pacote Sol R3 (consultoria editorial do Release 2)

Você audita o **pacote** que vai ao auditor externo (Sol) na rodada R3, da frente SOBERANIA-SOCIAL.
A T2 deu `CORRIGIR_ANTES_PACOTE` com dois achados de arquivo e três itens em que não conseguiu
conferir. Os dois achados foram corrigidos; o pacote é novo.

Cópia congelada, sem `.git` e sem remoto — não rode `git fetch`; histórico é limite declarado. O que
fecha o pacote é o `sha256` dos arquivos.

## O que mudou desde a T2

1. **Achado do índice (prefixos)**: `INDICE_R3.md` agora aponta `material/PUBLICADO_prosa.md`,
   `material/PUBLICADO_leitura.html` e `material/MANIFESTO_FONTES_SOL.json` (com prefixo), e cita
   `auditoria_sol_r1/MANIFESTO_FONTES_SOL.json` só como a origem da cópia, com a frase "cópia
   idêntica à de". A duplicata do parágrafo do manifesto foi removida.
2. **Achado do brief (fundamentos)**: o mapa e o defeito 5 agora dizem a mesma coisa: a absorção de
   `fundamentos` é **declarada por ato de 17/12/2026, vale pelo `write_scope`, mas a migração dos
   .md ainda não foi feita** — os 25 `.md` continuam em `docs/analyses/fundamentos/`. Não há mais
   "absorvida" sem a ressalva.
3. **T2/T1 (reprodução do HTML pelo gerador)**: a T1 e a T2 rodaram com sandbox que não escreve em
   `/tmp`. O 2º argumento do gerador é o caminho de saída. Para esta rodada a cópia é
   `repo-cong3/` e você pode escrever a saída **fora do pacote** em
   `../saida_gerador_T3.html` (diretório pai do clone, gravável) — o gerador não é tocado. Comando:
   `python3 docs/analyses/soberania-social/auditoria_sol_r3/material/gerar_html_estado_da_arte_soberania.py docs/analyses/soberania-social/auditoria_sol_r3/material/PUBLICADO_prosa.md ../saida_gerador_T3.html`
   (rodando de dentro da cópia). Depois, `shasum -a 256 ../saida_gerador_T3.html` tem de dar
   `a3a47e1fb01e021f…`. Para conferir que o pacote não foi alterado, compare o sha256 de
   `material/` antes e depois (o manifesto lista todos).
4. `PR_BODY.md` e histórico Git continuam fora da cópia; não são exigidos.

## Objetos (nesta cópia)

| arquivo | bytes | sha256 (completo) |
|---|---|---|
| `docs/analyses/soberania-social/auditoria_sol_r3/MANIFESTO_AUDITORIA_SOL_R3.json` | 10.742 | `ac9fe0b7c36b549acebd1543a87dd67b9cc0778eb40e3347173ea865f1804df5` |
| `docs/analyses/soberania-social/auditoria_sol_r3/BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md` | 13.684 | `d6332e398f5f51c65ec427ac55abcfad8607da7339d2c89355f88ab402326ac1` |
| `docs/analyses/soberania-social/auditoria_sol_r3/INDICE_R3.md` | 3.504 | `139d6573a62a1449e6ebaf630e162d65d8ae5071aa4da9f426d2f8e0ed207d93` |
| `docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V12.md` (objeto) | 78.602 | `50c6d06da444e693db8ccc65618230d96af4ffcf6ddbaf7f6899e502faf1f7c0` |
| `.../auditoria_sol_r3/material/PUBLICADO_prosa.md` | 78.602 | `50c6d06da444e693db8ccc65618230d96af4ffcf6ddbaf7f6899e502faf1f7c0` |
| `.../auditoria_sol_r3/material/PUBLICADO_leitura.html` | 88.075 | `a3a47e1fb01e021fbfc81df68596bb638a7bf6474c9b31ce28000dd55a3070cc` |

## Os itens (vocabulário fechado: `OK | PROBLEMA`, uma linha por item)

```
T1 = OK | PROBLEMA — o MANIFESTO_AUDITORIA_SOL_R3.json confere com os arquivos: sha256 e bytes do objeto, do derivado e de todos os entradas de material_de_consulta; `total_material` = len(lista) = 48; sem arquivo do material fora da lista nem lista fora do disco.
T2 = OK | PROBLEMA — o objeto é a v12: sha256 do PUBLICADO_prosa.md = sha256 da V12.md = 50c6d06d…, 78.602 B; o PUBLICADO_leitura.html (88.075 B, a3a47e1f…) é o mesmo da V12.html; rodar o gerador gravando `../saida_gerador_T3.html` reproduz a3a47e1f…; o material/ não foi alterado pela execução (sha256 iguais ao manifesto depois).
T3 = OK | PROBLEMA — o BRIEF responde ao pedido do soberano (consultoria editorial do corpus do Release 2, com a soberania social como um dos eixos), tem P1–P5 com critério, títulos e datas do mapa existem nos arquivos da cópia e as contagens por tipo_documental conferem; o parágrafo do mapa e o defeito 5 dizem a mesma coisa sobre `fundamentos` (absorção declarada, migração dos .md ainda não feita); nenhuma instrução exige `git log` nem caminho que não existe.
T4 = OK | PROBLEMA — o INDICE_R3.md aponta só caminhos que existem, sem prefixo duplicado; os hashes truncados com … batem com o começo do sha256; os tamanhos (78.602, 88.075) conferem; a linha do tempo (R1 72.085/97eb4c04…, R2 76.050/59610a72…) confere com as rodadas anteriores da cópia (auditoria_sol_r1/ e auditoria_sol_r2/ existem em docs/analyses/soberania-social/).
T5 = OK | PROBLEMA — o material fecha: 48 entradas, 41 fichas, o gerador, a nota de Montaigne, CONFERENCIA_DE_CUSTODIA_20261218.md, REVISITA_FRENTES_20261218.md e MANIFESTO_FONTES_SOL.json idênticos em sha256 às cópias em docs/analyses/soberania-social/ (e o manifesto igual ao de auditoria_sol_r1/); nenhum PDF; o alvo do link interno da v12 (nota de Montaigne) existe em material/.
T6 = OK | PROBLEMA — consultoria editorial, não reauditoria; o auditor externo não determina estado de frente; parecer não é homologação.
T7 = OK | PROBLEMA — frente SOBERANIA-SOCIAL, rodada R3, data 2026-12-18, coerente em manifesto, brief e índice.
```

## O que NÃO julgar

- Não julgue o estilo nem a prosa da v12.
- Não reconte a custódia no Drive (sem remote; limite declarado).
- Não confira citação por página.
- Não exija `PR_BODY.md`.

## Formato do parecer

1. `VEREDITO: OK | CORRIGIR_ANTES_PACOTE` na primeira linha.
2. Uma linha por item `T1..T7`, com a evidência (comando/arquivo/linha).
3. **ACHADOS NOVOS** — só o que você provou; arquivo, linha, o que está errado, a evidência.
4. **NAO_CONSEGUI_CONFERIR** — o que tentou e não achou, com motivo.
5. **LIMITE_ACEITO_POR_CORTESIA** — o que você aceitou sem confirmar, escrito com essas palavras.

Não escreva o parecer em arquivo: devolva-o inteiro na sua mensagem final.
