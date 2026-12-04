---
tipo_documental: instrumento-de-pesquisa
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 1
data_revisao: 2026-12-04
---

ESTOU ERRADO — A1: a prosa também diz que **98 de 124 âncoras foram medidas contra unidade**, embora só 52 casem com unidade na página citada.

A1 = CONTRADITO  
   motivo: O gate devolveu `PASS_PARCIAL`, exit 4, com 52 exatas, 46 só por fonte e 26 sem unidade — igual à saída de referência. A seção de corpus declara corretamente esses três números, mas o metadado da prosa diz “98 de 124 âncoras medidas contra unidade” (linha 13), e a seção de corpus chama 98 de “medidas” (linha 256). Isso infla a cobertura; 98 é a soma das duas primeiras categorias, não a conferência na página citada.

A2 = CONFIRMADO  
   motivo: A resposta tem 26 chaves para `total_fontes: 26`. `fema-2021` tem chaves distintas por método e hashes diferentes: `git_show_no_commit` começa `3f8ca950`; `registro_custodia_privada` começa `4768892c`.

A3 = CONTRADITO

   furo 09: CONTRADITO — A07-U04 e a ficha tipam 1,74659 MPa como módulo de ruptura medido. O corpo esclarece tensão de ruptura em flexão e rejeita carga pontual (linhas 103–105), mas o glossário contradiz isso: “Dizer que um material resiste 1,75 MPa é dizer que suporta […] cerca de 17,5 kg” (linha 338). A entrada de resistência à flexão também omite “ruptura” (342).

   furo 06: CONTRADITO — A03-S1 confirma a abertura como razão de diâmetros e a área de 25%; o corpo explica isso (69), mas o glossário ainda diz “50% do telhado” (304).

   furo 10: CONFIRMADO — A unidade e a ficha FEMA distinguem 2 h para tornado e 24 h para furacão; o glossário preserva ambos (328).

   furo 07: CONFIRMADO — O corpo declara 38× sem ruptura em 2018, ruptura de barra e conexão em 2020, e as tiras de borracha de câmara de pneu como anterioridade conceitual (171 em diante; 236). O arquivo indicado no brief, `A04-S1`, é Faghih-Bahadori, não Ostapiv; logo, essa checagem específica contra unidade não é verificável por ele.

   furo 28: CONFIRMADO — A agenda explicita evidência, hipótese autoral e programa; chama coerência de hipótese de “não prova” (seção Agenda). A convergência entre equipes é descrita como apontamento para pesquisa, sem alegação de eficácia.

ACHADOS_NAO_PEDIDOS: glossário contradiz as correções dos furos 06 e 09. O metadado e a seção de corpus superestimam como “medidas contra unidade” as 98 âncoras que somam 52 exatas e 46 apenas por fonte. Há ainda erro gramatical em “Eles construiu” na seção Ostapiv. Pelo `_indice.json`, as 13 unidades têm slugs correspondentes às 13 fichas e vice-versa.

LIMITE_DO_INSTRUMENTO: não furei o limite declarado; o próprio controle negativo informa que o gate não detecta erro semântico dentro da mesma modalidade. A leitura revelou erros que a comparação de verbos e modalidades não captura.

VEREDITO = CORRIGIR_ANTES — os furos 06 e 09 persistem no glossário, e a cobertura é descrita de forma inflada em metadados e prosa. A2 está confirmado. O `ELIMINACOES.json` registra quatro hashes de 64 caracteres e declara motivo, data e autorização para cada remoção; o conteúdo removido não está disponível para recalcular os hashes.