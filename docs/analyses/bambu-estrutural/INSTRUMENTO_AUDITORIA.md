---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Instrumento de auditoria externa: artigo didático de bambu estrutural, versão 11"
gaveta: bambu-estrutural
data_redacao: 2026-12-05
responsavel_curadoria: Fabio Takwara
autoridade: "Fabio Takwara, autor deste acervo, que responde por ele. Em 2026-12-05 pediu o fechamento do pacote para a auditoria GPT-Sol"
publico: "auditor externo sem acesso ao disco do autor"
---

# Instrumento de auditoria externa: bambu estrutural, versão 11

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
- **As fichas que ele cita:** 43 arquivos em `docs/analyses/bambu-estrutural/`, um por obra
- **Registro de conferência de âncoras:** `docs/analyses/bambu-estrutural/REGISTRO_CONFERENCIA_artigo-didatico-bambu-estrutural.json`
- **Índice de custódia:** `docs/analyses/bambu-estrutural/INDICE_CUSTODIA.json`
- **Os PDFs:** pasta compartilhada em leitura no Drive, `TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-estrutural-auditoria-sol-20261205/pdf/`

## 3. O que a peça é e o que ela não é

É um artigo didático para quem vai decidir usar bambu numa estrutura: arquiteto, engenheiro, técnico, cooperativa, autoconstrutor informado. Deriva do estado da arte da gaveta, e cita 50 referências.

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

**Bloco 4, próximo passo.** Critério: o material aprovado sustenta o passo seguinte, que é a publicação como artigo e o depósito no Zenodo? Sim, não, ou sim com condições listadas.

## 5. Os defeitos que o autor já conhece

**E1, corrigido.** A v2 citava a coletânea de 2017 pela obra inteira, com a marca "ficha ainda não escrita", e errava o fólio nas duas citações: o rendimento de 31,34% estava atribuído ao fólio 445 e está no 450; o adesivo importado estava no 447 e está no 449.

**E2, corrigido.** O texto dizia "aproveitar 30% significa descartar 70%" sem dizer de que medida. O mesmo capítulo mede **72% de aproveitamento em peças**. As duas leituras passaram a aparecer separadas, em volume e em peças.

**E3, corrigido.** Uma ficha afirmava que os autores não discutem a causa da falha em água. O capítulo discute, e diz que o PVAc não resiste à umidade.

**E4, corrigido.** Uma ficha chamava o T08 de melhor absorção, quando o melhor valor aparece duas vezes, em T07 e T09.

**E5, fechado nesta rodada.** O registro de conferência mede, para cada citação, se cada número contido nos parênteses aparece em algum lugar do corpo da ficha correspondente. Placar: 250 de 250 resolvidos, e 0 blocos em aberto, sobre 45 fontes. A régua mudou junto com a citação: ela passou de chave interna da ficha para autor e ano, e o ano conta como número e passa pela mesma prova. Três fontes não têm ficha e ficam declaradas no registro: os dois textos autorais, de 2021 e 2026.

**E6, aberto e declarado.** A ficha de Pereira (2012) descreve as tabelas por assunto, não por número, e por isso a resolução automática de página falha nela. A conferência existe, a resolução automática não.

**E7, corrigido nesta versão.** A v4 publicada, que é a anterior a esta, **perdeu conteúdo científico da v3 por erro de operação**: o arquivo foi restaurado de uma cópia de trabalho presa na v2, e não do commit que carregava a v3. Voltaram com isso a citação à coletânea inteira, os fólios errados (445 e 447) e a leitura de aproveitamento sem a distinção entre volume e peças. A v5 recupera o conteúdo da v3 e mantém só as duas correções editoriais legítimas da v4: a voz em primeira pessoa e o negrito nos valores com unidade. A perda foi identificada pelo auditor externo na conferência de recebimento do pacote R2, e o achado dele está aceito por inteiro.

