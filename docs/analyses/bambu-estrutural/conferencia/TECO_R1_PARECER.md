---
tipo_documental: instrumento-de-pesquisa
titulo: "Parecer TECO R1 — auditoria adversarial do corpus BAMBU-SCIENCE (veredito: REPROVADO)"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
identificador: "TECO/BAMBU-SCIENCE/R1 — head auditado 95bf52d9"
declaracao_ia: "parecer produzido pelo auditor interno (Codex/Luna, esforço high) sobre clone do head da PR #171; reproduzido aqui sem edição"
---

# Parecer TECO — BAMBU-SCIENCE, rodada R1

**VEREDITO: REPROVADO.** Há pontos acionáveis: uma afirmação de ausência contradiz o próprio v5; a bibliografia contém erro de autoria e contagens inconsistentes; e foram omitidos estudos recentes diretamente relevantes ao eixo de ligações e vigas.

**Identificadores do checkout**

- `HEAD_AUDITADO=38f54c03c5295baacf7ec1a457e3eb64993bd0e9` (`main`)
- `BRANCH_AUDITADA=refs/pull/171/head` — branch real `hermes/bambu-leitura-integral-r1`, SHA `95bf52d91f1679664712c7ea9bbac6fc1c6f10c7`. A PR #171 está aberta e tem `main` como base.
- A branch chamada `docs/analyses/bambu-estrutural` **não existe** no remoto; o fetch literal falhou. Auditei o head público da PR #171, que contém o v5 e as fichas.
- **A main publicada está defasada e um leitor que só clone a main não vê este corpus R1.** A main tem material anterior da gaveta, mas não este estado da arte v5 nem o conjunto atual da frente.

## 1. Amostra numérica e rastreabilidade

A amostra cobre 25 valores de seções diferentes. Em **25/25**, localizei a ficha correspondente, o valor declarado nela e uma página ou faixa de páginas indicada. Isso mede correspondência **v5 → ficha**, não fidelidade à fonte original.

| Nº | Valor no v5 | Ficha e localização declarada |
|---:|---|---|
| 1 | 15 MPa | `marcal-2018-normas-internacionais-bambu`, pp. 116/123 |
| 2 | 5 MPa | `marcal-2018-normas-internacionais-bambu`, p. 122 |
| 3 | 20,5% | `ficha-efecto-humedad-guadua-gutierrez-2014`, p. 94 |
| 4 | 28,4% | mesma ficha, p. 94 |
| 5 | 41,5% | mesma ficha, p. 94 |
| 6 | 70,3 MPa | `pereira-2012-projeto-bambu`, p. 104 |
| 7 | 63,4 MPa | mesma ficha, p. 104 |
| 8 | 20,097 kN | `sanchez-cruz-2002-phyllostachys-aurea-flambagem`, p. 98 |
| 9 | 19,19 kN | mesma ficha, pp. 100–102 |
| 10 | 16,022 kN | mesma ficha, p. 104 |
| 11 | 10,75 kN | mesma ficha, p. 104 |
| 12 | 4 MPa | `rusinque-2009-tenacidade-modo-i-ii`, p. 54 |
| 13 | 247,6 MPa | `azadeh-2018-calor-propriedades-dendrocalamus`, pp. 181–189 |
| 14 | queda de 17% a 175 °C/3 h | mesma ficha; v5 aponta pp. 181–189 e 196 |
| 15 | queda de 58% a 175 °C/24 h | mesma ficha; mesma faixa declarada |
| 16 | 46,8 MPa | mesma ficha; mesma faixa declarada |
| 17 | 445 kN·mm | `kravtsova-2011-torcao-flexao-moso`, pp. 83–89 |
| 18 | 800 kN·mm | mesma ficha, pp. 83–89 |
| 19 | 1148 MPa | mesma ficha, p. 90 |
| 20 | 3,12 MPa | `navarro-2011-bambu-reforco-concreto`, p. 51 |
| 21 | 7,19 MPa | mesma ficha, p. 51 |
| 22 | fator 4,5 | mesma ficha, p. 119 |
| 23 | 241,30 MPa | `sa-2022-densificacao-dendrocalamus-asper`, p. 59 |
| 24 | cerca de 45% | mesma ficha, pp. 48–49 |
| 25 | 239,24 MPa | `tarverdi-2024-paineis-bambu-achatado-colado`, p. 88 |

**Taxa medida:** 25/25 valores aparecem nas fichas; **0/25 páginas foram verificadas contra o PDF original**. Portanto, a taxa de fidelidade à fonte primária é **NAO_CONFERIVEL — fonte fora do clone**. O número de páginas declarado pela ficha não confirma, por si, que a página exista no exemplar. Não procurei os PDFs privados, conforme o brief.

