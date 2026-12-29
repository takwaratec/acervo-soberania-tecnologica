---
schema: ACERVO_RECONCILIACAO_HOMOLOGACAO
gaveta: pu-vegetal
frente: PU-VEGETAL
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
data_revisao: 2026-12-29
responsavel_curadoria: "Fabio Takwara"
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "reconciliacao nominal terminal dos 45 objetos citados, sintese canonica v6 e instrumentos da gaveta PU-VEGETAL no PR #571 apos saneamento B01-B03 (issuecomment-8194094587); sem homologacao unilateral"
titulo: "Reconciliação nominal de homologação documental — PU-VEGETAL — R4 Terminal (29/12/2026)"
versao: 4
---

# Reconciliação nominal de homologação documental — PU-VEGETAL (R4 Terminal, 29/12/2026)

Este instrumento reconcilia nominativamente todos os arquivos Markdown da gaveta `docs/analyses/pu-vegetal/` após o despacho soberano `GOAL=PR571_PU_VEGETAL_SANEAMENTO_FINAL_HOMOLOGACAO_R4` (`issuecomment-8194094587`, complementar ao parecer residual `issuecomment-8193706354` sobre `HEAD_AUDITADO=d4a819c7600ed8f4f94b40fd4c29c17c93570f44`).

**Cadeia de versões e princípio de honestidade documental (R4):**
- **R3 (`d1c62d18`):** saneamento B01–B08 da síntese e 8 fichas; promoveu unilateralmente 35 fichas sem ato integral (revogado em R4).
- **R4 reconciliação (`d4a819c7`):** correções cirúrgicas Kubrusly/Poliquil, FDA L124, Melo L21 e síntese v6 (`df70a076138e`); reversão de `estado_documental` dos 35 itens para `em-revisao-documental`.
- **R4 terminal (presente commit):** saneamento integral de **B01** (remoção dos campos contraditórios `homologado_por` e `parecer` nos 35 arquivos marcados `M`), **B02** (contenção estatística nas 5 fichas: `cazella-2022`, `kubrusly-et-al-2012`, `saran-et-al-2014`, `vianna-1997`, `zaia-et-al-2015`) e **B03** (revisão de `patente-us-8338498-kryptonite.md` L96, L113–117, L126, L140). A síntese canônica v6 (`LEITURA_estado-da-arte-pu-vegetal.md`, `df70a076138e`) e seu espelho determinístico (`estado-da-arte.md`, `242ae9edb85a`, corpo idêntico `e12be07c14f2`) não apresentaram remissões afetadas por B01–B03 e permanecem intactos byte a byte.
- **Zero homologação unilateral:** os 43 objetos auditados na matriz complementar de `issuecomment-8194094587` e a síntese v6 permanecem em `em-revisao-documental` até a conferência pontual do delta B01–B03 pela Editoria Geral e o ato soberano de homologação de Fabio Takwara.
- **Retificação de competência (Fabio Takwara):** `ZENODO=EXCLUSIVO_HERMES_ORCID_ZENODO_R1_PR572`; `DESTINACAO_EDITORIAL=ALMANAKÊ_VOLUME_1_DEZEMBRO_2026_APOS_HOMOLOGACAO`; `STOP=ANTES_DE_MERGE_PUBLICACAO_WEB_DEPLOY_ZENODO`.

---

## 1. Saldo nominal reconciliado (45 objetos citados, separados da síntese e dos instrumentos)

| Universo / Classe documental | Homologados (`homologado-documentalmente`) | Em revisão (`em-revisao-documental`) | Total | Situação efetiva pós-B01–B03 |
|---|---:|---:|---:|---|
| **A. Fichas científicas e acadêmicas citadas (universo de 40)** | **2** | **38** | **40** | 2 homologações legítimas preservadas byte a byte (`napolitano-2024`, `jose-beraldo-2010`); 38 auditadas em `8194094587` (33 `C`/`C+M` + 5 `R`/`R+M` saneadas em B01/B02) |
| **B. Fontes não científicas citadas (universo de 5)** | **0** | **5** | **5** | 5 auditadas em `8194094587` (4 `C`/`C+M` + 1 `R+M` saneada em B01/B03: `patente-us-8338498-kryptonite.md`) |
| **Subtotal — Universo dos 45 objetos citados (A + B)** | **2** | **43** | **45** | 37 `C`/`C+M` (sem ressalva de conteúdo) + 6 `R`/`R+M` (saneadas em B02/B03); 35/35 metadados `M` neutralizados (B01); aguardam conferência pontual do delta e gate soberano |
| **C. Síntese canônica única v6 + espelho determinístico** *(fora dos 45)* | **0** | **2** | **2** | `LEITURA_estado-da-arte-pu-vegetal.md` (`df70a076138e`) e `estado-da-arte.md` (`242ae9edb85a`, corpo idêntico `e12be07c14f2`); inalteradas neste commit; aguardam gate soberano |
| **D. Fichas comerciais/rótulos não citadas (lote Boomes)** *(fora dos 45)* | 0 | 3 | 3 | Não são condição para a síntese |
| **E. Instrumentos, índice, mapas, agenda, Art. 11.9 e pacote Sol** *(fora dos 45)* | 0 | 18 | 18 | Incluindo `index.md` e este registro (`versao: 4`) |
| **F. Pareceres da auditoria interna Teco** *(fora dos 45)* | 0 | 3 | 3 | `auditoria_interna_teco/{BRIEF,PARECER,PARECER_PU-VEGETAL_R1}.md` (sem frontmatter) |
| **Total geral de arquivos `.md` na gaveta** | **2** | **69** | **71** | 68 `.md` com frontmatter validado (`--strict`: 0 erros) + 3 em `auditoria_interna_teco/` |

