---
schema: ACERVO_GAVETA_R1
tipo_documental: indice
titulo: "Bambu tratamento sintético/químico: preservação, resíduo e contaminação"
gaveta: bambu-tratamento
frente: BAMBU-TRATAMENTO
estado_documental: em-revisao-documental
versao: 3
data_revisao: 2026-12-12
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
objeto: "tratamento e preservacao de bambu por elemento quimico ativo, com o residuo pos-tratamento como problema proprio"
herda: ["BORO (absorvida em 2026-11-28)", "COBRE (absorvida em 2026-11-28)", "gaveta bambu-tratamento (cisao de 2026-12-08)"]
declaracao_ia: "indice escrito com assistencia de IA a partir de medicao do proprio acervo; conferencia humana pendente"
---

# Bambu tratamento

Esta gaveta reúne o que se sabe sobre preservar bambu e sobre o que sobra depois. O recorte é por
elemento químico ativo do preservante, e não por produto comercial, porque o mesmo sal aparece em
três marcas e o mesmo resíduo aparece em quatro rotas de descarte.

Ela nasceu em duas etapas. Em 28 de novembro de 2026 a gaveta absorveu as frentes BORO e COBRE. Em 8 de dezembro de 2026 a gaveta foi retirada do escopo da BAMBU-SCIENCE e passou a
ser frente própria, com escopo próprio. Nenhum arquivo foi apagado em nenhuma das duas etapas.

Em 12 de dezembro de 2026 ela deixou de ser a única gaveta de tratamento: a decisão de 26/11/2026 (Onda 4 do
plano da frente) partiu o tratamento em duas, por **origem do agente**. As quatro fichas de pirolenhoso, vinagre
pirolisado e bi-óleo foram para [`bambu-tratamento-sustentavel`](../bambu-tratamento-sustentavel/README.md), com
hash conferido; esta gaveta fica com o tratamento **sintético/químico** — preservante industrial, boro, cobre,
termorretificação com aditivo — e com as normas, os limites regulatórios e o resíduo. A partição não homologa
nada e não apagou arquivo: o registro do movimento está em
[`RENOMEACAO_2026-12-12.json`](../bambu-tratamento-sustentavel/RENOMEACAO_2026-12-12.json).

## O estado da arte, e é aqui que se começa

[`estado-da-arte-tratamento-bambu.md`](estado-da-arte-tratamento-bambu.md) é a peça da gaveta: quase
dez mil palavras em sete partes, 130 citações com autor, ano e localização declarada, e 43 obras na
bibliografia. A tese é que a escolha do tratamento se faz pelo uso — exposição, retenção efetiva,
perda de eficácia por lixiviação e destino do resíduo, medidos em conjunto — e não pela preferência
por produto. A peça sustenta isso com o que os ensaios medem, não com o que os manuais recomendam,
e **não** conclui que tratamento químico nunca se justifica: conclui que hoje se decide sem o número
que fecharia a conta. A Parte 7 é glossário para leitor
leigo: elementos e produtos, a conta que traduz concentração em consequência, as normas, as siglas e
o que ficou fora por falta de fonte.

[`PREVIA_estado-da-arte-tratamento.html`](PREVIA_estado-da-arte-tratamento.html) é a mesma peça em
leitura editorial, gerada por [`gerar_previa_tratamento.py`](gerar_previa_tratamento.py), que roda
catorze verificações e recusa dez defeitos injetados no auto-teste. A prévia é reproduzível: o
arquivo versionado é byte a byte o que o gerador produz a partir da peça.

[`LEITURA_tratamento-bambu-peca-e-apendices.html`](LEITURA_tratamento-bambu-peca-e-apendices.html) é a
leitura pública: a peça e os três apêndices, em edição de leitura para leitor não especialista, num único
arquivo navegável, 81 seções. O texto vem dos quatro `LEITURA_*.md` derivados — sem nota de governança,
sem bastidor de produção, sem declaração de auditoria; sem travessão e sem o léxico interno. Gerada por
[`gerar_leitura_com_apendices.py`](gerar_leitura_com_apendices.py), que reusa o casco e o conversor da
prévia e roda onze verificações, entre elas a varredura do léxico proibido no texto publicado.
O registro auditado continua nos arquivos originais (`estado-da-arte-tratamento-bambu.md` v12 e os três
apêndices); a edição de leitura é derivada deles, e não os substitui.

