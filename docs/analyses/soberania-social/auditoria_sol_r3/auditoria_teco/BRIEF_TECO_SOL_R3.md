---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Brief Teco — pacote Sol R3, rodada T1"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-18
---

# BRIEF — auditoria interna (Teco/Luna), rodada T1 do pacote Sol R3 (consultoria editorial do Release 2)

Você audita o **pacote** que vai ao auditor externo (Sol) na rodada R3, da frente SOBERANIA-SOCIAL.
A pergunta: o pacote está consistente por dentro (selo, contagens, caminhos, hashes, links, ordem de
leitura, limites declarados), e o pedido ao Sol está bem formulado para o que o soberano pediu?

Cópia congelada, sem `.git` e sem remoto — não rode `git fetch`; o que faltar de histórico é limite
declarado, não impedimento. O que fecha o pacote é o `sha256` dos arquivos.

Pedido do soberano (18/12/2026): *fazer um pacote para a editoria Sol e pedir uma consultoria
editorial do corpus que será publicado no Release 2, tendo a soberania social como um desses eixos;
o que a editoria acha interessante que se cite nessa frente, a fim de direcionar o leitor ao acervo
científico contido no repositório.* Depois: *faça uma auditoria teco antes de fechar o pacote para o
sol.*

## Objetos a conferir (nesta cópia)

| arquivo | bytes | sha256 (completo) |
|---|---|---|
| `docs/analyses/soberania-social/auditoria_sol_r3/MANIFESTO_AUDITORIA_SOL_R3.json` | — | `8ba22dfab53cc9c682594f6070754420e57f8f10c0b967e0e1cbd6b84f918a1b` |
| `docs/analyses/soberania-social/auditoria_sol_r3/BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md` | — | `945b278948d96b3726388faae945582a999ee2c9aa055eafc5c18905ba706ac9` |
| `docs/analyses/soberania-social/auditoria_sol_r3/INDICE_R3.md` | — | `b2b433b4c4821dcf42076f82e41d7e13b47d304d524949e10f14dd72019f3a5f` |
| `docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V12.md` (objeto) | 78.602 | `50c6d06da444e693db8ccc65618230d96af4ffcf6ddbaf7f6899e502faf1f7c0` |
| `docs/analyses/soberania-social/auditoria_sol_r3/material/PUBLICADO_prosa.md` | 78.602 | `50c6d06da444e693db8ccc65618230d96af4ffcf6ddbaf7f6899e502faf1f7c0` |
| `docs/analyses/soberania-social/auditoria_sol_r3/material/PUBLICADO_leitura.html` | 88.075 | `a3a47e1fb01e021fbfc81df68596bb638a7bf6474c9b31ce28000dd55a3070cc` |

Material de consulta em `auditoria_sol_r3/material/`: 41 fichas em `fichas/`, o gerador
`gerar_html_estado_da_arte_soberania.py`, e `os-tupinamba-em-rouen-e-o-horror-de-montaigne.md`.

## Os itens (vocabulário fechado por item: `OK | PROBLEMA`)

```
T1 = OK | PROBLEMA — o MANIFESTO_AUDITORIA_SOL_R3.json confere com os arquivos: sha256 e bytes do objeto, do derivado e de TODOS os 45 arquivos de material_de_consulta listados (sha256 contra o arquivo em disco, bytes contra o tamanho); `total_material` = 45 = len(material_de_consulta); não há arquivo do material fora da lista nem lista fora do disco.
T2 = OK | PROBLEMA — o objeto é a v12 vigente: o sha256 do PUBLICADO_prosa.md e da V12.md são iguais, 78.602 B; o derivado HTML (88.075 B, a3a47e1f…) é o mesmo da v12 (.html); rodar o gerador (python3 gerar_html_estado_da_arte_soberania.py PUBLICADO_prosa.md, em diretório temporário) reproduz a3a47e1f…; o HTML confere com o gerador.
T3 = OK | PROBLEMA — o BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md responde ao pedido do soberano: pergunta por consultoria editorial do corpus do Release 2 com a soberania social como um dos eixos; tem P1–P5 com critério em cada uma; tem mapa do corpus com os números conferidos (verifique: 31 gavetas em docs/analyses/, 1.215 .md, 19 gavetas com estado da arte, contagem por tipo_documental nos arquivos) e as datas e títulos dos estados da arte que cita existem no repositório; declara limites (PDFs não viajam; revisão documental; IA); tem defeitos conhecidos enumerados.
T4 = OK | PROBLEMA — o INDICE_R3.md e o PR_BODY apontam para caminhos que existem: quebra das linhas do índice e da seção "Ordem de leitura" do corpo da PR (em docs/analyses/soberania-social/auditoria_sol_r3/) — cada caminho entre crases existe no repositório; os hashes citados (e os truncados com …) batem com o começo do sha256 do arquivo; os tamanhos (78.602, 88.075) conferem; a linha do tempo (R1 72.085/97eb4c04…, R2 76.050/59610a72…) confere com os briefs/índices das rodadas anteriores em auditoria_sol_r1/ e auditoria_sol_r2/.
T5 = OK | PROBLEMA — o que está no material fecha com o manifesto: 45 entradas; 41 fichas = número de fichas de auditoria_sol_r1/material/fichas cotejadas por nome e sha; a nota de Montaigne e o gerador copiados; não há PDF em lugar nenhum do pacote nem do material; e o link interno da v12 (nota de Montaigne) resolve dentro de auditoria_sol_r3/material/ (existe o arquivo).
T6 = OK | PROBLEMA — o pedido ao Sol não pede reauditoria de fidelidade (a R1 já fez); o brief e o índice declaram que é consultoria editorial; e a instrução "o auditor externo não determina o estado de frente nenhuma" está preservada; um parecer de consultoria não é homologação.
T7 = OK | PROBLEMA — a frente e o número do pedido estão certos: SOBERANIA-SOCIAL; R3 (rodadas: R1 fidelidade, R2 reauditoria, R3 consultoria); 2026-12-18.
```

## O que NÃO julgar

- Não julgue o estilo do brief nem a prosa da v12 (a v12 tem auditoria própria).
- Não reconte a custódia no Drive (não há remote aqui; é limite declarado).
- Não confira citação por página (não é o objeto desta rodada).

## Formato do parecer

1. `VEREDITO: OK | CORRIGIR_ANTES_PACOTE` na primeira linha, sobre o pacote.
2. Uma linha por item `T1..T7` no formato do bloco de cima, com a evidência (comando/arquivo/linha).
3. **ACHADOS NOVOS** — só o que você provou; para cada um: arquivo, linha se possível, o que está errado e a evidência.
4. **NAO_CONSEGUI_CONFERIR** — o que tentou e não achou, com motivo.
5. **LIMITE_ACEITO_POR_CORTESIA** — o que você aceitou sem confirmar, escrito com essas palavras.

Não escreva o parecer em arquivo: devolva-o inteiro na sua mensagem final.
