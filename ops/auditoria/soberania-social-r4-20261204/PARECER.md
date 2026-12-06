ACHADO 1
OBJETO   = `HASHES.json`; `material/CONTROLE_NEGATIVO.json`; `material/FURTADO-1959.json`
TRECHO   = Controle: “episódio da expansão comercial da Europa” em l.377; nos negativos, o extrato traz “coeficiente de importações” em l.3091, “300 mil pessoas” em l.3095, “5% ad valorem” em l.3835, “equipamentos importados” em l.1829 e “37.200 habitantes” em l.1070.
MEDICAO  = Recalculei os 15 SHA256 do manifesto: todos conferem. Testei os cinco controles contra o texto normalizado da linha indicada: todos foram rejeitados como citações inexistentes. O script `controle_negativo.py` apenas imprime contexto; a rejeição foi feita separadamente por comparação textual.
CENARIO  = Se uma dessas cinco citações inventadas fosse aceita, a medição do Furtado não seria confiável. Não foram aceitas; esse controle passou.
GRAVIDADE= NOTA

ACHADO 2
OBJETO   = `material/DIFF_rousseau-1762-contrato-social.patch`
TRECHO   = “o pacto [...] proíbe ao Soberano onerar um súdito mais que outro (l.236)” → “outro (l.290)”.
MEDICAO  = O diff registra uma troca explícita de âncora, l.236 por l.290. Também altera várias citações de `cf. l.` para `l.`. Sem extrato do Rousseau, não posso verificar qual linha sustenta a passagem nem validar os totais declarados.
CENARIO  = Tratar a versão de 04/12 como superconjunto sem ressalvas esconde ao menos uma âncora removida e outra acrescentada. A afirmação de que não houve troca de número de linha é contradita pelo diff.
GRAVIDADE= CORRIGIR

ACHADO 3
OBJETO   = `material/DIFF_ipea-atlas-violencia-2024.patch`
TRECHO   = “Também foi ele que apontou `p. 144` num documento de 80 páginas” → “Também foi ele que apontou a página 144 num documento de 80 páginas”. O diff também remove uma ocorrência de “(p. 40)” e uma de “(p. 20)”.
MEDICAO  = A correção de prosa alegada está no diff. As duas ocorrências removidas aparecem redundantes com “em p.40” no mesmo parágrafo e com `[p.20, p.22]` adiante. Não encontrei remoção de referência a página sem outra referência equivalente no trecho alterado.
CENARIO  = O diff sustenta que a versão de 04/12 corrige a frase e não mostra perda inequívoca de uma página-fonte única. Porém, sem o extrato do Atlas, não comprova que p.144 não existe no documento, que a frase era um falso positivo, nem que as citações remanescentes correspondem às páginas.
GRAVIDADE= NOTA

ACHADO 4
OBJETO   = `material/DIFF_furtado-1959-formacao-economica-do-brasil.patch`; `material/FURTADO-1959.json`
TRECHO   = `main`: l.376 “A ocupação econômica das terras americanas constitui um”; l.377 “episódio da expansão comercial da Europa. Não se trata de”; l.378 “deslocamentos de população provocados por pressão demográfica”. Versão 04/12: l.489 “podiam comportá-los. Demais, era fácil imaginar os enormes custos”; l.490 “que não teria de enfrentar uma empresa agrícola nas distantes”; l.491 “terras da América.É fato universalmente conhecido que aos”.
MEDICAO  = Conferi por exposição 15 âncoras de cada lado no extrato, incluindo a passagem citada como exemplo, linhas próximas em sequência, intervalos que atravessam conteúdo e citações compostas. Os trechos acima são a transcrição literal do bloco apontado. Na passagem de abertura, as linhas de 04/12 não contêm a afirmação que a ficha lhes atribui; a `main` a encontra em l.376–378.
CENARIO  = Publicar a versão de 04/12 atribui uma afirmação sobre expansão comercial a linhas sobre custos e terras na América. A amostra confirma o erro central alegado; ela não refaz, por si só, a comparação quantitativa de 225 parágrafos nem valida os escores 0,109 e 0,000 ou a contagem de 1.286 citações.
GRAVIDADE= BLOQUEIA

ACHADO 5
OBJETO   = `material/DIFF_furtado-1959-formacao-economica-do-brasil.patch`
TRECHO   = O diff troca, no argumento de abertura, “constitui um episódio da expansão comercial da Europa” `(cf. l. 376)` por `(l. 489)`; “pressão demográfica” `(cf. l. 378)` por `(l. 491)`. Mais adiante, a versão nova aponta a sequência `(l. 495)`, `(l. 497)`, `(l. 500)`, `(l. 504)` e `(l. 507)` para esse argumento.
MEDICAO  = Conferi os blocos citados contra o extrato, não só a numeração impressa na ficha. A troca inicial falha diretamente: l.489–491 é outro trecho. Não apliquei nem confirmei independentemente uma métrica global de similaridade dos 225 parágrafos.
CENARIO  = Declarar que a `main` é “corpo correto” com base num escore não reproduzido aqui excederia a evidência desta amostra. A amostra sustenta que 04/12 está errada nesses casos e que a `main` é melhor nesses pontos; não demonstra que todas as citações da `main` estejam corretas.
GRAVIDADE= CORRIGIR

