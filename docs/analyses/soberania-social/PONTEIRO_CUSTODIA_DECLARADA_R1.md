---
tipo_documental: instrumento-de-pesquisa
titulo: "Ponteiro de custodia declarada — obra central e originais do eixo soberania social"
versao: 1
data: 2026-11-30
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
estado_documental: em-revisao-documental
homologacao_automatica: false
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
origem_documental: gaveta superada GAVETA-GRAEBER-WENGROW (Laboratorio), realocada por decisao do soberano em 2026-11-30
---

# Ponteiro de custodia declarada

**O que este documento faz:** torna os binarios do eixo conferiveis por quem nao tem o disco. O
arquivo nao entra no Git; entra o hash, o tamanho, onde esta e de onde veio. Sem isso, o binario
existe e nao e custodia.

Manifesto completo, item a item: `MANIFESTO_CUSTODIA_DECLARADA_R1.json`
sha256 do manifesto: `0b33e0f03b693e5b3cfcba89ff0427869b354dcf0cd84dd9d7f143a4978b8578`

## Enderecos

```
destino canonico    gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/lote-SOBERANIA-SOCIAL-graeber-wengrow-20261130
origem historica    gdrive-custodia:CustodiaAcervo/gaveta-graeber-wengrow
endereco anterior   gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/gaveta-graeber-wengrow   (preservado, nao apagado)
```

O endereco anterior e a pasta da frente superada. Ele continua no lugar: realocar **nao apaga o
local**. A eliminacao so ocorre depois de o corpus estar definido e homologado.

## Cobertura

```
arquivos    21
bytes       80,890,640
quarentena-obra-central   6  (a obra: 5 PDF + 1 EPUB de controle)
originais                 15  (artigos de Graeber, Wengrow, recepcao critica e um de terceiro)
```

## Prova de que a custodia e a mesma

```
22/22 arquivos com md5 E tamanho identicos entre origem anterior e destino novo
21/21 sha256 medidos agora conferem com o que o MANIFESTO_CUSTODIA.json do Laboratorio declarava
0 divergentes
```

## Sobre o nome do campo `origem_historica__remoto_aposentado_nao_e_destino`

O nome e feio de proposito. O gate A11 (`check_destino_de_custodia.py`) classifica **linha por linha**
do JSON: a linha que cita um remoto aposentado precisa carregar, nela mesma, o marcador que a
classifica como historica. Campo em uma linha e nota em outra faz a linha do remoto ficar sem marcador
e o gate reprova — corretamente. O nome do campo e o portador do marcador.

## Regra de licenca, e ela e dura

`quarentena-obra-central` tem `STATUS_LICENCA=NAO_AUTORIZADA`. Isto significa, sem atenuante:

- nenhuma ficha pode cita-la como edicao autorizada;
- nenhum texto derivado dela vai para `docs/` publico, para o Acervo publico ou para PR publico;
- a edicao legitima em portugues (`PT-LIV-01`, Companhia das Letras 2022) **nao foi obtida**;
- a obra sustenta analise **interna**; o que for a publico sai do dominio publico, dos artigos de
  acesso aberto e da amostra oficial — nunca dela.

## O que este ponteiro nao faz

- nao declara o corpus do eixo definido — a obra central esta custodiada, nao homologada;
- nao declara as fichas escritas — as fichas do Laboratorio nao se transplantam, o artefato e novo;
- nao remove nada do disco local.

Obra de referencia: `The Dawn of Everything: A New History of Humanity` (Graeber & Wengrow, 2021).
Exemplar escolhido entre 6 medidos: `ode_B.pdf`, FSG 1.a ed. americana, ISBN 9780374157357,
712 paginas, 2 paginas sem camada de texto.
