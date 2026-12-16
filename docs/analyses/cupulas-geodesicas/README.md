---
schema: ACERVO_README_GAVETA_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: indice-tematico
aberta_em: 2026-11-28T17:16:11Z
ledger_commit: d5c81cb4
titulo: "Cúpulas Geodésicas — análise documental do eixo"
estado_documental: em-revisao-documental
homologacao_automatica: false
versao: 1
data_revisao: 2026-11-28
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
---

# Cúpulas Geodésicas

Gaveta de um **eixo próprio** de pesquisa. Não é subdivisão do eixo bambu: **bambu estrutural é
subdivisão do eixo bambu; cúpulas geodésicas é estudo à parte**, com fichas próprias e **referência
cruzada** ao eixo bambu por arquivo-stub.

## O objeto, em duas metades que não se misturam

**1. A cúpula geodésica como estudo** — arquitetura, forma, origem, história. O domo geodésico como
sistema construtivo: as patentes de Fuller (1954) e South (1979), a engenharia da casca, o
comportamento térmico e energético, a ação do vento e dos eventos extremos, a regulação e o
financiamento imobiliário, os materiais do envelope.

**2. A cúpula geodésica como proposição** — o enfrentamento das crises climáticas, em duas frentes
distintas: **habitação sustentável** e **abrigo temporário e emergencial**. É aqui que a TAKWARA e o
PU vegetal entram, e é aqui que a gaveta se encontra com o eixo bambu.

A separação é o que impede a gaveta de virar guarda-chuva: a metade 1 é história e ciência da forma;
a metade 2 é proposição com consequência prática.

## O que NÃO entra aqui

- **bambu estrutural**, tratamento, fitossanitário, carbono — são gavetas do eixo bambu, e têm dono
- **boro**, **pu-vegetal**, **cobre** — gavetas próprias, cada uma com o seu regime

Ficha de bambu que sirva à cúpula entra por **stub de referência cruzada**, nunca por cópia. Duas
fichas do mesmo texto em duas gavetas divergem na primeira correção e a auditoria seguinte reprova
por integridade antes de ler o conteúdo.

## Estado do corpus — 28/11/2026

> **LIMITE DE VERIFICAÇÃO, declarado no topo.** O corpus herdado (`DOM-HAB-R1`, 917 arquivos,
> 317 MB) e os binários recuperados vivem em `_privado/`, que **o repositório ignora**: eles **não
> acompanham worktree nem clone**. Todo número deste corpus que dependa deles — contagens, bytes,
> páginas, `sha256` — é verificável **apenas na base local**. Auditor externo que clone o repositório
> verá os documentos e **não verá a fonte**, e a resposta correta para ele é `NÃO MEDIDO`, não
> `CONFERE`.

**Fase: revisão documental.** Não é homologação, não é Release 2. A R4 está em curso; o Release 2
será o congelamento do repositório homologado ao final dela.

**Auditoria interna de 28/11/2026: veredito `REPLANEJAR`** — 14 alvos atacados, 9 sustentados, 4
parciais, 1 refutado. Os bloqueantes e o que mudou por causa deles estão em
`04-auditoria-teco-e-reparos.md`.

**Segunda auditoria, de conciliação: veredito `DIVERGENTE`** — 14 alvos, 3 confirmados, 6 parciais,
4 divergentes, 1 não verificável. Em `06-auditoria-conciliacao.md`.

**Dois critérios fecharam em 30/11, sem contrato admitido:** C3 (ponteiro da herança) e C4 (recorte
enumerado) agora têm arquivo. E C5.b fechou na metade que era da R4: os dois recuperados estão
custodiados no Drive, verificados por hash do provedor **e** reabertura.

**Estado em 2026-12-16:** o **contrato** da frente foi admitido em 06/12/2026
(`CUPULAS-GEODESICAS-AUDITORIA-20261205-R1`), e a frente está `ABERTA` no registro R4 — é o espelho de
`governanca/frentes/CUPULAS-GEODESICAS.json`. Esse espelho ainda carrega a medição de 02/12/2026
(13 fichas, 71 unidades) e a nota de que a custódia não existia; os números desta página foram
remeçidos em 16/12/2026 e estão no quadro abaixo. **A gaveta não homologa nada por si: a homologação
é ato do soberano, documento por documento.**

