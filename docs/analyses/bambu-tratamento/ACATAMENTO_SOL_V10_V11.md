---
schema: ACERVO_ACATAMENTO_R1
tipo_documental: sintese-critica
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Acatamento do parecer do Sol sobre a v10 — o que mudou, o que não mudou e o que depende do autor"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
parecer_acatado: "SOL, parecer de 2026-12-14 sobre a v10 (PR #283, merge 063b4445); veredito CORRECOES_LOCALIZADAS_ANTES_DA_PUBLICACAO"
objeto_da_v10: "estado-da-arte-tratamento-bambu.md, sha256 411f9029…, 129.394 B"
objeto_da_v11: "estado-da-arte-tratamento-bambu.md — hashes na §8 do instrumento, remedidos no commit"
versao: 1
data_revisao: 2026-12-14
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "documento escrito com assistência de IA a partir do parecer do Sol e da conferência de cada achado contra o binário custodiado e as fichas da frente"
---

# Acatamento do parecer do Sol — v10 → v11

## 1. O que o parecer disse, e o que ele não disse

O parecer de 14/12 deu **integridade PASS**, confirmou os hashes da peça e da prévia em três referências, reconferiu
as **57 obras** e as **176 citações**, e baixou os quatro PDFs prioritários da custódia privada para recalcular o
`sha256` — **4/4**. O veredito foi **correções localizadas antes da publicação**, e a tese central ficou preservada.

O diagnóstico que interessa é o do método: *"o Acervo já possui as informações necessárias para corrigir quase todos
esses defeitos. O problema está na transposição do conhecimento das fichas para a obra de leitura."* Isso é
verdadeiro e é verificável neste acatamento — **sete dos oito achados de conteúdo já estavam corretos na ficha**, e
o manuscrito perdeu a precisão na passagem.

Não é parecer de forma. Dos nove achados, três **bloqueiam a publicação** da afirmação (F01, F02, F03), quatro são
correção material (F04, F05, F07, F08), um é manutenção bibliográfica (F06) e um depende do autor (F09).

## 2. Achado por achado, com a conferência feita aqui

### F01 — a espécie atribuída não é sustentada · **acatado, bloqueante**

**Conferência.** O PDF custodiado (`ficha-beraldo-2014-pirolenhoso__original.pdf`) traz no resumo: "avaliar o efeito
do ácido pirolenhoso no tratamento preservativo de taliscas de **bambu-gigante**". A ficha da frente já registrava,
desde a redação: "A obra não declara a espécie das taliscas ensaiadas nem a idade do colmo. O nome 'bambu-gigante' é
usado como designação popular, e a única espécie citada no texto é *Dendrocalamus giganteus* Munro, mencionada na
introdução a propósito de mobiliário, sem afirmar que seja a matéria-prima do ensaio."

**Portanto:** a peça atribuía *Bambusa vulgaris* a um material que a fonte não identifica. Não substituí por
*Dendrocalamus giganteus*, porque o parecer está certo nisso também: seria trocar uma atribuição sem lastro por
outra.

**Antes:** "as taliscas de 15 × 2,0 × 0,6 cm de *Bambusa vulgaris* tratadas com pirolenhoso…"
**Depois:** "as taliscas de 15 × 2,0 × 0,6 cm tratadas com pirolenhoso eram de **bambu-gigante** — designação
comercial, sem identificação taxonômica declarada pelos autores".

### F02 — a ANOVA foi generalizada · **acatado, bloqueante**

**Conferência nas Tabelas 1 e 2 do PDF**, página 7: solo, Em0: F = 0,20; p = 0,6540 (não significativo). Solo, MOR:
F = 42,54; p = 0,0000. Concentração, Em0: F = 5,37; p = 0,0004. Concentração, MOR: F = 2,05; p = 0,0894. Tempo, Em0:
F = 4,05; p = 0,0083; tempo, MOR: F = 7,19; p = 0,0001. Interação concentração × tempo: p = 0,0012 (Em0) e p = 0,0008
(MOR). O resumo do próprio artigo diz o mesmo: o tipo de solo não influenciou o Em0, e a concentração não influenciou
o MOR.

**Portanto:** a frase da v10 estava **certa para o MOR e errada como afirmação sobre o ensaio**. O erro não é de
número — é de escopo, e é o tipo de erro que um leitor de boa-fé não detecta sem abrir a tabela.

**Antes:** "separaram-se pelo solo (F = 42,54; p = 0,0000) e não pela concentração do produto (F = 2,05; p = 0,0894)",
citando p. 8.
**Depois:** efeitos separados por propriedade, com os quatro valores, a interação e o tempo, citando **p. 7**.

### F03 — viabilidade econômica não demonstrada · **acatado, bloqueante da afirmação**

