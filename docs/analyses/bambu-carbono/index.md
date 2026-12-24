---
tipo_documental: indice
estado_documental: em-revisao-documental
responsavel_curadoria: Fabio Takwara
data_revisao: 2026-12-24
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
> *Advances in Bamboo Science*) e o **lote R4 do corpo** (19 fichas novas, achadas pela leitura do corpo das 249
> extrações — 44 fichas do acervo ao todo) estão em `fichas/`, todas `em-revisao-documental` — nada homologado.
> A conferência de custódia e a fila de busca externa seguem em `CONFERENCIA_BUSCA_EXTERNA_20261220.md`; o
> recorte pela leitura do corpo está em `RECORTE_BAMBU-CARBONO_R4.md`.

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
- [Edição de leitura — estado da arte em prosa](LEITURA_estado-da-arte-carbono.md) e o HTML derivado
  [`LEITURA_estado-da-arte-carbono.html`](LEITURA_estado-da-arte-carbono.html), gerados por
  [`gerar_leitura_carbono.py`](gerar_leitura_carbono.py): 52 fichas (48 obras científicas + 4 normas de
  certificação), 11 partes, referências com DOI. Todas as fichas em `em-revisao-documental`; nada homologado.
- [Texto para leitor leigo](LEITURA_carbono_para_leitor-leigo.md) e o HTML derivado
  [`LEITURA_carbono_para_leitor-leigo.html`](LEITURA_carbono_para_leitor-leigo.html): a mesma matéria sem as
  passagens de edição e de governança; gerado pelo mesmo script com o mesmo casco.

## Lote R4 — 25 fichas em leitura integral (20/12/2026)

- `fichas/` — 25 fichas `ficha-<ano>-<nº>.md`, uma por obra de carbono do recorte, em ficha R4 de leitura
  integral (§1 o que a obra é … §9 controle de revisão); manifesto em
  `LOTE_R4_20261220_LEITURA_INTEGRAL_MANIFESTO.json`; gerador em `registro/gerar_fichas_carbono_20261220.py`.
- Todas `em-revisao-documental`: 100 citações literais conferidas no marcador de página da extração e 706 achados
  do §4 com página. Revisão Codex/Teco e chancela humana pendentes — nada homologado.

## Lote R4 do corpo — 19 fichas novas (24/12/2026)

- [Recorte pela leitura do corpo — 254 PDFs](RECORTE_BAMBU-CARBONO_R4.md) e o JSON
  [`RECORTE_BAMBU-CARBONO_R4.json`](RECORTE_BAMBU-CARBONO_R4.json), gerados por
  [`registro/triagem_carbono_corpo_20261224.py`](registro/triagem_carbono_corpo_20261224.py): 25 do recorte R1
  + 23 candidatas do script (10 forte + 13 média) → 19 fichadas (10 fortes + 9 médias) e 4 descartadas na leitura + 201 fora
  + 5 PDFs sem extração custodiada.
- 19 fichas novas em `fichas/` (100009, 100012, 100005, 100054, 100055, 100067, 100173, 100205, 100253,
  100256, 100259, 100029, 100049, 100060, 100105, 100126, 100209, 100219, 100250), ficha R4 de leitura
  integral: 68 citações literais conferidas no marcador de página e 144 achados do §4 com página; manifesto em
  `LOTE_R4_20261224_CORPO_MANIFESTO.json`. Todas `em-revisao-documental`; 4 obras triadas e sem ficha
  (100024, 100032, 100047, 100063) ficam registradas no recorte para a próxima rodada.

## Fontes externas custodiadas — 4 fichas (20/12/2026)

- 4 fichas das fontes do Caderno 6 achadas na busca externa e custodiadas em local e Drive em 20/12/2026:
  [Chambers 2025](fichas/ficha-chambers-2025-bamboo-to-biochar.md),
  [Matarru & Shin 2025](fichas/ficha-matarru-shin-2025-biochar-emissoes-negativas.md),
  [Rodrigues 2023](fichas/ficha-rodrigues-2023-qualidade-biochar-rendimento-pirolise.md),
  [EBC v10.4E (2024)](fichas/ficha-ebc-2024-guidelines-biochar-v10-4e.md); todas `em-revisao-documental`.

## Certificações — 4 fichas (24/12/2026)

- [Verra VM0044 v1.2 (2025) — biochar](fichas/ficha-verra-2025-vm0044-biochar-v1-2.md)
- [Verra VM0047 v1.1 (2025) — ARR, com bambu nomeado](fichas/ficha-verra-2025-vm0047-arr-v1-1.md)
- [Gold Standard PARC M400-16 v1.0 (2026) — biochar](fichas/ficha-goldstandard-2026-parc-m400-16-v1-0.md)
- [Puro.earth Biochar Edition 2025 v2 (2025)](fichas/ficha-puro-2025-biochar-edition-2025-v2.md)

Custódia em `_privado/fontes-documentais/bambu-carbono-certificacoes-20261224/` e extração em
`_privado/governanca-operacional/extracoes/bambu-carbono-certificacoes-20261224/` (`MANIFESTO_SHA256.txt`).
Busca externa de 24/12/2026; as fichas leem os documentos direto.

## O que a gaveta NÃO contém ainda

- **Reprocessamento das fichas herdadas** de outras gavetas (por ora, link).

## Onde mora o carbono do acervo fora desta gaveta

- **Caderno 6 autoral** — `docs/analyses/visao-do-autor/caderno-06-biochar-pirolise-uso-cascata.md` («Biochar de
  biomassa e uso em cascata do bambu: solo, carbono, energia e coprodutos», Zenodo `10.5281/zenodo.21515443`).
  **Não entra na bibliografia desta gaveta** nem nas suas fichas: caderno autoral produzido pela R2/R3, ainda sem
  crivo da R4; quando o corpus da frente estiver finalizado, o Caderno 6 passa por revisão própria. Sua bibliografia
  serve só como orientação de busca (ver `CONFERENCIA_BUSCA_EXTERNA_20261220.md`, nota de escopo).
- Fichas de outras gavetas que tocam o tema (não migram por vizinhança; entram por link): `bambu-estrutural`
  (`mendonca-2018` cinzas), `bioeconomia-amazonica` (`martins-2004`), `reforma-agraria-agrofloresta`
  (`tome-acu-brancher-2010`).
