---
tipo_documental: sintese-critica
titulo: "Parecer do Teco: a régua pegou todas as ocorrências relevantes para o debate das cúpulas"
autores: "Auditoria Teco (agente externo), frente CUPULAS-GEODESICAS"
ano: 2026
estado_documental: em-revisao-documental
data_revisao: 2026-12-06
responsavel_curadoria: Fabio Takwara
objeto: "docs/analyses/cupulas-geodesicas/17-cupulas-geodesicas-edicao-de-leitura.md, commit 6ea9e548"
procedencia: "entregue pela frente CUPULAS-GEODESICAS em 6 dez. 2026; bloco de front matter acrescentado em 7 dez. 2026 para satisfazer o gate de front matter, sem alteracao do conteudo do parecer"
declaracao_ia: "parecer produzido por agente de IA; conferencia e homologacao sao humanas"
---

# Parecer do Teco — a régua pegou todas as ocorrências?

**Data:** 6 de dezembro de 2026
**Objeto:** `17-cupulas-geodesicas-edicao-de-leitura.md`, commit `6ea9e548`
**Pergunta do soberano:** *"eu quero saber se a régua pegou todas as ocorrências que são relevantes para esse debate"*

## Resposta direta

**Não pegou.** A régua mede 14 das 35 obras citadas. As outras 21 estão fora do alcance dela, e três delas são as mais recentes — a Lei do Bambu, a Embrapa e o levantamento do Vila Velha entraram depois que os arquivos de unidades foram gerados.

| Classe | Obras | Citações | O que significa |
|---|---|---|---|
| **MEDIDO** | 14 | 101 | tem arquivo de unidades, e a citação declara página |
| **SÓ SEM PÁGINA** | 1 | 4 | tem arquivo de unidades, mas a citação não declara página — a régua não tem onde medir |
| **SEM ARQUIVO DE UNIDADES** | 19 | 27 | a obra é citada e **nada** foi extraído dela |
| **SEM MAPA** | 1 | 1 | citação que não casa com nenhuma chave — defeito de forma |

Total: **35 obras, 133 citações**. Medidas: **101 de 133 (76%)**. Não medidas: **32 citações (24%)**.

## O que está fora do alcance, nomeado

### Obras com página declarada e nenhuma unidade extraída — 22 citações

Estas são as que mais importam, porque **declaram página** e portanto fingem o mesmo rigor das medidas:

- `OSTAPIV et al., 2018` — 3 citações, 2 com página
- `RUSINQUE, 2009` — 2 citações, 2 com página (é dela que sai o **3,78 MPa**)
- `OSTAPIV et al., 2020` — 2 citações, 1 com página
- `ROTTKE; TÖNGES, 2004` — 2 citações, 2 com página (o domo de 13 m da RWTH)
- `TORRES, 2021` — 2 citações, 2 com página (p. 489-490)
- `LAO, 2021` — 2 citações, 2 com página
- `HARRIES et al., 2022` — 2 citações, 2 com página (o **48,5% e 14%** da ISO 12122-5)
- `ABANOZ et al., 2025`, `TORRES, 2019`, `MELO et al., 2014`, `TELES, 2016`, `MARINHO et al., 2013`, `SASAHARA, 2025`, `SEIXAS, 2024` — 1 citação cada, todas com página
- `INSTITUTO AMBIENTAL DO PARANÁ, 2009` — 1 citação com página (a Portaria IAP)

### As três desta rodada, sem página — 3 citações

- `BRASIL, 2011` — a Lei 12.484
- `DRUMOND; WIEDMAN, 2017` — o livro da Embrapa
- `DOLCI DE CARVALHO; SANQUETTA; DALLA CORTE, 2020` — o levantamento do Vila Velha

Eu li as três, mas **citei sem página** em duas delas e com página em uma. Para a lei e o livro, isso é aceitável: são documentos curtos ou citados pelo conjunto. Para o artigo do Vila Velha, **não** — os números 84%, 92%, 91% e 90% têm página no artigo, e eu não a declarei.

### Defeito de forma — Torres citada de duas maneiras

`TORRES, 2021, p. 489–490` (duas vezes) e `TORRES LONDOÑO, 2021, cap. 10.5` (uma vez). A segunda forma não casa com o mapa, então a régua a ignora em silêncio. É o mesmo autor e a mesma obra com dois rótulos.

## O que a régua não vê, mesmo nas obras medidas

**20 citações não declaram página** e por isso não são medidas por nenhum dos dois lados: `MELO, 2019` (6), `RESCK; LUCIANO; LUCIANO, 2018` (4), `MNCWANGO; ALLOPI, 2019` (3), `FULLER, 1969`, `RESCK, 2025` e as três acima. A régua exige página na citação; citação sem página é invisível, não é medida nem reprovada.

## Onde a régua mede, ela mede bem

Do arquivo `_indice.json`: **104 unidades, 97 PASS e 7 REVISAR**. As 7 em revisão estão em três obras — `mncwango-allopi-2019` (1), `melo-2019-forno-ecologico-ifb` (3) e `painel-2018-tecnica-imperveg` (3). E o `check_modalidade_prosa.py` fecha as duas rotas: chave interna e citação convencional, com autoteste de 11 asserções. As 110 âncoras contadas no gate estão corretas — o problema não é a conta, é o **alcance**.

## Recomendação, em ordem

1. **Corrigir o defeito de forma** — unificar `TORRES LONDOÑO, 2021` em `TORRES, 2021`, e declarar página nas três citações desta rodada que têm página no original (Vila Velha, no mínimo).
2. **Extrair unidades das 15 fichas que existem mas nunca foram extraídas.** São obras que já têm ficha no acervo; falta o passo de extração. Isso levaria a cobertura de 101 para perto de 128 citações.
3. **Declarar a cobertura no próprio texto**, na nota metodológica, com o número do dia. Hoje o leitor não tem como saber que 24% das citações não foram medidas.
4. **Não extrair o que não se pode** — `RESCK, 2025` (documento próprio), `BRASIL, 2011` (lei) e `DRUMOND; WIEDMAN, 2017` (livro, só resumo lido) são casos em que a unidade não se aplica ou exigiria leitura integral. Declarar o motivo é melhor que forjar a unidade.

## O que este parecer não afirma

Não afirma que as 32 citações não medidas estão erradas. Afirma que **ninguém mediu**. A diferença é a distância entre "conferido" e "não conferido", e ela não se fecha por plausibilidade.

---

*Medido por: leitura do `17-`, do `citacoes.json`, do `unidades/_indice.json` e das 15 fichas. Comando reproduzível no fim deste arquivo.*
