---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Handoff Codex — BAMBU-PLASTICO / NANOCELULOSE R2 — PR 535"
data_revisao: 2026-12-25
responsavel_curadoria: Fabio Takwara
gaveta: bambu-plastico
frente: BAMBU-PLASTICO
assistencia_documental: "Handoff preparado com assistência de IA e autorizado pelo titular; instrumento operacional, não ficha científica ou homologação."
---

# HANDOFF — BAMBU-PLASTICO / NANOCELULOSE R2

**Data:** 25/12/2026  
**Executor:** Codex local, Ravi  
**GOAL:** BAMBU-PLASTICO-NANOCELULOSE-R2  
**Escopo de escrita:** `docs/analyses/bambu-plastico/` e área privada canônica autorizada da mesma frente.  
**Natureza:** correção incremental e aprofundamento científico; não reiniciar o lote, não homologar automaticamente.


## Roteamento e leitura deste handoff

Leia este instrumento diretamente no ref publicado do handoff. Não faça merge da branch de handoff para iniciar a execução; produza na worktree correta da frente e atualize o PR #535. A publicação deste roteiro isolado foi autorizada pelo titular em 25/12/2026; não transfere autoridade sobre a custódia nem autoriza publicação científica.

```text
SESSION_POLICY=CURRENT_SESSION_OK
SESSION_REASON=Continuidade da R1 se a sessão estiver livre e na worktree correta; sem duplicar executor.
EXECUTION_CLASS=L2_INTERPRETATIVE
EXECUTOR=CODEX_LOCAL
PROVIDER=TO_BE_RESOLVED
MODEL=TO_BE_RESOLVED
REASONING=medium
MODEL_REASON=Curadoria e correções incrementais; usar apenas ID validado e política local vigente.
FALLBACK_PROVIDER=TO_BE_RESOLVED
FALLBACK_MODEL=TO_BE_RESOLVED
FALLBACK_REASONING=TO_BE_RESOLVED
LLM_REQUIRED=YES
COST_POLICY=SCRIPT_FIRST; LOWEST_RELIABLE_COST; sem escalada não autorizada
INDEPENDENT_AUDIT_REQUIRED=YES
```

## 1. Ponto de partida e contrato

- Repositório: https://github.com/takwaratec/acervo-soberania-tecnologica
- Roteiro autorizado: https://github.com/takwaratec/acervo-soberania-tecnologica/pull/534
- Entrega candidata: https://github.com/takwaratec/acervo-soberania-tecnologica/pull/535 (aberto, não mergeado na consulta de 25/12/2026).
- Base empilhada do PR 535: `chatgpt/bambu-plastico-roteiro-nanocelulose-20261225-r1`, SHA `ea8bf2f2d98aeb9ffdedcf398c487f83bec00ed0`.
- Head observado: `codex/bambu-plastico-nanocelulose-r1-20261225`, SHA `d068b9e26909caaac0a1df2bc01eacbd58e57e2b`.
- Entrega R1: 12 arquivos na gaveta, sem deleções, cinco fichas, estado da arte, mapa, agenda, índice, manifesto, recibo e registro de conferência. A custódia 5/5 e as validações são declaradas no PR; não foram verificadas independentemente no Mac/Drive pelo auditor externo.
- A decisão é preservar o trabalho válido, corrigir falhas localizadas, ampliar a evidência e entregar R2 no mesmo PR, mantendo a revisão humana e o STOP antes de merge/publicação.

### Gate inicial, sem burocracia adicional

1. Ler AGENTS.md, instruções locais, ledger e roteiro R1.
2. Conferir PR 534/535, head atual e a worktree real que contém a branch Codex. Não assumir que a worktree anteriormente usada por Hermes (`hermes/bambu-plastico-correlacao-20261224`) seja esta. Verificar estado Git, autoria/proveniência, processos e ausência de colisão. Não duplicar executor em execução.
3. Se a branch mudou depois do SHA observado, ler o diff incremental e preservar o trabalho posterior; se houver conflito de autoridade, trabalho humano não identificado ou PR fechado/mergeado, reportar e parar antes de alterar.
4. Reutilizar os cinco originais, extrações e fichas, consultando manifesto e custódia canônica. Não redownloadar, extrair ou fichar novamente sem motivo de integridade ou correção documental demonstrado. Não alterar a peça P2 antiga nem documentos de outras gavetas.
5. Aplicar o modelo e a régua vigentes para a execução local, sem elevar modelo ou ampliar custos sem autorização. Usar operações Git/rclone determinísticas, sem polling por modelo, e sem Telegram.

## 2. Correção R4 — denominador, unidades e vereditos

Arquivo: `docs/analyses/bambu-plastico/registro-conferencia-nanocelulose-r1.json` e respectivas frações no recibo e na descrição do PR.