ACHADO 6
OBJETO   = `material/DIFF_furtado-1959-formacao-economica-do-brasil.patch`
TRECHO   = O front matter acrescenta `regime_de_custodia: pagina-de-original`, `ancoras_verificadas: 284` e uma nota de localização por “casamento de 60+ caracteres normalizados”. O brief descreve a publicação como `regime_de_custodia: linha-de-extrato`.
MEDICAO  = O diff fornecido não contém o regime `linha-de-extrato`; o regime efetivamente mostrado é `pagina-de-original`. O corpo muda `cf. l. N` para `l. N` em muitas passagens. Não consigo inspecionar o front matter final da PR separadamente com os objetos fornecidos.
CENARIO  = Se o corpo publicado usar linhas do extrato, mas declarar custódia por página do original, o leitor recebe dois critérios de localização diferentes. A alegação sobre o regime final da PR não pode ser confirmada por este diff.
GRAVIDADE= CORRIGIR

ACHADO 7
OBJETO   = `material/DIFF_furtado-1959-formacao-economica-do-brasil.patch`
TRECHO   = `ancoras_verificadas: 284`; `arquivo_sha256: "9b616675c8a013a5"`.
MEDICAO  = O campo informa 284 âncoras verificadas, sem indicar no próprio campo ou trecho mostrado que seja uma amostra de 1.286 citações. O SHA tem 16 caracteres hexadecimais, não 64, e não declara truncamento.
CENARIO  = O leitor pode interpretar 284 como cobertura total ou como cobertura de todas as citações relevantes. E não consegue verificar `arquivo_sha256` como SHA-256 completo a partir do valor publicado.
GRAVIDADE= CORRIGIR

ACHADO 8
OBJETO   = `material/portao_custodia_e_citacao.py`; `material/SAIDA_REFERENCIA_PORTAO.txt`
TRECHO   = A saída de referência declara “fichas do eixo medidas: 204” e `PASS`. O instrumento aponta como evidência `PROVA_CITACOES.json` e `CUSTODIA_E_CITACAO_EIXO.json`; ambos não estão em `material/`.
MEDICAO  = Executei o instrumento no diretório fornecido: parou com `FileNotFoundError` para `CUSTODIA_E_CITACAO_EIXO.json`. Pela leitura do código, citações em regime `LINHA_DE_EXTRATO` são contadas sem comparar o texto ao extrato; a verificação por token é aplicada às páginas de `PAGINA_DE_ORIGINAL`. A saída de referência não pôde ser reproduzida.
CENARIO  = O `PASS` demonstra o resultado de uma execução com dependências e estrutura externas aos objetos entregues; não demonstra correspondência textual das citações por linha do Furtado. Lê-lo como aprovação de todas as citações dá ao instrumento alcance que o código não tem.
GRAVIDADE= BLOQUEIA

ACHADO 9
OBJETO   = `material/ARQUIVOS_DA_PR.txt`
TRECHO   = `R058 docs/analyses/reforma-agraria-agrofloresta/siliprandi-2011-mulheres-agroecologia-resumo-rbagroecologia.md docs/analyses/reforma-agraria-agrofloresta/siliprandi-2009-mulheres-agroecologia-resumo-rbagroecologia.md`
MEDICAO  = A lista registra o rename e o novo caminho usa o ano 2009. Não foram fornecidos os diffs de `mkdocs.yml` nem de `INVENTARIO_ACERVO.json` para procurar referências residuais ao slug 2011.
CENARIO  = Se navegação ou inventário ainda apontarem para o caminho antigo, links podem quebrar ou o registro pode ficar duplicado. Não é possível concluir pelo status de rename que essas referências foram corrigidas.
GRAVIDADE= CORRIGIR

ACHADO 10
OBJETO   = `material/ARQUIVOS_DA_PR.txt`
TRECHO   = A lista contém alterações em `docs/analyses/arquitetura-vernacular/…`, `docs/analyses/bioeconomia-amazonica/…`, `docs/analyses/avaliacao-pos-ocupacao/…` e outras gavetas além de `docs/analyses/soberania-social/`.
MEDICAO  = Conferência dos caminhos e status na lista: há arquivos alterados fora da gaveta SOBERANIA-SOCIAL; o material não demonstra por que cada alteração transversal é necessária para a PR.
CENARIO  = Merge da PR pode publicar alterações de outras frentes junto com o eixo auditado, ampliando o impacto e dificultando atribuir revisão e regressões ao escopo pretendido.
GRAVIDADE= CORRIGIR

A1_ROUSSEAU = CONTRADITO (o diff troca ao menos l.236 por l.290; o extrato ausente impede validar a linha correta)
A2_IPEA     = NAO_VERIFICAVEL (a correção e as alterações de citação aparecem no diff; sem o extrato não se confirma a veracidade nem a canonicidade)
A3_FURTADO  = NAO_VERIFICAVEL (a amostra confirma erro da versão de 04/12 e vantagem da main nesses pontos; não reproduzi a comparação global nem conferi o corpo final publicado)
SOBERANIA_COVERAGE = 15 citações conferidas de 1.286 possíveis em cada versão, por amostragem dirigida; o denominador é o informado no brief, não recalculado
VEREDITO    = FAIL
NAO_PUDE_VER= comparação quantitativa dos 225 parágrafos e dos escores alegados; confirmação da canonicidade integral da main; verificação do corpo final da PR linha a linha; conteúdo-fonte de Rousseau e Ipea; reprodução do portão sem os JSONs de dependência; referências ao slug antigo nos diffs de mkdocs.yml e INVENTARIO_ACERVO.json; governança central e local, ausentes dos objetos entregues.