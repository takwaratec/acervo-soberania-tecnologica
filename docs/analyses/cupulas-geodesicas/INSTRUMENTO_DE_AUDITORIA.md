---
schema: ACERVO_INSTRUMENTO_AUDITORIA_R1
titulo: "Instrumento de auditoria externa — Cúpulas Geodésicas"
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
manifest_id: CUPULAS-AUDITORIA-EXTERNA-20261204-R1
auditor_destinatario: GPT-Sol (auditor externo)
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
data_revisao: 2026-12-04
---

# Instrumento de auditoria externa — Cúpulas Geodésicas

**Para:** auditor externo (GPT-Sol), com acesso ao repositório público e à pasta de custódia privada que lhe for compartilhada.

## 1. O que se pede

Este documento vem antes do objeto. Ele diz o que auditar, onde está cada coisa, o que já se sabe estar errado e o que não foi medido. A intuição é simples: auditor que descobre sozinho o defeito confirma a honestidade da declaração; auditor que recebe o limite escrito julga o que importa.

Peço quatro coisas, e as quatro podem dar negativo:

1. **A fonte sustenta a afirmação?** Para cada número e cada citação, a página que o texto declara contém aquele número com aquele sujeito.
2. **As fichas estão em condição de homologação?** Um terceiro refaz a conta só com a ficha e o PDF, e chega ao mesmo resultado na mesma condição.
3. **A peça faz o que declara fazer?** Informa sem enganar, e declara o que não sabe com a mesma clareza com que afirma o que sabe.
4. **O material aprovado sustenta o passo seguinte?** Este estado da arte sustenta um artigo submetido à Rede Brasileira de Bambu? Sim, não, ou sim com condições listadas.

**"Aprovado com ressalvas" é resposta aceitável. "Parece bom" não é.** Não se pede elogio, e elogio não será usado como prova de nada.

## 2. Onde está o material

| artefato | caminho no repositório | o que prova |
|---|---|---|
| Estado da arte, fonte | `docs/analyses/cupulas-geodesicas/16-estado-da-arte-em-prosa.md` | o objeto principal — prosa, glossário e bibliografia |
| Estado da arte, peça de leitura | `docs/analyses/cupulas-geodesicas/estado-da-arte.html` | derivado do `.md` por script; serve para conferir se o gerador não alterou conteúdo |
| Gerador da peça | `scripts/gerar_html_estado_da_arte_cupulas.py` | imprime o `sha256` do fonte no rodapé — é assim que se prova que o HTML é derivado e não editado à mão |
| As 13 fichas | `docs/analyses/cupulas-geodesicas/fichas/` | cada ficha é a ponte entre a fonte e a afirmação |
| Unidades ancoradas | `docs/analyses/cupulas-geodesicas/unidades/` | 104 unidades (97 `PASS`, 7 `REVISAR`), cada uma com a página declarada |
| Relatório de corpus | `docs/analyses/cupulas-geodesicas/00-relatorio-de-corpus.md` e `09-retrato-do-corpus.md` | como as 13 obras foram selecionadas e o que ficou fora |
| Manifesto do pacote | `docs/analyses/cupulas-geodesicas/AUDITORIA_SOL_CUPULAS_MANIFEST_R1_337cd181.json` | hashes e método por fonte |
| Resposta de hashes | `..._HASHES_RESPONSE_R1_337cd181.json` | o selo do manifesto, relido do disco |

## 3. O que esta peça é, e o que ela não é

**É** um estado da arte em prosa sobre cúpulas geodésicas, organizado em três partes: a prosa, um glossário de termos e unidades, e a bibliografia em ABNT. O público declarado é quem tem alguma familiaridade com construção e quer saber o que treze obras medem e o que ainda não medem.

**Não é**, e isto deve ser lido como limite declarado e não como falha:

