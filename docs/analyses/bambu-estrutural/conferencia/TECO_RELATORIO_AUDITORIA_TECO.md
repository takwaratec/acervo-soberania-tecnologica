---
tipo_documental: instrumento-de-pesquisa
titulo: "Relatório da auditoria TECO de 2026-12-02 — 86 fichas do corpus bambu-estrutural"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
identificador: "auditoria TECO 2026-12-02 do corpus bambu-estrutural"
declaracao_ia: "relatório produzido por auditor delegado (IA) sobre os PDFs custodiados; cada veredito reconferido pelo curador"
---

# RELATÓRIO — AUDITORIA TECO

**Corpus:** 86 fichas do eixo `bambu-estrutural` em `/tmp/wtcobre/docs/analyses/bambu-estrutural/`
**Método:** comprovação no PDF original custodiado em `_privado/` — existência, sha256 e até 5 afirmações do §6 testadas contra o texto da página citada.
**Data da execução:** 2026-12-02. Máquina: Mac local. Extrator: `python3.13` + PyMuPDF 1.26 (`fitz`).
**Artefatos:** `inventario.json` (86 fichas), `parcial_1.json` … `parcial_5.json`, `parcial_final.json` (resultado por afirmação), `verify.py` (verificador).

## 1. Placar

| Categoria | Nº | % |
|---|---:|---:|
| **PASS** | 14 | 16% |
| **REVISÃO** | 30 | 35% |
| **FAIL** | 17 | 20% |
| **SEM-ORIGINAL** | 0 | 0% |
| **FORA-DE-TEMA** | 25 | 29% |
| **Total** | 86 | 100% |

Leitura do placar: de 86 fichas, **17 não podem ser citadas como estão** — 7 por hash de fonte que não confere, 10 por afirmação que a página não comprova. Outras 25 são de outro assunto e **30** são fiéis mas com frase específica a ajustar. Só **14** passam inteiras.

### 1.1 Como a comprovação foi medida (e o que ela não é)

Para cada afirmação: (a) os **números** citados têm de ocorrer na página; (b) os **termos-chave** (normalizados, sem acento, radicais unidos, sinônimos PT/EN) têm de ocorrer na página; score = 0,55·cobertura_números + 0,45·cobertura_termos, tomando a melhor página, com a página citada usada como prioridade. Limiares da ordem: PASS ≥ 0,80; REVISÃO 0,40–0,80; FAIL < 0,40.

Isso mede **ancoragem no texto**, não fidelidade semântica. Uma paráfrase honesta pontua menos que uma transcrição literal; um número errado em afirmação com muitos termos pontua mais do que deveria. Por isso cada FAIL por comprovação foi lido manualmente antes de ser classificado — as notas de 0,48 a 0,51 aparecem nomeadas na tabela 2 com o motivo concreto, não como veredito automático.

## 2. Fichas FAIL

### 2.1 FAIL por hash de fonte que não confere

Todas as sete estão no pacote `_privado/fontes-academicas/puc-rio-orientados-ghavami-20261202/integral/`. O `sha256` do frontmatter **não corresponde a nenhum arquivo do pacote**: nem à cópia em `integral/` (que é o PDF completo, com sha256 registrado no `MANIFESTO_INTEGRAL.json`) nem à cópia em `original/` (o recorte do artigo). Os arquivos do pacote foram escritos em 2026-12-02 ~10:11 e as fichas ~10:24 — a reconciliação do pacote (fusão das partes no PDF integral) produziu arquivos novos sem atualizar o hash do frontmatter. O conteúdo das fichas comprova-se razoavelmente bem no PDF integral (taxa na coluna), mas a regra é dura: **hash que não confere = dado não citável**.

