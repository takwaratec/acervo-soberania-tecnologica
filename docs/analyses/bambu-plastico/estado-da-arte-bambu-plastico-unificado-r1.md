---
tipo_documental: estado-da-arte
estado_documental: em-revisao-documental
titulo: "Bambu, plástico e biomateriais: estado da arte unificado R2"
data_revisao: 2026-12-26
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA; revisão humana e auditoria independente incremental pendentes"
gaveta: bambu-plastico
frente: BAMBU-PLASTICO
versao: 2
declaracao_ia: "Síntese argumentativa R4 produzida a partir das fichas públicas já custodiadas; não homologada"
---

# Bambu, plástico e biomateriais — estado da arte unificado R2

## Estatuto, método e fronteiras

Este texto consolida, em uma única leitura, três linhas que foram abertas em momentos diferentes: a pesquisa sobre *bamboo ware* vendido como «plástico de bambu»; a pesquisa de polpa, celulose, CNF, CNC e LCNF; e a correlação com passivo ambiental e PU vegetal. Ele preserva a autoria curatorial de Fabio Takwara, mas não transforma hipótese em resultado experimental.

Os denominadores são documentais. A gaveta BAMBU-PLASTICO reúne 15 fichas do eixo Bamboo Ware, regulação e mercado e cinco fichas do eixo de biomateriais. As 15 primeiras incluem 12 fichas do lote P2 e três fichas do adendo EFSA/UE; as cinco últimas são Borges (2018), Zhang (2020), Lin (2022), Casalini (2023) e Zhang (2024). As fontes integrais e seus hashes permanecem nos manifestos de [`CUSTODIA_P2_20261223.md`](CUSTODIA_P2_20261223.md), [`CUSTODIA_ADENDO_EFSA_UE_20261224.md`](CUSTODIA_ADENDO_EFSA_UE_20261224.md) e [`manifesto-custodia-nanocelulose-r1.json`](manifesto-custodia-nanocelulose-r1.json). Fontes apenas candidatas continuam candidatas; nenhum resumo foi usado como evidência integral.

Em cada seção, **fato** significa afirmação localizável na ficha ou na fonte; **interpretação** é a articulação curatorial; **hipótese** é uma proposta de pesquisa. O estado documental continua `em-revisao-documental`, sem homologação automática. O PR #493 permanece uma linha aberta de correlação e custódia; o PR #539 permanece uma linha aberta de aprofundamento das cinco fichas. Esta consolidação os reconcilia por conteúdo em uma branch nova, sem merge remoto dos PRs.

## 1. Genealogia do chamado plástico de bambu

O nome «plástico de bambu» nasceu de uma operação de linguagem que aproxima uma carga vegetal de um material cuja matriz continua sendo uma resina sintética. As fichas de BfR, Comissão Europeia, FSA UK, LGL Bayern, AESAN e FCM registram o objeto de mesa como uma mistura de resina melamina-formaldeído (MFR) e pó ou fibra de bambu. O bambu dá aparência, volume e narrativa de naturalidade; não converte a matriz em polímero de bambu nem elimina a química da resina ([`ficha-bfr-2026-faq-melamina-bambu.md`](ficha-bfr-2026-faq-melamina-bambu.md), p. 2; [`ficha-fsa-uk-2024-bambu-plastico.md`](ficha-fsa-uk-2024-bambu-plastico.md)).

**Fato.** A ação europeia «Bamboozling» registrou **748 casos notificados** em 21 países durante um ano. O balanço distribui esses casos em **644 produtos encontrados no mercado da UE** e **104 mercadorias rejeitadas na fronteira**; dentro dos 644 produtos de mercado, **580 eram vendidos, às vezes exclusivamente, pela internet**. Portanto, 644/104 são destinos de fiscalização e 580 é um subconjunto dos 644, não três categorias aditivas nem «medidas de mercado» independentes ([`ficha-ce-bamboozling-2022.md`](ficha-ce-bamboozling-2022.md), p. 2). **Interpretação.** A genealogia comercial combina a materialidade híbrida com alegações que deslocam a atenção para a planta. O problema não é a presença de bambu em qualquer material; é tratar carga vegetal, resina, uso, migração e destino como se fossem uma única propriedade.

## 2. Bamboo Ware: composição, resinas e aditivos

