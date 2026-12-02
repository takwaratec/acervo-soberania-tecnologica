---
tipo_documental: instrumento-de-pesquisa
titulo: "Revisão de escrita humana — passagem 1: travessão e staccato"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
identificador: "revisão de escrita BAMBU-SCIENCE r1"
declaracao_ia: "passagem feita por IA a pedido do autor; números e citações verificados por script contra a versão anterior, sem alteração"
---

# Revisão de escrita — passagem 1 (travessão e staccato)

O leitor identificou o texto como gerado por IA em segundos. A causa não era vocabulário: era **pontuação e ritmo**.
Esta passagem ataca só isso, sem tocar em nenhum número, nenhuma citação e nenhuma conclusão.

## 1. O que mudou, em medidas

| Métrica | Antes | Depois |
|---|---|---|
| Travessões (—) no documento | **157** | **33** |
| Travessões na Parte I (prosa) | 92 | **2** (ambos em título de norma, dentro de tabela) |
| Travessões na Parte II (glossário) | 15 | **0** |
| Travessões na Parte III | 48 | 31 (todos do padrão ABNT "Dissertação (...) — Universidade" ou título de norma) |
| Aberturas "E há" | 8 | 4 |
| Frases de efeito com 4 a 7 palavras, Parte I | 79 (medida inflada; ~16 reais) | **11** |
| Palavras | 11.502 | 11.412 |

**Ressalva metodológica que eu devo declarar:** a primeira medição de "87 frases curtas" estava **inflada** — o
contador tratava pedaços de citação partidos por quebra de linha ("122)." ) como frase. O número real de frases de
efeito era cerca de **16**. A contagem corrigida está na tabela.

## 2. O que foi feito, por tipo

1. **Aposição entre travessões virou vírgula ou dois-pontos.** "A ISO 22156 — a norma internacional — reconhece"
   passou a "A ISO 22156, norma internacional de projeto em bambu, reconhece".
2. **Travessão de remate virou ponto ou dois-pontos**, conforme o que vinha depois: "Não há contradição — há dois
   elementos" passou a "Não há contradição: são dois elementos".
3. **Frases de efeito fundidas na frase anterior**, quando não havia ponto de virada real: "Regularizar custa. O
   projetista compra previsibilidade com resistência." virou uma única frase com "portanto".
4. **Repetições de abertura variadas.** Cinco dos oito "E há" passaram a "Há também", "Um detalhe", "Existe agora",
   "Um antecedente", "O continente tem".
5. **Legendas e listas numeradas** da Parte III passaram de travessão a dois-pontos (`PASS`: ...).

## 3. Verificação de integridade

Script comparou a versão anterior com esta, token a token:

- **números**: idênticos, com uma única diferença intencional — a contagem "49 fichas" passou a **52** na frase das
  lacunas, corrigindo resíduo que já devia ter caído;
- **citações de ficha** (104 slugs entre crases): **nenhuma alterada**;
- **referências de página**: nenhuma alterada;
- `validate_frontmatter.py` → 553 `.md` / Erros 0;
- `guarda_contagem_v5.py` → 54 entradas, 33 PASS · 17 REVISAO · 2 área vizinha · 2 externas, contagens consistentes.

## 4. O que esta passagem NÃO resolve — e é honesto dizer

- **Variedade de ritmo caiu um pouco**: a média de palavras por frase ficou em 27,0 (era 27,7) e o desvio caiu de
  18,4 para 17,5. Fundir frases curtas reduziu o staccato, mas também tirou contraste. A passagem humana deve
  **reintroduzir** variação onde houver ênfase real — não onde eu tinha posto por hábito.
- **Voz continua não sendo de autor.** Nenhuma passagem de IA dá voz. O que se fez foi remover a marca.
- **Vocabulário não foi tocado.** Já estava limpo: zero "não é X, é Y", zero tríade adjetival, zero "o que importa".

## 5. Os três passes que faltam (humanos)

| Passe | O que olha | Quem faz |
|---|---|---|
| 2 | onde o texto deixa de ser convincente, parágrafo por parágrafo | o leitor que identificou a IA — pedir o parágrafo exato |
| 3 | precisão técnica: se cada afirmação é o que a fonte diz | revisor de engenharia |
| 4 | voz: se parece alguém falando com você | autor |

O passe 2 é o mais barato e o mais valioso. Uma frase do tipo "parei de acreditar aqui" vale por uma revisão inteira.

## 6. Defeitos que só apareceram no arquivo ENTREGUE

Conferir o gerador não confere o artefato. Duas falhas passaram pela revisão e foram encontradas medindo o HTML
que o leitor abriu, não o `.md` que eu editei:

