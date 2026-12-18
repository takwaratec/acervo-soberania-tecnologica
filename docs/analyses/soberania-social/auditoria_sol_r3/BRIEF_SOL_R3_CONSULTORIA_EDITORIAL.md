---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Soberania Social — brief da rodada Sol R3: consultoria editorial do corpus do Release 2"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-18
---

# BRIEF — auditoria externa (Sol), rodada R3 — consultoria editorial do corpus do Release 2

Você é consultor editorial. A pergunta desta rodada não é "o texto está fiel à fonte" (isso foi a
R1, 2026-12-16, e a reauditoria R2). A pergunta é o que a **Editoria Sol** aconselha ao autor
sobre o que o estado da arte da gaveta SOBERANIA-SOCIAL deve citar deste repositório, para
direcionar o leitor ao acervo científico que existe nas outras gavetas — e sobre o que o
**Release 2** do acervo deve conter, tendo a soberania social como um dos eixos.

**Você tem permissão escrita para me contradizer.** Se concluir que uma recomendação editorial
minha ou uma escolha de recorte está errada, escreva isso em maiúsculas antes de qualquer outra
coisa. O que se pede é que o leitor do acervo seja bem servido, não que a tese passe.

## Objeto

O corpus do Release 2 é o repositório `takwaratec/acervo-soberania-tecnologica`, na `main`.
O objeto desta consultoria é o conjunto abaixo, em dois planos:

**Plano 1 — a gaveta SOBERANIA-SOCIAL (o eixo social do Release 2).**
- `docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V12.md` — 78.602 B, sha256
  `50c6d06da444e693…`, 13 seções `##`, 53 obras na bibliografia numerada; cópia congelada em
  `material/PUBLICADO_prosa.md` (78.602 B, `50c6d06da444e693…`). Só ela é objeto de leitura
  editorial da prosa.
- `material/PUBLICADO_leitura.html` — a mesma peça em HTML (88.075 B, `a3a47e1fb01e021f…`).
- `material/fichas/*.md` — as 41 fichas das obras citadas no texto.
- `material/MANIFESTO_FONTES_SOL.json` — 46 PDFs em custódia privada: obra, arquivo, bytes,
  sha256, gaveta, ficha (cópia do estado de `auditoria_sol_r1/`).
- `material/CONFERENCIA_DE_CUSTODIA_20261218.md` e `material/REVISITA_FRENTES_20261218.md` —
  o que a frente custodiou (46 de 46 conferem com o manifesto em 18/12/2026) e o estado
  medido das gavetas que o texto cita.
- `material/os-tupinamba-em-rouen-e-o-horror-de-montaigne.md` — nota de 18/12/2026 sobre a cena de
  Rouen e a leitura do horror em Montaigne (acabou de entrar na v12; cópia no pacote para o link
  da v12 resolver).

**Plano 2 — o corpus do repositório (o acervo científico que o leitor pode alcançar).**
As outras gavetas de `docs/analyses/` e seus estados da arte. A consultoria pede um conselho de
curadoria editorial: quais desses eixos o texto de soberania social deve citar (e com que
forma), e como o Release 2 deve apresentá-los ao leitor.

### Mapa do corpus do Release 2 (medido em 18/12/2026, `main` = `47000cfc`)

Universal (medido na `main` de 18/12/2026, **antes** do pacote R3): 31 gavetas em `docs/analyses/`
(mais `docs/analyses/index.md` na raiz), 1.216 arquivos `.md` somando as 31 gavetas e o índice da
raiz — a cópia congelada tem os 1.216 mais 47 arquivos `.md` do próprio pacote R3
(`auditoria_sol_r3/`), e a contagem feita sobre a cópia dá 1.263 (é a cópia, não a `main`, que
acrescenta 47). Por `tipo_documental` (só os da `main`, antes do pacote): 329 `ficha-cientifica`,
278 `ficha-academica`, 214 `instrumento-de-pesquisa`, 62 `estado-da-arte`, 51
`laudo-ou-certificado-de-ensaio`, 46 `sintese-critica`, 40 `norma-ou-regulamento`, 30
`documento-institucional`, 24 `indice` e o resto até 1.216.

