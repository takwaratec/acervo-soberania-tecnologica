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
declaracao_ia: "reconciliacao nominal auditavel dos 45 objetos citados, sintese canonica e instrumentos da gaveta PU-VEGETAL no PR #571 (despacho R4); reverte promocoes unilaterais sem ato de homologacao integral e nao realiza autoauditoria"
titulo: "Reconciliação nominal de homologação documental — PU-VEGETAL — R4 (29/12/2026)"
versao: 3
---

# Reconciliação nominal de homologação documental — PU-VEGETAL (R4, 29/12/2026)

Este instrumento reconcilia nominativamente todos os arquivos Markdown da gaveta `docs/analyses/pu-vegetal/` após o despacho soberano `GOAL=PR571_PU_VEGETAL_FECHAMENTO_RESIDUAL_RECONCILIACAO_R4` (`issuecomment-8189723429`), sobre `HEAD_AUDITADO=d1c62d18dc17e7faa27703c3fa5cca3f7ccdbdb0`.

**Princípio de honestidade documental (R4):**
- O parecer independente R3 (`issuecomment-8188808246`) conferiu **45/45** fichas em metadados/estrutura/custódia no Drive, consultou textualmente **44 PDFs**, calculou independentemente o SHA-256 de **4 binários** e auditou passagens selecionadas, **mas não homologou integralmente os 35 objetos promovidos pelo executor no commit `d1c62d18`**. Conferência de selos, custódia, metadados e passagens selecionadas não equivale à validação integral de todas as fichas; CI verde também não é homologação científica.
- Por isso, **todos os 35 objetos promovidos unilateralmente em R3 (31 fichas científicas/acadêmicas + 4 fontes não científicas) foram regularizados de volta a `em-revisao-documental`** — alteração estritamente de metadados (`estado_documental`), sem modificar seu conteúdo científico já conferido.
- **Preservam-se integralmente** as **2 homologações legítimas anteriores** (`napolitano-2024` e `jose-beraldo-2010`), amparadas nos pareceres independentes Teco (`auditoria_interna_teco/PARECER_PU-VEGETAL_R1.md` e `PARECER.md`) e nos atos soberanos no PR #571 (`issuecomment-8174470480` e `issuecomment-8174781070`).
- **Retificação de competência (Fabio Takwara):** a competência do AntiGravity encerra-se na homologação documental da gaveta `PU-VEGETAL` (`ZENODO=FORA_DO_ESCOPO_ANTIGRAVITY`). A preparação do pacote coletivo do Volume 1, metadados, DOI e integração ORCID–Zenodo competem exclusivamente ao agente Hermes (`ORCID-ZENODO-R1`, PR #572).

---

## 1. Saldo nominal reconciliado (45 objetos citados, separados da síntese e dos instrumentos)

| Universo / Classe documental | Homologados (`homologado-documentalmente`) | Em revisão (`em-revisao-documental`) | Total | Fundamento / Situação efetiva |
|---|---:|---:|---:|---|
| **A. Fichas científicas e acadêmicas citadas (universo de 40)** | **2** | **38** | **40** | 2 homologações prévias preservadas (`napolitano-2024`, `jose-beraldo-2010`); 31 regularizadas de volta a `em-revisao-documental` (alteração apenas de metadados); 7 com alterações em R3/R4 (`kubrusly-et-al-2012`, `marinho-2013`, `barbirato-2022`, `medeiros-2023`, `melo-2023`, `lopes-2020-bagaco`, `lopes-2020-osb`) |
| **B. Fontes não científicas citadas (universo de 5)** | **0** | **5** | **5** | 4 regularizadas de volta a `em-revisao-documental` (`patente-us-8338498`, `certificado-ul94`, `ficha-tecnica-imperveg-ug132a`, `ficha-tecnica-mamonex-rd70`, alteração apenas de metadados); 1 com alteração em R3/R4 (`fda-k091382`) |
| **Subtotal — Universo dos 45 objetos citados (A + B)** | **2** | **43** | **45** | Nenhuma homologação por extensão; lacunas de cobertura independente nominalmente delimitadas nas seções 2 a 4 |
| **C. Síntese canônica única + espelho determinístico** *(fora da contagem dos 45)* | **0** | **2** | **2** | `LEITURA_estado-da-arte-pu-vegetal.md` (`versao: 6`, SHA-256 `df70a076138e`) e `estado-da-arte.md` (espelho de corpo idêntico, SHA-256 corpo `e12be07c14f2`); aguardam conferência residual do delta R4 (Kubrusly/Poliquil) e gate soberano |
| **D. Fichas comerciais/rótulos não citadas (lote Boomes)** *(fora dos 45)* | 0 | 3 | 3 | Não são condição para a síntese (`ficha-imperveg-vegetable-polyurethane`, `ficha-takwara-rapuy-rotulo-resina-mamona`, `ficha-takwara-rapuy-rotulo-espuma-expansivel`) |
| **E. Instrumentos, índice, mapas, agenda, Art. 11.9 e pacote Sol** *(fora dos 45)* | 0 | 18 | 18 | Incluindo `index.md`, este registro (`versao: 3`), `ENCAMINHAMENTO_ART11_9_MAMONA_AGROENERGIA_20261229.md` e `PACOTE_AUDITORIA_SOL_PU_VEGETAL_20261229.md` |
| **F. Pareceres da auditoria interna Teco** *(fora dos 45)* | 0 | 3 | 3 | `auditoria_interna_teco/{BRIEF,PARECER,PARECER_PU-VEGETAL_R1}.md` (sem frontmatter) |
| **Total geral de arquivos `.md` na gaveta** | **2** | **69** | **71** | 68 arquivos com frontmatter validado (`validate_frontmatter.py --strict`: 0 erros) + 3 em `auditoria_interna_teco/` |

**Artefatos HTML históricos (intactos byte a byte):** `LEITURA_estado-da-arte-pu-vegetal.html` e `PACOTE_PU_VEGETAL_HTML.html` não foram gerados nem modificados.

---

## 2. Objetos preservados como `homologado-documentalmente` (2 de 45)

| # | Arquivo | Classe documental | Selo SHA-256 (12) | Parecer / Ato aplicável | Cobertura efetiva e alterações pós-ato | Estado efetivo |
|---:|---|---|---|---|---|---|
| 1 | `napolitano-2024-paineis-sanduiche-bambu-pu-mamona-umidade.md` | `ficha-cientifica` | `a200913ab0cb` | Teco `PARECER_PU-VEGETAL_R1.md` + `PARECER.md`; atos PR #571 (`issuecomment-8174470480`, `8174781070`, `8188808246`, `8189723429`) | Auditoria independente integral da ficha contra PDF (ressalva ALTA 0,4 mm vs. 1,5 mm sanada); inalterada em R2/R3/R4 | `homologado-documentalmente` |
| 2 | `jose-beraldo-2010-bambusa-vulgaris-pu-ricino.md` | `ficha-cientifica` | `236dc3b7adef` | Teco `PARECER.md`; atos PR #571 (`issuecomment-8174470480`, `8174781070`, `8189723429`) | Auditoria independente Teco válida; ajuste pontual R2 na linha 29 sob determinação soberana (`issuecomment-8174781070`), sem alterar números/achados validados; preservada conforme R4 | `homologado-documentalmente` |

---

## 3. Reconciliação nominal dos 35 objetos regularizados de volta a `em-revisao-documental` (promoção unilateral R3 revertida)

**Natureza da alteração em R4 para todos os 35 itens abaixo:** **estritamente de metadados** (`estado_documental: homologado-documentalmente` → `em-revisao-documental`). **Zero alteração no texto científico ou nas âncoras de página.** As evidências já válidas da conferência R3 (`issuecomment-8188808246`: presença/metadados/custódia Drive 45/45, consulta textual de 44 PDFs e SHA-256 independente de 4 binários) permanecem reaproveitadas e **não devem ser repetidas**; o complemento independente pendente restringe-se à conferência científica integral da ficha contra o PDF custodiado e ao ato soberano individual/em lote.

### 3.1. Fichas científicas e acadêmicas regularizadas (31 itens)

| # | Arquivo | Classe documental | Selo SHA-256 (12) | Alteração em R4 | Cobertura independente já existente (reaproveitável) | Complemento independente faltante | Estado efetivo |
|---:|---|---|---|---|---|---|---|
| 1 | `araujo-1992-pu-oleoquimicos.md` | `ficha-academica` | `7b88640a8604` | Metadados apenas | `8188808246`: custódia/metadados + conferência p. 21 imp. (B02) | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 2 | `bertolini-2011-paineis-pinus-ccb-pu-mamona.md` | `ficha-academica` | `db7799d5489a` | Metadados apenas | `8188808246`: custódia Drive + metadados/ausência de lixiviação | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 3 | `bertolini-et-al-2014-paineis-pinus-cca-pu-mamona.md` | `ficha-cientifica` | `9f10cbaa0686` | Metadados apenas | `8188808246`: custódia Drive + metadados/ausência de lixiviação | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 4 | `cangemi-santos-claro-neto-2010-revolucao-verde-mamona.md` | `ficha-cientifica` | `d22ec843df40` | Metadados apenas | `8188808246`: custódia Drive + metadados/passagens citadas | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 5 | `carvalho-2023-paineis-casca-mamona-pu.md` | `ficha-academica` | `1725cbad9501` | Metadados apenas | `8188808246`: custódia Drive + metadados | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 6 | `cazella-2022-paineis-pinus-pet-pu.md` | `ficha-academica` | `ab7d7f4ada3a` | Metadados apenas | `8188808246`: custódia Drive + metadados | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 7 | `chen-tai-2018-castor-oil-polyurethane-bamboo-charcoal.md` | `ficha-cientifica` | `a9f2226ea983` | Metadados apenas | `8188808246`: custódia Drive + metadados | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 8 | `ciencia-florestal-2026-revestimento-pu-mamona-osb.md` | `ficha-cientifica` | `9c2bb2302625` | Metadados apenas | `8174470480` + `8188808246`: custódia Drive + tabela 2 EN 300 conferida | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 9 | `costa-2022-propriedades-eletricas-pu-mamona.md` | `ficha-academica` | `3da42782bc20` | Metadados apenas | `8188808246`: custódia Drive + autoria completa (B07) | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 10 | `dias-2024-absorcao-fibras-compostos.md` | `ficha-academica` | `1d2d6eed9790` | Metadados apenas | `8188808246`: custódia Drive + metadados | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 11 | `dontos-2005-fio-lifting-biologico.md` | `ficha-academica` | `f694e0457cb5` | Metadados apenas | `8188808246`: custódia Drive + autoria completa (B07); `revisor: pendente-revisao-gpt` | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 12 | `ficha-pibit-lucas-aciole-painel-acustico.md` | `ficha-cientifica` | `fd4c08a36d77` | Metadados apenas | `8188808246`: custódia Drive + metadados | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 13 | `frascino-braile-2003-cranioplastia.md` | `ficha-cientifica` | `47a43c44465b` | Metadados apenas | `8188808246`: custódia Drive + metadados; `revisor: pendente-revisao-gpt` | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 14 | `gurgel-et-al-2011-orbital-reconstruction.md` | `ficha-cientifica` | `57bb25281f7b` | Metadados apenas | `8188808246`: custódia Drive + metadados; `revisor: pendente-revisao-gpt` | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 15 | `ignacio-et-al-2002-falha-ossea-caes.md` | `ficha-cientifica` | `06d395e3ec31` | Metadados apenas | `8188808246`: custódia Drive + metadados; `revisor: pendente-revisao-gpt` | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 16 | `kamaruddin-et-al-2022-tratamento-alcalino-capim-limao.md` | `ficha-cientifica` | `1bb6ffe91bf0` | Metadados apenas | `8188808246`: custódia Drive + papel metodológico correlato | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 17 | `leithold-2015-biodegradacao-bioespumas.md` | `ficha-academica` | `9c5c5f7961e0` | Metadados apenas | `8188808246`: custódia Drive + autoria completa (B07) | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 18 | `mohd-radzi-ali-et-al-2026-bamboo-fibre-polyurethane-foam.md` | `ficha-cientifica` | `8f51260dcbc8` | Metadados apenas | `8188808246`: custódia Drive + metadados | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 19 | `naccache-tratamentos-bambu-concreto.md` | `ficha-cientifica` | `79e875c64640` | Metadados apenas | `8188808246`: custódia Drive + metadados | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 20 | `oliveira-2019-paineis-eucalipto-couro-pu.md` | `ficha-cientifica` | `31e7e851693c` | Metadados apenas | `8188808246`: custódia Drive + metadados | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 21 | `rocha-et-al-2013-pu-mamona-materiais-energeticos.md` | `ficha-cientifica` | `ef4189aa22a2` | Metadados apenas | `8188808246`: custódia Drive + metadados | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 22 | `saran-2011-osteogenese.md` | `ficha-academica` | `5cd075f10066` | Metadados apenas | `8188808246`: custódia Drive + metadados; `revisor: pendente-revisao-gpt` | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 23 | `saran-et-al-2014-mmp2.md` | `ficha-cientifica` | `9693dd2a028f` | Metadados apenas | `8188808246`: custódia Drive + metadados; `revisor: pendente-revisao-gpt` | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 24 | `silva-1996-resina-pu-mamona-construcao.md` | `ficha-academica` | `24ec8029b00c` | Metadados apenas | `8174470480` + `8188808246`: custódia Drive + autoria completa (B07) | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 25 | `silvaneto-2026-paineis-pinus-pet-pu.md` | `ficha-cientifica` | `9783b83c913a` | Metadados apenas | `8188808246`: custódia Drive + metadados | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 26 | `teixeira-kuramae-ramalho-1999-mandibula-sem-caco3.md` | `ficha-cientifica` | `efd9d5985726` | Metadados apenas | `8188808246`: custódia Drive + metadados; `revisor: pendente-revisao-gpt` | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 27 | `teixeira-ramalho-1999-mandibula-caco3.md` | `ficha-cientifica` | `b3a71bd4f46d` | Metadados apenas | `8188808246`: custódia Drive + metadados; `revisor: pendente-revisao-gpt` | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 28 | `usp-2025-bambu-laminado-colado-pu-mamona.md` | `ficha-academica` | `34fad9c81cf1` | Metadados apenas | `8174470480` + `8174781070` + `8188808246`: custódia Drive + Tabela 10/L68 sanada | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 29 | `vianna-1997-pu-mamona-tracao.md` | `ficha-cientifica` | `303634020623` | Metadados apenas | `8188808246`: custódia Drive + metadados | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 30 | `wei-et-al-2022-tubos-bambu-espuma-pu.md` | `ficha-cientifica` | `54732c15a995` | Metadados apenas | `8188808246`: custódia Drive + metadados | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |
| 31 | `zaia-et-al-2015-paineis-particulas-bambu-pu-mamona.md` | `ficha-cientifica` | `79e2cfc64c25` | Metadados apenas | `8188808246`: custódia Drive + metadados | Validação integral da ficha contra PDF + ato soberano | `em-revisao-documental` |

### 3.2. Fontes não científicas regularizadas (4 itens)

| # | Arquivo | Classe documental | Selo SHA-256 (12) | Alteração em R4 | Cobertura independente já existente (reaproveitável) | Complemento independente faltante | Estado efetivo |
|---:|---|---|---|---|---|---|---|
| 32 | `patente-us-8338498-kryptonite.md` | `documento-de-patente` | `dfabf5d739db` | Metadados apenas | `8188808246`: custódia Drive + classe própria + ausência de transferência USP; `revisor: pendente-revisao-gpt` | Validação documental na classe própria + ato soberano | `em-revisao-documental` |
| 33 | `certificado-ul94-imperveg-2010.md` | `laudo-ou-certificado-de-ensaio` | `e98ea282c69f` | Metadados apenas | `8188808246`: custódia Drive + classe própria (amostra LCP100267) | Validação documental na classe própria + ato soberano | `em-revisao-documental` |
| 34 | `ficha-tecnica-imperveg-ug132a.md` | `ficha-tecnica-de-produto` | `7b43aeceb82b` | Metadados apenas | `8188808246`: custódia Drive + classe própria (declaração de fabricante) | Validação documental na classe própria + ato soberano | `em-revisao-documental` |
| 35 | `ficha-tecnica-mamonex-rd70.md` | `ficha-tecnica-de-produto` | `977a84d01a9e` | Metadados apenas | `8174781070` + `8188808246`: custódia Drive + regularização R2 na classe própria | Validação documental na classe própria + ato soberano | `em-revisao-documental` |

---

## 4. Reconciliação nominal dos 8 objetos modificados em R3/R4 + síntese canônica v6 (em `em-revisao-documental`)

| # | Arquivo | Classe documental | Selo SHA-256 (12) | Tipo de alteração (R3 / R4) | Cobertura independente já existente | Pendência residual exata para aceite | Estado efetivo |
|---:|---|---|---|---|---|---|---|
| 1 | `kubrusly-et-al-2012-coracoes-artificiais.md` | `ficha-cientifica` | `d35d8c1b2f72` | **Científica (R3 + R4):** autoria real p. 392, grafia histórica do título em inglês, 7/20/30/40 dias, metodologia pp. 394–396 (Ti grau 2 composição exata, preparo dos discos pelos pesquisadores, lados Ti esq./Pm dir., anestesia 87/13 mg/kg, cortes 6 µm, Wilcoxon/Kruskal-Wallis/Fisher/binomial), Poliquil (Rossi & Guillen, sem Marcos Vianna/Vianna 1997), K-pump ~50 g | `8188808246` + `8189723429` (delta R3 conferido; 2 itens residuais despachados e sanados em R4) | Conferência residual do delta R4 (pp. 392, 394–399) + validação integral/ato soberano | `em-revisao-documental` |
| 2 | `fda-k091382-kryptonite.md` | `documento-institucional` | `bf2214532d8e` | **Regulatória (R3 + R4):** limite regulatório histórico da Seção 513(i)(1)(E) (p. 3) + remoção de "veto formal" na L124 | `8188808246` + `8189723429` (delta R3 conferido; L124 despachada e sanada em R4) | Conferência residual da L124 + validação documental/ato soberano | `em-revisao-documental` |
| 3 | `melo-2023-composto-reparo-madeira.md` | `ficha-cientifica` | `bb6ac17f6bec` | **Científica (R3 + R4) + links (R3):** distinção FRX óxidos vs. interpretação CCA no corpo (R3) e na abertura L21 (R4); 1 `file://` removido (R3) | `8188808246` + `8189723429` (delta R3 conferido; L21 despachada e sanada em R4) | Conferência residual da L21 + validação integral/ato soberano | `em-revisao-documental` |
| 4 | `marinho-pu-mamona-bambu-polimeros.md` | `ficha-cientifica` | `7e8725bb91a5` | **Científica (R3; inalterada em R4):** absorção 10%/15%/20% sem controle sem resina; afirmação autoral sobre COVs vs. evidência medida | `8189723429` (delta R3 B03 conferido sem ressalva residual) | Validação integral da ficha (aproveitando R3) + ato soberano | `em-revisao-documental` |
| 5 | `barbirato-2022-osb-bambu-pu.md` | `ficha-cientifica` | `417704c78cac` | **Científica pontual (R3; inalterada em R4):** explicitação de `COV` = coeficiente de variação (§7) | `8189723429` (delta R3 B03 conferido sem ressalva residual) | Validação integral da ficha (aproveitando R3) + ato soberano | `em-revisao-documental` |
| 6 | `medeiros-2023-compositos-pu-quitosana.md` | `ficha-cientifica` | `f28593f2be79` | **Científica + links (R3; inalterada em R4):** extremos 0,069 (`PU75QP25E`) e 1,089 MPa (`PU95QP5E`) na Tabela 26; 4 `file://` removidos | `8189723429` (delta R3 B05/B07 conferido sem ressalva residual) | Validação integral da ficha (aproveitando R3) + ato soberano | `em-revisao-documental` |
| 7 | `lopes-2020-composto-bagaco-cana.md` | `ficha-cientifica` | `da448ef2f82d` | **Metadados/links apenas (R3; inalterada em R4):** 2 links `file://` removidos (B07) | `8189723429` (higiene B07 conferida sem ressalva residual) | Validação integral da ficha + ato soberano | `em-revisao-documental` |
| 8 | `lopes-2020-osb-residuos-bambu.md` | `ficha-cientifica` | `0726a63fa3c1` | **Metadados/links apenas (R3; inalterada em R4):** 2 links `file://` removidos (B07) | `8189723429` (higiene B07 conferida sem ressalva residual) | Validação integral da ficha + ato soberano | `em-revisao-documental` |
| — | `LEITURA_estado-da-arte-pu-vegetal.md` (v6) + espelho `estado-da-arte.md` | `estado-da-arte` *(fora dos 45)* | `df70a076138e` / `242ae9edb85a` (corpo idêntico `e12be07c14f2`) | **Científica/editorial (R3 + R4):** B01–B08 (R3) + ajuste cirúrgico R4 nas passagens Kubrusly/Poliquil (fornecimento do polímero líquido; discos confeccionados pelos pesquisadores; pp. 395, 399) | `8189723429` (delta R3 B01–B08 conferido; ajuste Poliquil despachado e sanado em R4) | Conferência residual do delta R4 + gate soberano após fechamento documental das fontes citadas | `em-revisao-documental` |

---

## 5. Preparação de evidências para conferência independente faltante (sem autoauditoria)

Os arquivos e selos para a conferência independente restante já se encontram consolidados em `PACOTE_AUDITORIA_SOL_PU_VEGETAL_20261229.md` (45/45 PDFs custodiados no Google Drive pessoal com SHA-256 verificados e âncoras de página em todas as fichas). Não foi realizada autoauditoria nem homologação unilateral neste ciclo R4.
