FURO_1 = RESOLVIDO
EVIDENCIA = HASHES.json: 23 valores recalculados; todos conferem. material/CONTROLE_NEGATIVO.json: cinco controles preservados.

FURO_2 = PARCIAL
EVIDENCIA = ACATAMENTO.md:31–32 corrige a descrição da PR, mas BRIEF.md:48–50 ainda afirma que 04/12 é “superconjunto”. Não recebi o extrato de Rousseau.

FURO_3 = RESOLVIDO
EVIDENCIA = ACATAMENTO.md:36–39 declara que a canonicidade do IPEA se apoia em medição do autor, não reproduzida pelo auditor.

FURO_4 = RESOLVIDO
EVIDENCIA = material/PUBLICADO_furtado-1959-formacao-economica-do-brasil.md:224 ancora a abertura em l.376 e l.378; o diff mostra que l.489–491 pertencia à versão de 04/12.

FURO_5 = PARCIAL
EVIDENCIA = ACATAMENTO.md:53–61 declara a medida literal, os resultados e o falso positivo por aspas compostas ou tradução. Porém, o código entregue não implementa essa medida: material/portao_custodia_e_citacao.py:69–74 só confere a forma `l. N`.

FURO_6 = RESOLVIDO
EVIDENCIA = material/PUBLICADO_furtado-1959-formacao-economica-do-brasil.md:11, 22, 28–32 declara `custodia-parcial`, 10 âncoras verificadas e as linhas não custodiadas; os campos são compatíveis.

FURO_7 = PARCIAL
EVIDENCIA = As fichas Rousseau e IPEA têm SHA-256 de 64 caracteres e `nota_sha` declara o truncamento anterior. Mas material/PUBLICADO_rousseau-1762-contrato-social.md:34 não diz que as 3 âncoras são amostra, apesar de ACATAMENTO.md:80–82 afirmar que a nota foi incluída.

FURO_8 = NAO_RESOLVIDO (FAIL-OPEN)
EVIDENCIA = material/portao_custodia_e_citacao.py:24–28, 69–74 não carrega `arquivo_extracao`, não valida linhas no extrato nem consulta `linhas_nao_custodiadas`; aceita citações de linha pela forma e contagem. `SAIDA_N1_CANONICA.txt` registra PASS, embora `SAIDA_N3_SEM_DECLARACAO.txt` registre 1.150 linhas fora do extrato. A declaração de uma faixa pode, portanto, liberar referências sem comprovar seu conteúdo.

FURO_9 = RESOLVIDO
EVIDENCIA = material/DIFF_mkdocs.patch:8–10 e material/DIFF_inventario.patch:9–10 mostram o slug 2011 removido e substituído pelo 2009; as ocorrências antigas estão apenas nas linhas removidas.

FURO_10 = PARCIAL
EVIDENCIA = ACATAMENTO.md:121–129 declara as 12 gavetas, a regra de recorte e a dívida de 121/158 arquivos sem `frente:`. Contudo, o citado `ESCOPO_DA_PR.md` não está no pacote.

ACHADOS_NOVOS = 0
VEREDITO_CONFERENCIA = FAIL
NAO_PUDE_VER = Extratos e PDFs de Rousseau e IPEA; a versão atual do corpo da PR; `ESCOPO_DA_PR.md`; arquivos de governança exigidos que não vieram no pacote.