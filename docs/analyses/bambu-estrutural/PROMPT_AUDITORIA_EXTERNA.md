---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
data_revisao: 2026-12-03
responsavel_curadoria: Fabio Takwara
titulo: "Auditoria externa do artigo didático — gaveta bambu-estrutural"
autor: Fabio Takwara
resumo: "Instrumento de auditoria independente do artigo didático de bambu estrutural: conferência de citação e página, condições de homologação do corpus de 36 fichas, finalidade da peça e suficiência para o artigo científico do Zenodo, com a tabela de custódia das 33 fontes em PDF."
---

# Auditoria externa do artigo didático — gaveta bambu-estrutural

## O que eu peço

Auditoria independente de um artigo de divulgação científica sobre construção com bambu estrutural, e do acervo
de fichas em que ele se apoia. O objeto principal é um texto em português, escrito por um autor não acadêmico,
que se propõe a dizer **o que a medição sustenta e o que ninguém mediu ainda** — e que só entra em circulação se
um terceiro conseguir refazer as contas.

O que se pede não é elogio nem parecer de estilo. É:

1. **Conferência de citação** — cada afirmação numérica do artigo traz uma ficha e uma página. A página contém
   aquela afirmação? O número citado é o número da fonte?
2. **Conferência do corpus** — as 36 fichas em que o artigo se apoia estão em condições de ser homologadas? O que
   falta nelas para isso?
3. **Conferência de finalidade** — a peça faz o que diz fazer? É divulgação com lastro, ou virou outra coisa?
4. **Recomendação de próximo passo** — se e somente se as três anteriores passarem, o material é matéria-prima
   suficiente para um artigo científico depositado no Zenodo, com as citações dos links do material homologado?

Veredito esperado em cada um dos quatro, com o motivo. "Aprovado com ressalvas" é resposta aceitável; "parece bom"
não é.

---

## 1. Onde está o material

**Texto para auditoria (público, sem login):**

`https://takwaratec.github.io/acervo-soberania-tecnologica/analyses/bambu-estrutural/artigo-didatico-bambu-estrutural/`

Fonte em Markdown, no repositório público `takwaratec/acervo-soberania-tecnologica`, branch `main`:

- `docs/analyses/bambu-estrutural/artigo-didatico-bambu-estrutural.md` — o artigo (cerca de 7.700 palavras de corpo, sem a bibliografia)
- `docs/analyses/bambu-estrutural/REGISTRO_CONFERENCIA_artigo-didatico-bambu-estrutural.json` — o registro de
  conferência: 36 fichas, 107 citações de página, 105 resolvidas, 2 em exceção declarada, e o relatório ficha por
  ficha com páginas citadas e páginas encontradas
- `docs/analyses/bambu-estrutural/ESTADO_DA_ARTE_ESTRUTURAL_V5.md` — o estado da arte em prosa, de onde o artigo
  deriva; é também onde estão os **defeitos herdados** que a auditoria deve encontrar (ver §4)
- `docs/analyses/bambu-estrutural/INVENTARIO_CUSTODIA_BAMBU_20261126.md` — o inventário de custódia, com a
  distinção explícita entre número reproduzível no clone e número `[EXTERNO]`
- `docs/analyses/bambu-estrutural/<slug>.md` — as 36 fichas citadas, uma por arquivo, nome igual ao `slug` usado
  no artigo
- `docs/analyses/bambu-estrutural/conferencia/MANIFESTO_SHA256.txt` — sha256 dos artefatos da conferência

**Fontes primárias (PDFs) — custodiadas no Google Drive, não no repositório:**

As 33 fontes em PDF estão em `_privado/` no disco do autor, espelhadas no Drive. Acesso: pasta compartilhada com
sua conta, em modo leitura. **O caminho relativo de cada fonte, o tamanho em bytes e o sha256 estão na tabela do
§5.** O pacote é composto por 20 diretórios, cerca de 301 MB no total.

Duas ressalvas de acesso, declaradas de antemão para não virarem achado:

- Os PDFs **não** estão no repositório público, e nem podem estar: são obras de terceiros (teses, artigos de
  editor, normas). A custódia privada com hash é o que permite conferir sem redistribuir.
- Dois lotes de backup no Drive estão cifrados (`.age`). A auditoria **não precisa deles**: tudo o que o artigo
  cita tem PDF aberto no pacote acima. Se algo faltar, isso é achado, e o registro está no §6.

