---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Parecer Teco — versão 7 do estado da arte estrutural (rodada 2, rodada 2, pós-acatamento, esforço high) — REPROVADO"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
auditor: "Teco (codex exec, gpt-6-luna, esforço high)"
data_auditoria: 2026-12-17
responsavel_curadoria: Fabio Takwara
fonte_primaria: "ESTADO_DA_ARTE_ESTRUTURAL_V7.md — documento único, 100 fichas custodiadas + 2 externas"
---

# PARECER TECO — v7 do estado da arte (rodada 2, pós-acatamento)
AUDITORIA: ESTADO_DA_ARTE_ESTRUTURAL_V7.md, pós-acatamento da rodada 1  
MODELO: gpt-6-luna (esforço high)  
DATA: 2026-12-17

## Veredito
VEREDITO: REPROVADO  
Permanecem erros de escopo das afirmações de ausência, uma divergência bibliográfica sobre as obras externas e uma atribuição normativa errada no glossário.

## Verificação dos reparos (E01–E10 e bastidor)

| # | Reparo fecha? | Defeito novo? | Observação |
|---|---|---|---|
| E01 | Sim | Sim | A série de módulo de elasticidade foi retirada e o resultado de Gutiérrez foi apresentado com a propriedade, espécie e condição corretas. A comparação “12% num galpão seco” versus “18% numa obra em Manaus” acrescenta uma condição local que a ficha citada não documenta. |
| E02 | Sim | Não | Os valores e percentuais de tração térmica têm bases declaradas; a comparação com os controles a 100 °C também está identificada. |
| E03 | Sim | Não | “Unconservative” foi explicado no sentido correto: risco de superestimar a capacidade por falta do fator de segurança do material. |
| E04 | Não | Não | A Parte I atribui corretamente os limites à norma peruana, mas o glossário ainda diz “limite normativo brasileiro” e cita p. 4. A fonte situa o cálculo e os limites na p. 110 (PDF p. 12). A repetição da comparação na Parte I, linha 305, também está sem citação junto à afirmação. |
| E05 | Sim | Não | Os três casos enumerados são agora contados como três. |
| E06 | Não | Não | A delimitação às 100 fichas aparece na abertura das ausências, mas ainda há afirmações contra “as 102 obras” nas linhas 124, 329 e 576. |
| E07 | Parcialmente | Sim | A degradação alcalina está identificada como mecanismo reportado, não medição própria. Contudo, a citação apresentada não sustenta os detalhes sobre lignina, hemicelulose e perda de resistência ao longo do tempo. |
| E08 | Sim | Não | “Lamela” e “scrimber” são explicados na primeira ocorrência. |
| E09 | Parcialmente | Não | A métrica de conferência e o resumo de estados saíram do front matter e da nota. Permanecem ali o estado “em-revisao-documental” e a declaração de que as âncoras foram testadas por script, que são informações de processo. |
| E10 | Sim | Não | A seção passou a organizar as obras por tipo e conclusão; as contagens de seis revisões e doze obras de borda fecham. |
| Bastidor | Parcialmente | Não | Não encontrei resíduos da lista solicitada na prosa da Parte I; “lote” e “referência anterior” têm sentido técnico ou bibliográfico. O front matter ainda contém estado editorial e descrição de conferência por script. As marcas da Parte III seguem a exceção já admitida. |

## Achados (novos)

### F01 — Siqueira aparece como obra fora das 102 entradas, mas está na bibliografia
- Gravidade: maior
- Tipo: COBERTURA
- Onde: Parte I, seção “O que a busca externa encontrou fora do corpus”, linha 349; Parte III, linhas 893–895.
- O texto diz: “Cinco obras pertinentes a este tema não estão nas 102 entradas… A tese de Siqueira, uma delas, está citada acima porque foi lida integralmente; as quatro abaixo, não.”
- A ficha diz: A ficha de Siqueira identifica a tese como lida integralmente e registra resultados citados no documento (tese p. 136; PDF p. 163).
- A fonte diz: A bibliografia do próprio documento lista Siqueira como referência `[PASS]` (linhas 893–895); a fonte da tese apresenta o resultado de tração direta do BLC na tese p. 136 (PDF p. 163).
- Por que é defeito: Siqueira não pode ser uma das obras ausentes das 102 entradas enquanto aparece na Parte III; a tabela abaixo da frase enumera apenas quatro obras.
- Correção proposta: Contar as quatro obras não listadas na bibliografia e tratar Siqueira separadamente como obra custodiada e citada, ou explicar com precisão outra definição para o grupo de cinco.

