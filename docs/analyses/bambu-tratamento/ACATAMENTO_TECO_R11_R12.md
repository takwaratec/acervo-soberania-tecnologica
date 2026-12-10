---
schema: ACERVO_ACATAMENTO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Acatamento das rodadas R11 e R12: fecho do ciclo de revisão adversarial interna"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
auditor: "Teco (revisão adversarial interna, rodadas 11 e 12)"
objeto_auditado: "fecho do ciclo aberto pelo parecer externo Sol v6"
veredito_do_auditor: "APTO — 0 pontos abertos"
achados: 0
data: 2026-12-11
---

# Fecho do ciclo interno — R11 e R12

## O placar final

**R12: `VERDICT=APTO, PONTOS_ABERTOS=0`.** Dezoito ocorrências do padrão "ausência afirmada como fato" varridas no documento inteiro, **18 legítimas, 0 sobreviventes**. O parecer conferiu o sha256 e liberou: `EXTERNA: PODE_IR`.

## O que a R11 fechou

Uma sobrevivente, na linha 195: *"O conjunto tem quatro respostas, e nenhuma delas é gratuita"*. Afirmação econômica geral — que toda alternativa custa — sem fonte que a demonstrasse. Reescrita para *"as fontes consultadas não apresentam nenhuma delas como isenta de custo"*.

A R11 confirmou como fechados os três lugares da R10 (a consequência "quem paga" na linha 318, o custo não localizado na 137, o título da 5.4.1) e registrou que a frase da 213 sobre "não existe norma" aparece **como erro anterior explicitamente corrigido**, não como conclusão atual.

## O que o ciclo custou, e o diagnóstico honesto

Sete rodadas internas — R6 fechou o ciclo anterior, e R7 a R12 fecharam este. O saldo:

- **R7**: 3 bloqueantes — contagem do Ibama errada, sobrevivente do F08, inferência normativa apresentada como leitura.
- **R8**: 1 bloqueante e 3 materiais — contagem errada pela segunda vez (categoria composta inventada), articulação afirmada como fato, divergência não propagada, metadado.
- **R9**: 1 aberto — a mesma frase sobre articulação em três lugares que eu não passei.
- **R10**: 1 sobrevivente — a **consequência** da frase corrigida ("quem paga o que hoje é desarticulação").
- **R11**: 1 sobrevivente — afirmação de custo sem fonte.
- **R12**: zero. APTO.

**Nenhuma dessas rodadas encontrou erro de conteúdo novo.** Todas encontraram a correção da rodada anterior incompleta. O conteúdo da seção 5.4 está estável desde a R7; o que estava instável era a **propagação** — e a propagação, não o conteúdo, foi o defeito real deste ciclo.

## As três formas do mesmo vício, agora nomeadas

1. **Sobrevivente literal.** A frase corrigida reaparece com outras palavras no mesmo documento: "não tem destino seguro" na 4.3, depois de corrigida na 4.2.
2. **Sobrevivente por herança.** A conclusão herda a premissa que a correção limitou: "quem paga o que hoje é desarticulação", no parágrafo que diz que as fontes não a demonstram.
3. **Sobrevivente por critério.** O número fecha por construção, não por conferência: a contagem do Ibama somou 42 na primeira versão e 53 na segunda porque a tabela era construída para fechar.

A regra que fica, e vale para a próxima frente: **depois de corrigir uma afirmação, procure a afirmação — não a frase —, e procure também o que ela sustenta.** O grep por texto exato não pega nenhuma das três formas.

## O que o ciclo não resolveu, e fica declarado

- NBR 17043, NBR 16828-1/-2, NBR 10004-1/-2 — texto integral não lido; nenhum requisito atribuído.
- DD CETESB 078/2025/I/C — não custodiada (403).
- CONAMA 237 — não custodiada; data corrigida, conteúdo não lido.
- Aplicação de preservante registrado para madeira em bambu — não verificada; lacuna 4 da 6.3.
- Formulação de tanino da planilha × formulação de Gauss — não conferidas.
- B1–B16 da rodada R7 — conferidos contra ficha, não contra original; falha de empacotamento declarada.
- Direção editorial e voz autoral — rodada própria, decisão do autor.

## Estado

`em-revisao-documental`, `homologacao_automatica: false`. Nenhuma ficha homologada. O parecer interno libera o pacote para a auditoria externa e **não homologa o conteúdo**.