- **Não é homologação científica por par.** Esse é o objeto desta auditoria, não algo que já tenha acontecido.
- **Não é tese nem resultado de pesquisa própria.** Uma seção apresenta **programa de pesquisa** do autor, com memorial escrito e patente depositada, e **sem ensaio de laboratório**. O texto declara isso na primeira linha da seção e na nota de leitura.
- **O autor não tem titulação acadêmica.** É trabalho empírico, de canteiro. Se o senhor entender que esse limite deveria estar declarado de outro jeito, isso é achado, e será tratado como achado.
- **Não é peça de engenharia executiva.** Não há dimensionamento, não há memória de cálculo, e nenhuma afirmação aqui autoriza construir.

## 4. O que conferir, em blocos com critério de aceite

### Bloco A — Citação e número

**Pergunta:** a página sustenta a afirmação, com aquele número e aquele sujeito?

**Critério:** nenhuma citação que afirme número sem página que o sustente. Divergência de arredondamento não é erro. Atribuir número a outra espécie, outro ensaio ou outra condição **é** erro grave.

### Bloco B — Corpus

**Pergunta:** as treze fichas estão em condição de homologação?

**Critério:** um terceiro refaz a conta com a ficha e o PDF e chega ao mesmo número na mesma condição.

### Bloco C — Fidelidade negativa

**Pergunta:** o que o texto diz que **não** existe realmente não existe no corpus?

**Critério:** afirmação negativa ("ninguém ensaiou X", "não há medição de Y") precisa ser sustentada pelo corpus inteiro, não pela ausência na leitura. **Este é o bloco onde esta frente já errou de forma grave**, e o defeito está declarado na seção 5, item F1. Procure outros.

### Bloco D — Finalidade

**Pergunta:** a peça informa sem enganar, e é legível para o público que declara?

**Critério:** declara o que não sabe com a mesma clareza com que afirma o que sabe.

### Bloco E — Próximo passo

**Pergunta:** o material sustenta um artigo submetido à RBB?

**Critério:** sim, não, ou sim com condições listadas.

## 5. Os defeitos que o autor já conhece

Auditor que os descobrisse sozinho confirmaria a honestidade da declaração; declarados aqui, ele gasta a rodada no que ainda não se sabe.

| id | defeito | estado |
|---|---|---|
| F1 | A versão anterior afirmava que nenhuma obra do corpus tinha ensaio de cúpula geodésica de bambu com curva de carga. **Era falso**: o acervo do próprio autor tinha Ostapiv 2018 e 2020. | corrigido na v6 |
| F2 | Declarou-se lacuna de memorial sobre as arruelas de borracha após busca com o termo errado ("anel"). O material existia como "arruela" e "disco de pneu". | corrigido na v5 |
| F3 | A âncora `krause-2009`, de uma ficha da gaveta de bambu, foi usada em texto de cúpulas. | corrigido |
| F4 | A bibliografia tinha o EEFIT/IStructE duplicado. | corrigido na v7 |
| F5 | O texto dizia "setenta anos" entre a patente de 1954 e a pesquisa de 2014; são sessenta. | corrigido |
| F6 | O artigo do ITB sobre junta radial de compressão está **retratado** pelo próprio periódico. Não é citado. | registrado |

### 5.1 O que a auditoria externa de 04/12/2026 encontrou, e o que esta versão fez

O parecer do auditor externo reprovou a v7 com 28 furos. Esta versão é a resposta. **Nenhum furo foi contestado por hierarquia**; cada um foi medido contra a fonte antes de aceitar ou refutar.