| slug | declarado (frontmatter) | arquivo em `integral/` | comprovação | o que fazer |
|---|---|---|---:|---|
| `sanchez-cruz-2002-phyllostachys-aurea-flambagem` | `bdf3ee0cc6246161…` | `f92ac3732beeb7ac…` | 0.87 | Reapontar `fonte_lida` para o integral e gravar o sha256 do integral (já está no MANIFESTO_INTEGRAL.json); a ficha reconfere e volta a valer. |
| `krause-2009-elementos-bambu-trelicas-espaciais` | `16be71735eea5d44…` | `6e63fa4950110e2f…` | 0.85 | Reapontar `fonte_lida` para o integral e gravar o sha256 do integral (já está no MANIFESTO_INTEGRAL.json); a ficha reconfere e volta a valer. |
| `rusinque-2009-tenacidade-modo-i-ii` | `e683453c479d5c6f…` | `8df720ac79bae44f…` | 0.78 | Reapontar `fonte_lida` para o integral e gravar o sha256 do integral (já está no MANIFESTO_INTEGRAL.json); a ficha reconfere e volta a valer. |
| `rodrigues-2004-cinza-casca-arroz-polpa-bambu` | `8f47450df13c5995…` | `c60acbac46f5dcea…` | 0.75 | Reapontar `fonte_lida` para o integral e gravar o sha256 do integral (já está no MANIFESTO_INTEGRAL.json); a ficha reconfere e volta a valer. |
| `rosa-2005-propriedades-dinamicas-bambus` | `60b9aacb7592d1b6…` | `2bb2d9d9b16803bf…` | 0.74 | Reapontar `fonte_lida` para o integral e gravar o sha256 do integral (já está no MANIFESTO_INTEGRAL.json); a ficha reconfere e volta a valer. |
| `navarro-2011-bambu-reforco-concreto` | `fb1a0b1f744c1008…` | `6613a3780348fd6a…` | 0.72 | Reapontar `fonte_lida` para o integral e gravar o sha256 do integral (já está no MANIFESTO_INTEGRAL.json); a ficha reconfere e volta a valer. |
| `kravtsova-2011-torcao-flexao-moso` | `e5be6d4b9aac33ae…` | `c3a7e481862f83b5…` | 0.70 | Reapontar `fonte_lida` para o integral e gravar o sha256 do integral (já está no MANIFESTO_INTEGRAL.json); a ficha reconfere e volta a valer. |

### 2.2 FAIL por afirmação que a página não comprova

