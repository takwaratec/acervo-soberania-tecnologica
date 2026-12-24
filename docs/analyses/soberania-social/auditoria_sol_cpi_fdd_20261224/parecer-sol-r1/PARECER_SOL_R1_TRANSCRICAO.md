---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Parecer do auditor externo (Sol) — rodada R1 do pacote Sol do relatório CPI/FDD (transcrição)"
data_revisao: 2026-12-24
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
---

**NATUREZA=transcrição do parecer recebido por mensagem — não há arquivo `.md` de origem.**

- Recebido em: 2026-12-24, colado pelo soberano no chat.
- Commit examinado (conteúdo): `981d0454e0a7ba89b0ed00dc213ad4ac086886dd`
- Head auditado (PR #501, draft): `b2340b342eef29bedf797f8c0992d29644966b18`
- Manifest ID: `SOBERANIA-SOCIAL-CPI-FDD-AUDITORIA-EXTERNA-20261224-R1`
- Veredito: **FAIL — NÃO HOMOLOGAR AINDA**

Texto recebido, sem edição (a formatação de tabelas é a da transcrição):

---

### SOL — Auditoria externa da PR #501

Frente: SOBERANIA-SOCIAL Objeto: O dinheiro carimbado e a prestação de contas: o que a CPI das ONGs mediu, e o que ainda não mede [PR #501 — Acervo Soberania Tecnológica](https://github.com/takwaratec/acervo-soberania-tecnologica/pull/501?utm_source=chatgpt.com) Manifest ID: SOBERANIA-SOCIAL-CPI-FDD-AUDITORIA-EXTERNA-20261224-R1 Commit de conteúdo: 981d0454e0a7ba89b0ed00dc213ad4ac086886dd Head auditado: b2340b342eef29bedf797f8c0992d29644966b18

### 1\. Mérito intelectual e delimitação do objeto

O relatório representa uma evolução importante da frente Soberania Social: passa da investigação das desigualdades territoriais ao exame dos mecanismos institucionais pelos quais os recursos destinados a enfrentá-las são arrecadados, administrados e aplicados.

Seu maior mérito é distinguir a falta de transparência da comprovação de desvio de recursos. São problemas diferentes, que exigem evidências diferentes.

Também considero correta a classificação como síntese crítica documental, e não como estado da arte científico de literatura. O objeto é um conjunto delimitado de documentos parlamentares, orçamentários e administrativos.

A questão central é legítima: em que medida os mecanismos institucionais asseguram que recursos destinados à reparação de direitos coletivos cumpram sua finalidade?

O rigor dessa investigação exige que o próprio dossiê não confunda autorização legal, destinação orçamentária, transferência financeira, aplicação efetiva e resultado social.

### 2\. Conferência independente da evidência quantitativa

Recalculei os valores a partir dos arquivos JSON disponibilizados no pacote, sem depender das conclusões do executor.

Fundo Amazônia — apoio contratado

### R$ 740,8 mi

26 projetos · 11 entidades

Fundo Amazônia — desembolsado

### R$ 427,9 mi

57,8% do apoio contratado

Convênios federais — pactuado

### R$ 33,6 mi

75 registros distintos

Convênios federais — liberado

### R$ 21,4 mi

63,6% do valor pactuado

Os quatro totais conferem. Não precisam ser recalculados pelo executor. Também confirmei que, entre os 75 registros de convênios examinados, nenhum apresenta situação de prestação de contas rejeitada, inadimplência ou tomada de contas especial.

Isso vale para os registros consultados, não para a totalidade das operações financeiras das entidades.

### 3\. FUROS — Achados impeditivos de homologação

As linhas abaixo correspondem ao [relatório em prosa no commit selado](https://github.com/takwaratec/acervo-soberania-tecnologica/blob/981d0454e0a7ba89b0ed00dc213ad4ac086886dd/docs/analyses/soberania-social/RELATORIO_CPI_ONGs_FDD_20261218.md?utm_source=chatgpt.com).

### F01 — ALTO · A régua da execução orçamentária do FDD

Localização: linhas 283–296 e 424–427.

O relatório calcula o percentual de empenho em relação à dotação inicial. Entretanto, a própria base disponibiliza também a dotação atualizada.

Recálculo Sol sobre FDD_execucao_orcamentaria_2019-2026.json. Consulta de 29/11/2026; exercício de 2026 incompleto.

A diferença é especialmente importante em 2025:

| Grandeza                     | Valor            |
| ---------------------------- | ---------------- |
| Dotação inicial              | R$ 616,9 milhões |
| Dotação atualizada           | R$ 323,6 milhões |
| Empenhado                    | R$ 159,0 milhões |
| Empenho / dotação inicial    | 25,8%            |
| Empenho / dotação atualizada | 49,1%            |

Os cálculos originais não estão errados. O problema é a interpretação de uma das razões como medida genérica de execução.

Pedido: declarar expressamente o denominador, apresentar ambas as razões e distinguir empenho de execução financeira.

### F02 — ALTO · R$ 7,3 bilhões de superávit não equivalem a R$ 7,3 bilhões retirados

Localização: linhas 268–281 e 403–406.

A ata do MJSP de 28/10/2025 registra superávit acumulado de R$ 7,3 bilhões. O Requerimento de Informação nº 1772/2026 registra valores destinados por duas portarias.

Superávit acumulado declarado na ata

### R$ 7,3 bilhões
Destinações do FDD indicadas no requerimento parlamentar

### R$ 180,3 milhões

Grandezas de datas e naturezas distintas. A comparação visual não demonstra que uma constitua parcela contábil da outra.

O manuscrito afirma, na linha 404, que perder R$ 7,3 bilhões de superávit para crédito significa perder política pública.

Essa perda integral não foi demonstrada.

Adicionalmente, o RIC 1772/2026 é um pedido parlamentar de informações, não uma resposta do Ministério da Fazenda nem um comprovante de transferência financeira. A bibliografia, linha 576, o identifica incorretamente como resposta oficial.

Pedido: distinguir estoque declarado, autorização normativa, valores indicados para destinação e movimentação financeira comprovada.

### F03 — ALTO · O próprio corpus contradiz a inexistência de editais

Localização: linhas 315–330, 350 e 388.

O relatório afirma que não houve chamamento de seleção de projetos entre 2021 e 2026.

Entretanto, o pacote contém:

| Documento                       | Objeto                                                                                                        |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| Edital FDD nº 1/2023 — PRONASCI | Seleção de propostas de projetos culturais, mediante termo de fomento.                                        |
| Edital FDD nº 2/2023 — NAS      | Seleção de entes públicos para implantação ou aperfeiçoamento de núcleos de atendimento aos superendividados. |

Ambos são chamamentos públicos, embora vinculados a programas específicos.

A captura de 29/11/2026 demonstra que não havia seleção em andamento naquela data. Não demonstra inexistência de chamamentos durante todo o período.

Pedido: distinguir chamamento geral, chamamento temático e ausência de seleção em andamento. O título da seção sobre o PEAC também deve respeitar essa distinção.

### F04 — ALTO · Valores contratados apresentados como recebidos

Localização: linhas 198–219.

A distinção corretamente estabelecida no início da seção desaparece na interpretação posterior.

| Entidade | Pactuado em convênios | Liberado   |
| -------- | --------------------- | ---------- |
| ISA      | R$ 18,48 mi           | R$ 9,43 mi |
| IPAM     | R$ 7,47 mi            | R$ 4,64 mi |

O texto afirma que essas entidades receberam os valores pactuados. Os registros não demonstram isso.

O mesmo problema ocorre na afirmação de que os projetos com 100% de desembolso estão concluídos. O JSON registra dois contraexemplos: Florestas de Valor, do Imaflora, e MapBiomas, do Arapyaú, classificados como contratados.

Pedido: uniformizar o sujeito e o estágio financeiro de cada cifra.

### F05 — ALTO · Contradição aritmética reproduzida da própria CPI

Localização: linhas 159–167.

A CPI afirma, na página 135, que as despesas de pessoal do ISA superaram 40% das receitas de 2022.

O cálculo com o total de receitas corrigido pela própria comissão resulta em:

\frac{27.405.316}{69.549.590}\times100
=39{,}40\%

O relatório Takwara identifica corretamente a troca das colunas de receita, mas reproduz uma conclusão percentual incompatível com essa correção.

Pedido: registrar a afirmação original da CPI e o resultado do recálculo, sem esconder a divergência.

### F06 — ALTO · A conclusão ultrapassa a evidência sobre financiamento estrangeiro

Localização: linhas 217–223 e 420–434.

O dossiê identifica financiamento estrangeiro relevante e deficiências de transparência. Não demonstra que a origem estrangeira do financiamento determine, necessariamente, a subordinação decisória de cada entidade.

Também não demonstra que todos esses recursos privados tenham a mesma vinculação jurídica dos valores arrecadados pelo FDD.

São dois regimes de financiamento distintos. A aproximação entre eles é legítima como questão de controle social, mas não constitui demonstração de um mecanismo financeiro comum.

Pedido: preservar a crítica autoral como interpretação ou hipótese, sem apresentá-la como conclusão financeira demonstrada.
### F07 — ALTO · Ausência de mecanismo localizado não prova ausência de responsabilidade

Localização: linhas 48–52 e 422–426.

O texto passa de uma constatação documental delimitada — não foi localizado determinado mecanismo no corpus — para uma conclusão sobre a inexigibilidade da obrigação no ordenamento jurídico.

O próprio material registra atuação do TCU, mecanismos de prestação de contas, decisões do CFDD e requerimentos parlamentares.

A questão é a suficiência desses instrumentos para garantir a destinação finalística, não a inexistência absoluta de controle ou de responsáveis.

Pedido: manter a conclusão dentro do alcance documental, sem antecipar um parecer jurídico que a investigação não realizou.

### 4\. Ressalvas adicionais

| ID  | Severidade | Achado                                                                                                                                                                                            |
| --- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| F08 | Média      | As receitas líquidas e as entradas de recursos do Imazon diferem em R$ 4,6 milhões. A diferença confere, mas a equivalência contábil das duas rubricas não foi demonstrada.                       |
| F09 | Média      | O manifesto Q4 atribui à TNC uma alternância de verde e vermelho entre exercícios. O manuscrito associa essa alternância ao Imazon. Conferir a categoria e a célula na imagem original da p. 129. |
| F10 | Média      | O acórdão do TCU, a decisão do TRF-3 e a referência doutrinária sobre o histórico do FDD não puderam ser conferidos integralmente no pacote. Preservar a condição de evidência indireta.          |

Não considero necessária a aquisição obrigatória de novas fontes para encerrar o relatório, desde que as afirmações sejam compatibilizadas com as fontes efetivamente disponíveis.

### 5\. O QUE ESTÁ CORRETO — Não reabrir

A conferência confirmou resultados que devem ser preservados.

* A troca dos totais das receitas do ISA em 2021 e 2022, inclusive a diferença de R$ 1,00 na soma recalculada.

* A diferença de R$ 101 mil na tabela de receitas por financiador do Imazon.

* Os números declarados pela Senacon na ata de 28/10/2025, inclusive a ressalva relativa à ADPF 944.

* Os totais dos convênios e dos desembolsos do Fundo Amazônia.

* A aprovação do parecer sobre o PL 6.047/2023 na CTFC, incluindo as alterações relativas à quarentena e à transparência.

* A declaração de interesse autoral no caso PEAC 60224 e o reconhecimento de que seu desfecho não possui comprovação independente.

A distinção entre falta de transparência e desvio comprovado constitui um princípio correto do relatório. Deve ser aplicada com a mesma consistência em suas conclusões.

### 6\. HASHES_CONFEREM

Manifesto e resposta de hashes

2/2

Objetos Git no commit de conteúdo

4/4

Cópias dos arquivos de dados

6/6

Correspondência manifesto × resposta

53/53

Os binários privados restantes não foram recalculados independentemente. A correspondência entre registros não substitui a conferência dos originais.

Recalculei o SHA-256 dos arquivos acessíveis acima. Não encontrei divergência de identidade documental.

### 7\. Resposta às seis perguntas do manifesto

| Q   | Objeto                        | Parecer                                                          |
| --- | ----------------------------- | ---------------------------------------------------------------- |
| Q1  | Bibliografia e identificação  | Parcialmente conferida, com ressalvas                            |
| Q2  | Fidelidade das citações       | Correções necessárias                                            |
| Q3  | Somas, percentuais e sujeitos | Reprovado em pontos materiais                                    |
| Q4  | Quadro de transparência       | Parcialmente verificado; cores pendentes de conferência visual   |
| Q5  | Limites e ausências           | Correções necessárias                                            |
| Q6  | Correspondência MD–HTML       | Favorável na conferência estrutural e das passagens selecionadas |

### 8\. Continuidade com a Obra Autoral Takwara

A PR #501 deve dialogar diretamente com três frentes já examinadas.

| Frente            | Continuidade                                                                               |
| ----------------- | ------------------------------------------------------------------------------------------ |
| HIS–ATHIS         | A existência de uma política pública não assegura sua execução.                            |
| Saneamento        | A disponibilidade financeira e tecnológica não assegura atendimento territorial.           |
| Passivo Ambiental | A transferência de tecnologia exige provisão de recursos e responsabilidade institucional. |

A contribuição específica deste relatório é investigar os instrumentos financeiros e institucionais necessários para que essas políticas possam sair da previsão legal e alcançar as populações destinatárias.

Essa articulação merece integrar o Almanakê Takwara, preservando a distinção entre investigação documental e posicionamento político do autor.

### 9\. Parecer final para homologação

VEREDITO — FAIL

NÃO HOMOLOGAR AINDA

Mérito intelectual e editorial: aprovado.

Fidelidade integral do conteúdo: devolvida para acatamento localizado de F01 a F07, com tratamento das ressalvas restantes.

OBSERVAÇÕES DE PROTOCOLO: não recomendo nova auditoria integral, ampliação compulsória do corpus ou criação de instrumentos adicionais. Basta corrigir as afirmações afetadas e conferir sua propagação ao HTML.

LIMITES DESTA AUDITORIA: respeitei o escopo de leitura pelo GitHub. Examinei o manuscrito, a estrutura do HTML, os documentos e extratos pertinentes, os dados financeiros e os instrumentos selados. Não examinei visualmente o quadro original da CPI, não confirmei integralmente todas as referências bibliográficas, não verifiquei diretamente os binários privados e não localizei o parecer Teco R3 no caminho consultado. Não realizei parecer jurídico nem alterei arquivos.

A tese merece ser preservada. O dossiê será mais sólido quando sua crítica ao funcionamento das instituições estiver rigorosamente submetida à mesma exigência de prestação de contas que dirige às instituições investigadas.

A homologação definitiva permanece ato do soberano.