| documento | o que traz |
|---|---|
| `00-relatorio-de-corpus.md` | inventário real: o que a herança tem, o que a frente desta semana acrescenta, e o que falta |
| `01-conflito-de-registro.md` | por que a gaveta nasceu com frente nova em vez de reusar `CALCULADORA` |
| `02-recuperacao-dos-dois-binarios.md` | dois PDFs que eram placeholders de 481 e 95 bytes — um recuperado, um bloqueado com motivo medido |
| `03-cruzamento-fonte-ficha.md` | **o mapa de identidade**: código de endpoint × catálogo × ficha pública × DOI/versão. Produzido por exigência da auditoria Teco, que reprovou a consolidação sem ele |
| `04-auditoria-teco-e-reparos.md` | o parecer interno, os bloqueantes e o que cada reparo mudou |
| `05-correcoes-ao-pacote-herdado.md` | o que foi renomeado no pacote, o que **não** foi editado, e por quê |
| `06-auditoria-conciliacao.md` | a auditoria de ponteiros e registros: **`DIVERGENTE`**, e a autorização é **`NÃO SEI`** |
| `ponteiro-heranca-dom-hab-r1.json` | **o ponteiro da herança** (C3): pacote `DOM-HAB-R1` por referência, com bytes, contagens e os recuperados custodiados no Drive com `sha256` e `drive_id` |
| `fichas/` (20 arquivos) | **as fichas próprias do eixo**, no molde R4 com `ficha_id` por sobrenome de autor, DOI e fonte conferida por `sha256` |
| `07-fichas-com-endereco-errado.md` | o registro de que `P03-01` e `P03-02` são do eixo `pu-vegetal` e já estão publicadas lá |
| `08-extracao-propria-e-variancia.md` | **por que `04_canonical/` não é fonte**: cada PDF foi re-extraído, e a comparação página a página revelou 41 % de perda em uma das oito |
| `09-retrato-do-corpus.md` | **o retrato do corpus a ser homologado, com o estado da arte por pergunta do eixo** — o que o corpus sustenta, o que não sustenta, e o que falta |
| `unidades/` | **análise semântica por unidade de todas as 34 fontes** — 167 unidades (162 PASS, 5 REVISAR), cada uma com página, texto literal, papel semântico, sujeito, verbo, modalidade, valor tipado e decisão. Índice em `unidades/_indice.json` |
| `10-mapa-de-cobertura-artigo.md` | artigo proposto × corpus medido: as ocorrências sem ficha (mapa de 2026-12-05) |
| `11-faghih-duas-publicacoes.md` | as duas versões de Faghih comparadas; a de periódico é **anterior** e está fechada |
| `12-aquisicao-jena-kumamoto-osaka.md` | aquisição nova: Jena **obtida**, Kumamoto **parcial com achado negativo**, Osaka **não obtida** |
| `13-politica-de-descarte.md` | o que se custodia e o que se descarta — e por que Minke passou batido (título buscado era o subtítulo) |
| `13-politica-de-descarte.md` | o que se custodia e o que se descarta — e por que Minke passou batido (título buscado era o subtítulo) |
| `14-encerramento-auditoria-teco-r1-r2.md` | encerramento da rodada adversarial: R1 reprovou (3 pontos), R2 fechou (0). Registra a limitação conhecida **uma vez** |
| `auditoria/` | pareceres do Teco (R1 e R2) transcritos com proveniência, e os briefs que os originaram |
| `recorte-do-eixo.json` | **o recorte enumerado** (C4): cada ficha com caminho, `sha256`, gaveta de origem e modo (`STUB` × `PROPRIA`) |

### A herança — pacote `DOM-HAB-R1`, por referência

`_privado/fontes-documentais/DOM-HAB-R1/` — **917 arquivos, 317 MB**, 29 fontes em seis blocos.
**Herda-se por referência ao pacote, não por cópia:** a R1 nunca custodiou binários. A custódia dos
binários é da R4 e foi feita em lotes no Drive — 25 objetos declarados em
`PONTEIRO_CUSTODIA_FONTES_20261206.json`, com `sha256` e origem; os demais continuam só na base local.

A pacote `DOM-HAB-R1` **não é alterado**. Ele é histórico, e fica marcado como `superseded` até a
homologação do Release 2 — marcado, não apagado.

### O achado que redimensiona a gaveta

As fichas de cúpula **já estão publicadas** — não no pacote, mas em `docs/analyses/fundamentos/`,
sob nomenclatura de autor:

`fuller-1954-building-construction` · `south-1979-building-structure-method` ·
`park-et-al-2022-wind-pressure-spherical-domes` · `faghih-bahadori-2011-thermal-performance-domed-roofs` ·
`gonzalez-aviles-et-al-2024-energy-benefits-geodesic-domes` ·
`mncwango-allopi-2019-expanded-polystyrene-dwellings` · `fema-2021-safe-rooms-tornadoes-hurricanes` ·
`santos-2021-cupula-geodesica-analise-numerica`