**Conferência.** O texto do artigo, na página 8: "seria necessário efetuar-se uma análise econômica, considerando-se
os custos do ácido pirolenhoso e do aporte energético para o aquecimento da solução. […] uma possível escolha seria a
concentração de 10% e duração de tratamento de 90 min."

**Portanto:** "a opção economicamente viável" inverte o que a fonte diz. A análise econômica é declarada **necessária
e não realizada**; a escolha é hipótese de compromisso, não resultado.

**Depois:** "sugestão dos autores para otimização do processo, condicionada a uma análise econômica que eles declaram
necessária e não realizaram".

### F04 — Ferreira: número certo, grandeza e página erradas · **acatado**

**Conferência.** A ficha da UFES registra: penetração como **nota de padrão visual** lida por cinco avaliadores;
amostra de **oito hastes** (quatro novas, quatro maduras) que renderam **30 peças de 2,20 m**; notas 2,27 a 10 cm da
base, 1,37 a 55 cm, 0,57 a 1,10 m, 0,50 a 1,65 m e 0,33 a 2,10 m, **sem diferença estatística entre as três últimas**;
Tabela 6 em **PDF p. 25, fólio 17**.

**Portanto:** os valores estavam certos e a peça os apresentava sem a grandeza (nota, não milímetro nem porcentagem),
sem a origem da primeira posição (10 cm, não "a base") e com a página errada. A conclusão que o parecer manda
preservar — **o estudo não mediu retenção nem demonstrou aumento de vida útil** — continua no texto e não foi
tocada.

### F05 — Mwanja: denominador e exclusividade · **acatado**

**Conferência.** A ficha registra 63% como "dos que preservam" e 30% e 7,4% sobre a amostra; e registra as barreiras
como "dois impedimentos de forma qualitativa, sem percentual: o custo do CCA e a falta de acesso a preservativos e
equipamentos. Não há, na extração, nenhuma tabela ou frase que quantifique custo, odor, tempo ou treinamento como
barreira."

**Portanto:** a peça tinha razão no essencial e errou em duas coisas — o denominador do 63% e a exclusão categórica da
falta de informação, que o estudo **não mede** e por isso não autoriza excluir.

### F06 — quatro referências · **acatado**

Conferência contra as folhas de rosto dos PDFs custodiados:

- **[23]** o PDF é de **Christine Kalembe Mwanja** e o título é "…**in Uganda**". A peça trazia "G." e "…and
  livelihoods".
- **[38]** os autores são **Jéssica Harue Matsuoka** e **Antonio Ludovico Beraldo**, e o título impresso é
  "*Avaliação do tratamento preservativo de taliscas de bambu com ácido pirolenhoso*", em **FLORESTA, Curitiba, v.
  44, n. 1, p. 11-20, jan./mar. 2014** — o veículo, o volume e as páginas da peça estavam certos; o título e as
  iniciais, não.
- **[44]** o autor é **Lucas Guilherme Reis Ferreira** e o título é "*Qualidade do tratamento preservativo de bambu
  (Bambusa vulgaris Schrad.)*". A peça trazia "R. de S." e um título que não é o do trabalho.

**Sobre [26], o manual do INBAR — acatado com uma ressalva de método.** O parecer propõe a identificação como
*Bamboo in construction: an introduction*, de Jayanetti e Follett (TRADA/INBAR/DFID, 1998, ISBN 1-900510-03-0), e
sustenta com registro bibliográfico externo e com a figura 3 do próprio PDF, que cita Janssen (1995) — o que
**inviabiliza** a edição de 1994 que a peça atribuía. Aceito a identificação e a razão. **O que não faço** é
apresentá-la como se a folha de rosto tivesse aparecido: a peça agora nomeia a obra provável **e declara que a
identificação é externa ao objeto**, porque o exemplar custodiado continua sem página de rosto. A ficha mantém o campo
`identificacao_pendente`, e a diferença entre "obra identificada por registro externo" e "obra identificada no objeto"
é preservada em vez de apagada.

### F07 — dois resíduos de vigência · **acatado**

**Antes:** "os dois únicos do recorte que interessam a este texto e que seguem vigentes na data."
**Depois:** validade até 2029 **na lista de agosto de 2024**, com a frase que separa validade futura em lista
histórica de registro ativo hoje.

**Antes:** "a lei existe desde 2011 […] e espera decreto de regulamentação."
**Depois:** "…e, no diagnóstico desta peça — delimitado a dezembro de 2025 —, esperava decreto de regulamentação".

### F08 — fluoreto não é a classificação global · **acatado**

**Conferência.** A peça já distinguia lixiviação de solubilização, mas juntava duas coisas: o resultado de fluoreto no
ensaio de solubilização (24 a 27 mg/L contra a referência de 1,5 mg/L) e a classificação global do resíduo. O próprio
estudo faz a periculosidade decorrer do **arsênio**.

