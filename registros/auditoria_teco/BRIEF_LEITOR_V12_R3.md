# BRIEF — auditoria do leitor, versão 12, rodada 3 (fechamento)

Objeto: `TEXTO_FINAL.html`, `sha256` = `6ad3d70a5d9207c0...`, 12.1xx palavras. Cópia congelada, sem
`.git`. Material em `material/` (`FONTE.md`, `FICHAS/`, `PDF/`, `BIO/`, `SHA256.txt`).

A rodada 2 deu `CORRIGIR_ANTES` com um único motivo: os itens I1, I2, I5 e I9 estavam **OK**, mas você
não conseguiu concluir a conferência bidirecional da bibliografia. Esta rodada traz o resultado dessa
conferência e as correções que ela obrigou. Confira só isso.

## O que a conferência bidirecional achou e o que foi feito

A conferência (por sobrenome + ano, aceitando edição antiga citada pelo ano da primeira edição entre
colchetes e citação de dois autores pelo primeiro autor) achou **3 entradas sem citação autor-ano no
corpo**:

- [9] DELA BANDERA 2023 (*O contra Rousseau de Graeber e Wengrow*) — não era citada; **removida**.
- [27] MARICATO 2011 (*Metrópoles desgovernadas*) — não era citada; **removida**.
- [41] RIBEIRO 2014 (*Teoria do Brasil*) — era citada por título, sem autor-ano; o corpo passou a dizer
  `*Teoria do Brasil* (RIBEIRO, 2014)`.

A bibliografia passou de 55 para **53 entradas** e o encerramento diz «cinquenta e três obras».

Também ficou assim, e é preciso conferir:

- [10] DICTIONARY OF CANADIAN BIOGRAPHY é citado no corpo como «(DICTIONARY OF CANADIAN BIOGRAPHY,
  verbete Kondiaronk)», sem ano; a entrada traz ano de acesso 2026. Aceito como obra de referência citada
  por verbete.
- [30] MONTAIGNE: entrada «Londres, 1685 [1580]»; corpo «(MONTAIGNE, 1580, ensaio 30)». Citado pela
  primeira edição declarada em colchetes.

## O que conferir

```
B1 = OK | PROBLEMA   — 53 entradas numeradas [1]..[53]; nenhuma entrada sem citação autor-ano no corpo (além de Dictionary e Montaigne, aceitos como acima)
B2 = OK | PROBLEMA   — nenhuma citação autor-ano no corpo sem entrada correspondente
B3 = OK | PROBLEMA   — o encerramento diz «cinquenta e três obras»
B4 = OK | PROBLEMA   — `(RIBEIRO, 2014)` existe e a entrada [41] é a única de RIBEIRO 2014
```

E, se tudo fechar: **ACHADOS NOVOS**, **O QUE ESTA RODADA NAO PROVA**, **VEREDITO** —
`APTO_PARA_LEITURA` ou `CORRIGIR_ANTES`. Não reabra os itens já fechados nas rodadas 1 e 2.
