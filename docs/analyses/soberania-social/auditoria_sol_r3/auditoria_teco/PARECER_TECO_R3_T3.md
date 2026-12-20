---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Parecer Teco — pacote Sol R3, T3"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-18
---

VEREDITO: CORRIGIR_ANTES_PACOTE

T1 = OK — `MANIFESTO_AUDITORIA_SOL_R3.json`: 48 entradas, 48 arquivos em `material/`, sem ausências ou extras; bytes e SHA-256 conferem para todas as entradas e para objeto/derivado.

T2 = OK — hashes e tamanhos de `PUBLICADO_prosa.md` e da V12 coincidem; os HTMLs também são idênticos (88.075 B, SHA-256 `a3a47e1f…`). O comando de reprodução gerou esse mesmo hash em `../saida_gerador_T3.html`; a conferência posterior não encontrou alteração em `material/`.

T3 = PROBLEMA — `BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md:54–56` informa 1.215 arquivos `.md` e contagens por tipo que não correspondem à cópia: contei 1.263 arquivos `.md` em `docs/analyses/` e 1.260 com `tipo_documental`; por exemplo, 351 `ficha-cientifica` e 297 `ficha-academica`, contra 329 e 278 no mapa. O trecho sobre `fundamentos` é consistente entre `:92`, `:120–122` e `:193–194`, incluindo a ressalva de que a migração não foi feita.

T4 = OK — `INDICE_R3.md:27–40` aponta para os caminhos de pacote existentes; prefixos de hash conferem com os hashes completos. Os tamanhos e os dados R1/R2 conferem com os objetos das rodadas anteriores na cópia.

T5 = OK — 41 fichas em `material/fichas/`; o gerador, a nota de Montaigne, a conferência e a revisita têm hashes idênticos às cópias na gaveta. `MANIFESTO_FONTES_SOL.json` também é idêntico ao de `auditoria_sol_r1/`. O alvo da nota de Montaigne existe em `material/`.

T6 = OK — `BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md:1–4, 138–145` delimita consultoria editorial, não reauditoria; `:145` explicita que o auditor não determina estado de frente.

T7 = OK — frente, rodada e data estão coerentes no manifesto, brief e índice.

**ACHADOS NOVOS**

- `docs/analyses/soberania-social/auditoria_sol_r3/BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md:54–56` — o mapa de contagem não bate com os arquivos `.md` da cópia. Evidência: contagem recursiva em `docs/analyses/` encontrou 1.263 `.md` e 1.260 com `tipo_documental`; contagem das categorias listadas também diverge. Corrigir o mapa ou identificar explicitamente o escopo usado na contagem.

**NAO_CONSEGUI_CONFERIR**

- Não conferi se os números do mapa reproduzem o estado histórico de `main` no commit `47000cfc`: a cópia não tem `.git` nem remoto, e o histórico foi declarado fora do escopo.
- Não conferi os PDFs nem a custódia no Drive, conforme os limites declarados.

**LIMITE_ACEITO_POR_CORTESIA**

- Aceitei sem confirmar a medição de custódia no Drive (46 de 46), conforme o corte solicitado.