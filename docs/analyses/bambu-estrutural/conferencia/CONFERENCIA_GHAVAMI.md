---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Conferência das nove fichas de Ghavami: 442 literais conferidos, 20 resíduos explicados, nenhuma citação inventada"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
identificador: "conferência mecânica das fichas do lote puc-rio-orientados-ghavami-20261202"
declaracao_ia: "conferência por script sobre o texto extraído do PDF; inspeção visual das páginas em que a extração falha"
---

# O que foi conferido, e como

## Escopo

```
9 fichas ............................. 17 a 32 achados cada (219 achados no total)
2 adendos de cauda ................... Navarro 2011 (pp. 119-138), Rodrigues 2004 (pp. 207-265)
1.414 páginas de PDF ................. 9 obras, integrais
462 citações entre aspas ............ cada uma testada contra a página citada
```

## Resultado

**442 conferem / 20 não fecham automaticamente = 95,7%.**

As 20 foram examinadas uma a uma. Nenhuma é citação inventada:

- **12 no Krause 2009 — artefato de extração.** A camada de texto desse PDF embaralha e trunca palavras
  (`"com Componentes ios à tração na base do nó … in ante característica de cerca de 10kN"`). Renderizei as
  páginas 33, 101 e 112 a 150 dpi e li por visão: **as citações batem com o documento**. O defeito é do
  arquivo, não da ficha.
- **4 no Kravtsova — convenção de fólio.** A ficha declara usar o fólio impresso, que começa em 1 na
  Introdução (PDF p. 18). O script testa página do PDF; a diferença é de 17 páginas, sistemática.
- **3 no Rosa** — duas são passagens que o PDF só entrega decodificado por offset, uma é elipse marcada.
- **1 no Sánchez Cruz** — valor citado como literal que está na tabela da página seguinte.

## O que a conferência corrigiu no caminho

1. **Custódia, três vezes.** Primeiro "os PDFs estão truncados"; depois "são seis partes por obra"; o certo
   é **7 a 9 partes, variável por obra**. Refundido: 989 páginas nas sete que estavam partidas, mais as duas
   de doutorado que já eram integrais — **1.414 páginas**. Cada uma das sete fichas recebeu nota de custódia
   com o tamanho real e a garantia de que a numeração citada não mudou (as partes foram acrescentadas ao fim).
2. **Dois adendos de cauda** devolveram o que as fichas declaravam ausente: as conclusões de Navarro e de
   Rodrigues, a bibliografia de ambos e o Apêndice I com as tabelas de armadura.
3. **Frontmatter:** os dois adendos vieram sem `estado_documental` e sem identificador; `validate` acusou 4
   erros, corrigidos — 529 `.md`, Erros 0.

## O que continua faltando, e é de outra natureza

- **Krause 2009, Kravtsova, Rusinque e Rosa** têm adendos de cauda em produção (conclusões, geometria dos
  colmos do Anexo A, referências e apêndices).
- **Moreira & Ghavami 2012** (KEM v. 517, p. 3-13) segue **pago e não obtido** — é a única peça de ligação
  com pino que falta.
- **Nenhuma das nove passou por auditor independente.** Esta conferência prova literalidade, não
  interpretação: que a frase existe na página, não que a leitura que a ficha faz dela seja a melhor.
