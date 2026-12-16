---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Como citar obra sem custódia: os quatro regimes lícitos e o que cada um proíbe"
fonte_primaria: "decisão do soberano de 2026-12-04; prática editorial (ABNT NBR 10520, ISO 690) e doutrina de direitos autorais (Lei 9.610/98, art. 46)"
data_revisao: 2026-12-04
responsavel_curadoria: Fabio Takwara
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
---

# Como citar obra sem custódia

Você não tem o impresso, e isso não o impede de usar o dado: o que muda é a **forma da citação**.
Existem quatro regimes lícitos, e a regra que vale acima de todos é uma só — **a citação descreve
exatamente o que o curador teve em mãos, nunca o que ele não teve.**

## Regime 1 — Referência bibliográfica (o padrão, e é o que resolve o seu caso)

Citar obra que você não possui é prática editorial normal: **toda lista de referências do mundo
faz isso**. O que se declara não é a posse, é a existência e o endereço. A forma:

> SOBRENOME, Nome. **Título da obra**. Local: Editora, ano.

E, quando a obra é consultável em linha, com o endereço e a data de acesso:

> SOBRENOME, Nome. **Título da obra**. Local: Editora, ano. Disponível em:
> `https://…`. Acesso em: 4 dez. 2026.

**O que isso autoriza:** atribuir a obra, dizer que ela existe, indicar onde encontrá-la.
**O que isso não autoriza:** dizer "conforme li", "o autor demonstra na página 42". Referência
bibliográfica não é leitura; é indicação.

## Regime 2 — Citação encadeada (`apud`) — o dado que veio de segunda mão

Quando o dado que você quer **já foi publicado por um terceiro** que cita a obra original, você cita
o intermediário — que está em custódia — e nomeia a cadeia:

> Segundo Fulano (ano, p. N, *apud* Beltrano, ano, p. M), …

A norma (ABNT NBR 10520) reserva `apud` exatamente para o que não se consultou no original. Duas
consequências obrigatórias:

1. **o intermediário precisa estar em custódia**, porque é ele que você realmente leu;
2. **o número de página que você cita é o do intermediário**, não o do original — a página do
   original vai como informação do encadeamento, marcada como tal.

**Isto é o que você descreveu** — «nós podemos utilizar isso, da obra de fulano de tal publicada em
tal lugar». É lícito, é o uso mais comum em ciência, e resolve a responsabilidade de custódia física
sem inventar leitura.

## Regime 3 — Dado de fonte secundária oficial (o mais seguro de todos)

Se o número foi publicado por **órgão que responde por ele** — Ipea, IBGE, Atlas da Violência, Inpe,
ó órgão estadual —, você cita **o órgão**, não o livro que o reproduziu. Cada número pede cinco
campos: órgão, série, ano, recorte territorial e limite declarado. Isso é mais forte que citar
qualquer obra acadêmica que tenha usado o mesmo dado, porque a fonte é a produtora primária.

**Regra prática:** antes de citar o livro que reproduz um número, procure o número na fonte oficial.
Se achar, cite a oficial e ignore o livro. Se não achar, o livro é referência (regime 1) e o número
sai com a ressalva de que não foi conferido na origem.

## Regime 4 — Leitura humana de exemplar físico (quando você TEM o livro)

Vale registrar porque é o regime oposto ao seu: aqui há posse e leitura, não há arquivo. Declara-se
`leitura humana do exemplar adquirido`, com capítulo conferido e «página não registrada» onde não
houve anotação. **Você não tem esse caso** — e por isso não se declara.

## O regime que NÃO existe: custódia presumida

O que a auditoria derruba, e é a razão desta nota existir, é a ficha que diz
`fonte_primaria: "PDF integral conferido"` sem ter o arquivo. Essa frase **afirma leitura**, e leitura
afirmada sem arquivo é o único defeito grave aqui. As três frases abaixo são as únicas honestas,
e a escolha depende do que aconteceu:

| o que aconteceu | como se escreve | o que se pode fazer |
|---|---|---|
| você leu o impresso que possui | `leitura humana do exemplar físico` | citar com página conferida |
| você leu onde um terceiro citou | `referência externa, apud <intermediário em custódia>` | citar encadeado, página do intermediário |
| você só sabe que a obra existe | `referência bibliográfica; não consultada` | atribuir e indicar endereço, **sem número** |

## O que a lei permite copiar, e é pouco

A Lei 9.610/98, art. 46, III, permite «a citação em livros, jornais, revistas ou qualquer outro meio
de comunicação, de passagens de qualquer obra, para fins de estudo, crítica ou polêmica, na medida
justificada para o fim a atingir, indicados o autor e a origem». Três limites que a prática
jurisdicional acrescenta e que a citação do acervo respeita:

- **trecho curto**, justificado pelo argumento — não capítulo, não página inteira;
- **autoria e origem indicadas** — sempre;
- **fim de estudo, crítica ou polêmica** — não republicação nem uso comercial do trecho.

Citar um número, um conceito ou uma tese é ainda mais seguro que citar literal: **dado não é obra
protegida**. O que a lei protege é a forma de expressão, não o fato. Um percentual publicado pode ser
mencionado com atribuição mesmo quando a obra está fora de catálogo; uma página inteira de prosa, não.

## Decisão para o eixo, a partir daqui

1. **Obra sem custódia entra como referência bibliográfica** ou como citação encadeada, com o
   intermediário em custódia. Nunca como `PDF integral conferido`.
2. **O front matter declara o regime** em campo próprio: `regime_de_custodia: referencia-bibliografica`,
   `citacao-encadeada-apud`, `fonte-secundaria-oficial` ou `leitura-humana-exemplar-fisico`.
3. **O portão de custódia passa a exigir o campo** e a **proibir** `fonte_primaria` com linguagem de
   conferência quando o regime não autoriza leitura.
4. **Nenhum número entra no texto sem os cinco campos do regime 3** ou sem o `apud` do regime 2.
   Número com atribuição vaga («segundo estudos») é o que vira erro de 4,3% citado como 43%.

## O que fica proibido, e é o que o senhor pediu para evitar

O atalho de citar a obra como se lida, «para nos livrarmos da responsabilidade de custódia». Ele é
tentador porque ninguém confere — e é exatamente por isso que a auditoria o encontra primeiro: a
ficha afirma `PDF integral conferido`, o auditor pede o arquivo, e não há arquivo. A citação
honesta não custa a afirmação: custa uma frase a mais dizendo de onde veio.
