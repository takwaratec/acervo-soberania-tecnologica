---
schema: ACERVO_ACATAMENTO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Acatamento da rodada R3 — Teco sobre 5a59cefd: volume final, água acrescentada e o limite do verificador"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
alvo_auditado: "5a59cefd6d3eb9f162c6b054d7f317848f79500e"
veredito_do_auditor: NAO_APTO
pontos_abertos_declarados: 2
data: 2026-12-10
---

# Acatamento — Teco R3

Rodada de fecho sobre o delta da R2. Três dos cinco pontos fecharam (Rusch, régua do arsênio, NBR 16143). Dois abriram, e os dois eram justos.

## P1 — Volume final não é água acrescentada

**Acatado, e é uma distinção que eu não fazia.** A conta 1,0 ÷ 0,009 = 111,11 dá o **volume final** da diluição. Desses 111,11 litros, um é o efluente; a **água limpa acrescentada** é 110,11. Para o balde: 2.222,22 L de volume final e **2.202,22 L de água**.

O texto chamava os 111 de "água de classe 1" e dizia "111 baldes", que é o volume final dividido pelo volume do balde. A diferença é de 0,9% e não muda a ordem de grandeza, mas a frase estava errada no que afirmava.

Corrigido: o parágrafo agora separa as duas grandezas — *"precisa chegar a 111 litros de volume final… ou seja, 110 litros de água limpa acrescentados"* — e diz por que a distinção está escrita: somar as duas coisas é o erro mais fácil de cometer nesta conta.

**Padrão que se repete e que eu registro:** três rodadas, três defeitos de conta, todos na mesma seção e todos de **unidade** — piscina por caixa d'água, volume de piscina por litro de efluente, volume final por água acrescentada. Não são erros de multiplicação; são erros de **o que a grandeza mede**. A lição não é revisar a conta: é nomear a grandeza antes de calcular.

## P3 — O verificador é parcial, e agora diz isso

**Acatado, e parcialmente sanável.** O auditor mostrou dois furos reais:

- inserir **"20 dias"** no parágrafo do cobre passa, porque "20" é o volume do balde e já está no vocabulário de números permitidos;
- o script compara com valores **codificados nele**, e não extrai as premissas do parágrafo.

O segundo furo é sanável; o primeiro **não é**, e é honesto dizer por quê: uma lista de números permitidos é um vocabulário, e vocabulário não distingue um número legítimo repetido de um número inventado que tem o mesmo valor.

**O que mudou:**

1. A lista foi apertada — saíram as entradas de redação ("vinte", "meio", "1/21") que só serviam para calar falso positivo, e entraram os valores novos (110 e 2.202).
2. O **limite está escrito no cabeçalho do script**, com o caso "20 dias" como exemplo do que ele não pega.
3. O resultado deixou de dizer "TODAS AS CONTAS FECHAM", que soava a gate definitivo, e passou a dizer **"CONSISTÊNCIA ARITMÉTICA OK (verificação parcial, não gate de verdade)"**.

**O que ele continua provando, e prova contra mutação:** "22.500 litros" derruba no cobre, "0,42 litro" derruba no arsênio, "111" → "110" derruba, "0,009" → "0,01" derruba. Ele não substitui conferência de fonte nem auditoria de tese, e o pacote de auditoria diz isso no lugar certo.

## Fechados nesta rodada

- **P2, Rusch:** o auditor confirmou que a formulação atual é a mais forte que a fonte sustenta, limitada a um caso, sem atenuação.
- **P4, régua do arsênio:** confirmou que não sobrou atribuição de água de consumo à CONAMA 357; as menções a água de consumo atribuem os valores à OMS.
- **P5, NBR 16143:** registrada.

## O que continua aberto

- **NBR 16143:2024** pelo resumo público.
- **PN Ibama 151/1997** não obtida por acesso automatizado (403 no domínio oficial, 503 na cópia do SNIF).
- **Varredura integral dos 92 objetos do Drive** não feita.
- **Nenhum ensaio de creosoto em bambu** no corpus.
- **Verificador de contas** é parcial, com limite declarado.
- **Nenhuma ficha homologada.**

## Estado

`em-revisao-documental`, `homologacao_automatica: false`. Não homologa, não autoriza merge.
