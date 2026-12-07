---
tipo_documental: instrumento-de-pesquisa
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 1
data_revisao: 2026-12-07
---

# BRIEF — auditoria externa (Sol), rodada R2

Você audita **um documento**: a peça de leitura das cúpulas geodésicas. O resto do pacote é material de
consulta, não objeto.

**Você tem permissão escrita para me contradizer.** Se concluir que eu estou errado, escreva isso em
maiúsculas antes de qualquer outra coisa. Três rodadas atrás eu afirmei uma cobertura de fontes que nenhum
artefato demonstrava; a auditoria interna pegou, e por isso o mapa de cobertura agora existe. Espere encontrar
defeito, e não elogio.

## Objeto

`material/PUBLICADO_prosa.md` — 130.940 bytes, sha256 `1315a143400afe8e…`. É a peça de leitura como está
publicada. **Só ela é objeto.**

Material de consulta, para você medir o objeto e não para emitir parecer:

| arquivo | o que é |
|---|---|
| `material/COBERTURA_CITACOES.json` | cada ocorrência de citação do texto resolvida para um arquivo de unidades — sha256 `441c80b16392996a…`, e o campo `objeto_sha256` dentro dele tem de ser `1315a143400afe8e…`, que é o sha do `PUBLICADO_prosa.md` |
| `material/_indice.json` | o índice: 33 fontes, 161 unidades, decisão por unidade — sha256 `89715d5caca98ff4…` |
| `material/citacoes.json` | qual slug corresponde a qual rótulo autor-ano — sha256 `f77fbe51fb9bdc21…` |
| `material/PONTEIRO_CUSTODIA_FONTES_20261206.json` | 21 objetos no Drive com sha256, drive_id e URL de origem — sha256 `fb9560d03afe605d…` |
| `material/ACATAMENTO_TECO_R3_20261207.json` | o acatamento da auditoria interna de hoje — sha256 `a5fa4aa38cf4f825…` |
| `material/pacote_cupulas.json` | manifesto do pacote selado (56 objetos) — sha256 `588d6500cd5d09ac…` |

Comece conferindo essa cadeia: o sha do objeto tem de estar declarado **dentro** do mapa de cobertura. Se não
estiver, o mapa mede outro arquivo e todo o resto da rodada é sobre o texto errado.

## O que o documento afirma sobre si

O texto declara, no método, que **todas as 132 citações de 33 obras foram conferidas contra o documento na
página declarada**. Essa é a frase que esta rodada existe para testar. Ela só pode constar se o registro a
sustentar — e o registro é `COBERTURA_CITACOES.json`.

## As afirmações em disputa, e por que cada uma importa

Teste estas cinco. Se eu estiver errado numa delas, publique-se coisa errada com aparência de auditada.

**A1 — a cobertura é total, e o mapa a demonstra.**
O texto diz que há arquivo de unidades para as 33 obras citadas e que ele cobre as 132 citações. Refaça a
conta você mesmo a partir do texto: conte as ocorrências de citação, conte quantas resolvem para um arquivo de
unidades pelo mapa, e diga o número que encontrar. **Se a sua contagem divergir de 132, é achado** — e o
motivo mais provável é que a minha extração por expressão regular não conte do mesmo jeito que a sua leitura.
Diga qual é o número certo.

**A2 — quatro correções de hoje são de fato correções.**
- Sasahara: o texto afirma que `1,72 ± 0,35 MPa` é de **estudo de terceiro** citado na revisão, e que o dado
  próprio do autor é **0,59 MPa** (não tratado) e **2,17 MPa** (melhor caso, 3,7×). O texto cita p. 11.
- Harries: o texto afirma que os percentuais **48,5% e 14%** que antes constavam **não existem** no manual, e
  que a regra real é **percentil 5 com 75% de confiança**, seção 7.8.3, p. 100.
- Abanoz: chapa de **1,5 mm** na **p. 265** (antes 264).
- Lao: higroscopicidade na **p. 1 impressa**.

