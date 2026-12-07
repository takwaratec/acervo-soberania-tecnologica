# Acatamento da auditoria — 10 achados, medidos um por um

Auditoria: Teco (Luna) `gpt-6-luna`, `high`, `read-only`, 2026-12-04. Parecer: `PARECER.md` (9.776 B),
veredito `FAIL`. Triagem feita por mim, que sou parte — o parecer apontou contra o meu próprio trabalho.

Regra da triagem: **cada achado é CONFIRMADO ou CONTRADITO com a medição que o sustenta.** Nenhum foi aceito
nem descartado em bloco.

## ACHADO 1 — HASHES e controle negativo · NOTA · CONFIRMADO

Ele recalculou os 15 sha256 e todos conferem, e rejeitou as 5 citações inventadas. O controle fez o papel:
autoriza o método. Sem correção.

## ACHADO 2 — Rousseau: houve troca de âncora · CORRIGIR · CONFIRMADO, e a troca é uma correção

Ele tem razão: a versão de 04/12 troca `l.236` por `l.290` — não é superconjunto puro, minha frase na descrição
da PR estava errada. Ele não pôde dizer qual das duas linhas sustenta a passagem porque não recebeu o extrato.
Eu recebi. Medi:

- **l.290** (extrato em custódia): «…le pouvoir Souverain, tout absolu, tout sacré, tout inviolable qu'il est,
  ne passe ni ne peut passer les bornes des conventions générales… de sorte que **le Souverain n'est jamais en
  droit de charger un sujet plus qu'un autre**, parce qu'alors, l'affaire devenant particuliere, son pouvoir
  n'est plus compétent.»
- **l.236**: «Afin donc que ce pacte social ne soit pas un vain formulaire, il renferme tacitement cet
  engagement… quiconque refusera d'obéir à la volonté générale, y sera contraint par tout le corps…»

A afirmação da ficha é «o pacto proíbe ao Soberano onerar um súdito mais que outro». Está em **l.290**, palavra
por palavra. A versão de 03/12 apontava l.236, que trata do engajamento tácito de obediência — assunto vizinho,
não a afirmação. **A troca foi acerto, e a minha frase sobre ela era a errada.**

Correção: a descrição da PR passa a dizer «corrige uma âncora (l.236 → l.290), com a linha conferida no
extrato», em vez de «acrescenta só o front matter».

## ACHADO 3 — IPEA: correção de prosa confirmada, canonicidade não verificável · NOTA · CONFIRMADO

Mesma natureza do 2: ele não tinha o extrato do Atlas. Reconheço o limite: o que o diff prova é que 04/12
corrige a frase do `p. 144` e não perde página-fonte única. Não declarei no pacote que a canonicidade do IPEA
estava apoiada em lastro medido com extrato que eu não entreguei. Passa a estar declarado como **canonicidade
apoiada em medição minha, não reproduzida pelo auditor**.

## ACHADO 4 — Furtado: o erro central está confirmado · BLOQUEIA · CONFIRMADO

Ele conferiu 15 âncoras de cada lado e transcreveu. A passagem de abertura, na versão de 04/12, aponta
l.489–491 («custos», «empresa agrícola», «terras da América») onde a ficha afirma «episódio da expansão
comercial da Europa»; a `main` aponta l.376–378, onde a frase está literalmente. **Confirma o bloqueio.**

## ACHADO 5 — «corpo correto» excedia a evidência · CORRIGIR · CONFIRMADO

Justo. Eu escrevi «o corpo correto é o da main» a partir de um escore global (0,109 × 0,000) que ele não
reproduziu. A formulação certa é a que a evidência sustenta: **nos pontos amostrados a `main` ancora e a versão
de 04/12 não** — não que toda a `main` esteja certa.

Correção de método: o escore de 5-gramas que usei media paráfrase por semelhança lexical — instrumento frágil,
que dá 0,000 para ficha honesta escrita em português sobre fonte francesa. Ele foi **substituído**, no portão,
por uma medida do que é conferível: trecho literal entre aspas tem de existir na linha citada. Resultado nos
dois corpos, com o mesmo instrumento:

