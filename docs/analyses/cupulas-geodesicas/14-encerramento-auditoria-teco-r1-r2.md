---
schema: ACERVO_RELATORIO_AUDITORIA_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
titulo: "Encerramento da auditoria adversarial Teco R1→R2 — veredito, o que fechou e a limitação que fica"
auditado_r1: 28f739484c3cc39d331d604fc292b5402e73bfcb
auditado_r2: 87c7e369c1589dc8e3ebaee0b17b1ab5d5a0ab97
data_revisao: 2026-11-30
---

# Encerramento da auditoria adversarial — R1 reprovou, R2 fechou

**Auditor:** Teco = `CODEX_LUNA_MEDIUM` (`gpt-6-luna`, reasoning `medium`), via `codex exec`
**Sandbox:** `danger-full-access` sobre **clone limpo do remoto publicado** (não a árvore de trabalho)
**Objeto:** a peça de homologação (`homologacao.html`, 157.394 B) e o corpus da gaveta

| rodada | commit auditado | veredito | pontos abertos |
|---|---|---|---|
| **R1** (objeto completo) | `28f73948` | **NAO_APTO** | **3** |
| **R2** (delta) | `87c7e369` | **APTO** | **0** |

Registros: `PARECER_TECO-CUPULAS-R1.md` (5.176 chars) e `PARECER_TECO-CUPULAS-R2.md` (1.721 chars),
ao lado dos briefs. Os traces completos (169.663 e 31.942 chars) ficaram em
`~/.hermes/cache/scratch/teco-cupulas-r1/LOG.jsonl` e `.../teco-cupulas-r2a/LOG_FECHO.jsonl`.

---

## 1. O que a R1 reprovou, e não era redação

### P1 — o documento citava o commit em que **não** vive

O HTML dizia `commit f5bf6850`; o commit que o contém é `28f73948`. Não era digitação: o gerador
chamava `git rev-parse --short HEAD` **durante a geração**, então a peça sempre nomeia o commit
anterior — o defeito **se re-fabricava a cada regeneração**.

**Conserto no mecanismo:** o commit saiu do documento e o chip passou a declarar «peça derivada — o
commit se lê no git, não aqui». Regra que fica: **documento não cita o head em que vive.**

### P2 — a lacuna estrutural tinha endereço

O retrato declarava a estrutura ausente sem dizer que a literatura a cobre. A R1 levantou três
fontes que atacam exatamente a lacuna:

| fonte | o que cobre | DOI | situação |
|---|---|---|---|
| Guan, Virgin & Helm 2018, *Int. J. Solids and Structures* | pós-flambagem de treliça geodésica, **com ensaio** | `10.1016/j.ijsolstr.2018.07.022` | **não adquirida** |
| Pilarska & Maleska 2021, *Materials* 14(16):4493 | comportamento **sísmico** de domo geodésico | `10.3390/ma14164493` | **não adquirida** |
| Skejić et al. 2019, *Građevinar* 71(2):85–93 | **nó** de ligação pré-fabricada, **com ensaio** | `10.14256/JCE.2464.2018` | **não adquirida** |

Confirmei autor, veículo, ano e DOI das três antes de registrar. Elas entraram em
`09-retrato-do-corpus.md` §3.2 e em `recorte-do-eixo.json` →
`lacunas_estruturais_identificadas_teco_r1`, **com atribuição ao auditor**.

**O que muda no teor:** «a estrutura está ausente» valia sobre o corpus e **não vale sobre a
literatura**. A lacuna é de **aquisição**, não de inexistência — e enquanto não for adquirida, o
artigo não pode escrever que a literatura não cobre estrutura.

### P3 — a negativa era refutada pelo próprio corpus

O retrato escrevia: *«Nenhuma fonte do corpus mede a cúpula geodésica em escala real.»* **Falso.** A
ficha de **Minke** (p. 62) descreve uma cúpula geodésica de **bambu construída** — 20 m², 200 kg,
sustentando cobertura verde de **12 t = 60× o próprio peso**, no Building Research Laboratory (FEB).
É objeto em escala real com afirmação de carga, e **está na gaveta**.

**Causa raiz:** o retrato foi escrito na ordem 6; Minke entrou na ordem 7; **ninguém re-derivou o
retrato**. Não era erro de frase — era documento descrevendo um corpus que deixou de existir.

**O que sobrou de pé, e é o que se afirma agora:** nenhuma fonte do corpus submete a cúpula a
**ensaio estrutural** com protocolo e curva carga-deslocamento. A ficha de Minke não traz nem
protocolo nem curva. A negativa ficou estreita e verdadeira, com o texto anterior citado ao lado.

