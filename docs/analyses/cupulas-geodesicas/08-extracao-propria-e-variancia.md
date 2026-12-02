---
schema: ACERVO_INSTRUMENTO_PESQUISA_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
titulo: "Variância na extração herdada — cada fonte re-extraída do PDF"
data_revisao: 2026-11-30
---

# A extração herdada não se herda — cada fonte foi re-extraída

**Ordem do soberano (30/11/2026):** *"passar pela régua da R4 não é apenas conferir as fichas que já
haviam sido escritas no release 1. Você vai processar como se fosse aquisição nova, porque as extrações
podem estar contaminadas. Então você vai fazer as extrações, reler o documento, fazer a análise
curatorial, semântica, sujeito e verbos e tudo que manda a R4."*

**Consequência operacional:** `04_canonical/` **não é fonte**. A fonte é o PDF. Toda ficha desta gaveta
foi escrita sobre **extração própria, medida agora**, e cada uma declara o `sha256` do texto que leu.

---

## 1. O método

| etapa | o que foi feito |
|---|---|
| 1 | PDF identificado por **prefixo de código**, não por nome de arquivo (o nome de `A03-S1` estava errado) |
| 2 | `sha256` e bytes do PDF, medidos |
| 3 | extração própria com `fitz` 1.27.2, **página a página**, marcador `----- PAGE n / N -----` |
| 4 | `sha256` **do texto extraído**, gravado na ficha |
| 5 | comparação com `04_canonical/` herdado, **página a página** |
| 6 | folha de rosto lida para autoria, ano e identificador — não o cabeçalho herdado |

## 2. O que a comparação página a página encontrou

### A03-S1 — a extração herdada perdeu **41% do documento**

| página | herdado | re-extraído | perdido |
|---|---|---|---|
| 3 | 1.329 | 4.573 | **3.244** |
| 8 | 2.272 | 6.295 | **4.023** |
| 10 | 2.087 | 5.732 | **3.645** |
| 13 | 786 | 3.826 | **3.040** |
| 15 | 2.239 | 4.951 | **2.712** |
| 9, 14, 11, 17, 6, 16… | — | — | 1.300 a 2.500 cada |
| **total** | **48.143** | **82.348** | **34.205 (41,0 %)** |

**19 páginas nos dois** — a perda **não aparece na contagem de páginas**. Um gate que só confere "a
página existe" aprovaria este canônico.

**O que estava no bloco perdido da página 10, e que a ficha herdada não podia ter lido:**

- **§3.4 Coeficientes de pico negativo e positivo de pressão líquida** — dois coeficientes que a ficha
  herdada trata como se não existissem
- **a comparação com Cheon et al. [13] para f/D = 0,1**, que é o eixo de variação do estudo: sem ela não
  se sabe que f/D = 0,05 é um ponto **dentro** de uma série do mesmo grupo, não um valor isolado
- **o valor absoluto de 1,2 nos coeficientes de pico** na radius 0,5 da linha L7
- a explicação de que o pico líquido **cai** em módulo em relação ao pico externo, e por quê

**Isso muda o que a ficha pode afirmar.** A ficha herdada descrevia o estudo como "pressões externa,
interna e líquida". Não é falso — é **incompleto no ponto que decide a transferência**: a série de f/D e
a comparação com Cheon são o que permite dizer se o número medido vale fora daquele modelo.

### As outras sete fontes

| fonte | herdado | re-extraído | diferença | natureza |
|---|---|---|---|---|
| A01 | 41.405 | 41.201 | −204 | espaço em branco de fim de página |
| A02 | 33.657 | 33.425 | −232 | idem |
| A04-S1 | 22.849 | 22.614 | −235 | **1 linha** de figura (`Fig. 2`) |
| A05 | 77.539 | 77.328 | −211 | idem |
| A06-S1 | 58.714 | 58.468 | −246 | idem; **4 páginas com menos de 50 caracteres** (páginas de figura) |
| A07 | 25.688 | 25.383 | −305 | idem |
| A08 | 572.665 | 572.620 | −45 | idem — **a que menos diverge**, e é a maior |

**Diferença de 200–300 bytes em sete de oito não é defeito: é versão do `fitz`** (o cabeçalho herdado
declara 1.27.2.3; o meu é o mesmo, mas o trato de espaço no fim de página muda). **O caso A03-S1 é de
outra natureza e de outra ordem de grandeza: 34.205 bytes, 41 % do documento, concentrados nas páginas
de conteúdo.**

**Regra que fica:** `sha256` do PDF igual **não** significa texto extraído igual. A prova de que a
extração está íntegra é a **razão caracteres-por-página contra o PDF**, não o hash da origem.

## 3. O que isso faz com a ficha de Park

A ficha herdada foi escrita sobre um texto que **não continha 41 % do artigo**. As afirmações que ela
podia fazer sobre pressão líquida, pico negativo e positivo, e posição do f/D = 0,05 na série do grupo
**não tinham como ter sido lidas**.

**Portanto a ficha de Park nesta gaveta não é "a herdada com outro nome"** — é ficha nova, sobre leitura
completa. As outras sete têm extração íntegra, mas **também foram reescritas sobre leitura própria**,
porque a ordem foi processar como aquisição nova, e porque o cabeçalho de extração herdado **mente em
cinco das oito** (autor e DOI ausentes em A01, A02, A05; identificador que não é DOI em A06-S1 e A08;
autor de outra obra em A03-S1).

## 4. O que ainda não foi feito, e é a próxima camada

Esta rodada produziu **ficha de escopo, evidência e limitação** — o que a ficha precisa para não
enganar. **Não produziu ainda:**

- **a análise semântica por unidade** — `papel_semantico`, `modalidade`, `valor_tipado`, `span_de_blocos`,
  `pagina`, `decisao` por afirmação, no modelo do MTCC. Isso é **afirmação conferível com página**, não
  prosa de ficha.
- **a checagem sujeito-verbo** — a ficha atual diz o que o estudo fez; não garante, unidade a unidade,
  que o sujeito do verbo na fonte seja o mesmo sujeito do enunciado, nem que a modalidade ("reporta" ×
  "demonstra") esteja preservada.
- **os 4 ramos das 4 lacunas P0 do LILD**, que nem têm fonte no pacote.

**Declarado assim para que ninguém leia "8 fichas prontas" onde há 8 fichas de escopo.** A régua do MTCC
tem mais de uma camada, e esta rodada fechou a primeira.

## 5. Artefatos

| artefato | caminho | conteúdo |
|---|---|---|
| extrações novas | `~/.hermes/cache/scratch/reextracao/*.reextraido.txt` | 8 textos, `PAGE n / N` |
| metadados | `~/.hermes/cache/scratch/reextracao_meta.json` | pdf bytes, `sha256` do PDF, páginas, chars, `sha256` do texto |
| fichas | `docs/analyses/cupulas-geodesicas/fichas/*.md` | 8 fichas, cada uma com `origem_sha256` **e** `texto_extraido_sha256` |

**Nada disto foi copiado para `_privado/`.** O acervo original do Release 1 segue **intacto**: nenhum
arquivo do pacote foi movido, apagado ou reescrito.

> **Limite de verificação, de novo e sempre:** as extrações novas estão em cache de sessão e **o cache
> desta máquina já se apagou uma vez nesta semana**. O `sha256` de cada texto está gravado na ficha — mas
> o texto, não. Quem precisar reconferir re-extrai do PDF, que é a fonte da verdade de qualquer forma.
