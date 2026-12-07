---
tipo_documental: instrumento-de-pesquisa
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 3
data_revisao: 2026-12-07
---

# BRIEF R3 — auditoria interna das ÚLTIMAS escritas

Hoje o texto recebeu correções grandes. Esta rodada audita **o que mudou hoje**, não o texto inteiro: as
rodadas R1 e R2 já fecharam o resto, e reabrir tudo gasta a rodada no que já passou.

**Você tem permissão explícita para me contradizer.** Se concluir que eu introduzi defeito novo, escreva isso
em maiúsculas na primeira linha do parecer, antes de qualquer outra coisa. Auditor que só concorda não serve
aqui: eu já errei quatro vezes hoje e descobri sozinho, o que significa que errei mais do que descobri.

## Objeto

`material/PUBLICADO_prosa.md` — o texto de leitura, como está publicado. **Só ele é objeto.** As fichas de
unidade (`material/A*.unidades.json`, `material/MELO.unidades.json`), o índice e o ponteiro de custódia são
**material de consulta**: você os usa para conferir o texto e não emite parecer sobre eles.

A cópia é congelada. Não rode `git fetch`; o que faltar de histórico é limite declarado, não impedimento.

## O que mudou hoje, e é o que você confere

Hoje entraram treze obras novas no corpus (Seixas, Lao, Torres 2019, Abanoz, Meló, Sasahara, Torres 2021,
Harries/ISO, Portaria IAP, Vila Velha, Embrapa, Lei 12.484) e **quatro erros meus foram corrigidos**:

- **Sasahara** — eu citava `1,72 ± 0,35 MPa` como se fosse do autor. É **estudo de terceiro** citado na revisão
  dele. Troquei pelo dado próprio: **0,59 MPa** (não tratado) e **2,17 MPa** (melhor caso, 3,7×), Tabela 4, p. 11.
- **Harries** — eu citava **48,5% e 14%** "sob ISO 12122-5". **Nenhum dos dois consta** do documento. Troquei
  pelo literal: a capacidade característica é o **percentil 5 com 75% de confiança** (seção 7.8.3, p. 100).
- **Abanoz** — a chapa de 1,5 mm estava citada na p. 264 e o trecho é na **265**.
- **Lao** — eu "corrigi" p. 3 para p. 2 e estava errado: o PDF do IOP traz duas folhas de capa, e a
  higroscopicidade está na **p. 1 impressa** (PDF p. 3). Está de volta em p. 1.

E duas coisas foram **retiradas por decisão do soberano**: a ancoragem `(RESCK, 2025)` no capítulo II e a entrada
do documento de boas-vindas. Fonte própria não se cita.

## O que eu quero que você ataque, em ordem de gravidade

1. **As afirmações NOVAS.** Cada frase que cita as treze obras novas precisa corresponder ao que a unidade
   respectiva transcreve. Onde o texto afirmar algo que **não** está na unidade, é invenção minha — e é o achado
   mais grave que esta rodada pode produzir. Confira uma por uma: Sasahara (0,59 / 2,17 / 3,7×), Harries
   (percentil 5), Lao, Abanoz (1,5 mm / 5-6 cm), Meló (8 m / 3,8 m / 96 peças / 36 peças), Torres 2021 (cap.
   10.5), Torres 2019 (seis semi-arcos / Escrig), Seixas (6,5 kN / 7,5× / nenhuma corda rompeu / PU
   insuficiente), Embrapa, Vila Velha (84/92/91/90%), Portaria IAP (Categoria I / bambu-dourado), Lei 12.484.

2. **O padrão do meu vício: citação trocada.** Hoje eu errei duas vezes do mesmo jeito — atribuí ao autor um
   número que ele só citava de terceiro (Sasahara) e citei percentuais que não existem no documento (Harries).
   Procure **sobreviventes** desse padrão no texto inteiro: número atribuído a quem não o mediu, percentual
   sem página, afirmação sobre norma que a norma não faz. **Este é o ângulo em que eu me mostro não confiável,
   e sua leitura vale mais que a minha varredura.**

3. **A retirada do RESCK.** Eu retirei a ancoragem, mas será que o texto ficou com afirmação em primeira pessoa
   que **precisa** de fonte e agora está sem nenhuma? Leia o capítulo II e diga se alguma frase ficou órfã.

4. **Contradição entre camadas.** O texto diz que a cobertura é total ("centro e trinta e duas citações"). O
   `_indice.json` e as unidades sustentam isso? Se o texto afirmar cobertura que o índice não mostra, é achado.

## O que eu aponto como frágil no meu próprio texto

- **MELO-U09 e U07**: a fonte diz "não foi possível concluir". O texto a usa só como vedação, mas confira se
  em algum lugar ela virou evidência.
- **MELO-U10**: o texto passou a escrever "uma espécie do gênero *Phyllostachys*", porque o relatório grafia o
  nome específico de três maneiras. Confira se sobrou nome específico em outro lugar.
- **A07 (Mncwango)**: o texto declara que a fonte se contradiz e que o rótulo "módulo de ruptura" está errado.
  Confira se ele **prova** o que afirma (a comparação dos números) ou se só afirma.
- **PERGUNTA QUE PODE VOLTAR INCONCLUSIVA, E ISSO É O RESULTADO CORRETO**: o julgamento físico sobre causa da
  trinca é leitura do autor e está marcado como tal. `INCONCLUSIVO` ali é acerto, não falha.

## Formato da resposta

```
VEREDITO: APTO | CORRIGIR_ANTES

NOVAS_AFIRMACOES_CONFERIDAS: <n de 12>
INVENCAO: <lista ou NENHUMA>
   onde: <linha do texto>
   o que a unidade diz: <transcricao>
   o que o texto afirma: <transcricao>

CITACAO_TROCADA_SOBREVIVENTE: <lista ou NENHUMA>
   onde: <linha>
   por que: <medicao>

RESCK_ORFAO: <lista ou NENHUMA>
COBERTURA_DIVERGE: <sim/nao + onde>
FRAGILIDADES_CONFIRMADAS: <lista>
```

Não escreva o parecer em arquivo próprio: devolva-o inteiro na sua mensagem final.