Há também números no v5 sem âncora de página no próprio documento: por exemplo, **1428 N e 693 N** para capacidade de ligação. A ficha correspondente declara pp. 8–9, mas o v5 cita apenas o slug. Isso contraria a promessa de que os números aparecem sempre com a página de origem.

## 2. Contradições e correções

**Achado bloqueante — ensaio em mesa vibratória.** Na discussão do amortecimento, o v5 afirma que o corpus não tem nenhuma estrutura de bambu ensaiada em mesa vibratória; o glossário repete a ausência. A seção sísmica, porém, descreve o ensaio de mesa do PUMA 2014, em escala 1:20. A ficha também o descreve como ensaio em mesa. Assim, a correção declarada no brief **não foi aplicada de forma consistente**. A redação deve distinguir, por exemplo, o ensaio reduzido do PUMA de ensaios em escala real ou em bambu laminado.

**15 MPa versus 5 MPa:** os dois valores aparecem de modo coerente com a tabela da ficha de Marçal. Não são resultados experimentais, mas tensões admissíveis de normas. O trecho que os chama de comparação entre países que compartilham “o mesmo clima” extrapola: a ficha identifica espécies e bases de referência, não identidade climática entre Colômbia, Equador e Peru.

**20,5% / 28,4% / 41,5%:** estão registrados como efeitos em três teores de umidade diferentes. Não há contradição interna aparente.

**175 °C:** as perdas de 17% e 58% distinguem 3 h de 24 h. Não são valores contraditórios.

**7,6 por mil versus 7 por mil:** a ficha PUMA declara 7,6/1000 como estimativa de deriva e compara com o limite de 7/1000 para concreto armado. Não encontrei conflito entre os números; o texto deve continuar preservando que a medida é reduzida e calculada, não uma leitura direta de deriva entre pavimentos.

**2,5 versus 1,5:** não é contradição. O manual distingue o limite máximo da norma e a recomendação prática mais conservadora por falta de dados.

**1,72 MPa:** esse valor não aparece no corpo nem no glossário do v5. A ficha de Sasahara 2025, entretanto, declara 1,72 MPa para talisca normal e 1,83 MPa para talisca bipartida. Como a obra está listada na bibliografia como `PASS` e trata diretamente da aderência bambu–concreto, omitir essas medições deixa a síntese de aderência incompleta. A ficha indica PDF pp. 53–54; **NAO_CONFERIVEL — fonte fora do clone**.

A divergência interna da fonte Tarverdi — 7,15 MPa na tabela e 7.015 MPa no texto — está explicitamente registrada no v5. A apresentação das duas versões é adequada; falta corrigir a ficha ou manter a advertência sem eleger um valor.

## 3. Bibliografia

Há **48 entradas marcadas** na seção “Referências”: 29 `PASS`, 17 `REVISAO` e 2 `ÁREA VIZINHA`. O texto afirma que são 49. Duas referências sísmicas adicionais — Zhu e Vengala — aparecem depois da lista, separadas por divisor e sem uma dessas marcas. Contando-as, o documento exibe 50 referências no total, não 49.

O parágrafo introdutório diz que **quatro** entradas têm campos incompletos, mas a lista enumera **cinco**: Ghanem, ISO 22156, Lao, Sánchez Vivas e Tarverdi.

Há erro bibliográfico acionável: a entrada da revisão chinesa de conexões atribui autoria a **Revista Brasileira de Bambu**. A ficha correspondente identifica os autores como **Hong et al.**, o periódico como *Journal of Renewable Materials*, v. 7, n. 8, pp. 713–730, e registra o DOI. A referência ABNT do v5 atribui a obra à entidade errada.

A ordem da lista principal parece alfabética pelo primeiro elemento declarado, mas a atribuição falsa de autoria compromete essa ordenação e a identificação da obra. Os registros de Zhu e Vengala ficam fora da lista ordenada e sem marca de fidelidade. Várias lacunas bibliográficas são reconhecidas pelo próprio documento; sem as fontes originais no clone, não posso validar os dados incompletos.

Uma ficha estar em `em-revisao-documental` não torna automaticamente incoerente um `PASS` de fidelidade: no v5, `PASS` é definido como a ficha ter se comprovado no original. Isso não equivale a homologação documental. O problema aqui é erro de autoria, contagem e referências sem status, não a coexistência de `PASS` e estado em revisão.

## 4. Escopo das ausências e subdeclarações