| corpo | trechos literais não localizados na linha citada |
|---|---|
| `main` (o que a PR publica) | **219 de 588** (37%) |
| versão de 04/12 | **537 de 538** (99,8%) |

## ACHADO 6 — regime declarado × regime publicado · CORRIGIR · CONTRADITO quanto à PR, CONFIRMADO quanto ao meu pacote

O diff que entreguei vai de `main` até o branch antigo, então mostra `regime_de_custodia:
pagina-de-original` e `ancoras_verificadas: 284` — que é o estado **intermediário**, não o publicado. O arquivo
final da PR tem `regime_de_custodia: linha-de-extrato` (e, depois desta rodada, `custodia-parcial`).

Mas o defeito é meu e é grave: **entreguei diff em vez do arquivo final.** Auditor que só recebe diff audita o
que o diff mostra. O pacote passa a incluir o arquivo publicado.

## ACHADO 7 — `ancoras_verificadas` e sha truncado · CORRIGIR · CONFIRMADO para 5 fichas

Duas coisas, e as duas eram reais:

1. **sha de 16 caracteres, sem declarar truncamento**, em 5 fichas do eixo — `ipea-como-construir`,
   `graeber-wengrow-2021`, `marini-1973`, `ipea-atlas-violencia-2024`, `rousseau-1762`. Medi: os 5 são
   prefixo do sha real. **Corrigido**: as 5 passam a publicar os 64 caracteres, recalculados sobre o binário em
   custódia, com `nota_sha` dizendo que antes era truncado.
2. **Número que se lê como cobertura total.** `ancoras_verificadas: 10` numa ficha com 1.286 citações de linha
   só é honesto se o campo disser que é amostra. Agora há `nota_de_ancora` dizendo o total e que as dez são
   amostra, e o portão passa a exigir essa nota quando `ancoras_verificadas` for menor que o número de trechos.

## ACHADO 8 — o portão não mede o que o PASS sugere · BLOQUEIA · CONFIRMADO, e era o pior de todos

Ele leu o código e acertou: para `LINHA_DE_EXTRATO` o portão exigia apenas que a citação tivesse a **forma**
`l. N` e que a contagem declarada batesse. **Nenhuma comparação com o texto da linha.** O `PASS` de 204 fichas
não dizia nada sobre correspondência de linha. E o instrumento nem rodou no diretório dele: parou com
`FileNotFoundError` no `CUSTODIA_E_CITACAO_EIXO.json`, que eu não entreguei. Pacote incompleto é defeito meu.

Correção, medida:

- o portão passa a carregar o `arquivo_extracao` declarado na ficha e conferir **três coisas**: (a) toda linha
  citada existe no extrato; (b) linha fora do extrato é falha, salvo se declarada em `linhas_nao_custodiadas`
  em regime `custodia-parcial` — declarar é permitido, esconder não; (c) trecho literal entre aspas tem de
  estar na linha citada, e o resultado é reportado.
- (c) **não reprova**. Medi por quê: o comparador de trecho tem falso positivo conhecido — captura o texto
  *entre* duas aspas quando a ficha usa aspas compostas, e trecho traduzido pelo autor não existe no original.
  Reprovar por isso produziria 219 falhas falsas e desligaria o instrumento. Fica como aviso, com a limitação
  declarada — e é por isso que o `PASS` continua **sem** significar «toda citação conferida».
- **O que o portão agora pega, e não pegava**: 45 citações de linha do Furtado (cobrindo 1.150 números distintos) apontavam para l.9171–l.10526
  num extrato que tem 9.170 blocos contíguos e termina na última página (p. 266). Nenhum instrumento olhava
  isso, e eu tinha dado `PASS`.

**Controles negativos, rodados em 2026-12-04:**

| controle | entrada | resultado |
|---|---|---|
| N1 | ficha canônica, sem alteração | **rc=2** · PARTIAL · dispensa de 45 citações declarada |
| N2 | corpo de 04/12 com o front matter de hoje | **rc=1** · 809 linhas fora do extrato; 537/538 trechos não localizados |
| N3 | `linhas_nao_custodiadas` removido da ficha canônica | **rc=1** · 1.150 números citados fora do extrato |