O eixo Bamboo Ware deve ser separado dos biomateriais celulósicos. Nas fichas de mercado e segurança, a estrutura relevante é MFR termofixa com carga vegetal. Formaldeído residual e melamina são os analitos mais recorrentes; o pó de bambu é parte da formulação e pode introduzir constituintes de baixa massa molecular, contaminantes de origem ou incompatibilidade entre matriz e carga.

Os ensaios reunidos não descrevem uma única formulação global. O BfR relata amostras de louça com bambu e recomenda não usar o material com alimento quente ou em micro-ondas ([`ficha-bfr-2026-faq-melamina-bambu.md`](ficha-bfr-2026-faq-melamina-bambu.md), pp. 2–5). LGL Bayern registra três de 20 amostras acima do limite e uma ação de recall ([`ficha-lgl-bayern-2018-bambu.md`](ficha-lgl-bayern-2018-bambu.md)). Liu et al. encontraram 35,90% das peças de bambu acima do critério chinês de melamina, contra 2,33% das peças de melamina pura e 0% das peças de palha de trigo ([`ficha-liu-2024-toxics-melamina.md`](ficha-liu-2024-toxics-melamina.md), p. 6).

**Limite.** Esses resultados são de louça, amostras ou formulações específicas. Eles não autorizam extrapolar a concentração para qualquer produto que contenha bambu, tampouco para papel, CNF, CNC, LCNF ou celulose regenerada.

## 3. Mercado, alegações ambientais e greenwashing

As alegações «100% bambu», «natural», «biodegradável» e «compostável» precisam ser decompostas. A Comissão Europeia e a FSA UK tratam como enganosa a apresentação que oculta a fração plástica ou sugere biodegradação do conjunto; a FSA UK registra também que o material misto não é reciclável como bambu ou como fluxo convencional de plástico ([`ficha-ce-bamboozling-2022.md`](ficha-ce-bamboozling-2022.md); [`ficha-fsa-uk-2024-bambu-plastico.md`](ficha-fsa-uk-2024-bambu-plastico.md)).

O dado comercial da ficha Comex Stat — **US$ 18.243.698 de importação e US$ 156.833 de exportação** nos quatro NCM em 2025 — mostra circulação econômica de códigos aduaneiros. No código 48236100, a importação passou de **US$ 60.139 em 2020 para US$ 317.752 em 2025**, aproximadamente 5,3 vezes. A API não distingue resina com pó de bambu, bambu prensado ou composição efetiva de cada peça ([`ficha-comex-4ncm-2020-2025.md`](ficha-comex-4ncm-2020-2025.md)). **Interpretação.** Mercado, alegação e material devem ser auditados em camadas: rótulo e publicidade, composição declarada, composição medida, uso pretendido e fim de vida.

Para celulose e nanocelulose, a alegação muda de natureza. Uma folha de papel kraft, um filme de CNF e um compósito de LCNF com ZIF-8 não são «plástico de bambu» apenas porque a matéria-prima é bambu. A origem vegetal também não prova biodegradabilidade, compostabilidade, segurança ou menor impacto ambiental do produto completo.

## 4. Migração química, evidências e regulação

No Brasil, a RDC 56/2012 registra **LME(T) de 15 mg/kg para formaldeído na p. 13** e **LME de 2,5 mg/kg para melamina na p. 18** ([`ficha-anvisa-rdc-56-2012.md`](ficha-anvisa-rdc-56-2012.md)). O parecer Teco apontou p. 14 e p. 19 ao contar a extração; a nota de acatamento mediu novamente o PDF e a extração 1-based e manteve p. 13/p. 18. O Q&A da Anvisa reproduz a resposta Q76 na p. 41, enquanto a passagem da p. 40 é outro contexto ([`ficha-anvisa-qa-materiais-contato-2020.md`](ficha-anvisa-qa-materiais-contato-2020.md), p. 41; [`NOTA_TECO_R1_ACATAMENTO.md`](NOTA_TECO_R1_ACATAMENTO.md)). A RDC 589/2021 altera atos anteriores, mas não nomeia bambu. Isso não equivale a uma autorização de carga vegetal.