---

## 2. O que é a peça, e o que ela não é

**Finalidade declarada pelo autor:** artigo didático de divulgação, para ser lido por engenheiro civil e por
leitor instruído sem formação em madeira ou bambu. Não é manual de cálculo, não é norma, não é homologação, não
substitui projeto com responsabilidade técnica. O texto declara isso em três lugares, e a declaração é parte do
objeto auditado: se o corpo do texto prometer mais do que a declaração permite, é achado.

**Finalidade prática declarada:** o autor pretende submeter a peça (a) à conferência de um engenheiro civil
ligado a uma indústria de polímeros vegetais, (b) à Rede Brasileira de Bambu como contribuição voluntária, e
(c) usar o material como base de um artigo científico a ser depositado no Zenodo, em português, inglês e espanhol.
O item (c) é o que depende do seu veredito.

**Natureza e limites que o próprio texto declara, e que não devem ser tratados como falha:**

- a redação foi assistida por inteligência artificial, declarado no artigo e no rodapé de cada HTML;
- toda a pesquisa partiu de **fontes públicas**; não houve acesso a artigo sob paywall. Dois casos de paywall
  estão nomeados e marcados (`Vengala e Rao 2020`; `Zhu e Lv 2012`), lidos apenas em resumo;
- é trabalho voluntário e espontâneo, sem financiamento, e o autor se declara autodidata, sem credencial
  acadêmica e sem vínculo institucional;
- o texto está em primeira pessoa onde expressa escolha e juízo, e em terceira onde relata o que a fonte mediu.

Se você considerar que algum desses limites deveria ter sido declarado de outro jeito, ou que a declaração
existe mas não é cumprida no corpo, **isso é exatamente o que se quer saber.**

---

## 3. O que conferir, em ordem, com o critério de aceite

### 3.1 Citações e páginas

O artigo usa a convenção `` `slug-da-ficha` (p. N) `` no corpo. Para cada uma:

- a página N existe na fonte?
- o conteúdo da página N sustenta a afirmação feita, e **com aquele número**?
- quando o artigo diz "p. 249; PDF p. 6", as duas numerações se referem ao mesmo trecho?

O registro de conferência já fez a parte mecânica: das 107 citações, 105 têm a página presente no corpo da ficha.
**O registro mede presença de número, não fidelidade de afirmação.** Essa segunda parte está aberta e é sua.

Critério de aceite: nenhuma citação que afirme número sem que a página sustente. Divergência de arredondamento
não é erro; atribuição de número a espécie, ensaio ou condição diferente da que a fonte declara **é** erro grave,
e há precedente registrado disso no próprio corpus (§4).

### 3.2 O corpus — condições de homologação

O que verificar em cada uma das 36 fichas:

- o `pacote_fonte_privado` / `fonte_lida` resolve para o PDF da tabela do §5, e o sha256 declarado confere?
  (Conferido pelo autor em 2026-12-03: 33 de 33 PDFs presentes, hash idêntico. Refaça ao menos 5, escolhidos por
  você.)
- a ficha separa o que a fonte **mede** do que a fonte **conclui** e do que o autor **interpreta**?
- a ficha declara as condições de ensaio (espécie, teor de umidade, geometria, número de corpos de prova,
  norma seguida) suficientes para que outro leitor não confunda o resultado com outro ensaio?
- a ficha declara o que **não** mediu?

Critério de aceite: uma ficha está em condição de homologação quando um terceiro consegue, só com ela e o PDF,
refazer a conta e chegar ao mesmo número com a mesma condição. Ficha que exige conhecer a árvore de diretórios do
autor para achar a fonte não está homologável, mesmo que esteja correta.

### 3.3 Finalidade da peça

Três perguntas, e a resposta pode ser "não" em qualquer uma:

1. O artigo **informa** o leitor leigo sem enganá-lo? Onde ele usa linguagem de divulgação, o número que sobra
   ainda é verdadeiro?
2. O artigo **declara o que não sabe** com a mesma clareza com que declara o que sabe? Há trecho em que a
   ausência de dado é suavizada em prosa?
3. O artigo é legível para o público que declara — engenheiro civil e leitor instruído? Termo técnico aparece
   explicado na primeira aparição, ou o texto pressupõe formação que declara não pressupor?

### 3.4 Próximo passo — Zenodo