**E8, corrigido nesta versão.** As contagens de fonte do texto eram herdadas, não medidas: o artigo declarava 39 fichas citadas e 41 referências, e o texto tem 43 fichas de obra e 50 entradas de referência. As contagens do corpo e do front matter passam a ser as medidas.

**E9, aberto e declarado.** A ficha de Siqueira (2025) declara os bytes na nota e o hash no campo do hash, sem `fonte_bytes` preenchido. É desvio de forma no front matter.

**E10, corrigido nesta versão.** A reauditoria externa da v6 encontrou sete inconsistências que alteravam o sentido da evidência, e todas foram corrigidas: a perda de tração a 150 °C (7,3% em 3 h e 23% em 24 h, e não um quarto na menor exposição), a divergência interna da fonte de Reghin entre 74,67 e 63,11 MPa, a leitura do teor de umidade de 12% como classe de serviço e não como ponto em que a parede deixa de responder, o nó da amarração que existe e fica oculto, o coeficiente de variação de 51,53% que é do deslizamento e não da configuração inteira, o aproveitamento de 72% que é medido em comprimento, e o verbete de tratamento preservativo que afirmava não alterar a resistência.

**E11, corrigido nesta versão.** A bibliografia foi refeita à mão, entrada por entrada: 45 entradas em ABNT, com o título impresso no lugar do título editorial da ficha (o caso de Siqueira), autoria recomposta (o caso de Scharfenberg), e três referências que existiam no corpo e não estavam na lista (Sasahara, Vengala e Rao, Zhu e Lv). A tabela de correspondência estava quebrada por um título de artigo inserido no meio dela, e foi refeita.

**E12, corrigido nesta versão.** A v7 lia como relatório técnico o que é investigação com história e finalidade. A v8 não reescreve o corpo científico: acrescenta a origem empírica da investigação na abertura (2010 autoral, 2018 em diante institucional documentado), a finalidade de alfabetização científica na régua, e cinco inserções autorais localizadas, cada uma com o limite declarado: a unidade de tratamento do IFB Planaltina, a pergunta sobre PU vegetal anterior à literatura, a formulação das conexões, a construção comunitária dos mutirões e o destino da fração residual. As lacunas passam a ser perguntas com desenho de ensaio, a contribuição autoral passa a ser dita, a condição de pesquisador independente passa a ser afirmada, e um encerramento liga o texto à série de oito estados da arte.

**E13, corrigido nesta versão.** O Plano Diretor da Obra Autoral, recebido em apreciação, respondeu a duas das três pendências da v8 e criou uma terceira. A pergunta sobre PU vegetal ganhou data e fonte: o texto de 23 de agosto de 2021, em que o autor declara pesquisar o produto na colagem do bambu havia oito anos, citado como antecedente e nao como fonte cientifica, e cujas afirmacoes de biodegradabilidade e atoxicidade o artigo nao repete. Os domos passam a ser nomeados como antecedente declarado e nao documentado, porque o acervo nao tem memorial, desenho datado nem registro de montagem. A terceira: o encerramento deixa de propor serie propria e passa a seguir o programa tematico do Plano Diretor, organizado por fluxo material.

**E14, corrigido nesta versão.** O capitulo das aparas tratava o residuo como insumo neutro. A avaliacao de ciclo de vida de Araujo et al. (2025), sobre uma unidade artesanal de Rio Branco, mede 93% do impacto potencial normalizado em toxicidade carcinogenica humana, com 91% vindo de residuos contaminados, e o texto passa a dar esses numeros, separando modelo de unidade de taxa clinica e impacto de destino de impacto de produto. Entram as duas saidas: encapsular a apara em tijolo ou painel de PU vegetal, declarada como proposicao autoral sem ensaio de lixiviacao, e trocar a carga preservativa por uma que nao inviabilize a conversao termica.