| furo | achado | o que se fez |
|---|---|---|
| 01 | Atraso térmico de 15,3 e 22,3 h apresentado como medição em calota real. A unidade A06-U04 declara `RESULTADO_DO_MODELO`. | **aceito**. A prosa passou a dizer "simulação, não medição"; método 1D declarado; página corrigida de 23 para 34 |
| 02 | "Dez pontos de medição" no Park; a unidade diz "10 **sample values**" — amostras temporais, não posições. | **aceito**. Texto distingue amostra de posição no telhado |
| 03 | Divergência f/D = 0.5 *versus* 0,05 corrigida sem transparência na prosa. | **aceito e declarado** adiante (ver 5.2) |
| 04 | O texto negava espessura de concreto para casca esférica; a unidade A06-U01 registra **76 mm** projetados. | **aceito**. A espessura entra no texto com estatuto de obra construída, não de norma |
| 11 e 26 | Negativas declaradas sem nomear o universo (13 fichas *versus* corpus ampliado). | **aceito**. Bloco novo declara as duas camadas antes de qualquer negativa, e as contagens passam a ser derivadas |
| 16 | "geodesic" no Fuller: a prosa dizia 2. A extração conta **5**. | **aceito** — e o número do parecer (3) também não confere: são 4 na p. 21 e 1 na p. 24 |
| 22 | A Minke descrita como "fora do eixo", embora integre as 13 fichas. | **aceito**. Determinada como fonte deste eixo em 04/12 |
| 25 | Índice publica 75 PASS / 3 REVISAR / 1 FAIL; os arquivos somam 79 PASS. | **aceito**. Índice passou a ser **derivado** dos arquivos, nunca digitado; `--check` reprova divergência |
| 27 | Pacote com metadados velhos (branch, selos, contagem de palavras). | **aceito em parte**. Branch e selos corrigidos; as palavras eram **método diferente de contagem**, não erro — o HTML passou a publicar as duas contagens com a legenda do que cada uma mede |
| 23 e 24 | Velasco Vega é monografia de graduação (Honors Thesis 316, BYU), não mestrado; patente, veículo e anais recuperáveis nos próprios PDFs. | **aceito**. As quatro entradas ABNT foram corrigidas com dado lido do PDF custodiado |

**Segunda leva — os furos de redação, corrigidos antes de qualquer nova rodada externa.** Por decisão do pesquisador, esta versão não voltou ao auditor enquanto restassem erros de prosa. Foram tratados um a um, medindo contra a unidade correspondente:

| furo | o que era | correção |
|---|---|---|
| 05 | "a estrutura mais eficiente que existe" | rebaixada: o que se mediu é a eficiência da geometria fechada; a superioridade universal não foi comparada sob mesmo protocolo |
| 06 | abertura de 50% lida como metade da superfície | é razão entre diâmetros (0,20 m / 0,40 m); a área removida é **25%** |
| 07 | "dois ensaiaram até a ruptura" | 2018 levou a **38× o peso próprio sem ruptura**; 2020 rompeu barra **e** conexão. E a **borracha de câmara de pneu** do Ostapiv 2018 entra como anterioridade conceitual da arruela |
| 08 | abertura "piora sempre" o desempenho térmico | eleva a **temperatura máxima**, o que não é o mesmo que conforto; os autores registram que a circulação passiva pode favorecer o conforto |
| 09 | 1,74659 MPa convertido em carga pontual | é **tensão de ruptura em flexão**; a unidade se converte, a equivalência física não existe |
| 10 | "duas horas em vinte e quatro" | são **períodos mínimos distintos**: 2 h para tornado, 24 h para furacão |
| 11 | lacuna sem universo declarado | negativa agora nomeia as três camadas: 13 fichas, corpus ampliado, literatura |
| 12 | González-Avilés como medição | é **simulação** |
| 13 | dispersão de 3% apresentada como comparação anual | é de **um dia desfavorável de verão** |
| 14 | "um décimo de milésimo da pressão atmosférica" | é **0,75% a 1%** |
| 15 | licença por "metro quadrado" sem qualificar; ouro como poder de compra | a licença incidia sobre **área de casca**; paridade em ouro **não é** poder aquisitivo |
| 17 | "0,2 g desde 1950" | coeficiente não é constante única: varia com estrutura, solo e combinação |
| 18 | limite de deriva de 7 por mil | a norma não está no corpus; o valor é **ordem de grandeza**, não exigência verificável |
| 19 | leveza apresentada como ausência de risco | leveza **reduz carga sísmica e não livra de flambagem** |
| 20 | resultados de conexão de bambu transferidos para cúpula | transfere-se o **mecanismo**, não o valor característico |
| 21 | grandes círculos e barras retas indistintos | grande círculo → arco → **corda reta** que se constrói |
| 28 | agenda autoral apresentando efeito esperado como mecanismo | a seção ganhou as **três camadas** explícitas (evidência / hipótese / programa) e a convergência entre equipes passou a valer como **princípio, não eficácia** |