Só depois de 3.1 a 3.3. A pergunta é: **este material, aprovado, é base suficiente para um artigo científico em
três idiomas, com citação dos links do material publicado na homologação?**

O que isso exige, e o que a peça atual ainda não é:

- formatação de periódico (resumo, palavras-chave, introdução, método, resultados, discussão, conclusão,
  referências);
- referências em ABNT NBR 6023 ou no padrão do periódico, com DOI onde houver;
- uma camada de revisão por idioma, porque tradução de número é onde erro entra sem aparecer.

Diga se a base sustenta isso, e o que falta. Se a resposta for "sustenta com estas condições", liste as condições.

---

## 4. Defeitos que o autor já conhece, e que a auditoria deve confirmar ou contestar

Declarados aqui de propósito. Um auditor que os encontra sozinho confirma que a declaração era honesta; um
auditor que os encontra e vê que **não** estavam declarados teria achado algo pior.

1. **Parágrafo da umidade sem âncora, na v5.** `ESTADO_DA_ARTE_ESTRUTURAL_V5.md` atribui a
   Gutiérrez-González (2014) quedas de 20,5%, 28,4% e 41,5% no módulo de elasticidade. A ficha mede **resistência
   à tração paralela**, não módulo, e a conclusão dela é outra: entre 12% e 19% de umidade a resistência
   praticamente não varia. O artigo novo já corrigiu; **a v5 não**. Quem citar a v5 herda o número errado.
2. **Erro de espécie em `estado-da-arte.md` (2026-08-21).** Atribui 226,28 MPa a *Guadua angustifolia* quando a
   ficha diz *Bambusa tulda* (p. 2).
3. **`drumond-wiedman-2017-bambus-no-brasil` não tem ficha.** É citada por fólio conferido na bibliografia da v5
   (fólios 445 e 447). As duas citações de página em exceção declarada no registro são dela.
4. **Escopo declarado e não executado.** A eliminação da ficha do fogão foguete está autorizada (auditoria TECO de
   2026-12-02) e **não** foi executada, porque 8 documentos da gaveta e o `nav` do `mkdocs.yml` ainda apontam para
   ela. A ficha foi restaurada para a main não regredir.
5. **Comparação de adesivos.** O artigo compara PVA e poliuretano de mamona, e o faz declarando que os ensaios
   **não** são do mesmo estudo nem simultâneos. Se você julgar que a comparação induz o leitor a atribuir ao
   adesivo o que é efeito de outra variável, diga onde e por quê — é o ponto mais frágil do texto, na avaliação
   do próprio autor.

---

## 5. Tabela de custódia — fonte de cada ficha

Coluna "fonte custodiada" é caminho **relativo a `_privado/`**, no pacote compartilhado. O sha256 está truncado em
16 caracteres; o completo está em cada ficha, no campo `hash_sha256`, e no manifesto do pacote.