**E15, corrigido nesta versão.** A PR #229 do Laboratório Editorial declara a custódia do material autoral no Drive (`memoria-autoral-20261205`, 842 entradas, manifesto com hash). Com isso, três ausências que as versões anteriores deste texto declaravam passam a ter fonte: a cronologia documental da trajetória; a declaração institucional do IFB de 27 jan. 2020, processo 23098.014691.2018-20, que reconhece dez anos de trabalho e a conclusão da unidade; e o segundo projeto do IFB, de impermeabilização de colmo com resina vegetal, registrado no plano de ação PEAC 60224 de julho de 2018, interrompido pela pandemia. O que continua ausente, e o próprio texto declara: as fotografias originais não estão entre os 846 arquivos copiados, e os 23 PDFs originais dos Anais seguem por baixar.

**E16, corrigido nesta versão.** O texto destinado ao leitor estava carregando o relato de como foi produzido. Saíram do corpo o histórico de versões, as contagens de fichas e de conferências, as referências a commits e manifestos, o relato de aquisição de documentos, a repetição das advertências metodológicas e as construções que falavam sobre o próprio texto. Ficaram os resultados, as divergências entre pesquisas, as limitações que mudam a interpretação de um número, as hipóteses e as perguntas abertas. A citação deixou de usar a chave interna da ficha e passou a usar autor e ano, apontando para a entrada da bibliografia; o mapa entre as duas formas é o arquivo CORRESPONDENCIA_CITACOES.json. Cinco obras citadas no corpo não tinham entrada na lista e entraram. A proveniência virou nota curta ao final, e os registros completos seguem nos instrumentos do Acervo. Nenhum número de medição, citação ou fólio foi alterado nesta passagem.

**E17, corrigido nesta versão.** Seis correções científicas pedidas na revisão de 2026-12-06, e uma alteração de estatuto. A faixa de 5 a 220 MPa passou a declarar que junta grandezas diferentes, e qual é qual. A frase de que a tração sempre cai, que contrariava a própria série de Azadeh (2018), foi substituída pela leitura correta, com as médias de 256,3 e 264,4 MPa dentro da dispersão de 14,8 MPa da referência. Os 4 MPa de lignina passaram a 3,69 MPa de cisalhamento interlaminar, média aritmética das onze fatias de tensão máxima da Tabela 2, que é a propriedade que a fonte mediu; o 3,78 MPa impresso na mesma tabela é a média da outra coluna, a de quatro leituras no limite proporcional. O ensaio de Siqueira (2025) passou a declarar o conjunto de quatro conectores e a carga por conector, sem apresentar média experimental como resistência de cálculo. Os 91% de Araujo et al. (2025) passaram a ter denominador explícito. A incorporação de resíduos em PU vegetal passou de saída a hipótese, com a distinção entre resíduo limpo, tratado e contaminado. E a negativa de que não havia documento sobre os domos foi substituída pelo relato autoral datado, com o painel de 2018 citado como documento não publicado.

**E18, aberto.** O painel de 2018 é descrito neste artigo como preparado para o Congresso Mundial de Bambu, sem afirmar que foi apresentado. Há divergência entre registros do acervo sobre esse ponto, e ela não foi resolvida. Fica declarado.

## 6. O que mudou da versão 7 para esta, e como isso se verifica

A v7 passou por cinco rodadas de correção (v8, v9, v9.1, v9.2 e v10), e cada uma está registrada nos defeitos E10 a E16 da seção 5, com o que foi corrigido e por quê. Em resumo: sete afirmações científicas foram ajustadas ao que a fonte mede; a bibliografia foi refeita à mão; a autoria passou a ser declarada e a finalidade pedagógica também; o capítulo dos resíduos ganhou o número da avaliação de ciclo de vida; e o material autoral custodiado no Drive em 5 dez. 2026 passou a sustentar três afirmações antes sem fonte.

**A verificação é executável.** O registro de conferência é regerado por script a cada mudança, e o placar dele é o da seção 5, E5. Os comandos que reproduzem cada número estão no README do pacote.

## 7. Tabela de custódia

