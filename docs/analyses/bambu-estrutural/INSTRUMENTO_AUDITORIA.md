---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Instrumento de auditoria externa: artigo didático de bambu estrutural, versão 3"
gaveta: bambu-estrutural
data_redacao: 2026-12-05
responsavel_curadoria: Fabio Takwara
autoridade: "Fabio Takwara, autor do acervo, que responde por este acervo. Em 2026-12-05 pediu o fechamento do pacote para a auditoria GPT-Sol"
publico: "auditor externo sem acesso ao disco do autor"
---

# Instrumento de auditoria externa: bambu estrutural, versão 3

## 1. O pedido

São seis perguntas, e cada uma espera um veredito próprio.

**Bloco 1, citação.** Cada afirmação numérica do artigo aponta para a página que a sustenta, com o número e o sujeito da fonte. Referência que não contém a afirmação é furo material.

**Bloco 2, ficha.** Cada ficha descreve o que a fonte mede, sem generalizar além do medido: espécie, escala, condição de ensaio, país.

**Bloco 3, força da afirmação.** Onde a fonte não compara, o texto não compara. Onde o corpus não tem braço de controle, o texto não declara superioridade.

**Bloco 4, declaração de cobertura.** O que o texto diz não medido não está medido neste corpus, e o que diz medido está medido.

**Bloco 5, método do pacote.** Toda instrução de leitura é executável no commit alvo.

**Bloco 6, atribuição.** As sete fichas de capítulo da coletânea de 2017 atribuem a cada autor o que é dele, e não ao livro inteiro.

`aprovado com ressalva` é resposta aceitável. `parece bom` não é. Não se pede elogio, e elogio não será usado como prova.

## 2. Onde está o material

- **Repositório público:** https://github.com/takwaratec/acervo-soberania-tecnologica
- **Objeto auditado:** `docs/analyses/bambu-estrutural/artigo-didatico-bambu-estrutural.md`
- **As fichas que ele cita:** `docs/analyses/bambu-estrutural/*.md`, uma por obra
- **Registro de conferência de âncoras:** `docs/analyses/bambu-estrutural/REGISTRO_CONFERENCIA_artigo-didatico-bambu-estrutural.json`
- **Índice de custódia:** `docs/analyses/bambu-estrutural/INDICE_CUSTODIA.json`
- **Os PDFs:** pasta compartilhada em leitura no Drive, `TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-estrutural-auditoria-sol-20261205/pdf/`, um arquivo por ficha, nomeado pelo slug da ficha

## 3. O que a peça é e o que ela não é

É um artigo didático para quem vai decidir usar bambu numa estrutura: arquiteto, engenheiro, técnico, cooperativa, autoconstrutor informado. Deriva do estado da arte da gaveta, e cita 41 referências.

Não é manual de cálculo, não é homologação e não substitui projeto com responsabilidade técnica.

Três limites que não devem ser lidos como falha, e que estão declarados no próprio texto:

- **A redação foi assistida por inteligência artificial.** A escolha do que afirmar e a decisão de custodiar são humanas.
- **Toda a pesquisa partiu de fonte de acesso aberto.** O autor é autodidata, sem vínculo institucional e sem financiamento. O que não foi encontrado pode ser pesquisa não feita, não publicada, ou publicada atrás de credencial. As três produzem o mesmo silêncio, e o texto diz que não pode distinguir.
- **Os PDFs de terceiros não estão no repositório.** A custódia vive fora, com `sha256`, e é isso que permite conferir sem redistribuir.

Se algum desses limites deveria ter sido declarado de outro jeito, isso é achado.

## 4. O que conferir, em blocos com critério de aceite

**Bloco 1, citação.** Critério: nenhuma afirmação numérica sem página que a sustente. Divergência de arredondamento não é erro; atribuir a outra espécie, outro ensaio ou outra condição é erro grave.

**Bloco 2, corpus.** Critério: um terceiro refaz a conta com a ficha e o PDF e chega ao mesmo número, na mesma condição.

**Bloco 3, finalidade.** Critério: informa sem enganar, declara o que não sabe com a mesma clareza com que afirma, e é legível para o público que declara.

**Bloco 4, próximo passo.** Critério: o material aprovado sustenta o passo seguinte (publicação como artigo, promoção na gaveta)? Sim, não, ou sim com condições listadas.

## 5. Os defeitos que o autor já conhece

**E1, corrigido nesta versão.** A versão anterior citava a coletânea de 2017 pela obra inteira, com a marca "ficha ainda não escrita", e errava o fólio nas duas citações: o rendimento de 31,34% estava atribuído ao fólio 445 e está no 450; o adesivo importado estava no 447 e está no 449.

