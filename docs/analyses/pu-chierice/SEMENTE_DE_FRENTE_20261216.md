---
schema: ACERVO_SEMENTE_DE_FRENTE
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Semente de frente — PU-CHIERICE: poliuretano vegetal de mamona como estudo de caso nacional (Chierice, IQSC-USP São Carlos, Kryptonite) — gaveta exclusiva em análise"
frente: PU-CHIERICE
gaveta: pu-chierice
responsavel_curadoria: Fabio F. Resck
data: 2026-12-16
assistencia_documental: "agente de IA, sujeito a revisao humana"
---

# Semente de frente — PU-CHIERICE

**Estado desta frente:** o pedido do soberano (16/12/2026) é que esta frente **não fique só como semente** — ela
deve **constar do ledger (`r4-claims`) e figurar como frente ABERTA, com material em curadoria pela R4**. O
pedido diz: *"Talvez uma gaveta exclusiva seja pertinente, dada a importância desse material. Vamos analisar isso
com calma."* — esta semente **abre a análise**, não decide a gaveta nova: a frente nasce com escopo proposto e a
decisão de gaveta exclusiva fica registrada como decisão em aberto do autor.

## O pedido do autor (16/12/2026)

- "Você verificou a gaveta do PU vegetal no acervo soberania do release 1? Poxa, nós temos muitas fichas lá de
  testes com bambu."
- "Temos aí um estudo de mercado da origem do PU vegetal, onde é produzido, a **criptonita** [Kryptonite], que foi
  batizada nos Estados Unidos, o uso na medicina. Temos um estudo maravilhoso do PU vegetal."
- "Talvez uma **gaveta exclusiva** seja pertinente, dada a importância desse material. Vamos analisar isso com
  calma."
- "Ele pode ser citado ainda na parte [adesivos] [questão da toxicidade], como foi feito já, mas o corpus permite
  um **estudo de caso bastante documentado** e é um produto de **origem nacional**, uma pesquisa 100% nacional,
  assim como o biodiesel. O professor Chierice diz que é um desperdício usar óleo de mamona para fazer biodiesel,
  sendo que a vocação dele está melhor aplicada no poliuretano."
- "ele é um **reprocessamento e incremento documental a partir de pesquisa externa**, que nós podemos buscar,
  inclusive nas referências desses artigos que nós já temos, locais que não estão custodiados ainda; essa custódia
  não foi feita no Drive, então nós temos que preparar esse material de custódia, re-extração, curadoria pelo
  motor, antes — porém, o registro."

## O que a gaveta existente já tem (medido, não é achado novo)

A gaveta `pu-vegetal` (41 arquivos na main) já é o dossiê de PU vegetal e tem duas frentes documentais:

- **PU-COMP-BIO-R1 (biomateriais e soberania tecnológica):** 12 fichas analíticas — Araujo 1992 (A01), Dontos 2005
  (A05), Frascino e Braile 2003 (A06), Saran 2011 (A07), Saran et al. 2014 (A08), Kubrusly et al. 2012 (A09),
  FDA 510(k) K091382 Kryptonite (A10), patente US 8,338,498 B2 (A12), Teixeira e Ramalho 1999 (B06), Teixeira,
  Kuramae e Ramalho 1999 (B07), Ignácio et al. 2002 (B08), Gurgel et al. 2011 (C01) — mais 2 documentos de
  corroboração (Yoshioka 2000; UNESP 1992). O estado da arte registra `BRAZIL_TO_KRYPTONITE_TECH_TRANSFER=NOT_DEMONSTRATED`.
- **Frente de materiais lignocelulósicos e construção civil:** 17 fichas, entre elas três diretamente com bambu
  (Barbirato 2022; Marinho 2013; Wei et al. 2022), além de `estado-da-arte.md`, `mapa-de-lacunas.md` e
  `agenda-de-pesquisa.md`.