**Varredura da classe:** as 15 negativas abrangentes dos `.md` da gaveta foram revisadas. As demais se
sustentam — `07` (as duas fichas não são cúpula), `12` (sísmico de Kumamoto, específico), `09`
(zero medição térmica em campo, que Minke não contradiz). A tabela de cobertura §3.1 também estava
stale: ganhou Minke e uma quinta pergunta (estrutural).

---

## 2. O que a R2 mediu, e o que ela devolveu

A R2 auditou **só o delta** — 4 arquivos, 67 inserções, 11 remoções. Nada mais foi reaberto.

- **P1 fechado** — `rev-parse` só aparece como `--show-toplevel`; duas gerações deram o mesmo
  sha256 (`66025c7b…`) e batem com o HTML publicado.
- **P2 fechado** — as três fontes no JSON e no §3.2, atribuídas ao auditor, marcadas como não
  adquiridas; a formulação «lacuna de aquisição, não de inexistência» foi julgada compatível com a
  evidência.
- **P3 fechado** — negativa estreitada ao ensaio com protocolo e curva; correção cita a redação
  anterior; varredura sem outra negativa abrangente refutada.

**DEFEITO_DO_PEDIDO (da R2):** o meu comando de P1 buscava hex de 7–40 caracteres, que também pega
`sha256` de conteúdo. Ele aplicou a distinção do próprio brief em vez de acusar falso positivo — e
isso está registrado porque o defeito era do pedido, não do auditor.

---

## 3. A limitação conhecida — declarada uma vez, aqui

**O que o auditor NÃO pôde medir, e não é falha dele:**

1. **Se cada `texto_fonte` volta literalmente na página declarada do PDF.** A extração de texto e os
   PDFs não estão no clone: a extração está custodiada em
   `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/cupulas-geodesicas-extracao-20261130`
   (10 objetos, verificada em duas passadas). O auditor mediu o que o clone permite —
   **71/71** literais idênticos na passagem JSON→HTML e **11/11** na conversão do markdown.
2. **A contagem de `dome` nas 99 páginas do relatório EEFIT** contra o próprio PDF, pela mesma razão.
3. **Mérito científico das fontes primárias** — fora do escopo do brief, declarado.

A âncora contra a página foi feita **na curadoria**, unidade por unidade (três trechos do literal
contra a página declarada, na 2ª passada 70/71, com a última resolvida por `paginas_span`). Isso é
registro do executor, **não** cobertura de auditor. Quem for conferir a peça contra o PDF precisa
reabrir a custódia.

---

## 4. O que este encerramento NÃO faz

- **Não homologa conteúdo.** `APTO` aqui significa que a peça de homologação resistiu à rodada
  adversarial e descreve o corpus fielmente — não que as fichas estejam homologadas. Homologação
  ficha a ficha é **ato do soberano**.
- **Não autoriza merge.** Merge é decisão separada.
- **Não resolve o que é de outro dono:** Minke continua em fase curatorial na frente
  `bambu-estrutural`, e o caminho daquela ficha segue não informado; Ripper/LILD (4 lacunas P0),
  normas brasileiras e a versão de periódico de Faghih continuam em aquisição.
- **Não cobre commits posteriores a `87c7e369`.** Este documento e o parecer que ele registra
  descrevem aquele estado. O delta até o HEAD no momento da publicação está medido na seção 5.

---

## 5. Delta depois do parecer

O parecer é sobre `87c7e369`. Este documento é publicado **depois**, e o commit que o contém tem
outro sha. A prova de que o objeto auditado não mudou:

```
git diff --name-only 87c7e369...HEAD
```

Saída no ato da publicação: **`homologacao.html` não aparece no diff.** Os arquivos acrescentados são
este encerramento, os dois pareceres e os dois briefs, todos em `auditoria/`. O objeto auditado não
mudou — os bytes que ele leu são os bytes publicados.

---

## 6. Histórico das rodadas Teco nesta frente

| data | objeto | veredito | o que rendeu |
|---|---|---|---|
| 28/11 | 4 documentos + 2 binários recuperados | `REPLANEJAR` | códigos de endpoint +1 a partir de González-Avilés; `A03` nomeando duas obras |
| 30/11 (R1) | peça de homologação + corpus | `NAO_APTO` | commit em que não vive; lacuna estrutural com 3 fontes; negativa de escala real refutada por Minke |
| 30/11 (R2) | delta da correção | `APTO` | 3 de 3 fechados |
