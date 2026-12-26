---
tipo_documental: instrumento-de-pesquisa
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 1
data_revisao: 2026-12-15
---

# BRIEF — auditoria externa (Sol), rodada R3

Você audita **um documento**: a peça de leitura das cúpulas geodésicas. O resto do pacote é material de
consulta, não objeto.

**Você tem permissão escrita para me contradizer.** Se concluir que eu estou errado, escreva isso em
maiúsculas antes de qualquer outra coisa. Na rodada R2 você derrubou uma atribuição minha que eu defendia
havia meses: eu citava os números de um artigo como se fossem de outro autor, e o PDF custodiado com o nome
de um era o do outro. Aqui está o que mudou desde então, e é isto que se pede para você conferir.

## Objeto

`material/PUBLICADO_prosa.md` — **135.440 bytes**, sha256 `2eb2602ce1916b81…`. Só ela é objeto.
A rodada R2 auditou `1315a143400afe8e…`, que é o texto **antes** destas correções; aquele pacote está
`SUPERADO` e não deve ser auditado.

| arquivo | o que é |
|---|---|
| `material/RUSINQUE_p51_p52.txt` | extrato literal da p. 51 (definição das colunas) e da p. 52 (Tabela 2) |
| `material/SASAHARA_p54_PDF_p52_impressa.txt` | extrato da p. 52 impressa do TCC de Sasahara |
| `material/PAHUJA_p11_tabela4.txt` | extrato da Tabela 4, p. 11, do artigo de Pahuja, Ghosh e Kumar |
| `material/PORTARIA_59_2015_arts_3_e_12.txt` | texto oficial do art. 3º (I e § 1º) e do art. 12 |
| `material/GUIA_IAT_p48_anexo1.txt` | Anexo 1 da 59/2015 reproduzido no Guia do IAT, p. 48 |
| `material/LAO_p2_impressa.txt` | extrato da p. 2 impressa do IOP |
| `material/ACATAMENTO_SOL_R2_20261207.md` | o que se acatou do seu parecer e da auditoria interna R4 |
| `material/LEITURA_RECONCILIADA_RUSINQUE_20261207.md` | a leitura comum às duas frentes |
| `material/A14,A20,A23,A27 unidades` | as unidades que transcrevem essas fontes |
| `material/COBERTURA_CITACOES.json` | 34 obras, 134 ocorrências: cada citação em arquivo de unidades |
| `material/_indice.json` | 34 fontes, 167 unidades, decisão por unidade |
| `material/citacoes.json` | rótulo autor-ano → slug |
| `material/PONTEIRO_CUSTODIA_FONTES_20261206.json` | 25 objetos no Drive, com sha256 |

Comece pelo campo `objeto_sha256` dentro de `COBERTURA_CITACOES.json`: tem de ser o sha do `PUBLICADO_prosa.md`.

## O que mudou desde o seu parecer R2 (e é o que você confere)

**A1 — Sasahara e Pahuja são duas obras, e cada número está na sua.**
O arquivo que eu custodiava como `sasahara-2025.pdf` é, na página 1, **PAHUJA; GHOSH; KUMAR (2025)**. Procede.
- O texto atribui ao **Sasahara** o dado próprio dele: **1,72 ± 0,35 MPa** (mín. 1,25 / máx. 2,10), p. 52
  — taliscas **com tratamento** por banho quente e frio em bórax e ácido bórico (seção 5.2, p. 40).
- O texto atribui ao **Pahuja** a Tabela 4, p. 11: **0,59 MPa** (colmo nu), **2,17 MPa** (3,7×) com Sikadur-32 LP
  e arame de aço, **2,56 MPa** (4,4×) com Dr. Fixit e arame.
- Confira: sobrou no texto algum **0,59** ou **2,17** atribuído a Sasahara? Algum **1,72** atribuído a Pahuja?
- Confira também: o texto ainda diz que o ensaio de Sasahara foi **sem** tratamento?

**A2 — a Tabela 2 do Rusinque tem duas colunas, e não há contradição na fonte.**
`τmax`: onze fatias (A1 3,35 · A2 4,50 · A3 3,42 · B1 3,14 · B2 3,08 · B3 3,82 · C1 3,55 · C2 3,87 · C3 2,27 ·
D1 5,29 · D2 4,29) → média **3,69 MPa**. `τpro`: quatro valores (3,75 · 3,35 · 3,23 · 4,79) → média
**3,78 MPa**, que é o que a tabela imprime como "Media". **Refaça as duas somas** a partir do extrato.
E confira: o texto atribui a τpro alguma definição que a fonte não dá? (A fonte associa "carga máxima / área
afetada pelo corte" a **τmax**; diz de τpro apenas "tensão media".)

**A3 — a Portaria IAP 59/2015 é o instrumento vigente, e sua exceção sustenta a tese do autor.**
A 125/2009 foi revogada pelo art. 12. O art. 3º, I, define a Categoria 1; o **§ 1º excepciona** "o uso ou
consumo de produtos e/ou subprodutos resultantes do processo de controle de espécies exóticas invasoras" e o
uso de espécimes mortos como matéria-prima. O Anexo 1 traz *Phyllostachys aurea* (bambu-dourado) na Categoria 1.
**Esta é a afirmação mais forte da rodada:** o texto diz que a norma **autoriza** usar o colmo que sai de ação
de controle. A letra sustenta? E o texto promete mais do que a norma dá (por exemplo, dispensar outras
exigências, ou autorizar a própria ação de controle)?

**A4 — página do Lao: p. 2 impressa; nome do sítio: Geranium.**
- Lao: o PDF do IOP traz folha de capa; a p. 3 do arquivo é a p. 2 impressa, onde está a higroscopicidade.
- O nome do sítio é **Geranium** (decisão do autor, tomada em 15/12/2026). A grafia "Gerânio", usada no seu
  relatório R2 e no texto da frente de bambu, está errada. Não é erro de fonte: é decisão do autor.

**A5 — o que a auditoria interna adversarial (Teco, R4) corrigiu depois do acatamento.**
- Havia uma **segunda** menção a 3,78 MPa, na seção das ligações de bambu, ainda associada às onze fatias.
  Corrigido para 3,69.
- Eu atribuía a "a autora" uma definição de τpro que a fonte não dá (e Rusinque é "o autor"). Retirada.

## O que não está neste pacote, e por que

Os **binários** das 34 obras não entram em repositório público: ficam na custódia privada, e o ponteiro
declara os 25 objetos do Drive com sha256. Só os extratos textuais das cinco obras em disputa viajam aqui.
Não peça o PDF no corpo do parecer: o que se pede é conferir o extrato, e apontar que a correspondência com o
PDF só é possível na custódia.

## Formato do parecer

- `VEREDITO: OK | CORRIGIR_ANTES`, na primeira linha.
- Uma linha por afirmação: `A1 SASAHARA/PAHUJA: CONFIRMADO | CONTRADITO | INCONCLUSIVO — motivo`.
- `ARITMETICA:` as duas somas conferidas.
- `INVENCAO:` onde o texto diz o que a fonte não diz.
- `NAO_CONSEGUI_CONFERIR:` o que você tentou e não achou, com o motivo.
