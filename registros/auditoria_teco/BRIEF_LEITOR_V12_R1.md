# BRIEF — auditoria do leitor, versão 12 (rodada 1)

Objeto: `TEXTO_FINAL.html`, `sha256` = `fbc54d7d6ca50c73...`, 12.107 palavras. Cópia congelada, sem `.git`,
sem remoto. O material de apoio está em `material/`: `FONTE.md` (texto em Markdown), `FICHAS/` (44 fichas do
eixo), `PDF/` (quatro exemplares custodiados: Freire 1987, Freire 2005, Arriada 2017, Gadotti s.d.) e `BIO/`
(cinco páginas biográficas oficiais). O `SHA256.txt` lista os sha256 curto de cada arquivo. Use `ler.py <pdf>
< página>` para ler uma página por vez e `ler.py <pdf> --buscar <termo>` para localizar.

O que esta rodada audita: **a versão 12 da peça de leitura**. A v11 foi aprovada com `APTO_PARA_LEITURA` em
três rodadas; esta v12 acrescentou seis coisas desde então. A pergunta é dupla: (a) os acréscimos fecham
com o corpo, sem promessa que o texto não cumpre, sem cargo sem data, sem afirmação sem fonte? (b) o
texto inteiro continua apto para o leitor leigo, iniciante em ciências sociais?

## O que a v12 tem de novo

1. **Seção «A escola e a palavra: Paulo Freire»** (linhas 119-140 do `.md`, seção do HTML entre «A formação,
   a política e o território» e «O presente medido»). Duas obras custodiadas: a conferência de 1960,
   reimpressão da RBEP 2005, e a *Pedagogia do oprimido*, ed. 1987. A seção declara que a edição brasileira
   não é o manuscrito, com Gadotti e com Arriada, Nogueira e Zasso.

2. **Seção «A matéria, o resíduo e a técnica»** (linhas 211-228). Liese 1986 (p. 4, citado na letra e
   traduzido), a recepção medida (1 em 46 e 6 em 68 citações) e Scharfenberg 2020. A lacuna normativa fica
   declarada.

3. **Fecho do método dentro do encerramento** (depois de «O que este corpus não autoriza afirmar»). A redação
   assistida por IA, a conferência por amostragem, a tese do autor e a ressalva de que os indicadores desse
   diagnóstico não estão medidos no corpus.

4. **O fecho com Graeber e Wengrow no encerramento** (linha 285). A abertura anunciava «a obra que fecha o
   arco»; o encerramento passa a retomá-la com p. 43, p. 375 e p. 265.

5. **A abertura autoral** (linha 29): o leitor não é especialista, o autor também não é, e não pressupõe
   que o leitor seja.

6. **Cargos com ano** nas notas de identificação (linhas 35-47): Furtado (1962-1963; Sudene 1959-1964),
   Darcy (1962-1963; 1983-1987; 1991-1997), Florestan (1987-1991), Milton (1964-1977; prêmio 1994),
   Maricato (1989-1992; 2003-2005). A origem das datas é declarada na própria seção e as páginas estão em
   `material/BIO/`.

7. **Bibliografia de 55 entradas** (v11 tinha 49). Entraram Arriada et al. 2017; Freire 1987; Freire 2005;
   Gadotti s.d.; Liese 1986; Scharfenberg 2020. Nada saiu.

## O que conferir (itens)

**I1 — cargos e anos contra `material/BIO/`.** Abra cada página biográfica em `material/BIO/` e compare
com a linha 35-47 do `.md`. O ano que o texto dá a cada cargo está na página? Onde a página diverge,
aponte: Darcy vice-governador (texto diz 1983-1987; a cronologia diz «1983/1986»); Florestan (texto diz
1987-1991; CPDOC diz «const. 1987-1988; dep. fed. SP 1987-1994»); Maricato (texto diz 2003-2005; linha
do tempo diz 2003–2005). Diga se a divergência é aceitável ou precisa de ajuste.

**I2 — citações da seção Freire contra `material/PDF/`.** Confira a p. 97 e a p. 100 da conferência
(Freire 2005: 2.244.342 e 838.045), a citação de *Pedagogia do oprimido* (cap. 2, a educação que deposita)
e o dado de Gadotti (p. 6) e Arriada (p. 27 e p. 28). A paginação bate?

**I3 — citações da seção da matéria contra as fichas.** Liese 1986 p. 4 (a citação em inglês) e
Scharfenberg 2020 (resumo). O que o texto diz está nas fichas ou nos PDFs de `material/PDF/`? O 1 em 46
e o 6 em 68 estão declarados como medição deste texto, não da fonte?

**I4 — o fecho com Graeber e Wengrow (linha 285).** As páginas 43, 375 e 265 estão na ficha
`graeber-wengrow-2021-dawn-of-everything.md`? O que o texto diz (escolha política, três dimensões do
Estado, horizonte de fuga) é o que a ficha sustenta?

**I5 — a promessa da abertura.** A frase «a obra que fecha o arco» (linha 59) agora tem desfecho no
encerramento. Confira que não há outra promessa na abertura sem cumprimento.

**I6 — a nota sobre a origem das datas (linha 29).** O parágrafo diz que os cargos e anos vêm de verbetes
biográficos oficiais e que esses verbetes não entram na bibliografia numerada. Isso é coerente com o
que o texto faz? Algum ano de cargo ficou sem origem?

**I7 — resíduo de bastidor e de método.** Procure no HTML palavras que o leitor leigo não deve ver:
custódia, ficha, acervo (no sentido interno), sha256, gate, PDF, binário, upload, parecer, versão. O que
encontrar, cite a linha. «Acervo» no sentido comum (acervo de conhecimento) pode ficar; «corpus» pode
ficar se explicado.

**I8 — bibliografia e citações nas duas direções.** A bibliografia tem 55 entradas numeradas. Confira que
toda entrada é citada no corpo e que toda citação autor-ano tem entrada. O texto diz «cinquenta e cinco
obras» no encerramento? Confira o número.

**I9 — o texto inteiro para o leitor leigo.** Leia a peça como um estudante que começa ciências sociais:
o argumento corre sem furo? Os autores são identificados na primeira menção? Os números têm unidade e
período? O que ficou obscuro, aponte.

## Formato

Para cada item:

```
I1 = OK | PROBLEMA
EVIDENCIA: a linha ou o elemento que demonstra
```

Depois: **ACHADOS NOVOS**, **O QUE ESTA RODADA NAO PROVA**, e **VEREDITO** — `APTO_PARA_LEITURA` ou
`CORRIGIR_ANTES`.

Se não houver achado de substância, não invente item para justificar a rodada. Não peça revisão novamente
de coisa já fechada na v11. Não abra o `.git` (não existe). O objeto da auditoria é o HTML; o `.md` é cópia
de apoio para leitura.