Na União Europeia, a nota do grupo FCM de 2020 registrou que não havia base legal para farinha de bambu como aditivo, e a AESAN tratou plásticos com carga vegetal não autorizada como não conformes ([`ficha-fcm-wg-note-2020-bambu.md`](ficha-fcm-wg-note-2020-bambu.md), p. 3; [`ficha-aesan-2021-plasticos-bambu.md`](ficha-aesan-2021-plasticos-bambu.md)). A atualização posterior precisa ser incorporada: a EFSA 2019 concluiu que a informação não sustentava a autorização de «wood flour and fibres, untreated» (FCM 96), rejeitou a presunção de inércia da madeira e exigiu avaliação caso a caso por espécie, origem, processamento e compatibilização, com migração comparativa com e sem o aditivo ([`ficha-efsa-2019-fcm96.md`](ficha-efsa-2019-fcm96.md), Abstract, Introduction 1.1 e Assessment 3.1). O Regulamento (UE) 2023/1442 revogou FCM 96 e FCM 121; o Regulamento (UE) 2025/2240 manteve medidas transitórias específicas para pedidos de madeira não tratada, sem criar autorização para bambu ([`ficha-ue-2023-1442-revogacao-fcm96.md`](ficha-ue-2023-1442-revogacao-fcm96.md), Considerando 3 e Anexo; [`ficha-ue-2025-2240-transicao-fcm96.md`](ficha-ue-2025-2240-transicao-fcm96.md), pp. 1–2).

**Convergência.** A regulação não autoriza a inferência «vegetal = inerte». **Limite.** FCM é regime de contato com alimento; a analogia com painéis construtivos ou PU vegetal serve para o método de declarar origem, tratamento, emissão e destino, não para transportar o regime jurídico.

## 5. Celulose, papel, CNF, CNC, LCNF e celulose regenerada

Há uma genealogia tecnológica diferente, centrada na fração celulósica e no processo de transformação.

### 5.1 Papel kraft e fibra

Borges et al. estudaram *Bambusa vulgaris* para polpa kraft de papel sackraft. A morfologia registrou fibras de 2,38 mm, largura de 26,73 μm, lúmen de 15,31 μm, espessura de parede de 5,95 μm e índice de Runkel 0,78. A composição incluiu 23,2% de lignina total, 46,2% de glucanas, 15,7% de xilanas e 8,9% de extrativos (Tabelas 3–5 da ficha [`ficha-borges-2018-papel-sackraft.md`](ficha-borges-2018-papel-sackraft.md)).

O cozimento usou álcali efetivo de 9,8% como NaOH, sulfidez de 35%, 170 °C e 180 min totais; o rendimento foi 54,9% e o kappa 67,8. **Fato.** Os autores consideram o resultado competitivo e apontam que o amido foi removido antes da polpação. **Limite.** O artigo não fabricou nem ensaiou a folha sackraft final; não há dado de rasgo, tração, barreira, selagem, custo, energia ou água.

### 5.2 NFC, CNC e resíduo de broto

Lin et al. trabalharam com partes basais de brotos de *Leleba oldhami* provenientes de processamento industrial. A rota combinou extração, NaOH 5%, H₂O₂ 8%, HCl com ultrassom e, para CNC, H₂SO₄ 62%. NFC mediu 952,45 ± 38,53 nm de comprimento e 69,97 ± 3,21 nm de diâmetro; CNC mediu 124,50 ± 51,94 nm e 7,23 ± 2,07 nm. Os potenciais zeta foram −15,5 ± 0,87 mV e −34,3 ± 1,23 mV, e os índices de cristalinidade 68,51% e 78,87% ([`ficha-lin-2022-nanocelulose-residuo-broto.md`](ficha-lin-2022-nanocelulose-residuo-broto.md), seções de morfologia e XRD).

A retenção de água foi 9,70 g/g para NFC e 13,07 g/g para CNC, contra 6,55 g/g para a IDF; a retenção de óleo foi 6,37 g/g para NFC e 3,31 g/g para CNC. **Interpretação.** Esses valores qualificam uma suspensão ou pó para desenvolvimento de biomaterial, mas não demonstram filme de embalagem, migração, toxicologia ou desempenho em alimento. A fonte explicitamente pede avaliação toxicológica antes do uso na indústria alimentícia.

### 5.3 CNF e LCNF de tecidos do colmo

Zhang et al. (2020) separaram fibra e parênquima de Moso bamboo por sedimentação/flutuação, produziram CNF por remoção mais intensa de lignina e LCNF por ácido maleico, e fabricaram filmes por filtração, prensagem e secagem. Os diâmetros foram aproximadamente 10–20 nm para CNF e 20–40 nm para LCNF; os ângulos de contato foram 72,4°/66,5° para F/P-LCNF e 26,2°/23,8° para F/P-CNF. A tração aproximada foi 184 MPa para CNF e 160 MPa para LCNF ([`ficha-zhang-2020-nanofibrilas-bambu.md`](ficha-zhang-2020-nanofibrilas-bambu.md), seções 3–4).

