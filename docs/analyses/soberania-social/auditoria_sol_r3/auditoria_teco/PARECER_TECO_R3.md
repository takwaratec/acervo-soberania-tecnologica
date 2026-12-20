---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Parecer Teco — pacote Sol R3, rodada T1"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-18
---

VEREDITO: CORRIGIR_ANTES_PACOTE

T1 = OK — `MANIFESTO_AUDITORIA_SOL_R3.json`: script de leitura comparou bytes e SHA-256 das 45 entradas; total e lista têm 45 itens únicos, sem ausências, sobras ou divergências.

T2 = PROBLEMA — Os hashes e bytes do objeto e dos dois HTMLs conferem com o manifesto e entre as cópias. Não executei o gerador: a cópia é somente leitura e a execução escreveria o HTML. Assim, não confirmei que ele reproduz o derivado.

T3 = PROBLEMA — O brief formula P1–P5, descreve a consultoria editorial e declara limites e defeitos conhecidos. Porém, nas linhas 38–42 e 141–145 de `BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md`, aponta para manifesto de fontes, conferência de custódia, revisita e histórico Git que não estão disponíveis como materiais R3 nesta cópia; a linha 38 ainda usa um caminho sem prefixo para o manifesto. A contagem de 31 diretórios foi confirmada; não validei todas as contagens por tipo nem os títulos e datas listados.

T4 = PROBLEMA — O índice R3 aponta para arquivos do pacote que existem e registra os tamanhos e prefixos de hash corretos (linhas 23–30 e 45–51). Mas a verificação solicitada da “Ordem de leitura” do corpo da PR não pôde ser feita: não há `PR_BODY.md` em R3 nem em R2; só encontrei o corpo de R1. O brief também aponta para `origin/main` (linhas 143–145), histórico inacessível nesta cópia sem `.git`.

T5 = OK — O manifesto fecha com o diretório `material`: 41 fichas, o gerador e a nota de Montaigne; os 45 arquivos listados correspondem aos arquivos em disco. Conferi também que as cópias R3 das 41 fichas têm os mesmos nomes e SHA-256 das fichas R1. Não encontrei PDFs no material. O caminho apontado pela nota de Montaigne existe.

T6 = OK — O brief enquadra a rodada como consultoria editorial, distingue-a da reauditoria de fidelidade (linhas 16–20 e 154–156) e diz que o auditor externo não determina o estado de frente (159–160). Não caracteriza o parecer como homologação.

T7 = OK — Manifesto e front matter do brief e do índice identificam `SOBERANIA-SOCIAL`, Sol R3 e 2026-12-18; o índice descreve R1 como fidelidade, R2 como reauditoria e R3 como consultoria editorial (linhas 45–51).

**ACHADOS NOVOS**

- `docs/analyses/soberania-social/auditoria_sol_r3/BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md`, linhas 38–42 e 141–145: o brief pede consulta a documentos de custódia/revisita e ao histórico Git, mas esses materiais não estão disponíveis no pacote R3 nesta cópia; em particular, não há `CONFERENCIA_DE_CUSTODIA_20261218.md` nem `REVISITA_FRENTES_20261218.md` sob `auditoria_sol_r3/`.
- `docs/analyses/soberania-social/auditoria_sol_r3/BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md`, linha 38: `MANIFESTO_FONTES_SOL.json` é indicado sem caminho; o manifesto localizado está em `auditoria_sol_r1/MANIFESTO_FONTES_SOL.json`.

**NAO_CONSEGUI_CONFERIR**

- Reprodução do HTML pelo gerador: não executei porque a cópia é somente leitura e o gerador grava saída.
- Caminhos da seção “Ordem de leitura” do corpo da PR: não há `PR_BODY.md` de R3 ou R2 nesta cópia.
- Histórico `origin/main`, contagens completas por tipo documental e existência de todos os títulos/datas do mapa: histórico/remoto indisponível e não concluí a conferência exaustiva desses itens.

**LIMITE_ACEITO_POR_CORTESIA**

- Não conferi a custódia no Drive nem citações por página, conforme os cortes do pedido.
- Aceitei como declaração, sem confirmação independente nesta cópia, o estado histórico das rodadas anteriores e as medições editoriais do mapa que não validei integralmente.