Gavetas com estado da arte publicado (`tipo_documental: estado-da-arte`), data do front matter:
- `reforma-agraria-agrofloresta` — «Reforma agrária, agroecologia e sistemas agroflorestais: o
  que 53 leituras medem e o que ainda não medem» (17/12/2026; 54 fichas, 53 lidas por página, 1
  bloqueada; 44 obras citadas; HTML ao lado).
- `athis` — «O técnico que a lei criou e o dinheiro que ninguém vinculou» (10/12/2026; 26 obras;
  23 seções; 116 objetos custodiados; 76.565 B).
- `bambu-estrutural` — V7 «Construir com bambu: o que este corpus mede, e o que ainda não
  mede» (17/12/2026; 102 refs; 100 fichas citadas).
- `bambu-tratamento` — v13 «Tratamento químico do bambu: durabilidade, exposição e custo
  ambiental» (17/12/2026; 130.008 B) e `LEITURA_...` para leitor não especialista.
- `bambu-tratamento-sustentavel` — v1 «Tratamento sustentável do bambu: o que pirolenhoso,
  vinagre …» (17/12/2026; 4 fichas).
- `bambu-botanica` — «O bambu, a planta e o nome» e «O bambu, a gramínea que virou metal»
  (16/12/2026).
- `bambu-exotico-e-nativo` — «O bambu exótico está medido em pontos, não em escala»
  (16/12/2026).
- `educacao-catedra` — «A cátedra do bambu e a importância da educação» (16/12/2026).
- `tratamentos-naturais` — «Bambu preservado sem biocida de risco» (17/12/2026).
- `pu-vegetal` — «Poliuretano de óleo de mamona: o que a literatura mede…» (17/12/2026; 33
  fichas).
- `mercado-e-atores` — «Mercado e atores do bambu no Brasil…» (13/12/2026) + p1–p5.
- `regulamentacao-lei-bambu` — «A odisseia da regulamentação da Lei do Bambu» (07/12/2026;
  42.869 B; frente BAMBU-POLITICA).
- `cupulas-geodesicas` — «Cúpulas geodésicas: o que treze obras medem…» (04–05/12/2026;
  94.413 B).
- `bioeconomia-amazonica` — PT/EN/ES (01/08/2026).
- `habitacao-social` — PT/EN/ES (30/08/2026).
- `arquitetura-vernacular` — PT/EN/ES (23/08/2026).
- `cooperacao-brasil-china` — «estado-da-arte-bam-chn-ago27» (11/09/2026).
- `visao-do-autor` — cadernos autorais (Zenodo, CC-BY 4.0) e `estado-da-arte-anais-da-pesquisa`
  (14/12/2026).

Gavetas **sem** estado da arte (só fichas/índice): `povos-indigenas` (44 `.md`, 43 fichas
científicas, lote MTCC de 16/12/2026), `saneamento` (37 fichas, Teco R16), `fundamentos` (25
`.md`; absorção declarada por ato de 17/12/2026, vale pelo `write_scope`, mas a migração dos .md ainda não foi feita), `politica-habitacional` (15 `.md`),
`percecao-social` (9), `avaliacao-pos-ocupacao` (5), `grandes-obras-amazonia` (4), `tecnologia-takwara`
(17), `respaldo-academico` (14), `bambusc-catalogo-20261119` (9), `boro` (34), `cobre` (69).

As gavetas citadas pelo texto da soberania social (conferência de custódia de 18/12/2026):
reforma-agraria-agrofloresta (9 obras), politica-habitacional (8), percecao-social (6),
avaliacao-pos-ocupacao (4), bioeconomia-amazonica (4), grandes-obras-amazonia (3) — 34 das 46
obras custodiadas são de fichas de outras gavetas.