Zhang et al. (2024) usaram ácido maleico, separaram os tecidos e acompanharam M1, M2, M4, M6, M9, M12 e M15. O LCSR fibroso teve 65,75 ± 2,16% de rendimento e o parenquimático 61,61 ± 3,33%; em M9, os diâmetros foram 45,1 e 36,2 nm. A resistência em M9 foi 122,82 MPa para F-LCNF e 142,46 MPa para P-LCNF; em M12, 135,49 e 136,76 MPa. **Fato.** O parênquima atingiu desfibrilação com menos ciclos. **Limite.** Ciclos não são kWh/kg; não há WVTR, OTR, selagem, migração ou escala contínua ([`ficha-zhang-2024-lcnf-filmes.md`](ficha-zhang-2024-lcnf-filmes.md), seções 2–5).

### 5.4 Celulose regenerada

O corpus integral desta rodada não contém uma rota validada de dissolução e regeneração de polpa de bambu em filme. Celulose regenerada deve permanecer como categoria própria: solvente, recuperação, efluente, grau de substituição, resistência, barreira e fim de vida não são substituídos pelos resultados de CNF, CNC, LCNF ou papel kraft.

## 6. Filmes ativos e antimicrobianos

Casalini et al. produziram filmes de NFC de eucalipto com óleos essenciais de tomilho, canela e orégano e os testaram contra *E. coli*, *S. aureus* e em framboesas. Tomilho a 0,37 mg óleo/mg filme e orégano a 0,62 mg/mg chegaram a aproximadamente 100% de atividade em condições in vitro; em framboesas, fungos/leveduras no dia 12 chegaram a 2,6 log CFU/g com orégano no primeiro teste e a 0 log CFU/g com tomilho e combinação tomilho-orégano no segundo. A perda de massa não diferiu significativamente entre tratamentos em vários tempos ([`ficha-casalini-2023-embalagem-ativa-framboesa.md`](ficha-casalini-2023-embalagem-ativa-framboesa.md), seções 3–4).

**Fato.** A matriz foi NFC de eucalipto, não bambu. O estudo teve controles, duplicatas, quatro caixas por tratamento e painel sensorial de 21 pessoas, mas não mediu migração ou toxicologia. Há divergência interna entre 1 °C no método e 0,5 °C em legendas. **Interpretação.** Casalini é evidência de desenho experimental para embalagem ativa, não evidência de que NFC de bambu conservará framboesa ou de que um óleo essencial seja seguro em qualquer matriz.

Zhang et al. (2024) adicionaram ZIF-8 à LCNF e observaram redução de *E. coli* viva de 30.000 para 3.600 CFU/mL no modelo de aerossol. Esse resultado não é teste de alimento, migração ou aprovação regulatória. ZIF-8, zinco e qualquer ativo devem ter uma trilha própria de exposição e destinação.

## 7. Potencial de embalagens para supermercados

O supermercado apresenta funções distintas, que não podem ser reunidas em uma alegação «substitui plástico». Papel kraft pode atender saco seco ou embalagem de transporte se resistência, rasgo, gramatura e umidade forem medidos. CNF/LCNF podem formar filmes ou revestimentos, mas ainda faltam barreiras a vapor e oxigênio, selagem, perfuração, resistência úmida e migração. CNC pode atuar como fase funcional, mas seus parâmetros de dispersão, retenção e segurança precisam ser determinados. Embalagem ativa introduz uma segunda função, a liberação controlada de um agente, que exige controle de dose, retenção, sensorial e migração.

Não há no corpus integral um teste comparativo com um produto completo de PE, PP ou PVC na mesma função e com a mesma unidade funcional. Portanto, a pergunta adequada é «qual rota atende qual uso sob qual condição», e não «qual material é mais sustentável». A resposta exigirá comparar massa de embalagem, vida útil do alimento, rejeitos, energia, água, custo, barreiras, transporte e fim de vida.

## 8. Comparação funcional com materiais convencionais

PE e PP continuam referências de filmes e embalagens flexíveis por sua selagem, barreira e disponibilidade industrial; PVC aparece em usos específicos, mas traz uma família de aditivos e questões de composição que também exigem declaração. O corpus desta frente não fornece ensaios pareados suficientes para ranquear PE, PP, PVC, papel, CNF, CNC ou LCNF.