**Furo 16 — retificação do próprio auditor.** Ele contou 3 ocorrências de *geodesic* no Fuller 1969; a contagem que eu fiz dá **5**, e inclui variantes lexicais. Ele corrigiu a própria contagem na reauditoria: "a contagem anterior considerou a palavra inglesa exata; a de cinco inclui variantes". As duas precisam declarar o método — e nesta ficha está declarado: contagem por `re.findall(r"geodesic", ..., re.I)`, que casa *geodesic*, *geodesics* e *geodesicly*. "dome" = **0**.

**Furo 26 — perímetro bibliográfico.** Procede e permanece: 30 identificadores distintos no corpo, 13 cobertos por ficha selada. O selo cobre as fichas, não o argumento, e o texto agora declara isso explicitamente na seção de corpus.

### Trajetória autoral e o projeto do IFB (2026-12-05)

Entraram duas fontes: `melo-2019-forno-ecologico-ifb`, com **10 unidades** (7 `PASS`, 3 `REVISAR`), e
`painel-2018-tecnica-imperveg`, com **10 unidades** (7 `PASS`, 3 `REVISAR`). O total vai de **84** a
**104 unidades**, e as `REVISAR` de 1 para **7**.

**As 7 `REVISAR` não são defeito de leitura.** São registros que **proíbem** uso indevido da fonte, e a
proibição é o conteúdo da unidade, não um aviso de rodapé:

- **A07-U04** (Mncwango & Allopi 2019) — reaberta na auditoria R4 de 2026-12-04; a transcrição não confere
  com o original e o achado procede. A fonte não sustenta número até a transcrição ser refeita.
- **MELO-U07** — a coleta dos 80 corpos de prova foi obstruída pela pandemia. O projeto do IFB **não mede
  durabilidade**, e nenhum texto pode citá-lo como se medisse.
- **MELO-U09** — a versão inicial do relatório concluía que não houve conclusão, e a versão final substituiu
  a frase. A divergência entre versões do mesmo documento fica declarada, e a citação deve nomear a versão.
- **MELO-U10** — três grafias divergentes para a espécie. O texto público usa apenas o gênero.
- **IMPERVEG-U08, U09, U10** — a peça de 2018 foi confeccionada para o Congresso Mundial de Bambu e **não
  foi apresentada**; as três unidades vedam citá-la como comunicação em evento, como resultado de ensaio ou
  como validação externa.

O levantamento completo, com caminho de cada arquivo, está em
[`TRAJETORIA_AUTORAL_REGISTROS.md`](TRAJETORIA_AUTORAL_REGISTROS.md).

## Rodada R4 da auditoria externa (2026-12-04) — o achado que ela trouxe

O auditor externo recontou os hashes por conta própria, reconciliou fichas, manifesto, Markdown e
índice, e confirmou o placar de âncoras em **123 / 52 / 44 / 27** — os mesmos números que este
instrumento declara. O veredito foi `FAIL_LOCALIZADO`, com um bloqueio único: **A07-U04**.

O achado, que nem o auditor nem o curador tinham visto nas rodadas anteriores:

**A unidade A07-U04 tratava 1,74659 MPa como módulo de ruptura do poliestireno. É o módulo elástico.**
A Tabela 5 do próprio artigo (p. 12) dá, para as quatro amostras de 15 kg/m³, módulo elástico
1,78 / 1,73 / 1,76 / 1,71 (média **1,745**) e tensão de flexão sob carga máxima 0,11 / 0,09 / 0,10 / 0,09
(média **0,0975**). O número publicado acompanha a primeira coluna, não a segunda.

A confirmação não depende da coincidência: as duas "diferenças de módulo de ruptura" que o artigo
reporta — 15,81683 e 2,95991 MPa — reproduzem-se exatamente subtraindo os **mínimos de módulo elástico**
das Tabelas 5 a 7 (`20,49 − 4,67 = 15,82`; `4,67 − 1,71 = 2,96`). A série inteira que o artigo rotula
de módulo de ruptura é a série de módulo elástico.

