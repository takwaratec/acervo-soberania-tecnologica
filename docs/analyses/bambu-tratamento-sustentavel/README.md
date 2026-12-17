---
schema: ACERVO_GAVETA_R1
tipo_documental: indice
titulo: "Bambu tratamento sustentável: pirolenhoso, vinagre pirolisado e bi-óleo"
gaveta: bambu-tratamento-sustentavel
frente: BAMBU-TRATAMENTO
estado_documental: em-revisao-documental
homologacao_automatica: false
versao: 1
data_revisao: 2026-12-12
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
objeto: "tratamento de bambu com agente de origem biologica ou renovavel e processo de baixa agressao, separado da gaveta sintetica/quimica por decisao de 26/11/2026"
herda: ["particao da gaveta bambu-tratamento, Onda 4 do PLANO_FRENTES_GAVETAS_BAMBU_20261126"]
declaracao_ia: "indice escrito com assistencia de IA a partir da medicao das fichas movidas; conferencia humana pendente"
---

# Bambu tratamento sustentável

Esta gaveta reúne o tratamento de bambu feito com **agente de origem biológica ou renovável, em processo de baixa agressão**. Ela existe por decisão do soberano de **26 de novembro de 2026**, registrada na Onda 4 do plano de frentes e gavetas do bambu, e a partição foi executada em **12 de dezembro de 2026**.

## O critério, e por que ele não é a temperatura

A divisão entre as duas gavetas de tratamento é por **origem do agente**, não por temperatura nem por função. Foi essa a decisão de 26/11, e é por isso que três casos que parecem desta gaveta estão na outra:

- **vapor saturado** (Moso, 2020) — só calor, sem aditivo declarado, e mesmo assim fica fora daqui;
- **termorretificação de scrimber** — idem;
- **PDMS** (2020) — a temperatura é baixa, mas o agente é composto sintético: vai para a sintética/química, porque a divisão é pela origem do que é aplicado, não pelo calor do processo.

Se o critério fosse a temperatura, essas três ficariam do lado errado. Ele é a origem.

## O que está aqui

Quatro fichas, movidas de `bambu-tratamento` com hash conferido e link reapontado. O registro do movimento está em [`RENOMEACAO_2026-12-12.json`](RENOMEACAO_2026-12-12.json), que traz origem, destino, bytes e `sha256` de cada uma.

- [`ficha-beraldo-2014-pirolenhoso.md`](ficha-beraldo-2014-pirolenhoso.md) — Matsuoka e Beraldo, 2014: ácido pirolenhoso em taliscas, ensaio de apodrecimento acelerado. O efeito que separa os grupos é o solo (F = 42,54; p = 0,0000), não a concentração do produto (F = 2,05; p = 0,0894).
- [`ficha-silva-2011-pirolenhoso-brocas.md`](ficha-silva-2011-pirolenhoso-brocas.md) — Silva, 2011: ácido pirolenhoso contra *Dinoderus minutus* em *Dendrocalamus giganteus*, 105 corpos de prova. Mede broca, não fungo de podridão.
- [`ficha-pimentel-bio-oleo.md`](ficha-pimentel-bio-oleo.md) — Pimentel (sem data no objeto): tratamento térmico com bi-óleo em dois banhos. É proposta de método com relato parcial, não ensaio concluído.
- [`ficha-arsyad-2020-vinagre-cupim.md`](ficha-arsyad-2020-vinagre-cupim.md) — Arsyad et al., 2020: vinagre de bambu pirolisado a 300 e 400 °C contra cupim subterrâneo.

## O que esta gaveta NÃO afirma

- **Não é "tratamento natural" no sentido de inócuo.** Pirolenhoso e vinagre pirolisado são produtos de pirólise: a composição varia com a matéria-prima e com a temperatura, e nenhuma das quatro fichas mede o que o efluente desses banhos faz quando descartado. O resíduo continua sendo problema aberto na gaveta irmã.
- **Não há aqui nenhuma obra que compare, na mesma unidade funcional, um tratamento sustentável com um preservante industrial.** A comparação que existe é entre concentrações e tempos, dentro de cada produto.
- **Não há ficha de norma.** A gaveta sintética concentra as normas e os limites regulatórios (Ibama, CONAMA, OMS, NBR), e é lá que se procura o que a lei permite — inclusive para o descarte do que esta gaveta produz.

## Por que a partição não é cosmética

Tratamento com pirolenhoso muda de pergunta. Num preservante industrial, a pergunta é retenção e lixiviação de um princípio ativo conhecido, com norma que fixa o limite. No pirolenhoso, o que se aplica é uma mistura não padronizada, e a pergunta que as obras medem é outra: dose, tempo de imersão e o que a mistura faz ao organismo-alvo. Juntar as duas na mesma gaveta obrigava o índice a explicar, em cada leitura, de qual regime se estava falando.

## O estado da arte

[`estado-da-arte-tratamento-sustentavel.md`](estado-da-arte-tratamento-sustentavel.md) é a peça da gaveta,
escrita a partir das quatro fichas. A tese é que os quatro processos são executáveis em bancada, mas nenhum
demonstra contra a testemunha que preserva o bambu: os dois ensaios brasileiros medem resultado nulo (fungo e
broca), o resultado positivo foi medido em seringueira, e o relatório de bi-óleo é proposta de método. A peça
tem oito partes e glossário para leitor leigo. A edição de leitura está em [`LEITURA_estado-da-arte-tratamento-sustentavel.md`](LEITURA_estado-da-arte-tratamento-sustentavel.md) e em [`LEITURA_tratamento-sustentavel.html`](LEITURA_tratamento-sustentavel.html), gerada por [`gerar_leitura_tratamento_sustentavel.py`](gerar_leitura_tratamento_sustentavel.py).

## Estado

Quatro fichas e a peça do estado da arte, todas em `em-revisao-documental`, nenhuma homologada. A gaveta nasce pela partição, e a partição não homologa conteúdo: o que mudou foi o endereço, e o `sha256` de cada ficha prova que o conteúdo é o mesmo.