## O que pedimos (cinco perguntas, com o critério de cada uma)

**P1 — O que a gaveta SOBERANIA-SOCIAL deve citar do acervo.** Liste as obras, eixos ou peças
do repositório (estados da arte, fichas, cadernos autorais, mapas de evidência e de lacunas)
que, na sua leitura editorial, o texto da soberania social deveria citar ou ao menos apontar
para direcionar o leitor ao acervo científico — e por quê. Critério: cada indicação deve
apontar caminho, título e, se possível, a seção do estado da arte que sustenta o apontamento.
Evite indicação genérica ("citar o bambu"): nomeie a peça.

**P2 — Como citar sem contaminar a tese.** O texto declara `tecnologia_propria: nenhuma` e se
apresenta como síntese interpretativa restrita ao corpus custodiado. Diga, para cada indicação
de P1, se ela entra no corpo (com página e autor), se vai em nota de leitura, se vai só na
"agenda que sobra" do encerramento, ou se fica fora. Critério: o que entrar no corpo muda o
corpus citável de 53 obras; o que ficar fora deve ter motivo escrito. Aponte o risco de
contradição entre "tecnologia própria nenhuma" e citar gavetas técnicas.

**P3 — O Release 2 como conjunto.** Qual é, na sua leitura, o eixo de abertura do Release 2, o
que entra junto com a soberania social e o que fica para release posterior? Considere: (a) a
gaveta soberania social absorve `fundamentos` por ato de 17/12/2026 — escopo declarado, arquivos
ainda em `docs/analyses/fundamentos/` (25 `.md`); (b) há 19 gavetas com estado
da arte e 12 sem; (c) o recorte social R1 (122 fichas, 29/11/2026) é anterior às 54 fichas R4 de
reforma agrária e às 43 de povos indígenas. Critério: proposta executável, dizendo o que muda
no `index` e no que existe hoje.

**P4 — A porta de entrada do leitor.** O leitor do Release 2 é leigo. O que o acervo precisa
ter para que ele caminhe da soberania social até as gavetas técnicas (e de volta) sem se
perder? Pagina de leitura, tabela de "onde ler o quê", mapa de evidências, outra forma?
Critério: nomeie o artefato e o lugar onde ele moraria. Diga o que já existe que serve.

**P5 — O que está faltando no corpus que a consultoria editorial apontaria.** Se o acervo
quer fechar o arco que a soberania social sustenta (a crise climática decidida por quem
mantém território produtivo e habitável depois que o projeto termina), que eixos ou obras
você diria para o autor buscar — só os que hoje **não existem** em `docs/analyses/`. Critério:
proposta sem invenção de fonte, com o critério de entrada; a decisão de adquirir é do autor.

## O que conferir, e onde está

| Afirmação editorial | Onde está |
|---|---|
| tese da soberania social, 13 seções e a definição | `material/PUBLICADO_prosa.md`; front matter nomeia `recorte`, `natureza_declarada`, `tecnologia_propria` |
| bibliografia (53 entradas) e citações por página | `material/PUBLICADO_prosa.md`, seção «Bibliografia»; `material/fichas/*.md` |
| custódia e o que é de outras gavetas | `material/CONFERENCIA_DE_CUSTODIA_20261218.md`; `material/REVISITA_FRENTES_20261218.md` |
| estado medido das gavetas citadas | `material/REVISITA_FRENTES_20261218.md` |
| mapa do corpus e contagem por tipo | `docs/analyses/*` na cópia congelada (18/12/2026; medido na `main` antes do pacote) |
| estados da arte das gavetas | `docs/analyses/<gaveta>/estado-da-arte*.md` (títulos e datas acima) |

## O que este pacote é e o que não é (limites que NÃO devem ser lidos como falha)

- **Redação assistida por inteligência artificial**: o front matter declara `declaracao_ia`;
  conferência na fonte e homologação são humanas.
