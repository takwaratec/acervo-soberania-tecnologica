---
schema: ACERVO_INSTRUMENTO_PESQUISA_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
titulo: "Brief da auditoria Teco R1 — o que foi pedido ao auditor"
data_revisao: 2026-11-30
---

> **Documento de despacho.** O que se pediu ao auditor atacar, na ordem de maior risco, com a
> marcação `[EXTERNO]` para o que o clone não permite medir. Publicado para que o parecer seja
> legível contra o pedido — sem ele, o leitor não sabe o que foi perguntado.

# BRIEF — auditoria adversarial Teco · gaveta `cupulas-geodesicas` · rodada R1

## Identidade da rodada

- **REPO:** `https://github.com/takwaratec/acervo-soberania-tecnologica` (`origin`)
- **BRANCH:** `hermes/cupulas-geodesicas-corpus-20261128-r1`
- **ALVO (sha completo):** `28f739484c3cc39d331d604fc292b5402e73bfcb`
- **BASE (merge-base com origin/main):** `a34d427592e7` (confira com `git merge-base origin/main HEAD`)
- Você já está dentro do clone. O diretório é `repo/` se você foi apontado para o pai; se
  `git rev-parse HEAD` responder `28f7394…`, você está no lugar certo.
- **Escrever no repositório é PROIBIDO.** Cópias e rascunhos só em `/tmp`. Se quiser acrescentar
  algo ao brief, escreva `ADENDA_TECO.md` fora do repo e cite no parecer.
- **Head:** leia e devolva no parecer como `HEAD_AUDITADO=<sha que você leu>`.

## O que é o objeto

A peça de homologação da gaveta `cupulas-geodesicas` do Acervo Soberania Tecnológica. O soberano
vai ler este documento para decidir, ficha a ficha, o que fica homologado. Tudo que a peça afirma
tem consequência direta sobre essa decisão.

Arquivos principais (todos versionados no alvo):

```
docs/analyses/cupulas-geodesicas/homologacao.html                157.357 B  ← a peça
scripts/gerar_html_homologacao_cupulas.py                          ~26 KB   ← o gerador
docs/analyses/cupulas-geodesicas/fichas/*.md                       12 fichas
docs/analyses/cupulas-geodesicas/unidades/*.unidades.json          11 + _indice.json
docs/analyses/cupulas-geodesicas/unidades/_indice.json
docs/analyses/cupulas-geodesicas/recorte-do-eixo.json
docs/analyses/cupulas-geodesicas/README.md
docs/analyses/cupulas-geodesicas/0*.md, 1*.md                      14 documentos de análise
```

## O que a peça AFIRMA, item por item (é isto que se audita)

1. **Capa:** «12 fichas próprias · 9 stubs», «71 unidades ancoradas», «11 fontes com análise por
   unidade», «estado: EM REVIEW».
2. **KPIs do Panorama:** 11 fichas a homologar · 71 afirmações com página e literal · **67 PASS** ·
   **3 REVISAR** · **1 FAIL**.
3. **A peça diz que para cada afirmação mostra dois blocos:** «NO ORIGINAL» (texto **literal**
   copiado da página do PDF, com a página nomeada) e «NA FICHA / DECISÃO» (sujeito, verbo,
   modalidade, valor tipado, denominador, confiança, motivo) — e depois **o texto inteiro da ficha**,
   «convertido sem reescrita».
4. **Rodapé/método:** «Gerada por script a partir de `docs/analyses/cupulas-geodesicas/`. 11 fichas,
   71 unidades, 11 fontes com análise por unidade. Documento offline: nenhuma fonte externa, nenhum
   script, nenhuma imagem remota. Os gráficos são SVG desenhado no próprio arquivo.»
5. **Limites declarados:** a peça diz que **não homologa**, que PASS não é selo de verdade, e que
   «conferir que a frase existe na página não é julgar se a conclusão é legítima».
6. **Minke** aparece em seção própria, **fora** da homologação, por estar em fase curatorial em
   outra frente.
7. A peça declara que «três unidades estão em REVISAR e uma em FAIL».

## O QUE ATACAR, na ordem de maior risco

### A1 — O literal do HTML volta na página declarada? (maior risco; é o eixo central)