1. **Negrito partido.** Na passagem sobre torção, a edição que trocou o travessão por vírgula deixou o marcador
   aberto: a peça publicou `uma perda de **70% a 75%` com o asterisco à mostra. O `.md` já estava errado desde
   a passagem 1, e nenhum validador de front matter olha o corpo.
2. **Transbordo em celular.** Com viewport de 375 px, `scrollWidth` era **406** contra `clientWidth` **375** — a
   página rolava de lado. Causa: a coluna do sumário somada ao conteúdo, mais tabela larga sem contêiner.

**O que passou a existir por causa disso.** O gerador não termina mais sem medir o próprio produto:

```
pilha: OK · ** cru: 0 · externos: 0 · links resolvem: True · travessões no texto: 33
```

- `**` cru no texto renderizado → `rc≠0`, com o trecho impresso. Testado ao contrário: reintroduzido o defeito,
  o gerador falhou como devia.
- tags desbalanceadas (`div table tr td th p blockquote strong em ul li ol`) → falha;
- `href="#x"` sem `id="x"` → falha;
- recurso externo (`http(s)://` em `src`/`href`) → falha, porque a peça é offline;
- tabelas agora vão em contêiner com rolagem própria, então a página não estoura: **375 = 375**.

`validate_frontmatter.py` não vê nada disso — ele lê cabeçalho. O portão do render é o que faltava.

## 7. Passagem 2 — a leitura do filho do autor

O leitor que identificou o texto como gerado por IA em segundos entregou, por escrito, as marcas que viu. É a
leitura humana que nenhum script substitui: ele apontou **estilo**, e a conclusão dele é a mais correta do
processo — *"essas mudanças tratam de marcas de estilo; elas não permitem concluir se o texto foi ou não
escrito com IA"*. Marca de estilo não decide autoria; ela só remove o que denuncia.

Cinco apontamentos, cinco decisões:

| # | Apontamento | Decisão | O que mudou no texto |
|---|---|---|---|
| 1 | tom dramático: "a diferença não está na planta: está na regra" | **acatado** | "A diferença decorre dos critérios de cálculo de cada norma, não da planta." |
| 2 | metáfora: "quatro em cada dez unidades de rigidez evaporam" | **acatado** | descrição do efeito, com os três percentuais preservados: "Na condição mais úmida ensaiada, a rigidez medida fica em pouco mais da metade da que a peça seca apresenta." |
| 3 | absolutos: "ninguém mede" | **acatado no diagnóstico, corrigido de outro modo** | os cinco títulos passaram a **"O corpus não mede…"**. Ver a nota abaixo |
| 4 | conclusão maior que a evidência: "resistência suficiente × sistema insuficiente" | **acatado como formulação, preservado como conteúdo** | virou hipótese declarada, com o apoio à vista e o limite nomeado |
| 5 | slogan de produção: "caro por desenho de cadeia" | **acatado** | "tem o custo determinado por esses dois fatores" — rendimento e adesivo importado, que estavam medidos ao lado |

**Nota sobre o item 3 — por que não "permanece pouco documentado".** O defeito era de **escopo**, não de força:
o título afirmava sobre o mundo ("ninguém mede") o que só valia sobre o corpus. A correção que nomeia o universo
— "O corpus não mede X", seguido da frase que diz que X foi procurado nas 52 fichas e que a busca externa achou
o que achou — é **mais forte e conferível** do que a original. "Pouco documentado" troca uma afirmação
falsificável por uma que ninguém pode medir: não se sabe quanto é pouco. O mesmo ajuste foi feito em uma frase
do corpo ("o que ninguém mediu" → "o que nenhuma das 52 obras mediu").

**Nota sobre o item 4 — o que sobrou da tese.** "Há mais dados sobre material do que sobre sistemas" é verdade
e é banal: qualquer manual diz. O juízo que o corpus acrescenta foi mantido, mas **declarado como hipótese**,
com as três decisões de projeto que a sustentam (orientação das lâminas, conexão, manutenção) e com o limite
dito em voz alta: nenhuma das 52 obras mediu o sistema inteiro. Apagar o juízo seria perder a contribuição;
mantê-lo como resultado seria afirmar demais. Hipótese declarada é o lugar certo.

**Sobre o amortecimento (item 6 da leitura dele).** A ressalva pedida já estava no texto desde a v5: "esse
número é de **material**, medido em um segmento de 0,33 a 1 m, sem ligação nenhuma. Numa estrutura real, o
amortecimento vem sobretudo das ligações e do atrito entre componentes." Nada a acrescentar; conferido.

**Integridade depois desta passagem:** citações de ficha inalteradas; números idênticos, exceto a contagem
"52 obras", que ganhou uma ocorrência na nova frase da hipótese. Travessões seguem em 33 no texto renderizado;
`**` cru em 0; 375 px sem transbordo.