**Consequência:** a afirmação de que o poliestireno tem resistência à flexão 47% superior à do tijolo
saía de `1,74659 ÷ 1,185 = 1,474`, e portanto comparava **rigidez com resistência**. Com a tensão de
flexão da própria tabela, o poliestireno fica em **cerca de 8% do tijolo**. A afirmação foi **retirada**
do estado da arte, a unidade passou de `PASS` a `REVISAR`, e a unidade **A07-U06** foi criada para
ancorar a coluna de tensão de flexão — sem ela a divergência não seria conferível.

**O que este caso ensina sobre o instrumento:** o gate de modalidade conferia *se a prosa dizia
"medido" onde a unidade dizia `RESULTADO_MEDIDO`*. Ele não conferia **se o número que a unidade declara
é o número que a tabela da fonte contém**. Um número pode ser fielmente transcrito da discussão de um
artigo e ainda assim estar errado, porque a discussão do artigo contradiz a própria tabela dele.
Rastrear até a página não é rastrear até a tabela.

## 5.1.0 Onde está a configuração canônica do pacote

A configuração que gera este pacote vive em **`configs/pacote_cupulas.json`**, versionada na `main` desde a PR #202 (commit `1cd5833d`). Existe também uma cópia em `docs/analyses/cupulas-geodesicas/pacote_cupulas.json`, **byte-idêntica**, mantida só porque a remoção exige ato em `governanca/ELIMINACOES.json`, que é arquivo da regência e não desta frente.

Quem for reproduzir o selo deve usar a de `configs/`. As duas são iguais hoje, e é por isso que a duplicação não produz divergência — mas duas cópias iguais são uma divergência esperando acontecer, e a consolidação está pendente para a regência.

### 5.1.1 Defeito conhecido no selo de hashes, declarado e não corrigido aqui

O arquivo `AUDITORIA_SOL_CUPULAS_HASHES_RESPONSE_R1_<alvo>.json` declara `total_fontes: 26` e traz **13 chaves** em `fontes_sha256`. Não é perda de arquivo nem de hash: é colapso de chave.

O gerador (`scripts/pacote_auditoria/gerar.py`, linha `"fontes_sha256": {f["path"]: f["sha256"] ...}`) usa o **caminho da ficha** como chave tanto do objeto ficha quanto do objeto PDF. Os dois compartilham esse caminho, então o dicionário guarda 26 valores em 13 posições e o hash de uma das metades se perde.

**Onde está a verdade:** o **manifesto** mantém `fontes[]` com os 26 objetos separados, cada um com `path`, `metodo` e `sha256`. Quem for conferir hash deve ler `AUDITORIA_SOL_CUPULAS_MANIFEST_R1_<alvo>.json`, campo `fontes[]`, e não o índice consolidado da resposta.

**Por que não está corrigido nesta versão:** o gerador é instrumento compartilhado, fora do `write_scope` desta frente. A correção é de uma linha — usar chave que nomeie o tipo do objeto (`tipo::path`) — e foi medida e testada nesta frente, mas emendar ferramenta da regência de dentro de uma frente de conteúdo foi erro já cometido e revertido neste mesmo trabalho. A correção está proposta a quem mantém o instrumento compartilhado; até a autorização, o defeito fica declarado em vez de silencioso.

Se o senhor conferir por conta própria: rodar o gerador recalcula o mesmo arquivo com as mesmas 13 chaves. O defeito é reproduzível, e é isso que o torna auditável.

### 5.2 Auditoria interna (Teco/gpt-6-luna) — antes de voltar ao auditor externo

Esta versão não foi reenviada diretamente ao auditor externo: passou primeiro por auditoria interna, com o texto, as unidades, as fichas e os instrumentos na mão do auditor. Ele leu o que o externo não podia ler — a passagem ficha→prosa.

Duas rodadas. A primeira devolveu `FAIL` com cinco achados; **os cinco procediam**, e dois eram erro do curador introduzido no próprio ato de corrigir.

