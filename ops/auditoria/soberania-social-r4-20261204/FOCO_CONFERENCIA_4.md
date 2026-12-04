# CONFERÊNCIA 4 — o reancoramento dos 5 blocos estatísticos

Rodada 3 fechou `FURO_8 = PARCIAL` com uma frase sua, que eu aceitei como critério: *«A prova dessas citações
continua incompleta»*. O soberano autorizou a rodada editorial. **As 45 citações fora do extrato foram
reancoradas.** Esta rodada audita isso, e é a última antes do merge.

Antes: `python3 conferir_pacote.py` (esperado `rc=0`). Se divergir, o resto não vale.

## O que a ficha afirma hoje

`material/PUBLICADO_furtado-1959-formacao-economica-do-brasil.md`:

- `regime_de_custodia: pagina-de-original` (era `custodia-parcial`)
- `linhas_nao_custodiadas`, `citacoes_fora_da_custodia`, `marcas_dagger` — **removidos**
- **zero `†`** no corpo
- `material/SAIDA_N1_CANONICA.txt` → `rc=0`, `PASS`

## O que eu afirmo que fiz, e o que você tem de me derrubar se for falso

1. **As 45 citações que apontavam para fora de l.9170 deixaram de existir.** Não foram escondidas: foram
   trocadas pela linha onde o número/cláusula está no extrato. Verifique com
   `python3 -c` ou lendo o `PUBLICADO_`: não deve haver nenhum `l. N` com N > 9170.
2. **Os 5 blocos estatísticos foram reancorados pelo próprio número**, não por estimativa. A tabela está no
   `ACATAMENTO.md` (seção «Reancoramento final»). As 11 linhas conferidas:

   | cláusula | linha | número que prova |
   |---|---|---|
   | taxas 1920–57 | 8828–8835 | 4,5 em 8830; 5,3 em 8834 |
   | per capita por período | 9085–9089 | 2,5 / 0,3 / 0,7 / 2,8 / 1,6 em 9088 |
   | concentração industrial | 8938–8956 | 29,1 em 8938; 34,9 em 8940; 12,9 em 8945 |
   | SP × Nordeste 1955 | 8951–8956 | 10.330.000 em 8952; 20.100.000 em 8954 |
   | SP × Minas × RS | 9137–9139 | 2,1 em 9137 |
   | projeção 620 / 225 mi | 9073–9082 | 620 em 9075; 225 em 9079 |
   | Argentina | 9097–9105 | 5,1 em 9098; 0,5 em 9103 |
   | PNB 673 bi | 9110–9112 | 673 em 9110; 60 bi em 9112 |
   | cabotagem | 9122–9125 | «quatro vezes» em 9123 |
   | 230 dólares per capita | 9164–9166 | 230 em 9165 |
   | nota das 170 milhões | 9167–9170 | 170 em 9169 |

3. **A citação é da faixa quando o número está no miolo dela.** Onde a ficha cita `l. 8951–8956`, o número
   10.330.000 está em 8952 e 20.100.000 em 8954 — dentro da faixa, não na ponta. Isso é citação correta.
4. **O regime voltou a `pagina-de-original`** porque não há mais dispensa: o instrumento devolve `PASS`/`rc=0`,
   não `PARTIAL`/`rc=2`.

## As três perguntas desta rodada

**(A) O reancoramento é real, ou eu apenas troquei números por números plausíveis?** A prova que você tem é o
extrato `material/FURTADO-1959.json` — se ele não estiver no pacote, diga e eu passo a considerar o achado como
`NAO_VERIFICAVEL` por falta de material, não por ausência de prova. **Confira, na amostra que você escolher,
que a linha citada contém o número/cláusula que a ficha afirma.**

**(B) Algum número da ficha NÃO está na linha para onde a citação aponta?** Este é o furo que me importa. Um
número trocado por linha vizinha passa pelo portão — o portão confere existência e trecho literal, não aritmética
de afirmação. Se você achar um, é falha minha e o regime não pode ser `pagina-de-original`.

**(C) O `ACATAMENTO.md` descreve o que foi feito, sem exagero?** Você já me pegou três vezes declarando mais do
que o código entregue fazia. A seção «Reancoramento final» é a mais nova — leia contra o `PUBLICADO_`.

## O que eu NÃO afirmo

- Não afirmo que toda citação foi conferida por mim à mão: foram as 1.351 citações de linha do portão, mais as
  das 11 faixas acima conferidas número a número, fora do instrumento.
- Não afirmo que o `PASS` significa «toda citação conferida». Significa: toda linha citada existe no extrato, e
  não há linha dispensada por declaração. A correspondência de trecho literal é **aviso**, com o falso positivo
  conhecido declarado no código.
- Não afirmo que a canonicidade do Rousseau 1762 e do IPEA foi reproduzida por você — os extratos não estão no
  pacote, e isso segue declarado como limite.

## Resposta

```
(A) REANCORAMENTO = CONFIRMADO | PARCIAL | NAO_VERIFICAVEL
(B) NUMERO_FORA_DA_LINHA = <n achados; liste ficha:linha:afirmacao>
(C) ACATAMENTO_HONESTO = SIM | NAO | PARCIAL
VEREDITO_CONFERENCIA_4 = PASS | PARTIAL | FAIL
ACHADOS_NOVOS = <n>
```

Se `(B)` > 0, o veredito é `FAIL` e o merge não deve acontecer. Se `(A)` for `NAO_VERIFICAVEL` por falta de
material no pacote, diga isso na primeira linha — é responsabilidade minha, não sua.
