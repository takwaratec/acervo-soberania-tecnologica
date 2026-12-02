---
schema: ACERVO_INSTRUMENTO_PESQUISA_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
titulo: "Parecer do Teco R1 — transcrição do auditor (veredito NAO_APTO, 3 pontos)"
data_revisao: 2026-11-30
---

> **Transcrição.** Bloco final do `codex exec` (`gpt-6-luna`, reasoning `medium`, sandbox
> `danger-full-access`) sobre o commit `28f739484c3cc39d331d604fc292b5402e73bfcb`, em clone limpo do
> remoto publicado. Texto do auditor, sem edição. Trace completo: 169.663 chars em
> `~/.hermes/cache/scratch/teco-cupulas-r1/LOG.jsonl`. Brief desta rodada: `BRIEF_R1.md`.

HEAD_AUDITADO=28f739484c3cc39d331d604fc292b5402e73bfcb  
VEREDITO=NAO_APTO  
PONTOS_ABERTOS=3

POR_EIXO:

- **A1 literal no HTML** — **71 de 71** coincidem com `texto_fonte` do JSON correspondente. A associação foi pelo ID de unidade. Isso confirma a fidelidade JSON→HTML; não confirma que o JSON reproduz a página do PDF. A ficha correspondente está apresentada junto ao bloco e contextualiza as afirmações. A checagem de página contra a extração custodiada é **[EXTERNO] NÃO MEDIDO**.
- **A2 conversão do MD** — **11 de 11** correspondem ao resultado do conversor do gerador. Não encontrei perda de linhas, números alterados, divergência de colunas ou marcadores crus de Markdown.
- **A3 método declarado** — medi: `<script` 0; `<link rel` 0; `<img src="http…` 0; `@import`, `url(`, `srcset`, `iframe`, `object`, `embed`, `video`, `audio`, `fonts.googleapis`, `cdn.`, `unpkg` e `jsdelivr`: todos 0. O documento é estático e não tem dependência de rede visível. **Reprodução diverge:** ao rodar o gerador em clone temporário do mesmo HEAD, o HTML gerado difere do publicado no campo de commit: gerador `28f73948`, publicado `f5bf6850`. É um ponto P1: o artefato publicado não é reproduzível byte a byte pelo script versionado.
- **A4 contagens** — medi 11 arquivos de unidades e 71 unidades: 67 PASS, 3 REVISAR, 1 FAIL; a soma fecha em 71. O recorte contém 21 itens: 12 próprios e 9 stubs. Há 12 fichas `.md`; a única sem unidades é Minke, identificada na peça como fora da homologação. Assim, “11 fichas” refere-se às fichas homologáveis com unidades, e a peça explica a exclusão em seção própria.
- **A5 cobertura** — há lacunas acionáveis no eixo estrutural: capacidade, flambagem, ligações e sismo. Exemplos concretos: Guan, Virgin e Helm, “Structural behavior of shallow geodesic lattice domes” (2018), com ensaios de pós-flambagem; Pilarska e Maleska, “Numerical Analysis of Steel Geodesic Dome under Seismic Excitations” (2021); Skejić et al., “Analysis of prefabricated steel dome nodal connection behaviour” (publicado em 2019), com ensaio laboratorial de nó. São fontes diretamente relacionadas ao escopo estrutural e devem ser consideradas antes de tratar a cobertura como suficiente. [Guan et al.](https://doi.org/10.1016/j.ijsolstr.2018.07.022), [Pilarska e Maleska](https://doi.org/10.3390/ma14164493), [Skejić et al.](https://doi.org/10.14256/JCE.2464.2018).
- **A6 negativas** — o relato de “1 ocorrência de `dome` em 99 páginas” do EEFIT e sua página de origem são **[EXTERNO] NÃO MEDIDO**. No clone, a ficha de Minke descreve uma cúpula geodésica de bambu construída de 20 m², com cobertura verde de 12 toneladas. Isso contradiz a negativa abrangente de que nenhuma fonte do corpus mede uma cúpula geodésica em escala real. Minke estar fora da homologação não a retira do corpus da gaveta. A alegação mais estreita de que não há **ensaio estrutural** continua compatível com a ficha, que ressalva não trazer protocolo de ensaio nem curva carga-deslocamento. “Zero medição térmica em campo” não é contradita pelo caso descrito. A distinção entre casa-domo EPS de Kumamoto e cúpula geodésica não apresentou contradição local.
- **A7 anterioridade** — a ausência de fonte estrutural, a lacuna térmica de campo, Ripper/LILD, Seixas, Barth, Salcido e as normas brasileiras já estão registradas no retrato e nos documentos herdados; não são achados novos desta auditoria. O retrato também já registra a lacuna de análise por unidade nas fontes restantes. A recomendação bibliográfica estrutural acima é uma complementação desta auditoria, não uma descoberta que atribuo ao pacote anterior.

CONFERI_POR_CONTA:

- `git rev-parse HEAD` → `28f739484c3cc39d331d604fc292b5402e73bfcb`
- `git merge-base origin/main HEAD` → `a34d427592e7361c3f98de03fb7d7955483f6698` (prefixo do brief confere)
- Contagem dos JSONs de unidades → 11 arquivos, 71 unidades, decisões 67/3/1.
- Contagem de fichas e itens do recorte → 12 fichas, 12 próprias + 9 stubs.
- Comparação HTML/JSON por ID → 71/71 literais idênticos.
- Comparação da conversão Markdown pelo gerador com os blocos HTML → 11/11.
- Gerador em clone temporário do mesmo HEAD + comparação `cmp` → diverge no hash de commit embutido.
- Busca das dependências remotas e recursos incorporados enumerados em A3 → zero ocorrências.

NAO_CONFERIVEL:

- **[EXTERNO] NÃO MEDIDO:** se cada `texto_fonte` corresponde literalmente à página declarada no PDF original ou à extração custodiada em Drive; esses arquivos não estão no clone.
- **[EXTERNO] NÃO MEDIDO:** a contagem de “dome” no relatório EEFIT contra o próprio PDF.
- Não fiz auditoria do mérito científico das fontes primárias, conforme o escopo do brief.

DEFEITO_DO_PEDIDO:

- O critério A1(b) depende explicitamente de PDFs e extrações fora do clone. O brief prevê corretamente que isso seja marcado **[EXTERNO] NÃO MEDIDO**; portanto, não pode resultar em `CONFERE` nesta auditoria.
- A alegação de reprodução em A3 não especificava tratamento para o commit incorporado no HTML. Reproduzi no mesmo HEAD: o conteúdo e tamanho são iguais, mas o identificador embutido torna a comparação literal divergente. Isso continua sendo defeito acionável do artefato publicado.