| achado | o que era | o que se fez |
|---|---|---|
| A-1 (alta) | a prosa dizia "0,61 m de espessura de **laje**"; a ficha diz espessura de **solo**. E `A06-U04` só tipava 0in e 36in — o par 15,3 h / 24 in não tinha unidade | **aceito**. "Solo", com a distinção explícita; `valor_tipado` recebeu a série completa da Tabela 3 (0, 3, 6, 12, 24, 36 in); `A06-U05` passou a carregar as **duas** limitações da autora, não só a 1D |
| A-2 (média) | a correção do furo 04 trocou uma omissão por outra: apagou a camada de isolamento | **aceito**. "76 mm de isolamento ... e 76 mm de concreto" |
| A-3 (alta) | o gate devolvia `PASS` com 95 de 125 âncoras conferidas: limiar de metade virou licença | **aceito**. Estado `PASS_PARCIAL` com exit 4; `PASS` só com cobertura total; o código imprime a porcentagem |
| A-4 (média) | `--check` aprovava com arquivo de unidade ausente, se as contagens coincidissem | **aceito**. Reprova por `erro_de_leitura`; provado com o arquivo da MINKE faltando |
| A-5 (média) | L39, L133 e L268 com negativa sem universo declarado | **aceito**. As três escopadas; L268 passou a "nunca ensaiada **isoladamente**", porque o próprio texto cita Ostapiv carregando domos até a ruptura |

**Furo que o curador achou ao investigar o A-3, e que nenhum dos dois auditores viu:** a ficha do Fuller 1969 tem selo desde antes e **nunca teve arquivo de unidades** — quatro âncoras do texto sem nada que as conferisse, incluindo a contagem de palavras que o parecer externo disputou. O arquivo foi criado, com contagem refeita no PDF custodiado: "dome" **0**, "geodesic" **5** (4 na p. 21, 1 na p. 24). O índice passou de 79 para **83 unidades**, em 13 fontes.

Segunda rodada, só de confirmação: `PASS_COM_RESSALVAS`, cinco dos seis itens `RESOLVIDO`, e a única ressalva — a docstring do gate não listava o exit 4 que o próprio curador acabara de criar — foi fechada. Rodadas encerradas.

**Cobertura, declarada e não escondida:** das 124 âncoras de página, **98 foram medidas** contra unidade e **26 não foram**, por caírem em fontes sem arquivo de unidade. Entre estas está o número mais forte do texto, o de 38 vezes o peso próprio, que vem de Ostapiv. O instrumento diz isso porque o placar não pode ser lido como conferência total.

## 6. Tabela de custódia

As treze fontes primárias são PDFs de terceiros. **Não vão para o repositório público**: o que se publica é a custódia com `sha256`, e é isso que permite conferir sem redistribuir.

Todas as treze estão no Drive, na pasta única:

```
TakwaraTec_Acervo/00_CUSTODIA_R4/cupulas-geodesicas-auditoria-20261204/
```

Arquivo de índice com caminho completo, bytes e `sha256` de cada uma: `docs/analyses/cupulas-geodesicas/CUSTODIA_CUPULAS_DRIVE_20261204.json`.

