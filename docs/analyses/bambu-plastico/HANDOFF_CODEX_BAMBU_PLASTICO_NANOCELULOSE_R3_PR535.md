---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Handoff Codex local — manutenção pontual R3 do PR 535"
data_revisao: 2026-12-25
responsavel_curadoria: Fabio Takwara
assistencia_documental: "ChatGPT; execução local autorizada pelo titular"
gaveta: bambu-plastico
frente: BAMBU-PLASTICO
---

# Handoff R3 — manutenção documental pontual

GOAL=BAMBU-PLASTICO-NANOCELULOSE-R3-MANUTENCAO  
PR_ALVO=535  
HEAD_AUDITADO=17b39a0ad1312d24fff65883f48c1e4ea4e3a5ff  
BRANCH_ALVO=codex/bambu-plastico-nanocelulose-r1-20261225  
PARECER=CONTEUDO_APROVADO; INSTRUMENTO_R4_FAIL; PENDENCIAS_BIBLIOGRAFICAS_PARCIAIS

## 1. Contrato e limites

Leia as instruções locais vigentes e este handoff integral. Execute na worktree existente do PR #535 (identifique-a por git worktree list e confirme branch, HEAD e status; último caminho observado: /private/tmp/acervo-bambu-plastico-nanocelulose-20261225). Não crie worktree ou PR de produção duplicado. Se o HEAD divergir do auditado, confira o delta e preserve alterações posteriores; STOP em conflito ou trabalho concorrente.

O mérito científico da R2 foi aprovado no parecer externo: separação de correntes pré/pós-tratamento, limites de uso alimentar, diferenciação entre resina com carga vegetal e nanocelulose, e hipótese não alimentar de estabilização com PU vegetal. Não reescrever esses capítulos, reabrir pesquisa, baixar fontes, custodiar novamente, refichar, alterar as cinco fichas ou modificar gavetas correlatas. Sem experimentação, sem homologação automática, sem merge/deploy. A regra geral de custódia permanece local.

Únicas alterações admitidas: registro de conferência, recibo e manifesto de custódia; agenda ou seção nominal de pendências da síntese somente se indispensável para coerência das referências já identificadas; metadados do PR #535 para refletir os números efetivos. Não alterar conteúdo científico já aprovado. Este PR de handoff é para leitura, não merge/cherry-pick.

## 2. Correção do instrumento R4

Arquivos em docs/analyses/bambu-plastico/. O registro atual declara 12 unidades R2, 11 PASS, 1 NAO_MEDIDO (91,7%), porém a auditoria constatou agrupamentos e localizadores incorretos. Exemplos reproduzíveis no HEAD auditado:

- R2-003 agrupa cinco linhas de dados da tabela; localizador 25–31 não contém a tabela, que tem linhas de dados 34–38.
- R2-006 agrupa quatro itens de lista; localizador 47–54 não contém a lista, que ocupa 64–71.
- R2-010 agrupa três linhas de tabela (25–27) em um identificador.
- R2-004 aponta para 33–35, não para o parágrafo do IStructE (40–45); R2-012 aponta para o histórico R1 na linha 5, não para o campo r2_fontes_novas.
- R2-002, R2-005, R2-007, R2-008 e R2-009 também demandam conferência do localizador exato. Não se limite aos exemplos.
- A regra de escopo diz 314 unidades históricas, enquanto o array desagregado informa 318 (317 PASS e 1 NAO_MEDIDO). Corrigir a descrição sem recertificar a R1.

Fixe e registre, **antes de atribuir veredictos**, o universo incremental do delta R1 (d068b9e26909caaac0a1df2bc01eacbd58e57e2b) → R2 (HEAD_AUDITADO), conforme a régua já declarada: cada campo de frontmatter, cada parágrafo completo novo/alterado, cada item de lista autônomo e cada linha de dados de tabela; no manifesto, a unidade JSON definida pela régua. Inclua o capítulo novo integralmente (inclusive campos de frontmatter), alterações da síntese, agenda, índice e recibo/manifesto pertinentes; não inclua a totalidade histórica do índice, títulos/separadores ou metadados autorreferenciais recursivos do próprio registro. Explicite o tratamento de campos operacionais e alterações R3 surgidas exclusivamente desta manutenção, sem dupla contagem. Preserve o histórico R1, separado do denominador da conferência incremental; identifique seus localizadores como relativos à versão histórica correspondente, sem mascarar pendências antigas.

