---
schema: ACERVO_ACATAMENTO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Acatamento da rodada R5 — Teco sobre 7e53aa47: o percentual do solo era procurado, não conferido"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
alvo_auditado: "7e53aa47f64870d61bf9bfcef0cbd055684e80a2"
veredito_do_auditor: NAO_APTO
pontos_abertos_declarados: 1
data: 2026-12-10
---

# Acatamento — Teco R5

## O achado: cálculo sem conferência no caso do solo

**Acatado.** No caso do arsênio no solo, o script calculava o percentual e depois **só procurava a string `54%`** no parágrafo. O auditor provou o furo na prática: trocou a premissa de 46,3 para 30 mg/kg, o cálculo passou a dar 0,0%, o script imprimiu `0.0%` e **saiu com código 0 dizendo consistência OK**. Exatamente o defeito que o cabeçalho prometia não existir — "o cálculo muda com a premissa, e o resultado muda, ou o script cai".

**Correção:** o percentual do texto passou a ser **extraído e comparado numericamente** com o recalculado, com tolerância de ~1% (ou 0,6 ponto percentual). O caso do solo deixou de ser presença de string e passou a ser conferência de valor.

**Provado contra mutação:** trocar 46,3 por 30 mg/kg derruba o verificador — `lido: 30,0 e 30,0 mg/kg -> 0,0% | no texto: [54.0]` — e o script sai com código 1.

## O que foi confirmado nesta rodada

- **Premissas lidas do texto:** sim, o auditor confirmou que o script agora extrai concentração, limite, piscina e balde do próprio documento.
- **Tolerância adequada:** o auditor mediu 1,1% efetivo, aceitou 118.900 → "119 mil" como arredondamento de redação (0,084%), e declarou que 1% de 118.900 litros (1.189 L) não muda a tese, que usa o volume como ordem de grandeza. **Tolerância mantida**, com essa justificativa registrada.
- **Cabeçalho:** deixou de conferir com o código no caso do solo, e é o defeito que este acatamento corrige. A regra que fica: **cabeçalho de instrumento é afirmação testável, e cada afirmação dele precisa de um caso de mutação que a derrube.**

## Progressão das cinco rodadas, e por que ela indica fechamento

| Rodada | Achado | Profundidade |
|---|---|---|
| R1 | conta da piscina errada por mil, negativa falsa, gate cego | texto e mecanismo |
| R2 | 22.500 L no cobre, subdeclaração do Rusch, régua do arsênio | texto |
| R3 | volume final ≠ água acrescentada; verificador parcial | redação e método |
| R4 | premissas codificadas, não lidas | instrumento |
| R5 | percentual do solo procurado, não conferido | instrumento, caso único |

A cada rodada o achado ficou mais raso e mais local. Isso é o sinal que a prática registra: o documento está fechando, e o que resta são limites de instrumento, que se declaram em vez de se consertarem.

## O que continua aberto

- **NBR 16143:2024** pelo resumo público.
- **PN Ibama 151/1997** não obtida por acesso automatizado (403 no oficial, 503 no SNIF).
- **Varredura integral dos 92 objetos do Drive** não feita.
- **Nenhum ensaio de creosoto em bambu** no corpus.
- **Verificador de contas:** verificação parcial — não audita fonte, e o furo do "20 dias" continua (vocabulário não distingue número repetido de número inventado).
- **Nenhuma ficha homologada.**

## Estado

`em-revisao-documental`, `homologacao_automatica: false`. Não homologa, não autoriza merge.