**Consequência:** esta gaveta nasce com **stubs**, não com fichas duplicadas. Ficha própria cabe só
ao que ainda não tem nenhuma — Ripper/LILD, Seixas 2024, Barth 2016, Salcido 2016, as normas, e o
que a frente desta semana apurou.

**Mas a decisão de stub não se toma pelo código de endpoint.** A auditoria Teco mostrou que os
códigos da herança estão **deslocados em relação ao catálogo mestre** (a partir de González, todo o
resto está +1), e que `A03` significa coisas diferentes nos dois lados. O mapa correto está em
`03-cruzamento-fonte-ficha.md`: a identidade da obra é **autor + ano + DOI/versão**; o código é
apenas proveniência.

**Três consequências desse cruzamento que mudam o plano:**
- **Park não está ausente** — está em `fundamentos/`. O PDF em `03_originais` trazia o nome de outro
  autor (`A03-S1_**Jiang**_2022_...`) e **já foi renomeado** para
  `A03-S1_Park_2022_Wind_Pressure_Spherical_Domes.pdf`, `sha256` idêntico. O cabeçalho de extração
  da herança **continua errado e não foi editado**: é registro de época, corrigido por anexo em
  `05-correcoes-ao-pacote-herdado.md`.
- **O catálogo de gavetas está publicado numa branch, não na `main`.** Quem rodar o validador a
  partir de um checkout de `main` **não verá** `cupulas-geodesicas` e recusará o escopo. É o estado
  real enquanto o merge não for autorizado.
- **Faghih são duas publicações** — a WREC (DOI `10.3384/ecp110571946`) e o artigo de *Energy and
  Buildings* (DOI `10.1016/j.enbuild.2011.01.002`). Ficham-se as duas, com nota de relação.
- **Santos 2021 não está no catálogo nem na herança** — é ficha do acervo público sem proveniência
  no corpus herdado, e entra com essa declaração.

## O que já existe e serve de régua

O pacote herdado deixou quatro instrumentos que **decidem** o que a gaveta pode afirmar. Nenhuma peça
pública desta gaveta é escrita sem passar por eles:

| instrumento | onde | o que decide |
|---|---|---|
| `DO_NOT_SAY_REGISTER.md` | `DOM-HAB-R1/12_sintese/` | nove formulações **proibidas**, com a substituição correta |
| `EDITORIAL_FACTCHECK_MATRIX.tsv` | idem | claim por claim, o que está sustentado |
| `RIPPER_LILD_SOURCE_GAP_REGISTER.tsv` | idem | as lacunas P0 do LILD, com o item exato a obter |
| `ZENODO_BIBLIOGRAPHIC_AUDIT_V1.tsv` (69 ref.) + `ZENODO_NORMATIVE_AUDIT_V1.tsv` (22 normas) | idem | o que já foi conferido contra DOI e catálogo |

## O que a gaveta NÃO tem, e sabe que não tem

- **ACV de estrutura espacial de bambu efêmera**, berço-ao-túmulo, com desmontagens declaradas
- **norma de domo geodésico de bambu como sistema** — a NSR-10 colombiana G.9.3(c) nomeia "cúpulas
  geodésicas", mas não de bambu
- **ensaio de empuxo de colmo oco** — só a ISO/WD 26546, em rascunho
- **norma brasileira de incêndio para bambu** — a NBR 16828-1 remete a normas de outros materiais
- **ciclagem de montagem em colmo inteiro** — o melhor publicado parou em 4 ciclos
- **o IASS-SLTE 2014, a tese de Lucas Ripper (2015) e o artigo de Moreira et al.** — registrados
  como P0 desde setembro e ainda não adquiridos

## Próximos passos, na ordem

1. Triagem das 29 fontes do catálogo mestre: ficha própria, stub, ou já publicada
2. **Custódia dos binários** — os 10 PDFs válidos ganham hash; os 2 placeholders vão para falha de
   coleta, não para lacuna de mérito
3. Regeneração das 10 fichas do pacote no molde R4 (**sobrenome de autor**, nunca código de endpoint),
   **depois** de reconciliar o mapa de identidade de `03-cruzamento-fonte-ficha.md`
4. Fichas novas do que a frente desta semana trouxe
5. Stubs de referência cruzada com bambu, boro e PU vegetal
6. Reconciliação do aparelho editorial da herança
7. **Só então** o artigo e o depósito Zenodo

**Sobre o ensaio autoral:** não existe DOI Zenodo. O que existe é o aparelho de publicação pronto
(metadados InvenioRDM, appendices, gate checklist, cinco matrizes). Falta o depósito — e o
`PUBLICATION_MASTER_R2` ainda precisa de reconciliação com o que a frente apurou.