**Estas quatro são afirmações sobre AUSÊNCIA, e ausência é a mais fácil de errar.** Para a A2/Harries, o texto
afirma que dois números não estão lá. Ausência não se prova com uma leitura; se prova com a varredura que você
fizer. **Onde o texto afirmar que uma fonte não diz algo, isso é o ponto mais frágil de todo o documento.**

**A3 — a retirada do autor não deixou órfão.**
A ancoragem `(RESCK, 2025)` foi retirada do capítulo II por decisão do soberano: fonte própria não se cita. O
texto passou a narrar em primeira pessoa. Verifique se alguma frase ficou afirmando fato que **só** uma fonte
própria sustentaria e agora está sem apoio nenhum.

**A4 — a vedação da fonte que não concluiu.**
O texto usa a fonte de Meló apenas para **vedar** inferência de durabilidade, porque a própria fonte declara que
não chegou a conclusão. Verifique se em algum ponto do texto essa fonte virou **evidência de eficácia**.

**A5 — o número declarado como não aritmético.**
Rusinque: o texto diz `3,78 MPa de média declarada pela autora` e informa ao lado que a média aritmética das
onze fatias dá `3,69 MPa`. Confira se a conta está certa.

## O que eu aponto como frágil, sem que você precise descobrir

- **Mncwango**: o texto afirma que o artigo rotula como módulo de ruptura um valor que é módulo elástico, e
  prova por comparação de séries. A fonte **se contradiz de fato**. Mas o texto afirma mais do que a unidade
  entregue transcreve: as Tabelas 6 e 7 não estão nas unidades. **Se você concluir que a prova está incompleta,
  isso é achado, e o defeito é do meu pacote.**
- **Cinco unidades continuam em REVISAR** no índice, por vedação declarada e não por defeito a corrigir. Se
  você achar que alguma delas deveria ser RESOLVIDA e não vedada, diga.
- **Uma fonte afirma 20 anos de durabilidade** e o texto declara que os ensaios existentes não medem isso. A
  tensão entre o que a fonte alega e o que ela mediu é o que o texto tenta declarar; veja se declara bem.

## Perguntas que devem voltar INCONCLUSIVO por desenho

O texto tem juízo declarado do autor — leitura física sobre a causa da trinca, previsão de comportamento,
cenário que nenhuma fonte mediu. Esses trechos estão **marcados como leitura do autor**. `INCONCLUSIVO` ali é
o resultado correto; o defeito seria eles virem como achado de fonte.

## O que esta rodada NÃO prova

- **Não prova correspondência de citação contra o PDF.** Os PDFs estão no Drive, não neste pacote. Esta rodada
  prova coerência entre o texto, o mapa de cobertura e as unidades transcritas — não prova que a unidade
  transcreve fielmente o PDF. Essa é a rodada seguinte, e o pacote de custódia já existe para ela.
- **Não prova integridade do binário.** Hash prova que o arquivo do Drive é o do disco; não prova que ele é a
  obra citada.
- Os 21 objetos custodiados têm sha256 e `drive_id` no ponteiro. Você pode conferir os hashes declarados **entre
  si** (ponteiro × manifesto × índice); não pode conferir contra o provedor.

## Formato

```
VEREDITO: APTO | CORRIGIR_ANTES | INCONCLUSIVO

A1_COBERTURA: <numero que voce contou> de <total que voce contou>
   divisao: <onde diverge, se divergir>
   veredito: CONFIRMADO | CONTRADITO | NAO_VERIFICAVEL

A2_CORRECOES: <uma linha por correcao>
   sasahara: CONFIRMADO | CONTRADITO | NAO_VERIFICAVEL — <motivo>
   harries: ...
   abanoz: ...
   lao: ...

A3_RESCK: CONFIRMADO | CONTRADITO — <onde>
A4_MELO: CONFIRMADO | CONTRADITO — <onde>
A5_RUSINQUE: CONFIRMADO | CONTRADITO — <a conta>

ACHADOS_QUE_EU_NAO_PEDI: <lista>
O_QUE_ESTA_RODADA_NAO_PROVA: <o que voce mesmo declara>
```

Cada veredito carrega o motivo. Parecer sem motivo não é auditável.

Não escreva o parecer em arquivo próprio: devolva-o inteiro na sua mensagem final.
