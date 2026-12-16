---
tipo_documental: instrumento-de-pesquisa
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 4
data_revisao: 2026-12-07
---

# BRIEF R4 — auditoria interna da rodada do acatamento do Sol

Esta rodada audita **o que mudou depois da reauditoria externa**, em 7 de dezembro de 2026. As rodadas R1 a R3
já fecharam o resto; reabrir tudo gasta a rodada no que já passou.

**Você tem permissão explícita para me contradizer.** Se concluir que eu introduzi defeito novo, escreva isso em
maiúsculas na primeira linha do parecer. Auditor que só concorda não serve aqui: nesta rodada eu descobri que
passei meses citando uma obra pelos números de outra.

## Objeto

`material/PUBLICADO_prosa.md` — o texto de leitura como está agora. **Só ele é objeto.** As fichas de unidade
(`A14`, `A20`, `A23`, `A27`), o acatamento e os extratos de fonte são **material de consulta**: você os usa para
conferir o texto e não emite parecer sobre eles.

A cópia é congelada. Não rode `git fetch`.

## O que mudou, e é o que você confere

O Sol acusou: o PDF custodiado como `sasahara-2025.pdf` era, na página 1, **PAHUJA; GHOSH; KUMAR (2025)** — outra obra.
Aceitei e refiz. As afirmações NOVAS, uma a uma:

1. **Sasahara** — `1,72 MPa` e `±0,35 MPa` (mín. 1,25 / máx. 2,10), taliscas normais **com tratamento preservativo**,
   p. 52 impressa. Conferir: `SASAHARA_p54_PDF_p52_impressa.txt`. **Eu tinha RETIRADO esse número do texto** por uma
   "correção" anterior, e o número é do próprio autor. Verificar também: o texto deixa de atribuir a Sasahara o
   **0,59 MPa** e o **2,17 MPa**?
2. **Pahuja** — `0,59` (colmo nu) → `2,17` (3,7×) com **Sikadur-32 LP e arame de aço**, e `2,56` (4,4×) com
   **Dr. Fixit e arame**; Tabela 4, p. 11. Os rótulos SD e DF **não** são "sulfato de sódio". Conferir:
   `PAHUJA_p11_tabela4.txt`.
3. **Rusinque (A5)** — a Tabela 2 tem **duas colunas**: `τmax`, onze fatias, média **3,69 MPa**; `τpro` (tensão
   média), quatro valores (3,75 / 3,35 / 3,23 / 4,79), média **3,78 MPa**, que é a linha "Media" impressa. Conferir
   aritmética e atribuição: `RUSINQUE_p51_p52.txt`. **A fonte NÃO usa "limite proporcional"** — o texto não pode
   atribuir essa expressão a ela.
4. **Portaria IAP 59/2015** — substitui a 125/2009, revogada pelo art. 12. Art. 3º, I: Categoria 1. Art. 3º,
   **parágrafo primeiro**: exceção ao "uso ou consumo de produtos e/ou subprodutos resultantes do processo de
   controle". Anexo 1: *Phyllostachys aurea*, "bambu-dourado", Categoria 1. Conferir: `PORTARIA_59_2015_arts_3_e_12.txt`
   e `GUIA_IAT_p48_anexo1.txt`. **Ponto a atacar:** o texto afirma que a exceção dispensa autorização de pesquisa
   para o colmo oriundo de ação de controle. Isso está sustentado pelo que a norma diz, ou é leitura minha?
5. **Lao** — p. 2 impressa (o PDF do IOP tem folha de capa). Conferir: `LAO_p2_impressa.txt`.
6. **Sítio Geranium** — o autor decidiu: o nome é **Geranium**, não "Gerânio", que é a grafia do relatório do Sol e do
   texto da frente de bambu. O texto usa Geranium nas duas ocorrências. (Não é erro de fonte: é decisão do autor.)
7. **içamento e flutuação** — passaram de afirmação a hipótese, com "nenhum dos dois testes foi feito".
8. **Rio+20** — junho de 2012, não julho.
9. **Harries** — o texto nomeia **manual**, não artigo.
10. **Nota "Sobre a voz"** — ampliada: a primeira pessoa cobre o que o autor fez e viu, e não substitui referência.

## O que eu mais quero que você ataque

- **A afirmação 4** é a mais forte que fiz nesta rodada, e a que mais interessa ao autor: que a norma paranaense
  **autoriza** usar o colmo de controle. Se a letra não sustenta, diga.
- **A afirmação 1**: confira se o texto não ficou dizendo que o ensaio de Sasahara foi **sem** tratamento.
- **A afirmação 3**: confira se os dois números (3,69 e 3,78) aparecem com a coluna certa em cada lugar.
- **Aritmética**: some as onze de τmax e as quatro de τpro você mesmo, a partir do extrato.

## Formato do parecer

- Uma linha por afirmação: `1 SASAHARA: CONFIRMADO | CONTRADITO | INCONCLUSIVO — motivo`.
- `INVENCAO:` onde eu disse o que a fonte não diz.
- `ARITMETICA:` os dois conjuntos conferidos.
- `VEREDITO: OK | CORRIGIR_ANTES`, na primeira linha.