37 artefatos para 43 fichas de obra e 79 fichas na gaveta: 35 PDFs, 2 capturas web, e um livro que serve a 7 fichas de capítulo. Soma de 326.7 MB em disco na pasta original. Os dezesseis primeiros caracteres do `sha256` estão aqui; o hash completo está no `INDICE_CUSTODIA.json`.

| arquivo na pasta da rodada | bytes | sha256 (16) | fichas que apontam para ele |
|---|---|---|---|
| `drumond-wiedman-2017-bambus-no-brasil.pdf` | 22.523.164 | `73165684aeaf0364` | 7 fichas de capítulo da coletânea de 2017 (cada uma declara o fólio que leu) |
| `alves-2025-bambu-engenheirado-clb.pdf` | 15.716.462 | `60c32dab738b2b54` | `alves-2025-bambu-engenheirado-clb` |
| `azadeh-2018-calor-propriedades-dendrocalamus.pdf` | 15.136.792 | `d6d1b50ef1a93089` | `azadeh-2018-calor-propriedades-dendrocalamus` |
| `bambus-2002-conexoes-bambu.pdf` | 1.155.972 | `e5ced461b1928872` | `bambus-2002-conexoes-bambu` |
| `botero-2006-manual-industrializacao-bambu.pdf` | 5.518.069 | `223e1e035d6d05be` | `botero-2006-manual-industrializacao-bambu` |
| `bussinger-2024-bambu-sistemas-estruturais.pdf` | 70.142.566 | `bb08fb125ca6febc` | `bussinger-2024-bambu-sistemas-estruturais` |
| `china-bamboo-connections-review-2019.pdf` | 2.440.404 | `4d911c50ea39292d` | `china-bamboo-connections-review-2019` |
| `contecc-2025-especies-nativas-amazonia-construcao.pdf` | 428.951 | `a12727a212d2ad54` | `contecc-2025-especies-nativas-amazonia-construcao` |
| `contecc-2025-patologias-quiosque-coco-rio-branco.pdf` | 344.125 | `5bacbf450b3c2eb5` | `contecc-2025-patologias-quiosque-coco-rio-branco` |
| `cordero-1990-casa-paineis-bambu-argamassa.pdf` | 6.623.238 | `41baaf2bb3831644` | `cordero-1990-casa-paineis-bambu-argamassa` |
| `ficha-desempenho-sismico-bambu-concreto-puma-2014.pdf` | 709.880 | `9880327684178b9d` | `ficha-desempenho-sismico-bambu-concreto-puma-2014` |
| `ficha-efecto-humedad-guadua-gutierrez-2014.pdf` | 215.670 | `d9bdbef0bb2a08a9` | `ficha-efecto-humedad-guadua-gutierrez-2014` |
| `ghavami-2003-propriedades-mecanicas-colmos.pdf` | 583.931 | `e80ce921f05f1c02` | `ghavami-2003-propriedades-mecanicas-colmos` |
| `godoy-junior-2024-pretratamento-alcalino-densificacao.pdf` | 2.255.086 | `4be269ac7976acaf` | `godoy-junior-2024-pretratamento-alcalino-densificacao` |
| `goss-2026-amarracao-flauta-bambu.html` | 18.260 | `db479c330297973a` | `goss-2026-amarracao-flauta-bambu` |
| `hidalgo-lopez-1981-construccion-bambu.pdf` | 7.318.254 | `3e527b60769ef646` | `hidalgo-lopez-1981-construccion-bambu` |
| `inbar-2025-manual-projeto-iso-22156.pdf` | 41.316.253 | `f5c278d80eb3bf4a` | `inbar-2025-manual-projeto-iso-22156` |
| `iso-22156-2022-capacidade-ligacoes.pdf` | 6.005.336 | `c6ff68a54fea4456` | `iso-22156-2022-capacidade-ligacoes` |
| `kaminski-2016-durabilidade-preservacao-bambu.pdf` | 1.350.245 | `bebddb3c37705a43` | `kaminski-2016-durabilidade-preservacao-bambu` |
| `krause-2009-elementos-bambu-trelicas-espaciais.pdf` | 26.003.000 | `6e63fa4950110e2f` | `krause-2009-elementos-bambu-trelicas-espaciais` |
| `kravtsova-2011-torcao-flexao-moso.pdf` | 14.149.526 | `c3a7e481862f83b5` | `kravtsova-2011-torcao-flexao-moso` |
| `lao-2021-conexoes-estruturas-bambu.pdf` | 2.195.322 | `9090b08f140b03df` | `lao-2021-conexoes-estruturas-bambu` |
| `marcal-2018-normas-internacionais-bambu.pdf` | 8.787.444 | `73f688958de3220b` | `marcal-2018-normas-internacionais-bambu` |
| `martins-2021-industrializacao-bambu-laminado.pdf` | 3.239.000 | `7f90970f427f48b3` | `martins-2021-industrializacao-bambu-laminado` |
| `nec-2016-estruturas-guadua-equador.pdf` | 5.309.663 | `b5a4ae2d3feeb3fa` | `nec-2016-estruturas-guadua-equador` |
| `pereira-2012-projeto-bambu.pdf` | 2.391.412 | `79fca736489fd7f1` | `pereira-2012-projeto-bambu` |
| `reghin-2018-bambu-laminado-colado.pdf` | 5.553.319 | `5cb89ef3ab1f467d` | `reghin-2018-bambu-laminado-colado` |
| `rosa-2005-propriedades-dinamicas-bambus.pdf` | 3.931.602 | `2bb2d9d9b16803bf` | `rosa-2005-propriedades-dinamicas-bambus` |
| `rusinque-2009-tenacidade-modo-i-ii.pdf` | 1.174.466 | `8df720ac79bae44f` | `rusinque-2009-tenacidade-modo-i-ii` |
| `sa-2022-densificacao-dendrocalamus-asper.pdf` | 2.349.479 | `a308eee0fdd4ec77` | `sa-2022-densificacao-dendrocalamus-asper` |
| `sanchez-cruz-2002-phyllostachys-aurea-flambagem.pdf` | 3.881.808 | `f92ac3732beeb7ac` | `sanchez-cruz-2002-phyllostachys-aurea-flambagem` |
| `santos-2024-poetica-narrativa-tectonica-bambu.pdf` | 28.014.463 | `a4b4575e0645c030` | `santos-2024-poetica-narrativa-tectonica-bambu` |
| `sasahara-2025-aderencia-bambu-concreto.pdf` | 2.637.631 | `23cff388330d58da` | `sasahara-2025-aderencia-bambu-concreto` |
| `scharfenberg-2024-flexao-tres-especies-brasil.pdf` | 3.398.702 | `de277d88abd3356d` | `scharfenberg-2024-flexao-tres-especies-brasil` |
| `siqueira-2025-vigas-blc-bioconcreto.pdf` | 10.161.461 | `ee91fb1ea0d8678d` | `siqueira-2025-vigas-blc-bioconcreto` |
| `tarverdi-2024-paineis-bambu-achatado-colado.pdf` | 3.705.951 | `16ce059893b8205c` | `tarverdi-2024-paineis-bambu-achatado-colado` |
| `yonezawa-sd-amarracao-nailon-shakuhachi.html` | 12.997 | `34f35d1eb97b429e` | `yonezawa-sd-amarracao-nailon-shakuhachi` |