Achados reproduzíveis do parecer:

- O JSON possui efetivamente 314 IDs distintos, 313 PASS e 1 NAO_MEDIDO.
- A regra declarada restringe o índice à seção nova R1. Contudo, AF-273 a AF-301 são **29 unidades antigas** do índice (frontmatter e seções anteriores). Apenas AF-302 e AF-303 pertencem à seção acrescentada.
- AF-303 agrupa as linhas 113–117 (cinco itens de lista) em uma unidade, contrariando a regra de uma unidade por item. Há outros blocos/listas a conferir, inclusive referências do estado da arte (AF-213). Não presumir que o problema se limite a esses casos.
- O 99,7% declarado não está homologado. Não corrigir por simples subtração/soma; reconstituir o denominador por regra explícita, previamente fixada, sobre o escopo efetivamente alterado/novo.
- Manter as unidades R1 válidas, corrigir a granularidade e a classificação das unidades afetadas, e acrescentar conferência dos trechos novos R2. Registrar arquivo, seção, linhas, trecho breve, tipo de alegação, base da conferência e veredito. Nas alegações científicas, apontar especificamente página/tabela/figura/seção do original, não apenas DOI genérico ou a própria ficha.
- Separar fato primário, inferência curatorial, metadado/estado de acesso e proposição; NAO_MEDIDO onde couber. Não converter PASS operacional em validação científica. Não impor 100% nem excluir lacunas para aumentar porcentagem.
- Conferir amostra adversarial: números, unidades, denominadores, controle experimental, método e interpretação. Corrigir inconsistências materiais encontradas, com motivo, sem reescrever todo o corpus.
- Atualizar o recibo, registro e resumo do PR de modo coerente; conservar rastreabilidade da R1 pelo histórico Git. Não criar uma segunda burocracia de auditoria.

## 3. Genealogia e ampliação seletiva do corpus

O artigo motivador ainda não foi lido integralmente: é a prioridade, não uma conclusão já demonstrada.

| Prioridade | Fonte | Tarefa |
|---|---|---|
| P0 | Huang et al. (2024), DOI 10.1016/j.ijbiomac.2024.136249 | Obter integral e suplementos por via autorizada; rastrear bibliografia, parênquima, formulação, sequência de liberação de AgNP e óleo essencial, rede metal-polifenol, resultados negativos, controles, migração, citotoxicidade e conservação de mangas. |
| P0 | Ren et al. (2022), DOI 10.1016/j.ijbiomac.2022.04.171 | Antecedente direto: confirmar composição, prata, método de migração e relação bibliográfica com Huang. |
| P0 | Wang et al. (2015), DOI 10.1016/j.indcrop.2015.03.086 | Origem da matéria-prima, preparação de fibras/parênquima, energia, qualidade, genealogia. |
| P0 | Ejima et al. (2013), DOI 10.1126/science.1237265 | Genealogia da coordenação metal-polifenol; não converter em evidência de alimento ou bambu. |
| P0 | Guimarães Jr. et al. (2015), DOI 10.1166/jnn.2015.10854 | Rota brasileira de nanofibrilas de polpa de bambu; verificar integral/edição e condições de preparação. |
| P1 | Cainglet et al. (2025), DOI 10.1016/j.jcis.2024.09.060 | Contraponto obrigatório às barreiras de filmes CNF puros; confrontar WVTR/OTR, umidade e gramatura. |
| P1 | Chen et al. (2023/2024), DOI 10.1016/j.indcrop.2023.117539 e 10.1016/j.indcrop.2024.119427 | Identificar composição e trajetória da corrente de utensílios, incluindo riscos de contaminação; não equiparar a resina melamina-formaldeído ou a resíduos limpos. |
| P1 | EFSA (2021), DOI 10.2903/j.efsa.2021.6790 | Avaliar escopo exato do parecer sobre prata e a divergência de unidades indicada no roteiro R1; não inferir conformidade por conversão hipotética. |

Registrar explicitamente resultado para cada semente nuclear: integral lido/custodiado, já existente, pendente com motivo/rota de busca, ou fora de escopo com justificativa. Distinguir a coorte inicial 5/10 de uma expansão R2; denominadores novos não podem apagar o histórico. Procurar versões legítimas em editor, repositório institucional, autor e biblioteca; incluir suplementos pertinentes. Não comprar, burlar acesso ou criar ficha a partir de abstract. Se indisponível, encerrar com lacuna nominal. Cruzar as referências efetivamente citadas, sem inventar relações.

Em cada ficha nova, ou correção necessária, seguir o método Cavichiolli e R4. Para os cinco estudos válidos, preservar números e localizadores já conferidos; ampliar somente quando houver contributo concreto (processo, rendimento, método, controles, limitações). Não declarar leitura integral de suplemento quando somente sua lista foi lida.