- As fontes dessas fichas estão em `_privado/fontes-cientificas/set_5_PU-Vegetal_Complementar/` (PDFs A01–A12,
  B06–B08, C01) e `_privado/fontes-academicas/` (construção). **O que não está custodiado são as referências dos
  artigos que ainda não foram baixadas** — e o pedido é que isso seja feito (custódia + re-extração) antes de
  fichar.

## A pergunta que esta frente abre (e que a semente NÃO decide)

**Uma gaveta `pu-chierice` (exclusiva) deve existir, separada de `pu-vegetal`?** As opções, com o custo de cada:

1. **Gaveta exclusiva `docs/analyses/pu-chierice/**`** (opção em análise): reúne o estudo de caso nacional —
   Chierice, o IQSC-USP São Carlos, a linha Kryptonite, as raízes biomédicas, o mercado, a toxicidade (isocianato
   e a formulação). Custo: divide o corpus hoje em `pu-vegetal`; `pu-vegetal` tem escopo de `PU-COMP-BIO-R1` (o gate
   veria colisão se a gaveta fosse copiada para dentro de `docs/analyses/pu-vegetal/`).
2. **Adendo na gaveta `pu-vegetal`:** não cria gaveta; o incremento entra nas fichas e no estado da arte existentes
   (o que já é feito para os adesivos e a toxicidade).
3. **Gaveta exclusiva só para o estudo de caso** (o núcleo Chierice/USP/Kryptonite/mercado), deixando a camada
   de construção em `pu-vegetal` — a cisão de escopo.

A análise (prós, contras, o que muda de dono) é o primeiro produto desta frente; a **decisão é do soberano**.

## O plano de trabalho que o pedido fixa (protocolo R4, sem apressar)

1. **Registro no ledger `r4-claims`** + espelho `governanca/frentes/PU-CHIERICE.json` + `MANIFESTO.json`.
2. **Custódia**: levantar as referências dos artigos já fichados que **não estão custodiadas** (e a pesquisa
   externa que o autor autoriza), baixar o material, registrar hash, e **preparar a custódia no Drive** (a custódia
   não foi feita no Drive).
3. **Re-extração** das obras com marcador de página; **OCR** quando o PDF não tiver camada de texto.
4. **Fichas** (uma por obra), com citação literal e página, tabelas transcritas, `tipo_documental` e estado
   `em-revisao-documental`.
5. **Curadoria pelo motor (MTCC)** e rodada Teco antes de qualquer promoção.

## O que esta frente NÃO afirma

- Não reivindica a gaveta `pu-vegetal` para si (escopo de `PU-COMP-BIO-R1`).
- Não afirma que o PU de mamona do grupo de São Carlos "é" a Kryptonite: o estado da arte já registra
  `BRAZIL_TO_KRYPTONITE_TECH_TRANSFER=NOT_DEMONSTRATED`.
- Não afirma que o PU é inócuo nem que o catalisador da Imperveg é livre de isocianato (fala de engenheiro, sem
  publicação; ver `TRATAMENTOS-NATURAIS`, item 5 do D1).
- Não afirma o ineditismo da tese "biodiesel x PU" (a fala é do Prof. Chierice; a busca dirá se está publicada).
- Não cria gaveta nem muda escopo de outra frente sem o ato do soberano.

## Pendências declaradas

- A decisão "gaveta exclusiva ou adendo" é do soberano, com a análise desta frente.
- A custódia no Drive e a busca externa não foram feitas ainda.
- ~~O registro no ledger depende do ato do regedor (A9.6).~~ Registrado em 16/12/2026 (ver acima).


## Registro (mesmo ato, 16/12/2026)

- Ledger `r4-claims`: `frentes_abertas/PU-CHIERICE.json` — commit `09771852051e53342e281802dfe1a4aee268138f` (32 → 34 frentes).
- Espelho no acervo: `governanca/frentes/PU-CHIERICE.json` e entrada em `governanca/frentes/MANIFESTO.json` (derivação exata; `origem_commit` 09771852).
- Escopo: `docs/analyses/pu-chierice/**`; `_privado/governanca-operacional/extracoes/pu-chierice/**`.
- Estado no ledger: `ABERTA`.
