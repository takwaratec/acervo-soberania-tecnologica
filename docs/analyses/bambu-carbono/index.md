---
tipo_documental: indice
estado_documental: em-revisao-documental
responsavel_curadoria: Fabio Takwara
data_revisao: 2026-12-20
gaveta: bambu-carbono
frente: BAMBU-CARBONO
---

# Bambu, carbono — do estoque ao produto

Gaveta da frente `BAMBU-CARBONO`, aberta no ledger R4 em 20 de dezembro de 2026 por ato do soberano:
**«Merge da 440, abra frente carbono, verificando o material da R2, da R3, que é herdada do release 1. Lá nós
temos um levantamento de carbono sim.»** No mesmo dia, o soberano decidiu que a frente `BAMBU-SCIENCE` não deve
existir no mapa: o acervo *Advances in Bamboo Science* (254 PDFs) é **fonte** de material das gavetas temáticas,
não frente própria.

> **Estado.** Gaveta aberta em 20/12/2026; o **lote R4 inicial** (25 fichas das obras de carbono do acervo
> *Advances in Bamboo Science*) está em `fichas/`, todas `em-revisao-documental` — nada homologado. A conferência
> de custódia e a fila de busca externa seguem em `CONFERENCIA_BUSCA_EXTERNA_20261220.md`.

## Objeto

O carbono do bambu, do estoque ao produto. A gaveta cataloga o que foi medido sobre:

1. **Estoque e sequestro** — biomassa aérea e subterrânea, carbono do solo, equações alométricas, inventário e
   estimativa de estoque em floresta, plantação e área não florestal; MRV e crédito de carbono (política pública).
2. **Produtos de carbono e materiais** — carvão, briquetes, pellets densificados e materiais carbonosos derivados;
   transferência de carbono entre etapas de produção.
3. **Biochar** — pirólise, rendimento, qualidade, estabilidade, uso em solo, adsorção e remediação.
4. **Cinza, carvão e carvão ativado** — cinza de bambu, carvão de bambu, carvão ativado e suas aplicações.

## Fronteira declarada

Fica aqui: o que vira carbono, e o que se mede sobre o carbono do bambu — estoque, sequestro, produto, biochar,
materiais carbonosos, cinza, carvão e carvão ativado.

Não fica aqui: o que **queima para gerar calor** (forno, fogão, microreator — a gaveta
`bambu-alimentacao-e-outros-usos`, Onda 5); o **carvão produzido no forno** é desta gaveta, o forno daquela; a
**polpa e a celulose** ficam fora; o **dano** de ataque biológico é de `bambu-fitossanidade`; o **desempenho**
estrutural do colmo é de `bambu-estrutural`; o **líquido pirolenhoso** e os tratamentos por biocida são das gavetas
de tratamento. Quando uma fonte servir a dois objetos, a ficha mora em uma só e o outro entra por link.

## O que a gaveta contém nesta data

- [Conferência de custódia e busca externa — 20/12/2026](CONFERENCIA_BUSCA_EXTERNA_20261220.md): o que a
  bibliografia do Caderno 6 indica, o que já está na base local, o que está no Drive e o que falta; a triagem das
  254 obras do acervo *Advances in Bamboo Science* por sublinha; e a fila de busca externa.
- [Recorte do corpus candidato — `RECORTE_BAMBU-CARBONO_R1.json`](RECORTE_BAMBU-CARBONO_R1.json): saída medida do
  script de triagem, uma linha por obra (título, DOI, sublinha).
- [Gerador do recorte](registro/triagem_carbono_20261220.py): script versionado que produziu o JSON.

## Lote R4 inicial — 25 fichas (20/12/2026)

- `fichas/` — 25 fichas `ficha-<ano>-<nº>.md`, uma por obra de carbono do recorte; manifesto em
  `LOTE_R4_20261220_MANIFESTO.json`; gerador em `registro/gerar_fichas_carbono_20261220.py`.
- Todas `em-revisao-documental`: ficha inicial de cobertura, com a citação literal do resumo conferida na p. 1 da
  extração custodiada (25/25) e os valores e páginas de resultados apontados no PDF. Não são leitura integral
  para citação textual extensa.

## O que a gaveta NÃO contém ainda

- **Fichas de fontes externas** (as 4 da fila de busca não custodiadas).
- **Reprocessamento das fichas herdadas** de outras gavetas (por ora, link).
- **Custódia de fonte nova no Drive**.

## Onde mora o carbono do acervo fora desta gaveta

- **Caderno 6 autoral** — `docs/analyses/visao-do-autor/caderno-06-biochar-pirolise-uso-cascata.md` («Biochar de
  biomassa e uso em cascata do bambu: solo, carbono, energia e coprodutos», Zenodo `10.5281/zenodo.21515443`).
  **Não entra na bibliografia desta gaveta** nem nas suas fichas: caderno autoral produzido pela R2/R3, ainda sem
  crivo da R4; quando o corpus da frente estiver finalizado, o Caderno 6 passa por revisão própria. Sua bibliografia
  serve só como orientação de busca (ver `CONFERENCIA_BUSCA_EXTERNA_20261220.md`, nota de escopo).
- Fichas de outras gavetas que tocam o tema (não migram por vizinhança; entram por link): `bambu-estrutural`
  (`mendonca-2018` cinzas), `bioeconomia-amazonica` (`martins-2004`), `reforma-agraria-agrofloresta`
  (`tome-acu-brancher-2010`).