O quadro comparativo [`QUADRO_COMPARATIVO_PLASTICO_BAMBU_PASSIVO_PU_20261224.csv`](QUADRO_COMPARATIVO_PLASTICO_BAMBU_PASSIVO_PU_20261224.csv) é ampliado nesta rodada para separar: MFR com pó de bambu; papel kraft; CNF/CNC; LCNF; celulose regenerada como lacuna; PE/PP/PVC como referências funcionais; e compósito de resíduo com PU vegetal. O quadro não atribui superioridade ambiental onde não há unidade funcional, escala e destino medidos.

## 9. Segregação de resíduos pré e pós-tratamento

Resíduo limpo de colmo, fibra, parênquima ou broto deve ser identificado por espécie, parte, idade, lote, umidade e origem antes de qualquer rota. A corrente que passou por preservante, cola, pintura, laminação, resina, contato com efluente ou origem desconhecida não pode ser reclassificada como matéria-prima limpa apenas porque contém celulose.

O capítulo [`capitulo-segregacao-residuos-r2.md`](capitulo-segregacao-residuos-r2.md) distingue resíduo pré-tratamento, resíduo de broto e correntes potencialmente contaminadas. Depois de NaOH, H₂O₂, HCl, H₂SO₄, ácido maleico, branqueamento ou compatibilização, a corrente pós-tratamento requer balanço de massa, neutralização, efluente, reagente residual e destino próprios. «Biomassa» não é categoria suficiente para fechar risco. A contagem histórica da custódia também permanece separada: abertura P2 = 17 arquivos/13 fontes; pacote privado P2 = 26 capturas, 15 fontes P2 e 7 capturas de aprofundamento; adendo = +3 capturas, total histórico de 29 capturas/18 fontes P2. Esses números não são o denominador das 20 fichas da síntese.

## 10. Passivo ambiental e encapsulamento em PU vegetal

As fichas de Bertolini (2011/2014), Zaia (2015) e Lopes (2021), na gaveta [`BAMBU-PASSIVO-AMBIENTAL`](../bambu-passivo-ambiental/), mostram compósitos e painéis com resíduos e PU de mamona, mas não formam um único sistema. Bertolini trabalha com *Pinus* tratado com CCB ou CCA; Zaia e Lopes tratam de resíduos de bambu sem preservante declarado. Em Bertolini (2011), a retenção declarada de CCB é 7,5 kg/m³ e a retenção total medida após processamento é 6,1 kg/m³, com perdas de CrO₃, CuO e B registradas na ficha ([`../bambu-passivo-ambiental/ficha-bertolini-2011-ccb-pinus-particulas.md`](../bambu-passivo-ambiental/ficha-bertolini-2011-ccb-pinus-particulas.md), pp. 60, 91–95). Bertolini (2014) usa CCA com retenção de 6,5 kg/m³ e explicita a preocupação com cobre, arsênio e disposição de rejeitos ([`../bambu-passivo-ambiental/ficha-bertolini-2014-cca-pinus-paineis.md`](../bambu-passivo-ambiental/ficha-bertolini-2014-cca-pinus-paineis.md), pp. 339, 341). Zaia registra ligação interna de 2,21, 2,25 e 3,01 MPa ([`../bambu-passivo-ambiental/ficha-zaia-2015-bambu-particulas-laminas.md`](../bambu-passivo-ambiental/ficha-zaia-2015-bambu-particulas-laminas.md), p. 1430), e Lopes testa 20% e 40% em volume de fibra contínua e alinhada, com maior absorção de água no maior teor ([`../bambu-passivo-ambiental/ficha-lopes-2021-fibra-residuo-osb.md`](../bambu-passivo-ambiental/ficha-lopes-2021-fibra-residuo-osb.md), pp. 2317–2319). Os estudos medem propriedades físicas e mecânicas, mas não demonstram imobilização ou lixiviação completa do preservante.

O PU vegetal é uma família de formulações, não uma substância única. Napolitano (2024), na gaveta [`PU-VEGETAL`](../pu-vegetal/), registra, no PU de mamona, **+261% no módulo compressivo e +373% na resistência após 30 dias a 100% de umidade relativa**, enquanto anéis de bambu perdem até **78%** em módulo e resistência; o painel também perde carga máxima ([`../pu-vegetal/napolitano-2024-paineis-sanduiche-bambu-pu-mamona-umidade.md`](../pu-vegetal/napolitano-2024-paineis-sanduiche-bambu-pu-mamona-umidade.md), pp. 4, 6–7). Isso não resolve intemperismo, ciclos de umidade, UV, fogo, fragmentação ou fim de vida.