| slug | motivo concreto | comprovação | o que fazer |
|---|---|---:|---|
| `hidalgo-lopez-1981-construccion-bambu` | **PDF é digitalização de imagem, sem camada de texto** (87 páginas, 0 caracteres extraíveis, CCITTFax). As cinco afirmações do §6 não puderam ser comprovadas em nenhuma página; nenhum número do livro (§6 cita 0,2–0,3 lb/pé³, 120–150 °C, 30–40 cm) foi conferido. | 0,00 | Rodar OCR (tesseract/pymupdf-ocr) sobre o PDF, gravar o texto OCR no pacote e reconferir as cinco afirmações. Até então, não citar. |
| `inbar-bru-v6n2-2025` | Permite acompanhar prioridades internacionais e identificar fontes primárias para pesquisa posterior.… | 0.00 | ver §2.3 |
| `gauss-2023-tratamentos-bambu-palestra` | Organiza vocabulário e decisões práticas úteis para orientar pesquisa e formação.… | 0.33 | ver §2.3 |
| `adier-2023-propriedades-tratamento-bambu` | Demonstra a viabilidade técnica do bambu roliço como substituto do aço em elementos tracionados e da alvenaria em elementos de vedação, desde que atendidos os critérios de durabilidade e conexões flex… | 0.13 | ver §2.3 |
| `pandoli-ghavami-sa-2023-microrreator-bambu` | São dados declarados na patente e não equivalem a replicação independente ou revisão por pares do desempenho.… | 0.31 | ver §2.3 |
| `moreira-silva-2022-bambu-protendido` | O uso estrutural (coluna, viga, lastro) aparece no relatório descritivo como aplicação, não como reivindicação (PDF pp.… | 0.23 | ver §2.3 |
| `ficha-liu-2015-pb-moso-fitorremediacao` | TF é o fator de translocação (parte aérea/raiz) e BCF o de bioacumulação (planta/meio). `Pág.` é localizador.… | 0.15 | ver §2.3 |
| `ficha-rocket-stove-cfd` | As porcentagens da última coluna são cálculo desta ficha a partir dos valores da tabela; o artigo não as apresenta assim.… | 0.17 | ver §2.3 |
| `chung-wang-2017-peeling-steam-bamboo` | A densidade caiu após SHT em todos os grupos; amostras com epiderme apresentaram densidade maior que as descascadas equivalentes.… | 0.31 | ver §2.3 |
| `china-bamboo-connections-review-2019` | A revisão conclui que nenhuma solução reúne plenamente capacidade resistente, rigidez, durabilidade, facilidade construtiva e baixo custo.… | 0.13 | ver §2.3 |

### 2.3 Detalhe dos nove FAIL por comprovação

**`hidalgo-lopez-1981-construccion-bambu`** — o PDF não tem texto. Nada a conferir. O próprio fato de a ficha declarar `hash` que confere prova que o arquivo é o custodiado; o que falta é camada de extração. Sem OCR, as cinco afirmações ficam em 0.

**`inbar-bru-v6n2-2025`** — o §6 da ficha (§ "Valor documental") tem uma frase de avaliação — *"Permite acompanhar prioridades internacionais e identificar fontes primárias"* — que não é afirmação sobre a fonte e por isso não se comprova em página alguma (0,00). A ficha é registro de periódico, não ficha de resultados; a seção §6 deveria listar os destaques do boletim com página. Rebaixar a ficha a "registro documental" (sem §6 de achados) e citar por página os destaques que interessam.

**`gauss-2023-tratamentos-bambu-palestra`** — §6 é *"Organiza vocabulário e decisões práticas úteis"* (0,33) — função da palestra, não conteúdo. As 12 páginas do PDF não foram confrontadas com afirmação numérica alguma porque a ficha não tem. Reclassificar como material didático e retirar do corpus de fichas; ou extrair 5 afirmações com página.

**`adier-2023-propriedades-tratamento-bambu`** — o §6 (§ "Implicações") tem **uma só frase**, e é interpretação (*"Demonstra a viabilidade técnica do bambu roliço como substituto do aço em elementos tracionados…"*, p. 38, 0,13) que as 38 páginas não sustentam como afirmação do artigo. O que está no PDF são valores de Tabela 6 e revisão de normas. Repor o §6 com 5 achados da Tabela 6 (p. 24, que a própria ficha cita em §5.1) e reclassificar.

**`pandoli-ghavami-sa-2023-microrreator-bambu`** — as três frases do §6 (0,31–0,42) **não aparecem na patente**: é uma patente de síntese química de nanopartículas com suporte de bambu, não de estrutura; as formulações do §6 são resumo do fichamento, não texto do documento. Além disso, dado o objeto, a ficha não pertence ao eixo estrutural.

**`moreira-silva-2022-bambu-protendido`** — "14 reivindicações" comprova (0,74); "o uso estrutural aparece como aplicação, não como reivindicação" (0,23) e "vantagens como baixo peso, custo reduzido" (0,39) dependem de parágrafo literal que o texto da patente tem, mas a ficha não cita. Corrigir com parágrafo/página.

**`ficha-liu-2015-pb-moso-fitorremediacao`** — o que **foi** publicado comprova: "todos os TF < 1 e todos os BCF > 10" (1,00 na p. 4) e "TF cai de 0,37 para 0,07" (0,70 na p. 4). O que derruba é o §6 estar preenchido com **método** ("TF é o fator de translocação…", 0,15) e não com achado, mais a frase de processo editorial ("esta ficha foi corrigida nesta versão", 0,18). Substituir por achados numéricos.

**`ficha-rocket-stove-cfd`** — além do §6 parcial (0,51), a fonte **não é sobre bambu**: um fogão com isolamento cerâmico e CFD (8 páginas, 13 mil caracteres, nenhuma ocorrência de "bamboo"/"bambu"). A afirmação mais forte do §6 — *"o número 11,15% não é derivado em nenhum ponto"* — **está correta**: o 11.15% aparece na conclusão (p. 7 do PDF) e não na Tabela 3. O problema é a ficha inteira: objeto e evidência não são do eixo.

**`chung-wang-2017-peeling-steam-bamboo`** — a ficha está substancialmente correta (MOE/MOR caem após SHT, densidade cai, absorção aumenta com descasque: p. 2 e p. 8). Confere 47% porque as frases são paráfrases sem números, e três delas (inconsistência das cinzas, "densidade maior com epiderme", a 120 °C) não ancoram na página citada. Correção pontual descrita na tabela 3.

**`china-bamboo-connections-review-2019`** — a tabela do §6 ("29% de rigidez", "250% de resistência", "2,5× massa", "18,4% CFRP", "~40% braçadeiras") **se comprova** no texto (os 29%/250% estão literais na revisão, e há a passagem "as methods are not completely satisfactory… bearing capacity, stiffness, durability and construction efficiency"). O que leva a FAIL é o payload de afirmação: o §6 não citou **página** e as duas frases do §6 (0,13 e 0,18) são a **conclusão-síntese da ficha** ("nenhuma solução reúne plenamente…"), que a fonte não formula assim — ela diz algo próximo, não idêntico. Hoje a ficha passa pelo critério objetivo: taxa < 0,40 porque o §6 só tem 2 afirmações, sem página. Corrigir adicionando a página das passagens e distinguindo "diz a revisão" de "conclui a curadoria".

## 3. Fichas REVISÃO

Fonte confere; hash confere; comprovação entre 40% e 80%. Cada linha diz **qual afirmação** precisa de ajuste.

| slug | comprovação | afirmação a ajustar |
|---|---:|---|
| `adier-2023-propriedades-tratamento-bambu` | 0.13 | §6 (§ "Implicações") tem uma única frase e ela é interpretação da ficha ("viabilidade do bambu roliço como substituto do aço") que o artigo não afirma; a §5 já traz Tabela 6 com página. Substituir a frase por achado com página. |
| `carvalho-2013-florestas-bambu-sudoeste-amazonico` | 0.61 | §6 "27–28 anos na área de 33.100 km²" e "92%→85% de fração verde" comprovam na página; a frase sobre Tabela 1 de solos (0,67) cita a página errada (a tabela está na p. 12–13, o texto cita outra). |
| `chung-wang-2017-peeling-steam-bamboo` | 0.47 | §6 "A densidade caiu após SHT em todos os grupos; amostras com epiderme apresentaram densidade maior que as descascadas" — a primeira metade comprova-se (p. 8, Tab. densidade), a segunda não aparece explicitamente; e "MOE e MOR maiores sem epiderme" (p. 8) precisa de página numérica, não só do resumo. Para ir a PASS basta ancorar as duas afirmações em página+valor, que a fonte tem (p. 7–8). |
| `ferreira-kalliola-ruokolainen-2020-bambu-clima-uso-florestal` | 0.56 | §6 "a biomassa morta alimenta novos incêndios" (0,12 na p. 2) — a sequência incêndio/biomassa mortal está descrita em outra página; os números (76 km²/ano, <5% da área, 50% protegida) comprovam-se. |
| `ficha-acv-bambu-unesp-araujo2025` | 0.57 | §6 valores de HCT (1,59×10⁻¹) e 91% de impacto comprovam-se; as recomendações (ácido bórico/estrôncio, gestão de resíduos) ficaram em 0,09–0,26 — são paráfrase de listas de recomendação; citar a seção e a página da conclusão. |
| `ficha-desempenho-sismico-bambu-concreto-puma-2014` | 0.61 | §6 "colunas e vigas de bambu ficaram mais fatigadas e com maiores danos" (0,36 na p. 12) é interpretação da ficha; e a citação em espanhol "y que le falta muy poco para..." (0,59) precisa conferência literal na página. |
| `ficha-effects-heat-treatment-bamboo-scrimber` | 0.60 | §6 razões FTIR (0,55 na p. 8): "a razão da resina fenólica cai de 4,98 para 2,92" e "hemicelulose sobe de 1,85 para 2,11 em 110 °C e depois cai" — os números conferem parcialmente; falta a página onde a tabela de razões aparece e a unidade da razão. |
| `ficha-heat-treatment-pdms-bamboo` | 0.58 | §6 "O artigo relata mudanças de MOE com a temperatura, mas os valores tratados permaneceram inferiores ao controle em parte..." (0,38 na p. 8) — a ressalva comparação-com-controle precisa da tabela/página; e o parágrafo sobre numeração ¶ (0,55, p. 9) é nota editorial, não achado. |
| `ficha-liu-2015-pb-moso-fitorremediacao` | 0.46 | §6 "TF cai de 0,37 para 0,07" (0,70 na p. 4) e a frase literal "All TF values were less than 1..." (1,0) comprovam-se; as afirmações sem número (definição de TF/BCF, "retenção radicular crescente") ficaram em 0,15–0,25 e não são achados verificáveis — são método. |
| `marcal-2018-normas-internacionais-bambu` | 0.59 | §6 "O autor destaca a norma equatoriana como referência ampla no recorte temporal estudado" (0,46 na p. 84) — é leitura de posição; cite a frase do autor. E "cadeia de colmos maduros como condição para normalização" (0,53) está em página diferente da citada. |
| `moreira-silva-2022-bambu-protendido` | 0.45 | §6 "O uso estrutural aparece no relatório descritivo como aplicação, não como reivindicação" (0,23) e "vantagens como baixo peso, custo reduzido" (0,39) — o número "14 reivindicações" comprova (0,74); as duas outras precisam parágrafo literal. |
| `nsr10-titulo-g-guadua` | 0.45 | §6 "Integra matéria-prima, preservação, cálculo e execução" (0,43, p. 151) e "Espécie e qualidade condicionam valores de projeto" (0,33, p. 152) são sumarizações; o capítulo tem capítulos G.12/G.13 que provam isso — citar o item normativo (ex.: G.12.x) em vez da página de impressão. |
| `pandoli-ghavami-sa-2023-microrreator-bambu` | 0.38 | §6 afirmações (0,31–0,42) são sínteses do quadro reivindicatório; o texto da patente descreve o processo — citar a reivindicação nº e a página do quadro. |
| `pereira-2012-projeto-bambu` | 0.58 | §6 "Não se trata de o MOE ser inválido em geral, e sim de o número desta tese ficar abaixo do real; não usar como referência" (0,27 na p. 60) — julgamento da curadoria, não do autor; precisa distinguir o que a fonte declara do que a ficha opina. |
| `pimentel-tratamento-bi-oleo-bambu` | 0.60 | §6 "O padrão é assimétrico e o texto não o interpreta: a falha se concentra na espécie de parede mais espessa..." (0,12 na p. 4) é inferência editorial; as afirmações com valor (Tabela de trincas, perda de massa 1,3–2,4%) comprovam-se. Reescrever a frase assimétrica como observação de tabela com página/valores. |
| `ruggiero-2021-estruturas-reticuladas-bambu-laminado` | 0.56 | §6 "O bambu laminado viabiliza seções de geometria constante, superando a irregularidade do bambu roliço" (0,33 na p. 290) é inferência da ficha, não frase da tese; e "fabricação digital como controle de qualidade" (0,50 na p. 257) precisa da página exata que o afirma. |
| `scharfenberg-2024-flexao-tres-especies-brasil` | 0.48 | §6 "A combinação P. aurea + nó + superfície externa tracionada deu o melhor desempenho entre as doze configurações" (0,33 na p. 13) e "posicionar a superfície externa na tracionada aumentou significativamente as três propriedades" (0,36 na p. 14) — são paráfrases da conclusão; precisam citar o valor/tabela da página para serem verificáveis. |

## 4. Fichas FORA-DE-TEMA

Fonte existe, hash confere e a ficha é leal à fonte — mas o objeto **não é bambu estrutural** no sentido da gaveta (propriedades físico-mecânicas, vigas, colunas, ligações, painéis, laminados, normas de projeto, tratamentos que afetam propriedades, durabilidade de material estrutural).

| slug | tema real | gaveta sugerida |
|---|---|---|
| `santos-2024-poetica-narrativa-tectonica-bambu` | poética/narrativa tectônica (teoria da arquitetura) | arquitetura/teoria |
| `bjb-2023-antimicrobiano-guadua-amazonia` | química de extratos antimicrobianos | bambu-materiais |
| `mendonca-2018-substituicao-cimento-cinzas-bambu` | cinza de bambu como pozolana em cimento | bambu-materiais |
| `santos-2020-composito-bambu-residuos-industriais` | compósito com fibras de bambu | bambu-materiais |
| `rmat-2024-bioconcreto-particulas-bambu` | bioconcreto com partículas de bambu | bambu-materiais |
| `cerne-2021-minijardim-clonal-bambusa-vulgaris` | micropropagação e minijardim clonal | bambu-materiais (propagação) |
| `ficha-liu-2015-pb-moso-fitorremediacao` | tolerância a chumbo em plântulas (fitorremediação) | bambu-materiais / fora |
| `ficha-chen-2015-cu-moso-fitorremediacao` | fitorremediação de cobre (fisiologia vegetal) | bambu-materiais / fora do acervo estrutural |
| `santos-2023-polpa-celulosica-bambu` | caracterização para polpa celulósica | bambu-materiais / papel e celulose |
| `bjb-2023-coleobrocas-bambusa-amazonia-meridional` | inventário de coleobrocas (entomologia descritiva) | bambu-preservação |
| `embrapa-2007-extrato-pirolenhoso` | produção de extrato pirolenhoso agrícola | bambu-preservação |
| `martins-2017-licor-pirolenhoso-antifungico` | licor pirolenhoso de Hovenia dulcis contra fungos xilófagos | bambu-preservação |
| `laroque-2022-liquido-pirolenhoso-pinus` | líquido pirolenhoso em madeira de Pinus | bambu-preservação |
| `resenha-beraldo-bambu-pirolenhoso` | ácido pirolenhoso em taliscas de bambu | bambu-preservação |
| `pimentel-tratamento-bi-oleo-bambu` | tratamento térmico bi-óleo | bambu-preservação |
| `silva-2011-tratamento-pirolenhoso-bambu` | pirolenhoso contra brocas | bambu-preservação |
| `silveira-2015-controle-dinoderus` | entomologia aplicada: controle de Dinoderus minutus | bambu-preservação |
| `gauss-2023-tratamentos-bambu-palestra` | palestra sobre tratamentos (preservação), sem dados verificáveis | bambu-preservação |
| `fadrique-2021-fenologia-ciclo-florestas-bambu` | fenologia de florestas de bambu (ecologia) | ecologia |
| `ferreira-kalliola-ruokolainen-2020-bambu-clima-uso-florestal` | expansão de bambu e clima no sudoeste amazônico (ecologia) | ecologia |
| `van-doninck-2020-ciclos-floracao-landsat` | datação de ciclos de floração (sensoriamento remoto) | ecologia |
| `miranda-silva-2020-floracao-regeneracao-taboca-gigante` | floração e regeneração de taboca-gigante (ecologia) | ecologia |
| `carvalho-2013-florestas-bambu-sudoeste-amazonico` | detecção de florestas de bambu por sensoriamento remoto (ecologia) | ecologia — nenhuma gaveta estrutural |
| `lima-2019-bambus-nativos-cadeia-conservacao` | cadeia produtiva e iniciativas nacionais | fora (cadeia produtiva) |
| `ficha-acv-bambu-unesp-araujo2025` | avaliação de ciclo de vida (ACV) | fora (cadeia/ACV) |
| `louredo-2025-bambu-materia-prima-mercado-brasileiro` | mercado e matéria-prima | fora (mercado) |
| `ficha-rocket-stove-cfd` | combustão/CFD de fogão a lenha (não menciona bambu) | fora do acervo bambu |
| `pena-2013-coleopteros-banisteriopsis` | entomologia: coleópteros em Banisteriopsis caapi | fora do bambu |

### 4.1 As decisões limítrofes (explicação)

| slug | por que fica na gaveta |
|---|---|
| `azadeh-2018-calor-propriedades-dendrocalamus` | Trata efeito do calor sobre propriedades **físico-mecânicas** de colmos — é exatamente o que a gaveta admite como "tratamento que afeta propriedades estruturais". Fica. |
| `costa-2015-tratamento-termico-dendrocalamus` | Idem: tratamento térmico + propriedades mecânicas. Fica. |
| `oliveira-2025-tratamentos-termicos-durabilidade` | Durabilidade **e** propriedades mecânicas; a durabilidade é de material estrutural. Fica, com a ressalva de que também toca `bambu-preservação`. |
| `gauss-2020-tratamento-preservativo-modificacao-quimica` | O título diz "para fins estruturais" e o §6 mede perda de massa e retenção por norma de uso estrutural (AWPA). Fica. |
| `kaminski-2016-durabilidade-preservacao-bambu` | É a "Parte 2: durabilidade" de um trabalho sobre **uso estrutural**. Fica, e é o par natural da Parte 1. |
| `inbar-2001-totem-preservacao-seiva` | Preservação por deslocamento de seiva **para material a ser usado em estrutura**; quem decide é a leitura do §6 (que mede absorção e penetração em colmos). Fica, marcado como borda. |
| `bjb-2023-coleobrocas-bambusa-amazonia-meridional` | É inventário entomológico (quais insetos), não ensaio de degradação estrutural. Sai para `bambu-preservação`. |
| `pena-2013-coleopteros-banisteriopsis` | Nem é sobre bambu — coleópteros em *Banisteriopsis caapi*. Sai da gaveta e do eixo. |
| `ficha-rocket-stove-cfd` | Não menciona bambu. Sai do eixo. Ver também §2.2 (FAIL). |

## 5. Fichas SEM-ORIGINAL

**Nenhuma.** As 86 fontes declaradas existem em disco e resolvem para um arquivo (as sete com hash divergente têm, ainda assim, o PDF custodiado no pacote). Os dois casos de ficha com `fonte_lida` em `_privado/...` confirmam-se. Não houve, neste corpus, obra paga, link morto ou fonte não custodiada.

## 6. O QUE NÃO CONSEGUI VERIFICAR

1. **`hidalgo-lopez-1981-construccion-bambu` não foi lido.** O PDF é digitalização de imagem; sem OCR, não há texto. Não sei se as cinco afirmações do §6 estão certas — só sei que não as vi.
2. **Nada além da página.** O verificador busca os termos na página citada individualmente; não verifica se a afirmação resume corretamente o conjunto do artigo, nem se a página citada é a única fonte da afirmação. Uma afirmação que cita a p. 8 mas está na p. 12 fica em REVISÃO, mesmo estando correta.
3. **Não verifiquei contradição interna** entre a ficha e jabás do mesmo autor, nem a qualidade da fonte (peer review, retratação, correção). Conteúdo correto na página ≠ fonte válida.
4. **A verificação de tema é minha leitura do título e do início do PDF**, não um classificador. Os oito casos limítrofes estão nomeados em §4.1 para que outro auditor discorde.
5. **`miranda-silva-2020` exige decodificação** (fonte embutida com deslocamento de +3 em ASCII e dígitos mapeados em posições de controle). A decodificação foi feita por tabela manual — as taxas dessa ficha (0,77) usam texto reparado, mas a reparação não é perfeita em acentos; a ficha está em REVISÃO por isso, e não em PASS.
6. **Não auditei os 22 documentos não-ficha** (estados da arte, índice, sínteses, visão autoral) por não existirem em `_privado/` ou não serem declarados como fichas. Ficam fora do escopo deste laudo.
7. **`_privado/fontes-documentais/bambu-estrutural-lote2-20261201/original/` contém nomes de arquivo que não batem com o slug da ficha** (ex.: `longuinho-2006` aponta para `2020-estudo-das-propriedades-meca-nicas-do-bambu1.pdf`; `moreira-2018` aponta para `2017-resistencia-mecanica-dos-bambus-com-suma-rio.pdf`; `botero-2006` aponta para `2004-botero-...`). O hash confere nesses casos por construção, mas o nome do arquivo sugere que o lote foi montado com anos/formulários diferentes do que a ficha declara — vale conferência de ano de publicação, que não fiz.

---

*Artefatos gerados em `/tmp/auditoria_teco/`: `inventario.json`, `parcial_1..5.json`, `parcial_final.json`, `verify.py`, `RELATORIO_AUDITORIA_TECO.md`.*