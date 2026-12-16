# BRIEF — auditoria do leitor, versão 12, rodada 2 (confirmação)

Objeto: `TEXTO_FINAL.html`, `sha256` = `6adb05a5f0d4fe7d...`, 12.127 palavras. Cópia congelada,
sem `.git`, sem remoto. Material em `material/`: `FONTE.md`, `FICHAS/` (44), `PDF/` e `BIO/`;
`SHA256.txt` com os hashes. `ler.py <pdf> <pagina>` lê uma página.

A rodada 1 deu `CORRIGIR_ANTES`. Esta rodada audita **só os quatro itens corrigidos** e a coerência
geral que a correção possa ter mexido. Não reabra o que já estava OK (I3, I4, I6, I7).

## O que foi corrigido

**I1 — datas de cargo alinhadas às fontes.**

- Darcy: o texto dizia «vice-governador do Rio de Janeiro (1983-1987)». Agora diz «vice-governador do
  Rio de Janeiro (1983-1986, no governo Leonel Brizola)».
- Florestan: o texto dizia «deputado federal constituinte (1987-1991)». Agora diz «deputado federal
  constituinte (1987-1988) e deputado federal por São Paulo (1987-1994)», como o CPDOC.
- Furtado, Maricato e Milton já coincidiam com as fontes.

**I2 — a edição de Freire alinhada.**

- O corpo citava `(FREIRE, 1974, cap. 2)` e a bibliografia dava a 17ª edição, de 1987. Agora as duas
  citações do corpo dizem `(FREIRE, 1987, cap. 2)`.
- A nota de método passou a dizer que Freire é citado pela **17ª edição brasileira, de 1987**.
- A entrada bibliográfica segue `17. ed. ... 1987 [1974]` (edição citada [primeira edição]).

**I5 — a frase do fecho.**

O texto dizia: «E o autor deste texto, que fecha com a análise contemporânea, é *O despertar de tudo*,
de David Graeber e David Wengrow.» Agora diz: «A obra que fecha o arco, anunciada na abertura deste
texto, é a última palavra que falta aqui: *O despertar de tudo*, de **David Graeber** e **David
Wengrow**. É com ela que este texto fecha.»

**I9 — as glosas.**

- «superexploração do trabalho» ganhou a glosa «isto é, pelo pagamento abaixo do valor da força de
  trabalho».
- «processos cismogênicos» segue com a glosa «isto é, da ideia de que os povos ditos selvagens
  escolheram ser como são».
- «horizonte de fuga» é explicado no fecho com «poder sobre pessoas exige fechar a saída».

## O que conferir

```
I1 = OK | PROBLEMA
I2 = OK | PROBLEMA
I5 = OK | PROBLEMA
I9 = OK | PROBLEMA
```

E depois: a bibliografia continua fechando nas duas direções (55 entradas; toda citação autor-ano tem
entrada; toda entrada é citada)? O encerramento ainda diz «cinquenta e cinco obras»? A correção do
Freire não abriu nenhuma citação sem entrada?

Ao final: **ACHADOS NOVOS**, **O QUE ESTA RODADA NAO PROVA**, e **VEREDITO** — `APTO_PARA_LEITURA` ou
`CORRIGIR_ANTES`. Se os quatro fecharem e não houver achado novo, o veredito é `APTO_PARA_LEITURA`.