**Hipótese propositiva de Fabio Takwara.** Aparas ou partículas de bambu quimicamente preservado poderiam ser estabilizadas em um componente construtivo não alimentar de PU vegetal. **Condição epistemológica:** nenhum estudo custodiado testou esta combinação, nenhum mediu lixiviação do preservante encapsulado e nenhum autor autorizou chamá-la de neutralização. Encapsulamento pode reduzir liberação em uma condição; não significa destruição, neutralização ou eliminação do contaminante.

## 11. Viabilidade tecnológica, econômica e socioambiental

Tecnologicamente, o corpus mostra operações de laboratório: kraft, extração alcalina/ácida, branqueamento, hidrólise, moagem, homogeneização, filtração e casting. A existência dessas operações não demonstra planta, produtividade, recuperação de reagentes, qualidade constante ou custo por embalagem. O número de ciclos de Zhang (2024) é um indicador de processo, não uma medição energética.

Economicamente, há dado de importação de Bamboo Ware, mas não há custo pareado de biomaterial por função. Socioambientalmente, é necessário separar a valorização de resíduo limpo da transferência de passivo para outro produto. A avaliação deve incluir origem, trabalho, água, reagentes, efluentes, energia, exposição ocupacional, transporte, uso, migração/emissão e destino final.

O estado da arte não sustenta, hoje, as frases «substitui PE/PP», «é plástico biodegradável», «é seguro para alimentos», «neutraliza preservante» ou «tem menor impacto» sem especificar material, função, fronteira do sistema e evidência.

## 12. Agenda propositiva de pesquisa

1. **Huang et al. (2024) permanece prioridade.** Obter o integral e suplementos por acesso autorizado; registrar custódia; ler integralmente; não usar o resumo como evidência.
2. **Harmonizar matéria-prima.** Comparar broto, colmo, fibra, parênquima, cavaco e aparas em base seca, com identidade, idade, composição, cinzas, lignina, hemicelulose e rendimento.
3. **Definir funções de embalagem.** Ensaiar papel, filme passivo, filme ativo, bandeja e saco em unidades funcionais separadas, com PE/PP e papel comercial como controles.
4. **Medir desempenho.** Incluir gramatura, espessura, tração, rasgo, perfuração, resistência úmida, WVTR, OTR, selagem, aderência e estabilidade.
5. **Fechar segurança.** Medir migração por área/massa, simulante, tempo, temperatura e analito; incluir ativos, sulfatos, metais, formaldeído, melamina, ácido maleico e resíduos de processo conforme a formulação.
6. **Separar ativo de matriz.** Controlar NFC sem óleo, óleo sem NFC, matriz de bambu e matriz comercial; medir liberação, sensorial, microbiologia e vida útil.
7. **Medir processo e escala.** Registrar kWh/kg, água/kg, reagentes, recuperação, efluente, rendimento, produtividade e variabilidade por lote.
8. **Testar o passivo em PU apenas fora de alimento.** Lixiviação, emissão, envelhecimento, fogo, fragmentação, exposição ocupacional e fim de vida devem preceder qualquer alegação de estabilização.
9. **Reconciliar regulação por uso.** Atualizar o quadro brasileiro e europeu sem importar FCM para construção; registrar referências candidatas e decisões humanas.

## Conclusão

O nome «plástico de bambu» reúne materiais e regimes que precisam ser separados. Bamboo Ware é, nas fontes desta gaveta, um compósito de resina sintética e carga vegetal com problemas documentados de migração e alegações ambientais. Papel kraft, NFC, CNC e LCNF são rotas celulósicas com evidência laboratorial própria, promissora para biomateriais e embalagens, mas ainda insuficiente para segurança, escala e substituição funcional. PU vegetal com resíduo preservado é uma hipótese de valorização não alimentar, ainda sem demonstração de imobilização ou neutralização.

A síntese unificada preserva o que cada linha sabe e o que ainda não sabe. O avanço seguinte é experimental e documental: custodiar os integrais pendentes, harmonizar funções, medir migração e desempenho e manter as correntes limpas separadas do passivo químico.

## Referências de trabalho

As referências primárias e as fichas correspondentes estão no [`index.md`](index.md), no [`mapa-evidencias-bambu-plastico-unificado-r1.md`](mapa-evidencias-bambu-plastico-unificado-r1.md) e nos manifestos de custódia. As referências ainda candidatas permanecem listadas na agenda unificada; não foram promovidas a evidência integral.