| ficha | fonte custodiada (caminho relativo a `_privado/`) | bytes | sha256 (primeiros 16) |
|---|---|---|---|
| `alves-2025-bambu-engenheirado-clb` | `fontes-academicas/2025-alves-bambu-engenheirado-clb/original.pdf` | 15.716.462 | `60c32dab738b2b54…` |
| `azadeh-2018-calor-propriedades-dendrocalamus` | `fontes-academicas/puc-rio-orientados-ghavami-20261202/original/azadeh-2018-calor-propriedades-dendrocalamus.pdf` | 15.136.792 | `d6d1b50ef1a93089…` |
| `bambus-2002-conexoes-bambu` | `fontes-documentais/bambu-estrutural-lote2-20261201/original/2002-bamboo-connections.pdf` | 1.155.972 | `e5ced461b1928872…` |
| `botero-2006-manual-industrializacao-bambu` | `fontes-documentais/bambu-estrutural-lote2-20261201/original/2004-botero-manual-bambu-indus.pdf` | 5.518.069 | `223e1e035d6d05be…` |
| `bussinger-2024-bambu-sistemas-estruturais` | `fontes-academicas/2024-bussinger-bambu-sistemas-estruturais/original.pdf` | 70.142.566 | `bb08fb125ca6febc…` |
| `china-bamboo-connections-review-2019` | `fontes-academicas/2019-china-bamboo-connections-review/original.pdf` | 2.440.404 | `4d911c50ea39292d…` |
| `contecc-2025-especies-nativas-amazonia-construcao` | `fontes-academicas/2025-contecc-especies-nativas-amazonia-construcao/original.pdf` | 428.951 | `a12727a212d2ad54…` |
| `contecc-2025-patologias-quiosque-coco-rio-branco` | `fontes-academicas/2025-contecc-patologias-quiosque-coco-rio-branco/original.pdf` | 344.125 | `5bacbf450b3c2eb5…` |
| `cordero-1990-casa-paineis-bambu-argamassa` | `fontes-academicas/1990-cordero-casa-paineis-bambu-argamassa/original.pdf` | 6.623.238 | `41baaf2bb3831644…` |
| `drumond-wiedman-2017-bambus-no-brasil` | **sem ficha própria** — citada por fólio da v5 (445 e 447) | — | — |
| `ficha-desempenho-sismico-bambu-concreto-puma-2014` | `fontes-documentais/reintegracao-2026-07-22/2014-puma-desempenho-dinamico-bambu-concreto/original.pdf` | 709.880 | `9880327684178b9d…` |
| `ficha-efecto-humedad-guadua-gutierrez-2014` | `fontes-academicas/revisao-89/2014-gutierrez-takeuchi-umidade-guadua/original.pdf` | 215.670 | `d9bdbef0bb2a08a9…` |
| `ghavami-2003-propriedades-mecanicas-colmos` | `fontes-documentais/bambu-estrutural-lote2-20261201/original/2003-propriedades-bambu-khosrow-ghavami.pdf` | 583.931 | `e80ce921f05f1c02…` |
| `godoy-junior-2024-pretratamento-alcalino-densificacao` | `fontes-academicas/2024-godoy-junior-pretratamento-alcalino-densificacao/original.pdf` | 2.255.086 | `4be269ac7976acaf…` |
| `goss-2026-amarracao-flauta-bambu` | captura web integral de 2026-12-03 | — | `99f199deb4dbeda6…` |
| `hidalgo-lopez-1981-construccion-bambu` | `fontes-documentais/bambu-estrutural-lote2-20261201/original/1981-colombia-construccion-con-bambu-hidalgo-lopez.pdf` | 7.318.254 | `3e527b60769ef646…` |
| `inbar-2025-manual-projeto-iso-22156` | `fontes-documentais/bambu-estrutural-lote2-20261201/original/manual-for-the-design-of-bamboo-structures-to-iso22156.pdf` | 41.316.253 | `f5c278d80eb3bf4a…` |
| `iso-22156-2022-capacidade-ligacoes` | `fontes-documentais/bambu-estrutural-lote2-20261201/original/bamboo-joint-capacity-determined-by-iso-22156-comple-2022-advances-in-.pdf` | 6.005.336 | `c6ff68a54fea4456…` |
| `kaminski-2016-durabilidade-preservacao-bambu` | `fontes-documentais/bambu-estrutural-lote2-20261201/original/kaminski-2016-structural-use-of-bamboo-part2-durability.pdf` | 1.350.245 | `bebddb3c37705a43…` |
| `krause-2009-elementos-bambu-trelicas-espaciais` | `fontes-academicas/puc-rio-orientados-ghavami-20261202/integral/krause-2009-elementos-bambu-trelicas-espaciais.pdf` | 26.003.000 | `6e63fa4950110e2f…` |
| `kravtsova-2011-torcao-flexao-moso` | `fontes-academicas/puc-rio-orientados-ghavami-20261202/integral/kravtsova-2011-torcao-flexao-moso.pdf` | 14.149.526 | `c3a7e481862f83b5…` |
| `lao-2021-conexoes-estruturas-bambu` | `fontes-documentais/bambu-estrutural-lote2-20261201/original/2021-connections-for-bamboo-structures.pdf` | 2.195.322 | `9090b08f140b03df…` |
| `marcal-2018-normas-internacionais-bambu` | `fontes-documentais/chatbot-takwara-2026-07-14/2018-marcal-normas-bambu/original.pdf` | 8.787.444 | `73f688958de3220b…` |
| `martins-2021-industrializacao-bambu-laminado` | `fontes-academicas/2021-martins-industrializacao-bambu-laminado/original.pdf` | 3.239.000 | `7f90970f427f48b3…` |
| `nec-2016-estruturas-guadua-equador` | `fontes-documentais/bambu-estrutural-lote2-20261201/original/equador-nec-se-guadua-2017.pdf` | 5.309.663 | `b5a4ae2d3feeb3fa…` |
| `pereira-2012-projeto-bambu` | `fontes-academicas/2012-pereira-projeto-bambu/original.pdf` | 2.391.412 | `79fca736489fd7f1…` |
| `reghin-2018-bambu-laminado-colado` | `fontes-academicas/2018-reghin-bambu-laminado-colado/original.pdf` | 5.553.319 | `5cb89ef3ab1f467d…` |
| `rosa-2005-propriedades-dinamicas-bambus` | `fontes-academicas/puc-rio-orientados-ghavami-20261202/integral/rosa-2005-propriedades-dinamicas-bambus.pdf` | 3.931.602 | `2bb2d9d9b16803bf…` |
| `rusinque-2009-tenacidade-modo-i-ii` | `fontes-academicas/puc-rio-orientados-ghavami-20261202/integral/rusinque-2009-tenacidade-modo-i-ii.pdf` | 1.174.466 | `8df720ac79bae44f…` |
| `sa-2022-densificacao-dendrocalamus-asper` | `fontes-academicas/2022-sa-densificacao-dendrocalamus-asper/original.pdf` | 2.349.479 | `a308eee0fdd4ec77…` |
| `sanchez-cruz-2002-phyllostachys-aurea-flambagem` | `fontes-academicas/puc-rio-orientados-ghavami-20261202/integral/sanchez-cruz-2002-phyllostachys-aurea-flambagem.pdf` | 3.881.808 | `f92ac3732beeb7ac…` |
| `santos-2024-poetica-narrativa-tectonica-bambu` | `fontes-academicas/2024-santos-poetica-narrativa-tectonica-bambu/original.pdf` | 28.014.463 | `a4b4575e0645c030…` |
| `scharfenberg-2024-flexao-tres-especies-brasil` | `fontes-documentais/scharfenberg-2024/scharfenberg-2024-flexao-tres-especies.pdf` | 3.398.702 | `de277d88abd3356d…` |
| `siqueira-2025-vigas-blc-bioconcreto` | `fontes-academicas/2025-siqueira-vigas-blc-bioconcreto/original.pdf` | 10.161.461 | `ee91fb1ea0d8678d…` |
| `tarverdi-2024-paineis-bambu-achatado-colado` | `fontes-academicas/2024-tarverdi-paineis-bambu-achatado-colado/original.pdf` | 3.705.951 | `16ce059893b8205c…` |
| `yonezawa-sd-amarracao-nailon-shakuhachi` | captura web integral de 2026-12-03 | — | `ce1cc73c994051c3…` |