## ACHADO 9 — rename do Siliprandi não verificável · CORRIGIR · CONTRADITO

Ele não recebeu os diffs de `mkdocs.yml` e `INVENTARIO_ACERVO.json`. Medi agora: `git grep siliprandi-2011`
no branch da PR devolve **zero** ocorrência. O rename está completo — e o material passa a incluir os dois
diffs para que ele mesmo confira.

## ACHADO 10 — arquivos fora da gaveta · CORRIGIR · CONFIRMADO em parte

A PR muda 158 arquivos em **12 gavetas**, não só `docs/analyses/soberania-social/`: `reforma-agraria-agrofloresta`
(41), `fundamentos` (19), `cooperacao-brasil-china` (14), `politica-habitacional` (14), `bioeconomia-amazonica`
(11), `percecao-social` (8), `avaliacao-pos-ocupacao` (4) e as demais. É o eixo por definição de escopo, mas o
material **não demonstrava** isso — o auditor leu `ARQUIVOS_DA_PR.txt` e viu gaveta estranha, sem a regra que a
autoriza. Corrigido com `ESCOPO_DA_PR.md` (contagem por gaveta e a regra de recorte).

Achado dentro do achado, medido agora: **121 dos 158 `.md` não declaram `frente:` no front matter** (só 17
declaram `SOBERANIA-SOCIAL`). O recorte por gaveta é o único critério que existe — e é frágil. Fica como
pendência declarada, não como conserto desta PR.

## O que eu não consegui fechar

- **45 citações de linha do Furtado fora do extrato**, cobrindo 1.150 números distintos. Não reancorei: reancorar exige localizar cada
  afirmação no texto, e fazer isso por estimativa seria pior que declarar. As 13 fichas… os 13 parágrafos estão
  marcados com †, o regime caiu para `custodia-parcial`, e a faixa está declarada em `linhas_nao_custodiadas`.
- **Correspondência de trecho literal** segue medida e reportada, não imposta. Instrumento que reprova ficha
  honesta por causa de aspas compostas é ruído.
- **121 fichas sem `frente:`** — metadado ausente no corpus, não defeito da PR.

## Veredito da triagem

10 achados: **8 confirmados**, **1 confirmado em parte** (10), **1 contradito na medição** (9, o rename está
completo) — e um deles (2) estava certo sobre o fato e invertido sobre a conclusão: a troca de âncora que ele
apontou era uma correção, não uma perda.

O achado 8 é o que justifica a rodada inteira: o instrumento que eu apresentei como prova media forma, e a
descrição que eu escrevi deixava a impressão de que media conteúdo.


---

# Adendo — segunda e terceira rodadas (o que eu ainda errei)

## Rodada 2: 6 RESOLVIDO, 3 PARCIAL, 1 NAO_RESOLVIDO — e a causa era sempre a mesma

`FURO_8` voltou **NAO_RESOLVIDO (fail-open)** com a evidência `material/portao_custodia_e_citacao.py:24–28,
69–74 não carrega arquivo_extracao`. **Procedia.** Eu endureci o portão no repositório e **empacotei a cópia
anterior**. O auditor auditou a cópia certa de um arquivo errado.

Mesma raiz nos três parciais: `ESCOPO_DA_PR.md` citado e ausente; `CUSTODIA_E_CITACAO_EIXO.json` e
`PROVA_CITACOES.json`, que o instrumento exige e que nunca viajaram — foi por isso que a primeira rodada
recebeu `FileNotFoundError`; e a `nota_de_ancora` do Rousseau, que eu afirmei existir e não existia.

Correção de classe, não de item: **`conferir_pacote.py`**, que falha quando uma cópia em `material/` diverge
do original, quando um objeto publicado diverge, e quando o instrumento não implementa a conferência de linha.

## Rodada 3: três objeções ao portão, todas aceitas