**Depois:** "o resultado de fluoreto, **isoladamente**, não estabelece periculosidade"; a classificação **global**
decorre do arsênio; e o fluoreto, no ensaio de lixiviação, ficou abaixo de 150 mg/L.

### F09 — três resíduos autorais · **os três foram confirmados pelo autor e estão aplicados**

A confirmação veio por áudio do autor em 14/12/2026, e cada item caiu com produto, mecanismo e consequência
nomeados.

1. **Duração total × intervalo até a inspeção — confirmado e aplicado.** A seção 2.4 registra inspeção **aos três
   anos**; a seção 2.7 dizia "três anos e meio" sem distinguir. Agora diz: "resistiu três anos e meio com um reparo,
   e a inspeção que o texto registra na seção 2.4 ocorreu aos três anos de exposição".
2. **Resina do reparo — confirmado: PU expansivo, MAMONEX® RD70.** O autor é explícito: a resina foi a **RD70 da
   Mamonex**, e disso há registro no anúncio técnico da obra. Conferido no acervo: o Painel Técnico Imperveg®
   registra a mesma resina em dois usos — a fixação dos colmos com seringa descartável (§3.2) e a **única
   intervenção corretiva registrada**: "colmos rachados devido a exposição ao Sol, os quais foram preenchidos com a
   resina expansível MAMONEX® RD70" (§4). O que antes era "PU injetado" e uma característica mal atribuída passa a
   ser **produto nomeado, com a fonte nomeada**. A distinção que a peça fazia — expansivo na moldagem dos nós,
   injetado nas fissuras — era uma inferência minha a partir do verbo, e o autor a corrige: é a mesma resina
   expansiva, aplicada por seringa nas duas coisas.
3. **Primeira cúpula de 2012 — confirmado: rachadura de ponta, sem colapso.** O autor descreve o mecanismo por
   inteiro: a conexão era rígida, o esforço mecânico transferido concentrou-se nas **pontas** dos colmos, e elas
   racharam — **a vara inteira estourou nas pontas**. A estrutura **não colapsou**; foi reparada e seguiu em uso, e
   as pontas rachadas a deixavam suscetível ao colapso, que não ocorreu. O texto agora diz isso e separa as três
   coisas que a versão anterior confundia: **rachadura dos colmos por esforço de conexão**, **falha da conexão** (que
   não houve — a conexão funcionou como estava projetada) e **colapso integral** (que não houve).

**O que a nota anterior deste documento errava, e fica registrado:** eu havia escrito que a conexão "colapsou e
rachou os colmos", o que atribui o dano à conexão. O autor corrige a atribuição: **a conexão não falhou; ela
transferiu esforço**, e o que falhou foi a ponta do colmo sob esse esforço. É uma diferença de causa que muda a
lição de projeto — de "a conexão era ruim" para "a conexão rígida concentra esforço onde o colmo é mais fraco", que
é justamente a razão da conexão semiflexível que veio depois.

## 3. O que o parecer pediu e não foi feito, com a razão

- **Não refiz a tabela do Ibama nem reiniciei a investigação jurídica.** O parecer recomenda não ampliar a rodada, e
  a correção de F07 é de redação temporal, não de levantamento.
- **Não adquiri outro exemplar do manual do INBAR.** A identificação foi resolvida por registro externo, como o
  parecer propõe, com a pendência da folha de rosto declarada.
- **Não abri a CONAMA que substitui a 430.** O parecer registra que o MMA confirma a aprovação em setembro de 2026 e
  que o ato definitivo não foi localizado. A peça continua sem afirmar vigência que não pode provar.
- **Não mexi nas 53 referências anteriores** além das quatro que o parecer nomeou.

## 4. Sobre a custódia — o achado de contagem, aceito

O parecer refez a listagem e confirmou **62 objetos** e **162.402.529 bytes**, e apontou que a decomposição do
instrumento somava o relatório do CSB em duas categorias e compensava deixando de contar um arquivo de controle. A
composição correta é **52 PDFs do inventário + 6 objetos das emendas + 4 arquivos de controle = 62**; por formato,
**53 PDFs e 9 arquivos de outros formatos**.

**Acatado**, inclusive a instrução de não mover nem renomear nada para acomodar a contagem. O registro de **55
objetos** da frente continua sem reconciliação com os 62 da pasta, e continua declarado como divergência aberta — não
como número resolvido.

## 5. O que este acatamento não faz

Não homologa. **A homologação é do autor.** Este documento registra o que mudou no byte, o que ficou pendente de
confirmação autoral e o que foi deliberadamente recusado, com a razão.