Gere a enumeração diretamente dos arquivos reais, com um ID único por unidade, linha inicial/final compatível com o texto final, tipo, amostra literalmente localizável, base de conferência e veredicto justificável. Não use a amostra como substituto do texto integral. Não agrupe tabelas, listas ou parágrafos. Confira de modo determinístico todos os localizadores, ausência de sobreposição indevida e cobertura do universo enumerado, bem como contagens e aritmética. Distinga conferência documental de validade científica; uma pergunta prospectiva ou falta de evidência não deve receber PASS factual. Registro de ausência de acesso pode ser conferido como procedimento/status, não como conteúdo da fonte; explicite o critério. Não force uma meta de 100%. Declare contagens reais e pendências. Não invente denominador antecipado neste handoff.

Atualize o recibo e a descrição do PR #535 para os números recalculados, eliminando a apresentação de 91,7% como resultado válido. A manutenção é circunscrita ao instrumento; não repetir a auditoria integral das cinco fichas.

## 3. Registro nominal das referências pendentes

Preserve a coorte original: 5 integrais custodiados/lidos de 10 documentos identificados, sem nova aquisição nesta manutenção. As cinco referências pendentes da coorte são Huang (2024), Cainglet (2025), Chen (2023), Chen (2024) e EFSA (2021). A síntese também lista quatro referências nucleares adicionais, ainda não explicitadas individualmente no manifesto:

- Wang et al. (2015) — DOI 10.1016/j.indcrop.2015.03.086
- Ren et al. (2022) — DOI 10.1016/j.ijbiomac.2022.04.171
- Ejima et al. (2013) — DOI 10.1126/science.1237265
- Guimarães Jr. et al. (2015) — DOI 10.1166/jnn.2015.10854

Identifique-as em bloco separado de sementes nucleares fora da coorte R1, com DOI, status individual real de identificação/acesso/custódia/leitura/ficha e evidência disponível de tentativas anteriores, se existente. Não simule busca, tentativa de acesso, licenças ou leitura; se não há registro local, declare "não verificado nesta manutenção". Distinga Huang (2024), DOI 10.1016/j.ijbiomac.2024.136249, como P0 central, ainda sem integral/suplemento custodiado. Nenhum resumo entra como evidência. Não incluir as quatro sementes adicionais no denominador 5/10; não alterar IDs, hashes, originais, fichas ou resultado da custódia R1. Alinhar manifesto, recibo e indicação de pendências onde necessário, sem ampliar a síntese científica.

## 4. Entrega e STOP

- Validar JSON; realizar conferência automatizável da enumeração e localizadores no texto final (incluindo os exemplos acima) e recalcular denominador por veredicto. Se não conseguir demonstrar cobertura, registrar FAIL ou pendência, não fabricar PASS.
- Comparar o diff final contra o HEAD auditado; demonstrar que as cinco fichas, capítulo R2 e mapa de evidências ficaram intactos, bem como registros de custódia dos cinco documentos. Listar alterações de metadados permitidas. Rodar git diff --check e validações locais pertinentes à mudança, sem recustódia nem ciclo de auditoria científica.
- Comitar somente alterações desta manutenção e publicar na branch existente do PR #535, sem force push. Atualizar a descrição do PR com números reais, ressalvas e link para este handoff; não criar PR científico paralelo.
- Retornar receipt conciso: GOAL, RESULT, COMMIT, PR=535, arquivos alterados, contagens verificadas, checagem de granularidade e localizadores, status nominal das fontes, preservação dos artefatos, pendências reais e STOP=ANTES_DO_MERGE.

A aprovação científica anterior permanece delimitada ao material disponível. A obtenção futura do artigo Huang e das demais fontes é uma agenda separada, não bloqueia esta manutenção. O titular decide homologação e merge.