O `texto_fonte` de cada unidade foi ancorado **nos JSONs**, não no HTML. Eu **não reancorei** o
HTML depois de gerá-lo. Extraia do `homologacao.html` o texto de cada bloco `NO ORIGINAL`,
compare com o `texto_fonte` do JSON correspondente (a unidade é identificada por `A01-U01` etc.,
visível no cabeçalho de cada bloco), e verifique:

- (a) o texto do HTML é **idêntico** ao `texto_fonte` do JSON daquela unidade?
- (b) o `texto_fonte` do JSON aparece na **página declarada** da extração? A extração **não está
  no repositório** — ela foi custodiada em Drive. Marque este sub-item como `[EXTERNO]` e declare
  `NÃO MEDIDO` se não puder alcançar. O que você PODE medir é (a), e é o que importa aqui.
- (c) a ficha correspondente (`fichas/*.md`) realmente contém/usá essa afirmação?

Escreva o número: **N de M unidades com literal íntegro no HTML.** Divergência em qualquer uma é
achado P1. Se o HTML tiver texto que **não** está no JSON (inventado, emendado, normalizado), é P0.

### A2 — A conversão do markdown da ficha é fiel? (segundo maior)

A peça promete o «texto inteiro da ficha, convertido sem reescrita». Compare o bloco «Texto da
ficha» no HTML contra o `.md` de origem:

- (a) algum parágrafo, linha, item de lista, linha de tabela ou bloco de código **sumiu**?
- (b) algum número foi **alterado** na conversão?
- (c) alguma tabela tem **coluna a mais ou a menos** que o `.md` (o conversor divide por `|`
  rastreando backtick — verifique se funcionou)?