| ficha | arquivo no Drive | bytes | sha256 (16) |
|---|---|---|---|
| faghih-bahadori-2011 | `A04-S1_Faghih_Bahadori_2011_WREC_Thermal_Performance_Domed_Roofs.pdf` | 1.577.108 | `61b27a7550…` |
| fema-2021-safe-rooms | `A08_FEMA_P361_2021_Safe_Rooms_Tornadoes_Hurricanes.pdf` | 22.692.552 | `4768892c93…` |
| fuller-1954 | `A01_US2682235A_Fuller_Building_construction.pdf` | 1.412.987 | `0cb85755d8…` |
| fuller-1969 | `FULLER_1969_Operating_Manual_Spaceship_Earth.pdf` | 384.561 | `8cf351733d…` |
| gonzalez-aviles-2024 | `A05_Gonzalez-Aviles_2024_Energy_Benefits_Geodesic_Domes.pdf` | 2.544.346 | `00b2a2b2cf…` |
| icc-500-2020 | `P01-01_ICC_500_2020_Highlights_FEMA.pdf` | 1.444.871 | `429291787a…` |
| kumamoto-2016 | `EEFIT_IStructE_Kumamoto_Earthquake_Reconnaissance_2017.pdf` | 15.297.893 | `6a37b058c2…` |
| may-2015-shell-sellers | `MAY_Shell_Sellers_Zeiss-Dywidag_1923-1939_5ICCH.pdf` | 4.101.635 | `727e419381…` |
| minke-building-with-bamboo | `MINKE_Building_with_Bamboo_Birkhauser.pdf` | 69.653.538 | `0baee66443…` — ficha em revisão |
| mncwango-allopi-2019 | `A07_Mncwango_2019_Laboratory_Investigation_Appraisal.pdf` | 3.626.507 | `a3deeb8589…` |
| park-et-al-2022 | `A03-S1_Park_2022_Wind_Pressure_Spherical_Domes.pdf` | 9.760.777 | `cb8fcd2080…` |
| south-1979 | `A02_US4155967A_South_Building_structure.pdf` | 887.099 | `b6f16507fb…` |
| velasco-vega-2023 | `A06-S1_Velasco_Vega_2023_Thermal_Performance_Thin_Shell_Concrete_Domes.pdf` | 41.617.191 | `b8ad278c5f…` |

**Total: 13 PDFs, 175.001.065 bytes (166,9 MiB).** A soma é calculada do manifesto, não digitada.

**Método declarado:** cada PDF foi **baixado do Drive**, o `sha256` foi recalculado sobre o byte baixado e comparado ao declarado na ficha. Treze de treze conferem, zero divergências. As três que já estavam no Drive foram baixadas e reconferidas; as dez restantes foram enviadas ao Drive nesta rodada, a partir dos originais em disco, com o hash reconferido na origem antes da cópia.

**O que isso prova e o que não prova:** prova que o arquivo que o senhor vai abrir é exatamente aquele que a ficha descreve. Não prova que a obra publicada coincide com esse PDF — se o senhor tiver acesso ao artigo na editora e ele divergir, isso é achado.

## 7. O que não foi medido, e por quê

- **Cinco obras foram localizadas e não estão custodiadas**: a junta boca-de-peixe de Princeton (Archer 2016 — o PDF é restrito a Net ID institucional, e só o resumo foi lido; **não é fonte para número**), o domo do IIT Delhi, o domo de Friedman, a conexão radial de compressão do ITB (retratada) e um artigo de 2025 sobre abrigos de bambu sob sismo. **A ausência de uma referência deve ser lida como ausência de acesso, não como ausência de pesquisa publicada.**
- **A conexão semiflexível não tem ensaio.** Os cinco ensaios que faltam estão nomeados um por um no próprio texto, e nenhum número de desempenho é prometido.
- **O autor não leu todos os PDFs integralmente.** O texto declara isso quando acontece; o registro de unidades mede se o bloco citado é literal na página declarada, e **não** mede se a fonte sustenta a conclusão — isso é justamente o objeto desta auditoria.
- **Nada foi medido contra o artigo original fora do PDF custodiado.** Se o senhor tem acesso ao artigo publicado e ele divergir do PDF, isso é achado.

## 8. Formato do retorno

Veredito por bloco (A a E), achados **numerados** com localização — arquivo e linha, ou citação literal; **achado sem localização não conta** —, o que o senhor tentou conferir e não conseguiu (com o motivo), e a recomendação condicionada ao que passou.

Campos obrigatórios: `VEREDITO`, `MANIFEST_ID`, `COMMIT_CONFERIDO`, `HASHES_CONFEREM`, `FUROS` (lista aberta, sem teto), `O_QUE_ESTA_CORRETO`, `OBSERVACOES_DE_PROTOCOLO`, `LIMITES_DESTA_AUDITORIA`.

---

**Sobre o pedido de reauditoria:** este arquivo não cita o head, porque cada commit que o atualiza mudaria o head que ele citaria. Leia o head, devolva `HEAD_AUDITADO`, e aponte o commit deste instrumento por `git log -1 --format=%H -- docs/analyses/cupulas-geodesicas/INSTRUMENTO_DE_AUDITORIA.md`.