### F02 — Afirmações de ausência ainda incluem referências não custodiadas
- Gravidade: maior
- Tipo: COBERTURA
- Onde: Parte I, linhas 124, 329 e 331; glossário, linha 576.
- O texto diz: “nenhuma das 102 obras mediu”; “Nenhuma das 102 obras compara custo”; “nenhuma das 102 obras deste corpus a realiza”.
- A ficha diz: A abertura do documento distingue 100 fichas custodiadas de 2 obras externas. A nota da Parte III informa que Zhu & Lv e Vengala & Rao são externas, lidas só em resumo e não custodiadas.
- A fonte diz: Não há página de fonte que prove uma ausência universal; as duas obras externas estão descritas na Parte III como não custodiadas e sem leitura integral.
- Por que é defeito: A contagem de evidência integral muda de 100 para 102 nessas afirmações negativas, contrariando a delimitação expressa duas linhas antes.
- Correção proposta: Limitar essas afirmações às 100 fichas custodiadas ou explicitar o alcance e a base de verificação de cada uma.

### F03 — Exemplo de umidade em Manaus sem âncora para o valor local
- Gravidade: menor
- Tipo: VALOR
- Onde: Parte I, seção “O número não é do bambu…”, linha 36.
- O texto diz: “a mesma peça que está a 12% num galpão seco fica a 18% numa obra em Manaus.”
- A ficha diz: Gutiérrez-González e Takeuchi-Tam tratam de *Guadua angustifolia* na Colômbia; registram umidade de equilíbrio de 12% a 18,5% para cidades colombianas (p. 249; PDF p. 6).
- A fonte diz: A fonte citada apresenta a faixa colombiana e não fornece o valor de 18% para Manaus (p. 249; PDF p. 6).
- Por que é defeito: O exemplo transforma uma explicação geral sobre equilíbrio higroscópico em um valor específico de local que a referência não demonstra.
- Correção proposta: Retirar “em Manaus” e o valor de 18%, ou ancorá-los em fonte que informe a condição local.

### F04 — A descrição do mecanismo alcalino excede a fonte citada
- Gravidade: maior
- Tipo: FATO
- Onde: Parte I, seção “O que estas obras juntas revelam”, linha 319.
- O texto diz: “a lignina e a hemicelulose da fibra vegetal são atacadas e a fibra perde resistência ao longo do tempo.”
- A ficha diz: A ficha de Sasahara registra que a obra menciona incompatibilidade de pH e degradação da camada de fibras de celulose, mas não mede perda de resistência ao longo do tempo (PDF pp. 25 e 53–57).
- A fonte diz: A passagem citada atribui a Ferreira (2020) a afirmação de que a alcalinidade “destrói a camada de fibras de cellulose do bambu” (PDF p. 25); não especifica lignina, hemicelulose nem ensaio temporal.
- Por que é defeito: A citação sustenta a alegação geral de dano alcalino à camada de fibras, mas não os componentes químicos nem a evolução temporal descritos como mecanismo estabelecido.
- Correção proposta: Limitar a formulação ao que a passagem reporta, ou acrescentar uma fonte que sustente os componentes e a perda temporal.

### F05 — O glossário mantém a atribuição errada do limite sísmico
- Gravidade: maior
- Tipo: PAGINA
- Onde: Parte II, seção F, verbete “Deriva (drift)”, linhas 544–547.
- O texto diz: “7,6 por mil num modelo misto bambu-concreto, acima do limite normativo brasileiro de 7 por mil” e cita a ficha na p. 4.
- A ficha diz: O valor de 7,6/1000 excede o limite de 7/1000 para concreto armado, mas é admissível para bambu ou madeira até 10/1000, conforme a norma peruana (p. 110; PDF p. 12).
- A fonte diz: “Lo cual es admisible para una estructura de bambú o madera, según norma 10/1000, pero no para una de concreto armado que es de 7/1000” (p. 110; PDF p. 12).
- Por que é defeito: O glossário conserva a jurisdição e a página incorretas que o reparo corrigiu na Parte I.
- Correção proposta: Atribuir os limites à norma peruana e citar p. 110 (PDF p. 12), preservando a distinção entre concreto e bambu/madeira.

