# RECIBO DE MIGRAÇÃO — custódia R4

Data: 2026-11-28 14:05 (-03)

## Origem → destino

```
origem   gdrive-custodia:CustodiaAcervo  — origem historica, superada por esta migracao
                 (scope drive.file · 15 GiB)
destino  gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/
                                                 (fabiotakwara@gmail.com · scope drive · 5 TiB)
```

## Medição (não relato)

```
origem   369 objetos · 2154.9 MiB
destino  369 objetos · 2154.9 MiB
comuns=369  faltam_no_destino=0  sobram_no_destino=0
sha256 divergentes=0  tamanho divergente=0  sem_hash=0
VEREDITO=CONFERE
```

Hash comparado é o do **provedor**, nos dois sentidos (origem→destino e destino→origem), objeto a objeto.
Conferência: `confere_migracao.py` (sha256 abaixo). Transporte: `rclone copy --checksum`, nunca `sync`.

## O que NÃO foi feito

- nada foi apagado na origem; a pasta antiga continua íntegra e congelada;
- a decisão de descartar a origem é posterior e exige conferência própria;
- a lixeira da conta pequena (10,1 GiB) não foi tocada.

## Por que a raiz é esta

A conta pequena tem 15 GiB; só o lote do bambu é 1,34 GiB e o acervo cresce. Duas raízes de custódia
fariam a pergunta "onde está o acervo" ter duas respostas. A partir desta data, **raiz canônica única** é
`gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/`; `gdrive-custodia` deixa de receber lote novo.

## Divergência declarada

Os relatórios de lote em `_privado/custodia-backup-001/` (B1..B5, C) citam
`gdrive-custodia:CustodiaAcervo/` como destino — verdadeiro na data deles, **superado por este recibo**.
Não reescrevi os relatórios: registro histórico não se corrige, se complementa.