- **Autor sem credencial acadêmica**: o texto declara que autor e leitor não são especialistas
  em ciências sociais.
- **Síntese interpretativa, não revisão sistemática**: não houve busca em base de dados.
- **Consultoria editorial, não auditoria de fidelidade**: não se pede reconferir citação por
  página nesta rodada (a R1 já fez; a R2 reauditou achado por achado). Se um achado de
  fidelidade salte aos olhos na leitura, registre em `ACHADO_DE_FIDELIDADE` e ele será tratado.
- **Os PDFs de terceiros não viajam**: os binários estão em custódia privada, referenciados
  por sha256 no manifesto. O que o repositório publica é a ficha com âncora e página.
- **A frente do pacote é SOBERANIA-SOCIAL**, que encomendou a consultoria; o auditor é
  externo e não determina o estado de frente nenhuma.

## O que pedimos que você NÃO faça

- Não julgue estilo nem formatação, salvo quando for prejuízo de leitura.
- Não reescreva o texto por mim: aponte e diga a linha ou a seção.
- Não trate este material como publicado em nome de vocês. Você é auditor, não coautor.
- Não invente obra, autor, página ou DOI que não esteja no repositório ou na fonte citada.

## Formato do parecer

- `VEREDITO_EDITORIAL: APTO | APTO_COM_RESSALVA | REORGANIZAR_ANTES`, na primeira linha.
- P1–P5, uma seção por pergunta, cada indicação com: **peça/caminho**, **por que**, **onde
  citar** (corpo, nota, encerramento, fora), **risco**.
- `ACHADO_DE_FIDELIDADE:` se aparecer algum, com linha e fonte; se não, `nenhum observado`.
- `NAO_CONSEGUI_CONFERIR:` o que você tentou e não achou, com o motivo.
- Uma linha final com a observação mais importante da consultoria.

## Defeitos conhecidos, escritos aqui para que você não os descubra sozinho

1. **Nenhuma das 53 entradas da bibliografia redistribui PDF de terceiros.** Os binários estão
   em custódia privada, referenciados por sha256 no `material/MANIFESTO_FONTES_SOL.json` (46 PDFs no
   Drive, 46 de 46 conferidos em 18/12/2026).
2. **A v12 está em revisão documental** e já foi auditada (Sol R1, 2026-12-16, `CORRIGIR_ANTES`,
   achados F01–F10 corrigidos; R2 enviada sem parecer registrado no repositório). Nesta rodada
   o objeto é leitura editorial, não reauditoria.
3. **Cinco obras da gaveta não têm ficha própria no índice de custódia de 41** (Arinos 1937,
   Oswald 1928, Lahontan 1704, Dela Bandera 2025, EC 127/2022); elas estão no manifesto com
   sha256.
4. **O texto declara `tecnologia_propria: nenhuma`** e o acervo tem gavetas técnicas (bambu,
   PU, cúpulas, boro, cobre). É exatamente a tensão que a consultoria editorial P1/P2 deve
   dizer como resolver, se resolver — ou se declarar.
5. **A gaveta soberania social ainda não absorveu `fundamentos` fisicamente**: o ato de
   17/12/2026 declara a migração futura; `fundamentos` continua no repositório com 25 `.md`.
6. **Alguns estados da arte estão em revisão documental e têm data de front matter anterior à
   última entrada de fichas** (ex.: bioeconomia 01/08/2026 com fichas novas em 12/12/2026).
   Dia de consultoria: use a data do front matter e diga que usa.

Uma lista de defeito conhecido vazia seria sinal de que ninguém procurou. Esta tem seis
itens porque procuramos, e você deve encontrar outros.

## O que não deve estar aqui, e por que não pode

- **Não há PDFs de terceiros no pacote.** Vivem em custódia privada com sha256; o manifesto
  diz a chave no Drive e o hash.
- **Não há inventário de programas públicos.** O corpus é de obras.
- Se você procurar e não achar, isso é achado, não falha de entrega.