Reforçar celulose regenerada (rota de dissolução/regeneração distinta da nanofibrilação) e comparadores funcionais do supermercado quando houver fonte integral. Distinguir formulações experimentais com prata/ZIF-8 de possibilidades com ativos vegetais sem metal adicionado; ausência de prata, origem vegetal e citotoxicidade in vitro não comprovam segurança. As cinco fontes existentes não demonstram segurança alimentar, escala, TEA/ACV ou substituição do plástico comercial. Manter esse limite enquanto a evidência não mudar.

## 4. Aprofundamento central — cruzamento com BAMBU-PASSIVO-AMBIENTAL

**Referências internas de leitura; não editar a frente correlata neste mandato.**

- `docs/analyses/bambu-passivo-ambiental/estado-da-arte-passivo-bambu.md`
- `docs/analyses/bambu-passivo-ambiental/LEITURA_estado-da-arte-passivo-ambiental.md`
- `docs/analyses/bambu-passivo-ambiental/NOTA_R4_ALINHAMENTO_20261223.md`
- `docs/analyses/bambu-passivo-ambiental/ficha-istructe-2025-manual-iso22156.md`
- PR #477 (mergeado): correção do vínculo autoral do caso filipino e localizador A5.4.2 p. 59 impressa / PDF p. 70.
- PR #483 (mergeado): pacote de auditoria R2 do bambu plástico, com ponteiros de originais e extrações, sem homologação automática.
- Consultar também as fichas canônicas pertinentes de BAMBU-TRATAMENTO e PU-VEGETAL, sem duplicá-las ou deslocá-las. Conferir a versão/estado documental no ref efetivamente lido: usar leitura cruzada de main se a base empilhada estiver desatualizada, não incorporar main por merge desnecessário.

### 4.1 Princípio propositivo: separar o que ainda é recurso do que já é passivo

Construir no estado da arte de BAMBU-PLASTICO um capítulo enxuto, com referências cruzadas identificáveis, sobre a destinação diferenciada das correntes geradas ao longo do beneficiamento do bambu:

| Corrente | Hipótese de destino | Condição indispensável |
|---|---|---|
| Aparagem, pó, serragem e fração parenquimática segregados **antes** de tratamentos químicos, colagem e pintura | Polpa, CNF/CNC/LCNF, filmes ou papel de embalagem | Origem comprovada, caracterização e rastreabilidade; ausência de tratamento declarado não equivale a pureza nem segurança alimentar. |
| Resíduo de brotos de cadeia alimentar | Nanocelulose como rota distinta, não automaticamente equivalente à serragem | Identificar origem, composição, contaminantes, método de extração e adequação ao uso final. |
| Resíduo do processamento após tratamento químico (incluindo boratos/CCA/CCB quando aplicável), colagem, pintura, laminação ou origem desconhecida | Gestão do passivo conforme caracterização, legislação e condições da instalação; eventual pesquisa de estabilização para uso não alimentar | Não misturar à corrente limpa nem encaminhar a embalagens de alimentos. Não assumir que polpação/lavagem remove o risco. |
| Resíduo líquido, efluente, lodo e materiais de limpeza | Gerenciamento específico e destinação autorizada | Balanço de massa, concentração/identidade dos agentes, exposição, infraestrutura, responsabilidades e destino final. |
| Resíduo pós-consumo de utensílios ou embalagens | Avaliação por composição efetiva e contaminação | Não generalizar reciclagem a compósitos com melamina/formaldeído; não misturar ao circuito alimentar. |

Apresentar fluxo conceitual: **colmo → beneficiamento pré-tratamento → segregação e controle de origem → candidata limpa a biomateriais; tratamento/pós-tratamento → corrente segregada de passivo → caracterização e destinação apropriada.** Não prometer rendimento, economia ou eliminação da toxicidade.

### 4.2 Fundamento da responsabilidade ambiental

Conectar o princípio às fontes já custodiadas na frente de passivo, com localizadores, sem impor conclusões adicionais:

- Walter Liese e a responsabilidade institucional pela difusão de tecnologias de preservação: distinguir advertências sanitárias de 1980/1981 dos documentos posteriores que tratam explicitamente dos resíduos; não retroprojetar conteúdo em fontes não lidas.
- Kumar et al. (1994), manual IStructE (2025), e o trabalho de Kouyoumji/Heisel/Lopez (2022), respeitando atribuição autoral e limites de escopo. Identificar na fonte as correntes de aparas, poeira, lodos, efluentes, lixiviação e fim de vida. Não declarar que norma/manual equivale a comprovação de destinação correta.
- Araújo et al. (2025), se pertinente: examinar o inventário dos fluxos e a fronteira/unidade funcional da ACV já localizada. Não repetir percentuais sem confrontar a fonte, nem interpretar categoria LCIA como ocorrência de doença.
- Enfatizar o aspecto social da pequena unidade produtiva rural: segregação na origem, infraestrutura, treinamento, controle e responsabilidade pelo passivo. O desvio da matéria-prima limpa para usos de maior valor é hipótese propositiva de organização da cadeia, não prova econômica ou de eliminação do passivo.
- Registrar o ponto de contato com a política pública/cadeia de bambu, sem abrir frente nova nem escrever fora da gaveta.