[`PACOTE_AUDITORIA_SOL_v5.md`](PACOTE_AUDITORIA_SOL_v5.md) é o instrumento de auditoria externa. Traz
a que perguntas o auditor responde, os hashes do objeto, os quatro comandos de reprodução, a tabela
de custódia e — o que interessa mais — a lista dos quatro pontos frágeis que a própria frente declara
para serem atacados primeiro.

## O que existe hoje, medido

Medição de 14 de dezembro de 2026, sobre esta gaveta. Números anteriores a esta data descrevem outra
gaveta, e não devem ser usados.

- **149 arquivos** versionados nesta gaveta, este índice e o verificador incluídos: 72 fichas, a peça,
  a prévia, o gerador, o pacote de auditoria, os apêndices (cadeia e risco; acabamentos) e o documento das
  camadas 3 e 4 do IPBC, o plano, o parecer do Teco, o acatamento do Sol, a nota de creosoto e os manifestos.
- **72 fichas** contadas por `tipo_documental`, que é o critério correto: 48 `ficha-academica`,
  18 `norma-ou-regulamento` e 6 `ficha-tecnica-de-produto` (as três de acabamento — Osmocolor, Cetol e
  Sayermar — entraram em 14/12/2026). Das 21 que estão em `fichas-normas/`,
  18 são fichas de norma e 2 são as fontes de cadeia mineral (o resumo do USGS e a inspeção de Qaidam).
  O critério é o campo, não o nome do arquivo: a ficha de Liese se chama
  `liese-1986-preservation-bamboo-service.md`, não começa com `ficha-`, e é ficha acadêmica.
- Somando as gavetas `bambu-tratamento`, `boro` e `cobre`: **224 arquivos `.md`**, medidos por
  `tipo_documental` em 15/12/2026 — 56 `ficha-academica`, 58 `instrumento-de-pesquisa`,
  34 `norma-ou-regulamento`, 20 `fonte-primaria-privada`, 22 `sintese-critica`, 12 `ficha-tecnica-de-produto`,
  6 `manual-tecnico`, 3 `indice`, e os demais distribuídos em sete tipos com uma ou duas ocorrências cada
  (2 sem front matter). A medição de 09/12 declarava 204 arquivos e uma quebra por categoria que **não
  conferia** com a contagem por campo: fica substituída por esta, que é a que o verificador mede.

Contar ficha por pasta superestima, e por isso a contagem é por `tipo_documental`. Os números desta seção não são digitados à mão: [`conferir_numeros_readme.py`](conferir_numeros_readme.py) mede a árvore e compara com o texto, e sai vermelho quando divergem. Rode `python3 docs/analyses/bambu-tratamento/conferir_numeros_readme.py` antes de confiar em qualquer contagem deste índice. As contas da seção 7.2 da peça têm verificador próprio, [`conferir_contas_72.py`](conferir_contas_72.py), que recalcula as seis contas a partir das premissas impressas e recusa qualquer número que não saia delas. O diretório
`boro/fichas` tem 22 arquivos `.md`, e apenas 7 são ficha acadêmica; o resto é norma, manual,
instrumento ou fonte primária.

## As vinte e uma fontes normativas e oficiais fichadas

Cada uma declara o que a norma mede, quando foi criada, para que serve e o que não resolve. Oito têm
o texto integral custodiado e lido; a NBR 16143 está pelo resumo público, porque a aquisição por via
monetária está suspensa nesta pesquisa, e isso está escrito na ficha; o registro do Ibama e a inspeção
a Qaidam entram pela página oficial de serviço.

- **Água:** [Conama 357/2005](fichas-normas/ficha-conama-357-2005-classificacao-aguas.md), com a
  advertência de que a coluna de lançamento dela foi revogada; [Conama 430/2011](fichas-normas/ficha-conama-430-2011-lancamento-efluentes.md),
  que é a régua vigente de descarga.
- **Solo e resíduo:** [Conama 420/2009](fichas-normas/ficha-conama-420-2009-valores-solo.md) e
  [NBR 10004:2004](fichas-normas/ficha-nbr-10004-2004-classificacao-residuos.md), esta última com a
  proveniência declarada: as cópias são de repositórios institucionais, não da ABNT.
- **Produto químico:** [Lei 10.357/2001](fichas-normas/ficha-lei-10357-2001-controle-produtos-quimicos.md),
  [Decreto 4.262/2002](fichas-normas/ficha-decreto-4262-2002-regulamento-produtos-quimicos.md) e a
  [Portaria MJSP 204/2022](fichas-normas/ficha-mjsp-204-2022-lista-produtos-controlados.md).