- (d) algum marcador de markdown vazou cru para a tela (`**`, `|`, `` ` ``, `![` )?

Escreva **N de 11 fichas convertidas sem perda.** Perda de conteúdo é P1.

### A3 — A declaração de método é verdadeira? (a classe que mata a peça)

O rodapé afirma «nenhuma fonte externa, nenhum script, nenhuma imagem remota». Prove:

- conte `<script`, `<link rel`, `<img` com `src="http` no HTML → tem de ser **0** cada;
- há `@import`, `url(` em CSS, `srcset`, `<iframe`, `<object`, `<embed`, `<video`, `<audio`?
- alguma referência a `fonts.googleapis`, `cdn.`, `unpkg`, `jsdelivr`?
- o HTML abre e funciona sem rede? (é estático: verifique que não depende de nada)

E o item mais importante do eixo: **o rodapé diz «Gerada por script a partir de
docs/analyses/cupulas-geodesicas/»**. O gerador está versionado e faz o que o rodapé diz? Rode-o
em cópia (`/tmp`) e compare com o HTML publicado — se divergir, a peça publicada não é reproduzível
e é P1.

### A4 — As contagens são as do disco? (KPI que mente desqualifica tudo)

- «71 unidades»: conte em `unidades/*.unidades.json` (fora o `_indice.json`).
- «67 PASS · 3 REVISAR · 1 FAIL»: conte os campos `decisao` nos mesmos JSONs. **Some as três e
  compare com 71.**
- «11 fichas»: são 12 arquivos `.md` em `fichas/` e a peça mostra 11 (Minke fora). A peça diz isso
  em algum lugar que baste? Ou o leitor lê «11» e conclui que há 11 fichas no total?
- «12 fichas próprias · 9 stubs»: o `recorte-do-eixo.json` sustenta 21 itens = 12 próprias + 9
  stubs? **Conte no JSON, não confie no texto.**
- «11 fontes com análise por unidade»: são **11** arquivos `*.unidades.json` para **12** fichas `.md`.
  Uma ficha não tem unidades — identifique qual (dica: `ficha_id` das fichas contra os `ficha_id`
  dentro de cada JSON) e diga se a peça explica por quê no lugar onde o leitor encontra o número.

### A5 — Cobertura: o que a gaveta deveria ter encontrado e não encontrou?

O soberano pediu profundidade, não prudência. **Achar estudo, patente ou norma que eu deveria ter
achado é achado**, não ruído.

O objeto é cúpula geodésica habitacional de baixo custo e alto desempenho, com foco em: forma e
origem do sistema; desempenho térmico; vento; evento extremo; **estrutura** (capacidade portante,
nó, flambagem, sismo, junta); material local (bambu, terra, PU vegetal).

A gaveta tem 12 fontes: 2 patentes (Fuller 1954, South 1979), 3 artigos de periódico/conferência
(Park 2022 vento, González-Avilés 2024 energia, Faghih 2011 térmica), 1 tese (Velasco 2023),
1 artigo de EPS (Mncwango 2019), 2 normas (FEMA P-361 2021, ICC 500 2020), 1 historiografia
(May 2015), 1 relatório de campo (EEFIT/Kumamoto), 1 livro (Minke).

Pergunta explícita: **para um artigo sobre cúpula geodésica habitacional, o que falta aqui que a
literatura tem e que eu deveria ter achado?** Nomeie obra, autor, ano e onde se obtém. Foque em
lacuna que muda conclusão, não em bibliografia decorativa.

### A6 — A negativa está honesta?

A gaveta afirma coisas por **ausência**. Verifique cada uma:

- «1 ocorrência de "dome" em 99 páginas» do relatório EEFIT (unidade `KUM-U02`) — a extração é
  externa `[EXTERNO]`, mas se você puder obter o relatório, conte.
- «estrutura ausente» no retrato do corpus (`09-retrato-do-corpus.md`).
- «0 medição em campo» na térmica.
- «Kumamoto não se custodia por não ser cúpula geodésica».

Ausência declarada só pode significar ausência. Se algum documento da gaveta **contradiz** uma
dessas negativas, é achado P0 — porque o leitor vai homologar com base nela.

**E o oposto também:** eu **subdeclarei** algo? Retirar força que a evidência sustentava é erro
igual a extrapolar. Procure afirmação minha mais fraca do que a fonte permite.

### A7 — O corpus herdado: o que ele já sabia e eu apresentei como achado novo?

A gaveta tem 14 documentos (`00-` a `13-`) que registram o que rodadas anteriores já descobriram,
proibiram e deixaram pendente. Antes de tratar algo como descoberta, verifique se já estava
escrito ali. **Achado meu que já estava num desses documentos é defeito de leitura, não de
pesquisa** — e o título tem de mudar de «não encontrei» para «confirmo o que a frente registrou e
ainda não resolveu». Aponte os casos.

## O que NÃO fazer

- Não re-medir o que já está declarado como limite na seção 6 da peça (ela diz o que não faz).
- Não auditar mérito científico das fontes primárias (não é o objeto desta rodada).
- Não exigir que a peça homologe — ela declara que não homologa.
- Não escrever nada no repositório.

## Marcação obrigatória

A extração de texto dos PDFs e a custódia em Drive **não estão neste clone**. Todo item que delas
dependa vai marcado **`[EXTERNO]`** e você declara **`NÃO MEDIDO`** se não alcançar — nunca
`CONFERE`. Separe no parecer o bloco do que você **MEDIU** do bloco do que apenas **REGISTROU**.

## Escala de veredito

- `APTO` — nada bloqueia a leitura de homologação; pontos não bloqueantes listados.
- `APTO_COM_RESSALVA` — **sem** ponto acionável; só risco declarado.
- `NAO_APTO` — há ponto acionável que o soberano leria como verdade e não é.

**Atenção:** `APTO_COM_RESSALVA` **com** ponto acionável é reprovação com etiqueta educada. O que
vale é o campo `PONTOS`, não a etiqueta.

## Formato da resposta

Bloco fixo, item por item, com a medida que sustenta cada um:

```
HEAD_AUDITADO=<sha>
VEREDITO=APTO | APTO_COM_RESSALVA | NAO_APTO
PONTOS_ABERTOS=<n>
POR_EIXO:
  A1 literal no HTML ....... <N de M> — <achados>
  A2 conversao do md ....... <N de 11> — <achados>
  A3 metodo declarado ...... <medido> — <achados>
  A4 contagens ............. <medido> — <achados>
  A5 cobertura ............. <achados>
  A6 negativas ............. <achados>
  A7 anterioridade ......... <achados>
CONFERI_POR_CONTA:
  <comando que rodou> -> <numero obtido>
NAO_CONFERIVEL:
  <o que nao pode verificar e por que>
DEFEITO_DO_PEDIDO:
  <inclusive contra mim — se eu pedi algo medido de forma impossivel, ou descrevi o objeto errado, escreva>
```

O campo `DEFEITO_DO_PEDIDO` é obrigatório e vale tanto quanto os outros: auditor que só pode errar
contra o objeto mente por omissão. Se você achar que um critério do brief está errado, diga — eu
acato ou contesto com a fonte, as duas coisas por escrito.