### 4.3 PU vegetal — alternativa investigativa, não solução presumida

Retomar a agenda de estabilização/encapsulamento de resíduos contaminados com matrizes de PU vegetal exclusivamente como pesquisa correlata para finalidade **não alimentar**. Remeter à frente de passivo e à de PU vegetal; não produzir fichas dedicadas a PU dentro de BAMBU-PLASTICO.

Definir perguntas a serem encaminhadas, sem experimentação própria autorizada:

- Composição da matriz e do resíduo, agente contaminante, distribuição, fração retida/liberada, influência da interface e regime de exposição.
- Comparar controle sem encapsulamento e matriz sem resíduo; avaliar lixiviação/liberação e envelhecimento (umidade, radiação, desgaste), integridade, possibilidade de fragmentação e destino final.
- Avaliar possibilidade de transferência do passivo para o produto, para trabalhadores ou para o fim de vida. Encapsular/estabilizar não significa destruir, neutralizar ou tornar inofensivo o contaminante.
- Não denominar PU vegetal automaticamente biodegradável, compostável, atóxico ou apto ao contato alimentar. Nenhuma alegação de segurança ou de viabilidade sem dados específicos.
- Produzir como saída uma pauta de interlocução referenciada, de escopo delimitado, para o regente de passivo ambiental/PU; não escrever em suas gavetas sem autorização.

## 5. Entregáveis R2 e critério de aceite

Atualizar, com parcimônia, os artefatos existentes na gaveta:

1. Fichas R4 novas somente de fontes integrais adquiridas/lidas; correções localizadas nas existentes, se necessárias.
2. Estado da arte delimitado e mapa de evidências: trilha bibliográfica confirmada, rotas, comparação por uso de supermercado, achados contrários e capítulo de segregação/passivo. Preservar o subtítulo **Síntese Curatorial Baseada em Evidências** e os limites do estudo.
3. Agenda: perguntas prioritárias do artigo central, segurança/migração, desempenho, resíduos limpos, lacunas de escala e interlocução PU/passivo.
4. Registro/manifesto/recibo consistentes: correção do denominador, cobertura R1/R2, IDs de custódia (quando aplicável), fonte integral ou lacuna nominal. Verificar SHA-256 e integridade dos novos originais conforme A11, sem replicar lotes.
5. Índice: atualizar exclusivamente seção pertinente, links relativos válidos; sem promover candidatos a homologados.
6. Executar validações vigentes (escopo, frontmatter, inventário e build aplicáveis); declarar avisos legados separados de regressões. Verificar diff nominal, registrar mudanças de conteúdo e preservar material prévio.
7. Atualizar **PR #535**, mantendo a base empilhada do #534 enquanto não houver decisão de integração. Não criar PR duplicado sem necessidade. Se a situação dos PRs mudou, solicitar decisão de reencaminhamento. Relatar commit, diff, verificações, lacunas, estado de custódia e pendências.

### STOP

Sem merge, sem publicação no site, sem homologação automática e sem alteração das gavetas correlatas. Não inventar comprovação de leitura/custódia. A persistência das lacunas não impede a entrega delimitada, desde que documentadas em vez de omitidas. Não reexecutar verificações já válidas só para criar formulários.

## 6. Receipt conciso de retorno

```text
FRENTE=BAMBU-PLASTICO
TASK=BAMBU-PLASTICO-NANOCELULOSE-R2
PR=535
BASE=...
HEAD=...
WORKTREE=...
RESULT=PASS|PARCIAL|FAIL
R1_PRESERVADO=...
NOVAS_FONTES=...
PENDENCIAS_P0=...
DENOMINADOR_R4=...
PASS=...
NAO_MEDIDO=...
REVISAR_FAIL=...
CORRELACAO_PASSIVO=...
INTERLOCUCAO_PU=...
ARQUIVOS_ALTERADOS=...
VALIDACOES=...
CUSTODIA=...
PENDENCIAS=...
MERGE=NAO_REALIZADO
NEXT=REVISAO_HUMANA
```

**Objetivo científico:** não demonstrar que bambu substitui todo plástico. Investigar em quais aplicações e condições resíduos limpos podem assumir uma função útil de embalagem, sem transferir o passivo químico para os alimentos, o ambiente ou as comunidades produtoras.