- **Preservante de madeira:** [PI 292/1989](fichas-normas/ficha-pi-292-1989-registro-preservativos.md),
  [IN Ibama 5/1992](fichas-normas/ficha-in-ibama-5-1992-procedimentos-registro.md) e o
  [registro de preservativo no Ibama](fichas-normas/ficha-ibama-registro-preservativo-madeira.md).
- **Normas técnicas e categorias de uso:** [NBR 16143:2024](fichas-normas/ficha-nbr-16143-2024-categorias-de-uso.md).
- **Cadeia mineral e estatística oficial:** [USGS MCS 2026, boro](fichas-normas/ficha-usgs-2026-boron-commodity-summary.md),
  a [inspeção aos salares de Qaidam](fichas-normas/ficha-mee-2023-qaidam-salares-inspecao.md) e o
  [Sumário Mineral 2026 da ANM, cobre](fichas-normas/ficha-anm-2026-sumario-mineral-cobre.md).

## Os cinco elementos, e o que cada um já tem

Contagem de fichas desta gaveta em que o elemento aparece no texto. É medida de menção, não de
profundidade, e serve para o leitor saber onde procurar.

**Cobre.** 43 fichas. Entra como sulfato, como cobre-arsênio e como cobre-cromo. É onde está a maior
massa de pesquisa brasileira, inclusive a série S11 de custódia e leitura.

**Boro.** 38 fichas. É o preservante mais usado em colmo sob cobertura, e o próprio Liese escreveu (texto sem data declarada) por quê: contato com água ou solo induz lixiviação. Tem a base mais densa da gaveta, e é o
elemento com a correção de enquadramento mais importante desta rodada: a produção mundial dominante é
mineral, e quem apresenta total mundial de boro soma minério com óxido.

**Cromo.** 19 fichas, quase sempre acompanhando o cobre no CCB. Não há ficha dedicada ao cromo como
objeto próprio, e isso continua verdade.

**Arsênio.** 15 fichas. O CCA é o preservante mais regulado do mundo, e o resíduo de CCA é passivo
ambiental. O acervo trata o elemento dentro do composto, sem separar o arseniato do arsênio de origem
natural.

**Creosoto.** 11 fichas citam o produto, e a resposta curta está em
[`NOTA_CREOSOTO_E_EUCALIPTO.md`](NOTA_CREOSOTO_E_EUCALIPTO.md): existe no corpus como recomendação de
manual, não como achado de ensaio. A menção mais concreta é a do manual do NMBA (2006), com tabela de
retenção por categoria de uso. Contar a palavra sem ler a frase transformaria quatro obras de pirólise
em quatro fontes de preservante, e a nota mostra o cálculo.

## O que esta gaveta não sabe

Nomeado, porque gaveta que esconde lacuna não é mais confiável, é menos.

- **Portaria Normativa Ibama 151/1997** em texto integral: o endereço oficial responde **403** a
  acesso automatizado, e a cópia do SNIF responde 503. Isso descreve o obstáculo no caminho
  automatizado, e **não** que o ato esteja indisponível — a distinção importa e está registrada em
  [`RODADA_C_ATOS.md`](RODADA_C_ATOS.md). Existem cópias de terceiros em circulação, não oficiais e
  de fidelidade não conferida.
- **NBR 16143:2024** pelo resumo público, por decisão de método, e a ficha diz isso no corpo.
- **Percentual brasileiro na produção mundial de cobre**: resolvido nesta rodada pelo Sumário
  Mineral 2026 da ANM, com 2,0% do total mundial em 2025 e 454 mil toneladas contidas. A pendência
  que existia caiu, e a mesma fonte corrigiu o percentual do Peru.
- **Varredura de corpo inteiro dos 92 objetos do lote do Drive**: não foi feita. O que existe é a
  leitura das 75 obras custodiadas e a nota de creosoto.
- **Fonte de ensaio sobre creosoto em bambu**: não existe no corpus custodiado. A ausência de fonte
  continua sendo ausência, e a nota não a disfarça.

## O limite deste índice

Ele descreve o que está catalogado, não o que foi lido. Ficha em `em-revisao-documental` não é ficha
homologada, e **nenhuma das fichas desta gaveta passou por homologação**. Hash não é homologação, e
parecer de auditor não é homologação. Nenhuma conclusão sobre eficácia de preservante, segurança de
aplicação ou legalidade de descarte pode ser tirada deste índice.