A frase “cada ausência abaixo é uma obra que ninguém fez” é ampla demais para uma análise do corpus. Para a degradação alcalina, encontrei literatura externa que ensaia concreto armado com bambu sob solução alcalina e reporta redução de resistência à flexão. Esse estudo não mede isoladamente a degradação da fibra de bambu nem fecha a lacuna mecanística descrita no v5, mas impede apresentar a ausência como mundial. A conclusão precisa ser limitada ao corpus e ao tipo de medição procurado. [Ndububa e Otronyi, 2024](https://doi.org/10.5455/NJEAS.172924).

A alegação de que o corpus não mede a aderência com resina de mamona é corretamente delimitada: Naccache mede absorção de água, não aderência. A afirmação de que a literatura nomeia, mas não mede, o mecanismo alcalino também é defensável **para as fichas citadas**, desde que o escopo permaneça explícito.

## 5. Cobertura externa — omissões de alto valor

A busca encontrou obras que deveriam entrar na triagem do estado da arte, especialmente porque tratam diretamente das lacunas de ligações, vigas e normas:

- **Tese brasileira de 2025:** Thaís Pinto Lôbo Siqueira, UFRJ/COPPE, *Desenvolvimento de vigas compósitas de bambu laminado colado–bioconcreto de bambu: experimentação e modelagem*. Inclui ensaios push-out de conexão e flexão a quatro pontos de vigas BLC–BCB. É o achado de maior valor local para ligação e elemento estrutural brasileiro. [Registro oficial da tese na UFRJ](https://coc.ufrj.br/lista-teses-de-doutorado/desenvolvimento-de-vigas-compositas-de-bambu-laminado-coladobioconcreto-de-bambu-experimentacao-e-modelagem/).
- **Norma publicada depois de várias fontes citadas:** ISO 7567:2024 especifica requisitos de produto para membros estruturais de bambu laminado colado. O v5 discute ISO 22156 e o manual de 2025, mas não inclui essa norma de produto, diretamente pertinente ao bambu laminado. [ISO 7567:2024](https://www.iso.org/standard/83076.html).
- **Ligação e ensaio de viga:** Terai (2024), *Bond properties of bamboo reinforcement*, testa propriedades de ligação bambu–concreto; Li, Singh e Zhou (2024) comparam vigas I de bambu laminado conectadas por parafusos e pinos de bambu, com ensaios de flexão. Ambas são lacunas centrais do v5. [Terai (2024)](https://www.sciencedirect.com/science/article/pii/S2352710224004583), [Li et al. (2024)](https://www.mdpi.com/2075-5309/14/3/671).
- **Vigas sob cargas monotônicas e dinâmicas:** um estudo de 2025 testa vigas de concreto armado com bambu em diferentes configurações de superfície. Ele é relevante à seção de armadura bambu–concreto e à busca sísmica; exige triagem dos métodos e limites antes de incorporá-lo. [*Behavior of bamboo reinforced concrete beams under monotonic and dynamic loads*](https://doi.org/10.1016/j.conbuildmat.2024.139683).

Também encontrei a ABNT NBR 17043:2023, sobre colmos para uso estrutural, colheita, tratamento e classificação por diâmetro. Ela não substitui norma de produto para bambu laminado, mas merece triagem no enquadramento normativo brasileiro.

## 6. Descartes e classificações

A retirada de `ficha-rocket-stove-cfd` da gaveta estrutural se sustenta: a fonte pública identificada é sobre desenvolvimento e simulação CFD de fogão a lenha, não sobre bambu como material estrutural. [Artigo na Atlantis Press](https://www.atlantis-press.com/article/125994011).

Baixar `inbar-bru-v6n2-2025` e `gauss-2023` da contagem de fichas científicas também é conceitualmente correto se ficam classificados como registro institucional e material didático, respectivamente. Isso separa tipo documental de fidelidade científica; a conferência do conteúdo original permanece **NAO_CONFERIVEL — fonte fora do clone**.

## 7. Limites desta auditoria

Os PDFs de origem não estão no clone, conforme o brief. Por isso, a amostra de 25 não confirma literais, páginas físicas, unidades ou valores contra a fonte primária. A contagem e as comparações acima verificam o caminho entre o v5 e as fichas versionadas, além de contradições internas; não substituem conferência de fonte integral. Não usei os scripts de conferência do projeto como prova.

**Conclusão:** a rodada não está apta a aprovação. Corrigir a ausência contraditória do ensaio em mesa vibratória, limitar as conclusões de ausência ao corpus, reparar autoria e contagens da bibliografia e integrar — após triagem — as obras externas relevantes são ações necessárias.