### F06 — Metadados ainda expõem estado de produção e procedimento interno
- Gravidade: menor
- Tipo: BASTIDOR
- Onde: Front matter, linhas 4 e 14.
- O texto diz: `estado_documental: em-revisao-documental` e que “a âncora foi testada contra o PDF por script”.
- A ficha diz: Não se aplica: são metadados e declaração editorial, não resultados de obra.
- A fonte diz: Não há página de fonte; os trechos descrevem o estado do documento e um procedimento de conferência.
- Por que é defeito: Esses campos relatam o estado de revisão e o método interno de produção, destoando da apresentação como primeira edição.
- Correção proposta: Retirar o estado de revisão e descrever a declaração de assistência de IA sem relatar o teste interno por script.

### F07 — Termos repetidos no glossário A–I
- Gravidade: menor
- Tipo: ESTILO
- Onde: Parte II, verbetes “Esbeltez”, “Bambu laminado colado” e “Bambu densificado”; definições reaparecem nas seções D/E e I.
- O texto diz: Define “Esbeltez (λ)” nas seções D e I; “Bambu laminado colado” e “Bambu densificado” nas seções E e I.
- A ficha diz: Não se aplica; a duplicidade é interna ao glossário.
- A fonte diz: Não se aplica; as definições repetidas não têm âncora própria necessária para confirmar a duplicidade.
- Por que é defeito: A repetição de verbetes aumenta o glossário sem acrescentar distinção consistente entre os termos.
- Correção proposta: Manter uma definição por termo e remeter a ela nas demais seções.

## Amostra numérica

| Seção | Conferidas | Fecharam | Não fecharam |
|---|---:|---:|---:|
| Abertura e umidade | 3 | 3 | 0 |
| Calor | 5 | 5 | 0 |
| Sismo | 2 | 1 | 1 |
| Revisões e borda | 3 | 3 | 0 |
| Escopo e obras externas | 2 | 0 | 2 |
| **Total** | **15** | **12** | **3** |

A amostra cobriu: 478 corpos de prova, faixa de 12%–19% e previsão de queda normativa de até 20%; quatro condições de tração após aquecimento e as duas comparações com controles de 100 °C; os limites sísmicos 7,6/1000, 7/1000 e 10/1000; a contagem 6 + 12 obras de revisão/borda e os 59 artigos, 17 fatores e cinco dimensões de Liu; a contagem de cinco obras externas e a afirmação de ausência contra 102 obras. Na Parte I, a amostra sísmica fecha; a atribuição do glossário não.

## Contagem por tipo
COBERTURA 2 · VALOR 1 · FATO 1 · PAGINA 1 · BASTIDOR 1 · ESTILO 1

## O_QUE_ESTA_RODADA_NAO_PROVA

- Não reaudita integralmente as 100 fichas custodiadas nem todas as afirmações e citações do documento.
- Não verifica integralmente as obras externas conhecidas apenas por resumo ou reportagem.
- Não atesta segurança de projeto nem substitui ensaio ou conferência normativa independente.

## PAGINAS_LIDAS da peça
31 de 31 seções de segundo nível: Parte I — “O número não é do bambu…”, “O colmo: um tubo que já chega pronto”, “O nó: o anel que decide dois resultados opostos”, “O que o calor faz…”, “O colmo sob torção…”, “O dinamismo…”, “Aderência…”, “O que acontece quando a árvore vira tábua”, “A lâmina decide…”, “Por que o colmo não é a lâmina…”, “O que a norma permite calcular”, “O gargalo: a conexão”, “O que o compósito promete…”, “A indústria que existe…”, “O que a obra construída revela…”, “O desempenho sísmico…”, “Revisões e trabalhos de borda”, “O que estas obras juntas revelam”, “O que fazer com isso”, “O que a busca externa encontrou…”; Parte II — A a I; Parte III — “Referências” e “Lacunas de referência declaradas”.