**E2, corrigido.** O artigo dizia "aproveitar 30% significa descartar 70%" sem dizer de que medida. O mesmo capítulo mede **72% de aproveitamento em peças**. As duas leituras passaram a aparecer separadas.

**E3, corrigido.** Uma ficha afirmava que os autores não discutem a causa da falha em água. O capítulo discute, e diz que o PVAc não resiste à umidade.

**E4, corrigido.** Uma ficha chamava o T08 de melhor absorção, quando o melhor valor aparece duas vezes, em T07 e T09.

**E5, aberto.** O registro de conferência declara bloqueio parcial: duas citações de página não resolvem nas fichas, e treze fichas registram a página em tabela de conferência e não no corpo do texto. O onde está no registro, e não está escondido.

**E6, aberto.** A ficha de Pereira (2012) descreve as tabelas por assunto, não por número, e por isso a resolução automática de página falha nela. A conferência existe, a resolução automática não.

**E7, aberto.** A ficha de Siqueira (2025) declara o `sha256` no campo do hash e os bytes apenas na nota, não em `fonte_bytes`. É desvio de forma no front matter, e está declarado em vez de corrigido em silêncio.

## 6. Tabela de custódia

Uma linha por fonte: a ficha, o nome do arquivo na pasta compartilhada, os bytes e os dezesseis primeiros caracteres do `sha256`. O hash completo está no `INDICE_CUSTODIA.json`.

| ficha | arquivo | bytes | sha256 (16) |
|---|---|---|---|
| `alves-2025-bambu-engenheirado-clb` | `alves-2025-bambu-engenheirado-clb.pdf` | 15716462 | `60c32dab738b2b54` |
| `azadeh-2018-calor-propriedades-dendrocalamus` | `azadeh-2018-calor-propriedades-dendrocalamus.pdf` | 15136792 | `d6d1b50ef1a93089` |
| `bambus-2002-conexoes-bambu` | `bambus-2002-conexoes-bambu.pdf` | 1155972 | `e5ced461b1928872` |
| `botero-2006-manual-industrializacao-bambu` | `botero-2006-manual-industrializacao-bambu.pdf` | 5518069 | `223e1e035d6d05be` |
| `bussinger-2024-bambu-sistemas-estruturais` | `bussinger-2024-bambu-sistemas-estruturais.pdf` | 70142566 | `bb08fb125ca6febc` |
| `china-bamboo-connections-review-2019` | `china-bamboo-connections-review-2019.pdf` | 2440404 | `4d911c50ea39292d` |
| `contecc-2025-especies-nativas-amazonia-construcao` | `contecc-2025-especies-nativas-amazonia-construcao.pdf` | 428951 | `a12727a212d2ad54` |
| `contecc-2025-patologias-quiosque-coco-rio-branco` | `contecc-2025-patologias-quiosque-coco-rio-branco.pdf` | 344125 | `5bacbf450b3c2eb5` |
| `cordero-1990-casa-paineis-bambu-argamassa` | `cordero-1990-casa-paineis-bambu-argamassa.pdf` | 6623238 | `41baaf2bb3831644` |
| `drumond-wiedman-2017-bambus-no-brasil` | `drumond-wiedman-2017-bambus-no-brasil.pdf` | 22523164 | `73165684aeaf0364` |
| `ficha-desempenho-sismico-bambu-concreto-puma-2014` | `ficha-desempenho-sismico-bambu-concreto-puma-2014.pdf` | 709880 | `9880327684178b9d` |
| `ficha-efecto-humedad-guadua-gutierrez-2014` | `ficha-efecto-humedad-guadua-gutierrez-2014.pdf` | 215670 | `d9bdbef0bb2a08a9` |
| `ghavami-2003-propriedades-mecanicas-colmos` | `ghavami-2003-propriedades-mecanicas-colmos.pdf` | 583931 | `e80ce921f05f1c02` |
| `godoy-junior-2024-pretratamento-alcalino-densificacao` | `godoy-junior-2024-pretratamento-alcalino-densificacao.pdf` | 2255086 | `4be269ac7976acaf` |
| `goss-2026-amarracao-flauta-bambu` | `goss-2026-amarracao-flauta-bambu.html` | 18260 | `db479c330297973a` |
| `hidalgo-lopez-1981-construccion-bambu` | `hidalgo-lopez-1981-construccion-bambu.pdf` | 7318254 | `3e527b60769ef646` |
| `inbar-2025-manual-projeto-iso-22156` | `inbar-2025-manual-projeto-iso-22156.pdf` | 41316253 | `f5c278d80eb3bf4a` |
| `iso-22156-2022-capacidade-ligacoes` | `iso-22156-2022-capacidade-ligacoes.pdf` | 6005336 | `c6ff68a54fea4456` |
| `kaminski-2016-durabilidade-preservacao-bambu` | `kaminski-2016-durabilidade-preservacao-bambu.pdf` | 1350245 | `bebddb3c37705a43` |
| `krause-2009-elementos-bambu-trelicas-espaciais` | `krause-2009-elementos-bambu-trelicas-espaciais.pdf` | 26003000 | `6e63fa4950110e2f` |
| `kravtsova-2011-torcao-flexao-moso` | `kravtsova-2011-torcao-flexao-moso.pdf` | 14149526 | `c3a7e481862f83b5` |
| `lao-2021-conexoes-estruturas-bambu` | `lao-2021-conexoes-estruturas-bambu.pdf` | 2195322 | `9090b08f140b03df` |
| `marcal-2018-normas-internacionais-bambu` | `marcal-2018-normas-internacionais-bambu.pdf` | 8787444 | `73f688958de3220b` |
| `martins-2021-industrializacao-bambu-laminado` | `martins-2021-industrializacao-bambu-laminado.pdf` | 3239000 | `7f90970f427f48b3` |
| `nec-2016-estruturas-guadua-equador` | `nec-2016-estruturas-guadua-equador.pdf` | 5309663 | `b5a4ae2d3feeb3fa` |
| `pereira-2012-projeto-bambu` | `pereira-2012-projeto-bambu.pdf` | 2391412 | `79fca736489fd7f1` |
| `reghin-2018-bambu-laminado-colado` | `reghin-2018-bambu-laminado-colado.pdf` | 5553319 | `5cb89ef3ab1f467d` |
| `rosa-2005-propriedades-dinamicas-bambus` | `rosa-2005-propriedades-dinamicas-bambus.pdf` | 3931602 | `2bb2d9d9b16803bf` |
| `rusinque-2009-tenacidade-modo-i-ii` | `rusinque-2009-tenacidade-modo-i-ii.pdf` | 1174466 | `8df720ac79bae44f` |
| `sa-2022-densificacao-dendrocalamus-asper` | `sa-2022-densificacao-dendrocalamus-asper.pdf` | 2349479 | `a308eee0fdd4ec77` |
| `sanchez-cruz-2002-phyllostachys-aurea-flambagem` | `sanchez-cruz-2002-phyllostachys-aurea-flambagem.pdf` | 3881808 | `f92ac3732beeb7ac` |
| `santos-2024-poetica-narrativa-tectonica-bambu` | `santos-2024-poetica-narrativa-tectonica-bambu.pdf` | 28014463 | `a4b4575e0645c030` |
| `scharfenberg-2024-flexao-tres-especies-brasil` | `scharfenberg-2024-flexao-tres-especies-brasil.pdf` | 3398702 | `de277d88abd3356d` |
| `siqueira-2025-vigas-blc-bioconcreto` | `siqueira-2025-vigas-blc-bioconcreto.pdf` | 10161461 | `ee91fb1ea0d8678d` |
| `tarverdi-2024-paineis-bambu-achatado-colado` | `tarverdi-2024-paineis-bambu-achatado-colado.pdf` | 3705951 | `16ce059893b8205c` |
| `yonezawa-sd-amarracao-nailon-shakuhachi` | `yonezawa-sd-amarracao-nailon-shakuhachi.html` | 12997 | `34f35d1eb97b429e` |