**Artefatos HTML históricos (intactos byte a byte):** `LEITURA_estado-da-arte-pu-vegetal.html` e `PACOTE_PU_VEGETAL_HTML.html` não foram gerados nem modificados.

---

## 2. Objetos preservados byte a byte como `homologado-documentalmente` (2 de 45)

| # | Arquivo | Classe documental | Selo SHA-256 (12) | Parecer / Ato aplicável | Estado efetivo |
|---:|---|---|---|---|---|
| 1 | `napolitano-2024-paineis-sanduiche-bambu-pu-mamona-umidade.md` | `ficha-cientifica` | `a200913ab0cb` | Teco `PARECER_PU-VEGETAL_R1.md` + `PARECER.md`; atos PR #571 (`8174470480`, `8174781070`, `8188808246`, `8189723429`, `8194094587`) | `homologado-documentalmente` |
| 2 | `jose-beraldo-2010-bambusa-vulgaris-pu-ricino.md` | `ficha-cientifica` | `236dc3b7adef` | Teco `PARECER.md`; atos PR #571 (`8174470480`, `8174781070`, `8189723429`, `8194094587`) | `homologado-documentalmente` |

---

## 3. Matriz nominal dos 43 objetos auditados (`issuecomment-8194094587`) pós-saneamento B01–B03