---

## 6. O que está declarado como não medido, e por que

- **Fidelidade de afirmação à página.** O registro mede presença do número na ficha, não se a página diz aquilo.
  Fechar isso exige leitura, e é o núcleo desta auditoria.
- **Integridade de todos os 981 PDFs do acervo.** Medida a presença; sha256 e `%%EOF` foram conferidos só para os
  33 do artigo.
- **Conteúdo dos lotes cifrados (`.age`, 608 MB).** Não é objeto desta auditoria e não foi aberto.
- **As 254 obras da coleção Advances in Bamboo Science.** Custodiadas, nenhuma fichada, nenhuma citada no artigo.
- **Literatura paga.** Não acessada. A ausência de uma referência deve ser lida como ausência de acesso, não como
  ausência de pesquisa publicada — é o que o próprio artigo pede ao leitor.

---

## 7. Formato do retorno

Um documento, com:

1. **Veredito por bloco** — 3.1 citações, 3.2 corpus, 3.3 finalidade, 3.4 Zenodo. Aprovado / aprovado com
   ressalvas / reprovado, e o motivo em uma frase.
2. **Achados numerados** — cada um com: o que está escrito, o que a fonte diz, e o que deveria dizer. Achado sem
   localização (arquivo e linha, ou citação literal) não conta.
3. **O que você tentou conferir e não conseguiu** — com o motivo. Isso é tão útil quanto o resto: mede o limite
   do material, não o seu.
4. **Recomendação** sobre o depósito no Zenodo, condicionada ao que passou.

Não é necessário elogiar, e o elogio não será usado como prova. O que se pretende com esta auditoria é saber, antes
de publicar, o que um leitor rigoroso encontraria.