**Método:** cada PDF foi localizado no disco, o `sha256` foi recalculado sobre o arquivo e comparado com o hash declarado na ficha. São 36 fontes custodiadas, soma de 324,1 MB em disco na pasta original. Onde o hash do corpo da ficha não conferia, o valor foi tomado da nota do pacote e o desvio está declarado no índice.

Isso prova que o arquivo que você abre é o que a ficha descreve. **Não** prova que ele coincide com o publicado na editora.

## 7. O que não foi medido, e por quê

O registro de conferência mede se o número de página aparece na ficha. **Ele não mede** se a página contém a afirmação, e não mede se a fonte sustenta a conclusão. O placar está no registro, com `sha256` por arquivo, e não foi redigitado em lugar nenhum.

Duas fontes não têm PDF: as notas técnicas de ofício de Goss e de Yonezawa são capturas web integrais, com hash do texto. Não medem nada, e descrevem procedimento, não desempenho.

A coletânea de 2017 não tem ficha própria porque é a obra-mãe das sete fichas de capítulo. Ela aparece no índice de custódia e não no artigo como fonte de número.

O que não está nesta pasta não é objeto desta rodada.

## Formato do retorno

Veredito por bloco, achados numerados com localização (arquivo e linha, ou citação literal; achado sem localização não conta), **o que você tentou conferir e não conseguiu** com o motivo, e recomendação condicionada ao que passou.