1. **faixaauto-declarada dispensava tudo e ainda dava PASS.** Correção: dispensa declarada **impede PASS** — o
   portão devolve `PARTIAL` com `rc=2`, e a saída identifica a ficha, quantas citações e sobre quantas;
2. **o código só via linha acima do máximo, não linha ausente dentro do limite.** Correção: a citação de uma
   linha passa a ser testada contra o extrato inteiro, não contra `max_linha`;
3. **o total dispensado não aparecia identificado.** Correção: linha `DISPENSA:` própria, e o campo
   `citacoes_fora_da_custodia` na ficha tem de bater com a medção — declarar número errado é falha.

E a medição corrigiu o meu próprio número: **não são 1.150 citações, são 45** — as 1.150 eram a expansão das
faixas dentro delas. O número certo está publicado na ficha, no corpo (`†`) e na nota de regime.

## Reancoramento final — autorizado pelo soberano em 2026-12-04

Os 5 blocos estatísticos restantes foram reancorados **pelo próprio número citado, localizado no extrato** —
não por estimativa. Cada cláusula foi procurada no texto e a citação passou a apontar para a linha onde o número
está:

| cláusula da ficha | linha no extrato |
|---|---|
| taxas de crescimento 1920–57 (4,5 / 2,3 / 2,9 / 5,3 / 3,9) | 8828–8835 |
| per capita por período (2,5 / 0,3 / 0,7 / 2,8 / 1,6) | 9085–9089 |
| concentração industrial e renda regional (29,1 → 38,6; 27,0 → 17,0; 15,9 → 12,9; 39,6 → 45,3; 16,3 → 9,6) | 8938–8956 |
| SP 10.330.000 hab. contra Nordeste 20.100.000; 2,3× e 4,7× | 8951–8956 |
| SP 2,1× Minas e 33% acima do RS | 9137–9139 |
| projeção: 620 dólares, mais de 225 milhões, 2,4% a.a. | 9073–9082 |
| Argentina 1900–1929 (5,1%; per capita 1,7%) e 1929–1955 (0,5%) | 9097–9105 |
| PNB de 673 bilhões e importações de 60 bilhões em 1955 | 9110–9112 |
| cabotagem do Nordeste: quatro vezes as vendas ao exterior em 1954, duas em 1938 | 9122–9125 |
| produto bruto per capita de ≈230 dólares em 1950 | 9164–9166 |
| nota do autor: população não deve alcançar 170 milhões | 9167–9170 |

Também reancorados os dois achados teóricos que ainda estavam fora: «esta só canalizou» → l. 8431–8441 («foi
necessário que houvesse algo a redistribuir, cuja origem independia dela… canalizou para as mãos do empresário»)
e «não um fenômeno monetário» → l. 8637–8640 («não é em sua origem um fenômeno monetário»).

**Resultado medido pelo instrumento:** `regime_de_custodia` voltou a `pagina-de-original`,
`linhas_nao_custodiadas` e `citacoes_fora_da_custodia` saíram (não há mais dispensa), zero `†` no corpo, e o
portão devolve **`PASS` com `rc=0`** — não `PARTIAL`.

**Verificação independente:** as linhas foram conferidas contra o extrato fora do portão, número a número
(29,1 em l. 8938; 34,9 em 8940; 12,9 em 8945; 4,5 em 8830; 5,3 em 8834; 2,5 em 9088; 620 em 9075; 225 em 9079;
673 em 9110; «quatro vezes» em 9123; 2,1 em 9137; 230 em 9165; 170 em 9169). Quando o número está no miolo de
uma faixa (ex.: 10.330.000 em 8952–8953), a citação é da faixa inteira — e a faixa contém o número.

## O que continua aberto

- **Correspondência de trecho literal** é medida e reportada como aviso, não imposta — o comparador tem falso
  positivo conhecido (aspas compostas, tradução do autor). O `PASS` **não** significa «toda citação conferida».
- **Canonicidade do Rousseau 1762 e do IPEA** apoiada em medição minha, não reproduzida pelo auditor.
- **121 dos 158 `.md` sem `frente:`** — dívida de metadado do corpus.