| Nº | Arquivo | Classe documental | Novo selo SHA-256 (12) | Matriz `8194094587` | Ação neste commit (B01–B03) | Estado atual | Condição para homologação |
|---:|---|---|---|---|---|---|---|
| 1 | `araujo-1992-pu-oleoquimicos.md` | `ficha-academica` | `d9d6812ce734` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 2 | `barbirato-2022-osb-bambu-pu.md` | `ficha-cientifica` | `417704c78cac` | `C` | Inalterada (delta R3 já conferido) | `em-revisao-documental` | Elegível mediante gate soberano |
| 3 | `bertolini-2011-paineis-pinus-ccb-pu-mamona.md` | `ficha-academica` | `96c90fcea24d` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 4 | `bertolini-et-al-2014-paineis-pinus-cca-pu-mamona.md` | `ficha-cientifica` | `3c353fdc09e5` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 5 | `cangemi-santos-claro-neto-2010-revolucao-verde-mamona.md` | `ficha-cientifica` | `6ca707660eda` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 6 | `carvalho-2023-paineis-casca-mamona-pu.md` | `ficha-academica` | `751ede81e36e` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 7 | `cazella-2022-paineis-pinus-pet-pu.md` | `ficha-academica` | `9d690b662326` | `R+M` | B01 (metadados) + B02 (L81: desempenho próximo) | `em-revisao-documental` | Conferência pontual B01/B02 + gate soberano |
| 8 | `chen-tai-2018-castor-oil-polyurethane-bamboo-charcoal.md` | `ficha-cientifica` | `2f7851560a8e` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 9 | `ciencia-florestal-2026-revestimento-pu-mamona-osb.md` | `ficha-cientifica` | `63010e1074e2` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 10 | `costa-2022-propriedades-eletricas-pu-mamona.md` | `ficha-academica` | `c689edc480b2` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 11 | `dias-2024-absorcao-fibras-compostos.md` | `ficha-academica` | `b9b28bb02cbd` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 12 | `dontos-2005-fio-lifting-biologico.md` | `ficha-academica` | `23228eb88016` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 13 | `ficha-pibit-lucas-aciole-painel-acustico.md` | `ficha-cientifica` | `f265745a766c` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 14 | `frascino-braile-2003-cranioplastia.md` | `ficha-cientifica` | `1de2ad4a42de` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 15 | `gurgel-et-al-2011-orbital-reconstruction.md` | `ficha-cientifica` | `d69b5112c31c` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 16 | `ignacio-et-al-2002-falha-ossea-caes.md` | `ficha-cientifica` | `a37177998c10` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 17 | `kamaruddin-et-al-2022-tratamento-alcalino-capim-limao.md` | `ficha-cientifica` | `2e20034414a5` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 18 | `kubrusly-et-al-2012-coracoes-artificiais.md` | `ficha-cientifica` | `8252c207fe81` | `R` | B02 (L153: reduz variabilidade, sem eliminar viés/poder) | `em-revisao-documental` | Conferência pontual B02 + gate soberano |
| 19 | `leithold-2015-biodegradacao-bioespumas.md` | `ficha-academica` | `51c915ceae8c` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 20 | `lopes-2020-composto-bagaco-cana.md` | `ficha-cientifica` | `da448ef2f82d` | `C` | Inalterada (higiene R3 já conferida) | `em-revisao-documental` | Elegível mediante gate soberano |
| 21 | `lopes-2020-osb-residuos-bambu.md` | `ficha-cientifica` | `0726a63fa3c1` | `C` | Inalterada (higiene R3 já conferida) | `em-revisao-documental` | Elegível mediante gate soberano |
| 22 | `marinho-pu-mamona-bambu-polimeros.md` | `ficha-cientifica` | `7e8725bb91a5` | `C` | Inalterada (delta R3 já conferido) | `em-revisao-documental` | Elegível mediante gate soberano |
| 23 | `medeiros-2023-compositos-pu-quitosana.md` | `ficha-cientifica` | `f28593f2be79` | `C` | Inalterada (delta R3 já conferido) | `em-revisao-documental` | Elegível mediante gate soberano |
| 24 | `melo-2023-composto-reparo-madeira.md` | `ficha-cientifica` | `bb6ac17f6bec` | `C` | Inalterada (delta R3/R4 já conferido) | `em-revisao-documental` | Elegível mediante gate soberano |
| 25 | `mohd-radzi-ali-et-al-2026-bamboo-fibre-polyurethane-foam.md` | `ficha-cientifica` | `5b982c590825` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 26 | `naccache-tratamentos-bambu-concreto.md` | `ficha-cientifica` | `909694ca95f1` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 27 | `oliveira-2019-paineis-eucalipto-couro-pu.md` | `ficha-cientifica` | `a6d1f5953195` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 28 | `rocha-et-al-2013-pu-mamona-materiais-energeticos.md` | `ficha-cientifica` | `4499541dbf42` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 29 | `saran-2011-osteogenese.md` | `ficha-academica` | `814827053dea` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 30 | `saran-et-al-2014-mmp2.md` | `ficha-cientifica` | `c3bf34fcfbac` | `R+M` | B01 (metadados) + B02 (L147: ausência de diferença significativa) | `em-revisao-documental` | Conferência pontual B01/B02 + gate soberano |
| 31 | `silva-1996-resina-pu-mamona-construcao.md` | `ficha-academica` | `a6b42ec1fd93` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 32 | `silvaneto-2026-paineis-pinus-pet-pu.md` | `ficha-cientifica` | `e277e7d8d212` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 33 | `teixeira-kuramae-ramalho-1999-mandibula-sem-caco3.md` | `ficha-cientifica` | `097e709a8349` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 34 | `teixeira-ramalho-1999-mandibula-caco3.md` | `ficha-cientifica` | `31eaa4045a10` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 35 | `usp-2025-bambu-laminado-colado-pu-mamona.md` | `ficha-academica` | `9b2169e3c4d1` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 36 | `vianna-1997-pu-mamona-tracao.md` | `ficha-cientifica` | `d4fd1a4b398f` | `R+M` | B01 (metadados) + B02 (L36–37: sem teste formal de equivalência) | `em-revisao-documental` | Conferência pontual B01/B02 + gate soberano |
| 37 | `wei-et-al-2022-tubos-bambu-espuma-pu.md` | `ficha-cientifica` | `fb79b091fd03` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível após conferência pontual B01 + gate soberano |
| 38 | `zaia-et-al-2015-paineis-particulas-bambu-pu-mamona.md` | `ficha-cientifica` | `d1b2ff1f0a3a` | `R+M` | B01 (metadados) + B02 (L31, L81: Tukey ≠ equivalência formal) | `em-revisao-documental` | Conferência pontual B01/B02 + gate soberano |
| 39 | `certificado-ul94-imperveg-2010.md` | `laudo-ou-certificado-de-ensaio` | `75778cc42d5b` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível na classe própria após B01 + gate soberano |
| 40 | `fda-k091382-kryptonite.md` | `documento-institucional` | `bf2214532d8e` | `C` | Inalterada (delta R3/R4 já conferido) | `em-revisao-documental` | Elegível na classe própria mediante gate soberano |
| 41 | `ficha-tecnica-imperveg-ug132a.md` | `ficha-tecnica-de-produto` | `522a4ecb5d32` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível na classe própria após B01 + gate soberano |
| 42 | `ficha-tecnica-mamonex-rd70.md` | `ficha-tecnica-de-produto` | `bc0a117cd7eb` | `C+M` | B01 (metadados) | `em-revisao-documental` | Elegível na classe própria após B01 + gate soberano |
| 43 | `patente-us-8338498-kryptonite.md` | `documento-de-patente` | `8d3f30d1f898` | `R+M` | B01 (metadados) + B03 (L96, L113–117, L126, L140: exemplos/Shore D/claims) | `em-revisao-documental` | Conferência pontual B01/B03 + gate soberano |
