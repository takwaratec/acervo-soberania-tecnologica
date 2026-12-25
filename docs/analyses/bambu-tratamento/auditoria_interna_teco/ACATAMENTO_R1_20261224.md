---
schema: ACERVO_ACATAMENTO_AUDITORIA_INTERNA
tipo_documental: instrumento-de-pesquisa
titulo: "BAMBU-TRATAMENTO — acatamento do parecer Teco R1 (24/12/2026)"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
ano: 2026
data_revisao: 2026-12-24
estado_documental: em-revisao-documental
responsavel_curadoria: Fabio F. Resck
declaracao_ia: "acatamento escrito pelo executor da frente; nao corrige o parecer nem o reescreve"
---

# Acatamento do parecer Teco R1

Parecer: `auditoria_interna_teco/PARECER_R1_20261224.md` (transcrição do transcript).
Veredito na entrega: **RESSALVA**. Quatro achados, quatro acatados.

## M1 — README com contagem de 19/12 divergindo da medição de 24/12

**Acatado.** O README declara a data da própria medição e não é reescrito na contagem:
acrescentei, na seção "O que existe hoje, medido", a remissão a
`MEDICAO_CUSTODIA_20261224.json` como medição corrente, com a regra de que o JSON vale
onde a seção divergir. Corrigir número na mão é o que se evitou aqui: a contagem se
refaz por script, não por edição de texto.

## M2 — Nota dizia "o único commit da frente" depois de 20/12

**Acatado.** A frase tratava do período até o handoff e lia-se como cobrindo o próprio
registro. Reescrita: entre 20/12 e 23/12 o único commit é o handoff; o commit de 24/12
só acrescenta os quatro arquivos do registro e não altera ficha nem estado documental.

## M3 — os 27 hashes fora das duas pastas sem pareamento com a fonte

**Acatado em parte, e a parte que falta está nomeada.** O JSON passou a trazer
`hash_fora_das_duas_pastas_detalhe`: para cada uma das fichas, o `hash_sha256`, o
caminho qualificado na gaveta e a fonte declarada pela própria ficha
(`fonte_lida` / `pacote_fonte_privado`). **Não** fecha o achado inteiro: a fonte
declarada foi lida da ficha, não conferida contra o Drive nem contra o arquivo local
nesta rodada. A verificação fica como pendência aberta e declarada no item 3 desta
nota.

## B1 — três documentos de tratamento em `cobre/fichas` fora da gaveta principal

**Acatado como registro, sem mudança de lugar.** `boro` e `cobre` são gavetas herdadas
desta frente (ato de 28/11), com acervo próprio; a gaveta principal não as absorve, e
o critério de partição é o mesmo em todas. Os três documentos apontados são fichas de
tratamento da gaveta `cobre`, não lacuna da gaveta principal. A observação fica
registrada como diferença de enquadramento a decidir, não como erro de arquivo.

## O que o parecer mudou neste registro

1. README remete à medição corrente do JSON;
2. nota corrigida no período entre 20/12 e 24/12;
3. JSON ganhou o pareamento declarado das 27 fichas;
4. contagens de custódia passaram a cobrir também os lotes históricos
   (`tratamentos-bambu-20261208` recursivo, `tratamentos-liese-20261207`, `boro-20261218`),
   que o parecer apontou como não medidas.

Não foi alterado: parecer, instrumento de auditoria externa, estado documental de
qualquer ficha, `write_scope`.