**Método.** Para cada ficha citada, o hash e o caminho saem do front matter da ficha no commit. O arquivo é localizado no disco privado, o `sha256` é recalculado sobre os bytes, e depois recalculado outra vez sobre o byte **baixado do Drive**. Conferir contra o disco prova que o disco está certo; não prova que o auditor abre o arquivo. As 37 conferem nas duas medidas.

Isso prova que o arquivo que você abre é o que a ficha descreve. **Não** prova que ele coincide com o publicado na editora.

## 7A. As citações que NÃO pertencem ao corpus científico, e o regime de cada uma

O selo cobre as fichas. Ele **não** cobre todo identificador que o texto cita, e a lista abaixo existe para que a diferença não seja descoberta pelo auditor como omissão. Cinco entradas da bibliografia não têm ficha de custódia científica, e cada uma declara o próprio regime na entrada:

| entrada | o que é | regime | o que NÃO pode ser lido dela |
|---|---|---|---|
| TAKWARA (2021), *O poliuretano vegetal* | texto de divulgação do próprio autor, publicado no Medium em 23 ago. 2021 | antecedente documentado da pergunta; arquivo-mestre no repositório público do autor, `sha256` `497b2446` | não é fonte científica, e o texto **não repete** as afirmações de biodegradabilidade e atoxicidade que ele faz |
| TAKWARA (2026), *Tijolos ecológicos de biomassa prensada com PU vegetal* | nota técnica autoral da Série T | proposição de pesquisa | não há ensaio de lixiviação nem de resistência associado |
| IMPERVEG, ficha técnica UG 132 A | ficha de fabricante, sem data e sem versão declaradas | dado de produto | não é medição no colmo de bambu, e não foi conferida por terceiro |
| VENGALA e RAO (2020) | artigo em anais de conferência | resumo lido; texto integral sob paywall | o que está no resumo, e nada além |
| ZHU e LV (2012) | artigo de periódico | resumo lido | o que está no resumo, e nada além |

Além dessas, o texto cita um documento de direção editorial — o **Plano Diretor da Obra Autoral Takwara**, recebido do autor em 5 dez. 2026 — e diz, no próprio corpo, que ele **não está registrado no acervo**, porque nenhuma frente aberta tem escrita sobre a gaveta de autoria. Ele não entra na lista de referências: é citado como direção editorial em apreciação, não como fonte.

E a evidência empírica autoral — a unidade de tratamento do IFB, os mutirões, o PEAC 60224 — não é fonte científica: é **experiência documentada**, com registro no acervo e na custódia do Drive, e o texto a apresenta sempre com o limite ao lado. A ficha do PEAC 60224 e a da ficha técnica da Imperveg estão na gaveta e entram no índice de custódia; as duas **não** são PDF de terceiro e não estão na pasta de PDFs.

## 8. O que não foi medido, e por quê

**Regua das contagens deste instrumento.** As palavras e as referencias nao sao contadas a mao: saem do front matter do artigo, que por sua vez e regenerado por script a partir do proprio texto. Palavras contam o corpo a partir do titulo, sem bloco de codigo e sem o front matter; referencias contam as entradas numeradas da secao de Referencias. Se a sua contagem crua divergir daqui, a diferenca e de regua, e a regua e esta.

O registro de conferência mede se o número de página aparece na ficha. **Ele não mede** se a página contém a afirmação, e não mede se a fonte sustenta a conclusão. O placar está no registro, com a régua declarada, e não foi redigitado em lugar nenhum.

O manifesto do pacote não carrega contagem escrita à mão: o denominador é calculado pelo gerador.

O que não está nesta pasta não é objeto desta rodada.

## Formato do retorno

Veredito por bloco, achados numerados com localização (arquivo e linha, ou citação literal; achado sem localização não conta), **o que você tentou conferir e não conseguiu** com o motivo, e recomendação condicionada ao que passou.

**O que veta e o que não veta.** Veta a publicação: afirmação numérica cuja fonte não a contém; atribuição a espécie, ensaio ou condição diferente da que a ficha declara; e conclusão do texto mais ampla que o corpus. **Não** veta: divergência de arredondamento, diferença de régua de contagem (a régua está declarada no item 8), forma de citação, e limite de material declarado (obra de terceiro fora do repositório, resumo em vez de integral, evidência empírica que não é ensaio). Esses entram como achado de manutenção, e recomendação que trate limite declarado como falha será lida como excesso de classificação.
