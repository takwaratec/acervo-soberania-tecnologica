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
declaracao_ia: "reconciliacao nominal terminal dos 45 objetos citados, sintese canonica v6 e instrumentos da gaveta PU-VEGETAL apos parecer residual 8196793376 (B01/B02 PASS; B03 residual sanado); distingue ponto nuclear cotejado de auditoria integral"
titulo: "Reconciliação nominal de homologação documental — PU-VEGETAL — R4 Residual Final (29/12/2026)"
versao: 5
---

# Reconciliação nominal de homologação documental — PU-VEGETAL (R4 Residual Final, 29/12/2026)

Este instrumento reconcilia nominativamente todos os arquivos Markdown da gaveta `docs/analyses/pu-vegetal/` após o parecer residual independente da Editoria Geral (`issuecomment-8196793376`, sobre `HEAD=364103353f0d2120f34e4b6ada467d8f41de217f`), que declarou:
- **B01: PASS definitivo** (35/35 campos ativos contraditórios removidos, sem promoção automática);
- **B02: PASS definitivo** (5/5 retificações estatísticas acatadas em Cazella, Kubrusly, Saran 2014, Vianna e Zaia);
- **B03: PARCIAL -> sanado neste commit** (dois ajustes residuais aplicados em `patente-us-8338498-kryptonite.md`, L124 e L138);
- **Reconciliação documental -> ajustada nesta versão 5** para refletir fielmente o alcance real das evidências independentes já conferidas, **sem declarar elegibilidade automática para homologação integral** quando a conferência cobriu pontos nucleares e triagem numérica normalizada, e não auditoria semântica linha a linha de todos os 43 PDFs.

**Escopo e limites institucionais preservados:**
- **Duas homologações anteriores legítimas preservadas byte a byte:** `napolitano-2024-paineis-sanduiche-bambu-pu-mamona-umidade.md` (`a200913ab0cb`) e `jose-beraldo-2010-bambusa-vulgaris-pu-ricino.md` (`236dc3b7adef`).
- **Síntese canônica v6 e espelho determinístico preservados byte a byte:** `LEITURA_estado-da-arte-pu-vegetal.md` (`df70a076138e`) e `estado-da-arte.md` (`242ae9edb85a`, corpo idêntico `e12be07c14f2`), em `em-revisao-documental`.
- **Competência:** `ZENODO=EXCLUSIVO_HERMES_ORCID_ZENODO_R1_PR572`; `DESTINACAO_EDITORIAL=ALMANAKÊ_VOLUME_1_DEZEMBRO_2026_APOS_HOMOLOGACAO`; `STOP=ANTES_DE_HOMOLOGACAO_SOBERANA_MERGE_PUBLICACAO_WEB_DEPLOY_ZENODO`.

---

## 1. Saldo nominal reconciliado (45 objetos citados, separados da síntese e dos instrumentos)

| Universo / Classe documental | Homologados (`homologado-documentalmente`) | Em revisão (`em-revisao-documental`) | Total | Situação efetiva pós-`8196793376` |
|---|---:|---:|---:|---|
| **A. Fichas científicas e acadêmicas citadas (40)** | **2** | **38** | **40** | 2 homologações Teco preservadas byte a byte; 38 com ponto nuclear cotejado (`8194094587`) e B01/B02 encerrados definitivamente (`8196793376`), mas **sem auditoria linha a linha integral dos PDFs completos** |
| **B. Fontes não científicas citadas (5)** | **0** | **5** | **5** | 4 `C`/`C+M` com B01 PASS (`8196793376`) + 1 (`patente-us-8338498-kryptonite.md`, `548f64f0a7fa`) com B03 residual L124/L138 sanado neste commit (aguardando conferência pontual do delta) |
| **Subtotal — Universo dos 45 objetos citados (A + B)** | **2** | **43** | **45** | **Nenhuma declaração de homologação integral automática:** os 43 objetos permanecem em `em-revisao-documental` com delimitação explícita entre cobertura nuclear concluída e lacuna de leitura integral |
| **C. Síntese canônica v6 + espelho determinístico** *(fora dos 45)* | **0** | **2** | **2** | `LEITURA_estado-da-arte-pu-vegetal.md` (`df70a076138e`) e `estado-da-arte.md` (`242ae9edb85a`, corpo idêntico `e12be07c14f2`); inalteradas; uso das 43 fontes delimitado aos pontos e limites já cotejados |
| **D. Lote Boomes (3) + Instrumentos (18) + Teco (3)** *(fora dos 45)* | 0 | 24 | 24 | Fora da contagem dos 45 objetos-fonte (total geral da gaveta: 71 `.md`) |

**Artefatos HTML históricos (intactos byte a byte):** `LEITURA_estado-da-arte-pu-vegetal.html` e `PACOTE_PU_VEGETAL_HTML.html` não foram gerados nem modificados.

---

## 2. Distinção explícita de cobertura independente (item 3.3 do GOAL / parecer `8196793376`)

- **O que está efetivamente comprovado por auditoria independente (não repetir):**
  1. Custódia Drive/SHA-256 e metadados de 45/45 fichas e textos extraídos de 43/43 fontes pendentes conferidos (`8188808246`, `8194094587`), além de leitura visual direta das pp. 21–22 da patente Kryptonite (`8194094587`).
  2. Pontos nucleares cotejados em 43/43 objetos (`37` sem divergência de conteúdo + `6` ressalvas identificadas); **B01 (35 metadados) e B02 (5 fichas estatísticas) encerrados com PASS definitivo** em `8196793376`; **B03 residual (L124, L138)** sanado neste commit.
  3. Triagem numérica normalizada da matriz `8194094587`: 2.279/2.436 candidatos localizados; os 157 candidatos inicialmente não localizados não são 157 erros nem demandam nova triagem indiscriminada (correspondem a arredondamentos, conversões, paginação, OCR, cálculos curatoriais ou tabelas/figuras).
- **Lacuna real de cobertura (declarada sem simular fechamento):**
  - `C` na matriz `8194094587` significa **ponto nuclear cotejado**, **não auditoria semântica linha a linha nem leitura visual integral dos 43 PDFs**.
  - Consequentemente, os 43 objetos **não são declarados automaticamente homologados nem reduzidos a "pendência única de ato soberano"**: permanecem em `em-revisao-documental` para que a Editoria Geral conclua a conferência pontual do delta B03 residual (`patente-us-8338498-kryptonite.md`, L124 e L138) e para que Fabio Takwara delibere soberanamente se: (a) aprova o fechamento documental da gaveta e da síntese v6 com base na cobertura nuclear já concluída (com a contribuição das 43 fontes na síntese v6 estritamente delimitada aos achados e limites já cotejados), ou (b) determina conferência dirigida adicional em algum item específico com maior volume de triagem numérica não normalizada (ex.: `saran-2011` 43/20, `leithold-2015` 48/13, `dias-2024` 164/12, `usp-2025` 128/11, `naccache` 67/10, `oliveira-2019` 95/10).

---

## 3. Objetos preservados byte a byte como `homologado-documentalmente` (2 de 45)

| # | Arquivo | Classe documental | Selo SHA-256 (12) | Parecer / Ato aplicável | Estado efetivo |
|---:|---|---|---|---|---|
| 1 | `napolitano-2024-paineis-sanduiche-bambu-pu-mamona-umidade.md` | `ficha-cientifica` | `a200913ab0cb` | Teco `PARECER_PU-VEGETAL_R1.md` + `PARECER.md`; atos PR #571 (`8174470480`, `8174781070`, `8188808246`, `8189723429`, `8194094587`, `8196793376`) | `homologado-documentalmente` |
| 2 | `jose-beraldo-2010-bambusa-vulgaris-pu-ricino.md` | `ficha-cientifica` | `236dc3b7adef` | Teco `PARECER.md`; atos PR #571 (`8174470480`, `8174781070`, `8189723429`, `8194094587`, `8196793376`) | `homologado-documentalmente` |

---

## 4. Reconciliação nominal dos 43 objetos em `em-revisao-documental` (cobertura efetiva vs. lacuna real)

| Nº | Arquivo | Classe documental | Selo SHA-256 (12) | Matriz `8194094587` (triagem) | Cobertura independente efetivamente comprovada | Lacuna material / delimitação na síntese v6 | Estado efetivo |
|---:|---|---|---|---|---|---|---|
| 1 | `araujo-1992-pu-oleoquimicos.md` | `ficha-academica` | `d9d6812ce734` | `C+M` (72/3) | Ponto nuclear + p. 21 imp. (B02 R3) + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral além do ponto nuclear; uso na síntese v6 restrito a 1983/1984 e 4 elastômeros já cotejados | `em-revisao-documental` |
| 2 | `barbirato-2022-osb-bambu-pu.md` | `ficha-cientifica` | `417704c78cac` | `C` (50/8) | Ponto nuclear Tab. 3–4 + delta R3 B03 (`8189723429`, `8194094587`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito a MOR/MOE/AI/I24h e EN 300 já cotejados | `em-revisao-documental` |
| 3 | `bertolini-2011-paineis-pinus-ccb-pu-mamona.md` | `ficha-academica` | `96c90fcea24d` | `C+M` (85/4) | Ponto nuclear retenção CCB ≠ lixiviação + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito à ausência de ensaio de lixiviação já cotejada | `em-revisao-documental` |
| 4 | `bertolini-et-al-2014-paineis-pinus-cca-pu-mamona.md` | `ficha-cientifica` | `3c353fdc09e5` | `C+M` (43/2) | Ponto nuclear CCA ≠ neutralização + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito à ausência de ensaio de lixiviação já cotejada | `em-revisao-documental` |
| 5 | `cangemi-santos-claro-neto-2010-revolucao-verde-mamona.md` | `ficha-cientifica` | `6ca707660eda` | `C+M` (25/2) | Ponto nuclear dados 2009/composição + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito à referência histórica/divulgação já cotejada | `em-revisao-documental` |
| 6 | `carvalho-2023-paineis-casca-mamona-pu.md` | `ficha-academica` | `751ede81e36e` | `C+M` (53/1) | Ponto nuclear conformidade parcial NBR 14810 + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito à conformidade parcial já cotejada | `em-revisao-documental` |
| 7 | `cazella-2022-paineis-pinus-pet-pu.md` | `ficha-academica` | `9d690b662326` | `R+M` (124/0) | Ponto nuclear Tab. 22 (0 não loc.) + B01/B02 PASS (`8196793376`) | Sem auditoria linha a linha integral; ressalva estatística B02 encerrada | `em-revisao-documental` |
| 8 | `chen-tai-2018-castor-oil-polyurethane-bamboo-charcoal.md` | `ficha-cientifica` | `2f7851560a8e` | `C+M` (94/3) | Ponto nuclear Tab. 4 + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito às condições prensadas a quente já cotejadas | `em-revisao-documental` |
| 9 | `ciencia-florestal-2026-revestimento-pu-mamona-osb.md` | `ficha-cientifica` | `63010e1074e2` | `C+M` (78/3) | Ponto nuclear Tab. 2 EN 300 + R1/R2 + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; ressalva EN 300 pós-intemperismo já cotejada | `em-revisao-documental` |
| 10 | `costa-2022-propriedades-eletricas-pu-mamona.md` | `ficha-academica` | `c689edc480b2` | `C+M` (43/0) | Ponto nuclear PUR/PZT/MWCNT (0 não loc.) + B07 + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito à caracterização elétrica já cotejada | `em-revisao-documental` |
| 11 | `dias-2024-absorcao-fibras-compostos.md` | `ficha-academica` | `b9b28bb02cbd` | `C+M` (164/12) | Ponto nuclear PU puro 168 h e vazios + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral (12 candidatos de triagem não conferidos individualmente); uso na síntese v6 restrito a vazios e 168 h já cotejados | `em-revisao-documental` |
| 12 | `dontos-2005-fio-lifting-biologico.md` | `ficha-academica` | `23228eb88016` | `C+M` (19/0) | Ponto nuclear camundongos/série clínica (0 não loc.) + B07 + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; limites clínicos já delimitados na síntese v6 | `em-revisao-documental` |
| 13 | `ficha-pibit-lucas-aciole-painel-acustico.md` | `ficha-cientifica` | `f265745a766c` | `C+M` (83/3) | Ponto nuclear Tab. 7 NRC + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito ao NRC 0,21–0,25 já cotejado | `em-revisao-documental` |
| 14 | `frascino-braile-2003-cranioplastia.md` | `ficha-cientifica` | `1de2ad4a42de` | `C+M` (12/0) | Ponto nuclear 31 coelhos/24 semanas (0 não loc.) + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito ao modelo pré-clínico já cotejado | `em-revisao-documental` |
| 15 | `gurgel-et-al-2011-orbital-reconstruction.md` | `ficha-cientifica` | `d69b5112c31c` | `C+M` (3/0) | Ponto nuclear 2 casos/24 meses (0 não loc.) + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; limites de relato de 2 casos já delimitados na síntese v6 | `em-revisao-documental` |
| 16 | `ignacio-et-al-2002-falha-ossea-caes.md` | `ficha-cientifica` | `a37177998c10` | `C+M` (5/1) | Ponto nuclear 18 cães/ausência osteointegração + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito ao contraste sem osteointegração já cotejado | `em-revisao-documental` |
| 17 | `kamaruddin-et-al-2022-tratamento-alcalino-capim-limao.md` | `ficha-cientifica` | `2e20034414a5` | `C+M` (89/5) | Ponto nuclear amido/cera ≠ PU/bambu + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; papel restrito a referência metodológica correlata | `em-revisao-documental` |
| 18 | `kubrusly-et-al-2012-coracoes-artificiais.md` | `ficha-cientifica` | `8252c207fe81` | `R` (22/1) | Ponto nuclear + R3 B01 + R4 Poliquil/50 g + B02 PASS (`8196793376`) | Sem auditoria linha a linha integral; todas as ressalvas R3/R4/B02 encerradas | `em-revisao-documental` |
| 19 | `leithold-2015-biodegradacao-bioespumas.md` | `ficha-academica` | `51c915ceae8c` | `C+M` (48/13) | Ponto nuclear perda até 17% em 30 d + B07 + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral (13 candidatos de triagem não conferidos individualmente); uso na síntese v6 restrito a ASTM G160 30–90 d já cotejado | `em-revisao-documental` |
| 20 | `lopes-2020-composto-bagaco-cana.md` | `ficha-cientifica` | `da448ef2f82d` | `C` (109/1) | Ponto nuclear + higiene R3 B07 (`8189723429`, `8194094587`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito a MOR/MOE já cotejados | `em-revisao-documental` |
| 21 | `lopes-2020-osb-residuos-bambu.md` | `ficha-cientifica` | `0726a63fa3c1` | `C` (123/3) | Ponto nuclear Tab. 9 + higiene R3 B07 (`8189723429`, `8194094587`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito à reprovação em TP < 0,40 MPa já cotejada | `em-revisao-documental` |
| 22 | `marinho-pu-mamona-bambu-polimeros.md` | `ficha-cientifica` | `7e8725bb91a5` | `C` (48/0) | Ponto nuclear Tab. 1 (0 não loc.) + delta R3 B03 (`8189723429`, `8194094587`) | Sem auditoria linha a linha integral; absorção 10/15/20% e limite VOC já cotejados | `em-revisao-documental` |
| 23 | `medeiros-2023-compositos-pu-quitosana.md` | `ficha-cientifica` | `f28593f2be79` | `C` (92/2) | Ponto nuclear Tab. 26 + delta R3 B05/B07 (`8189723429`, `8194094587`) | Sem auditoria linha a linha integral; extremos 0,069/1,089 MPa e estabilidade térmica já cotejados | `em-revisao-documental` |
| 24 | `melo-2023-composto-reparo-madeira.md` | `ficha-cientifica` | `bb6ac17f6bec` | `C` (60/5) | Ponto nuclear Tab. 12 FRX + delta R3/R4 (`8189723429`, `8194094587`) | Sem auditoria linha a linha integral; distinção FRX/CCA e anomalias metrológicas já cotejadas | `em-revisao-documental` |
| 25 | `mohd-radzi-ali-et-al-2026-bamboo-fibre-polyurethane-foam.md` | `ficha-cientifica` | `5b982c590825` | `C+M` (71/1) | Ponto nuclear origem poliol não declarada + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito à não declaração de origem vegetal já cotejada | `em-revisao-documental` |
| 26 | `naccache-tratamentos-bambu-concreto.md` | `ficha-cientifica` | `909694ca95f1` | `C+M` (67/10) | Ponto nuclear absorção 96 h + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral (10 candidatos de triagem não conferidos individualmente); uso na síntese v6 restrito ao caráter exploratório de 96 h já cotejado | `em-revisao-documental` |
| 27 | `oliveira-2019-paineis-eucalipto-couro-pu.md` | `ficha-cientifica` | `a6d1f5953195` | `C+M` (95/10) | Ponto nuclear MOE e desvio −7,06% + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral (10 candidatos de triagem não conferidos individualmente); uso na síntese v6 restrito a P4 seco e desvio −7,06% já cotejados | `em-revisao-documental` |
| 28 | `rocha-et-al-2013-pu-mamona-materiais-energeticos.md` | `ficha-cientifica` | `4499541dbf42` | `C+M` (91/2) | Ponto nuclear caracterização bancada + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito à redução de Tg em bancada já cotejada | `em-revisao-documental` |
| 29 | `saran-2011-osteogenese.md` | `ficha-academica` | `814827053dea` | `C+M` (43/20) | Ponto nuclear leito ósseo/MMP/osteoindução + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral (20 candidatos de triagem/arredondamentos não conferidos individualmente); uso na síntese v6 restrito à aposição em leito ósseo e ressalva sobre osteoindução já cotejadas | `em-revisao-documental` |
| 30 | `saran-et-al-2014-mmp2.md` | `ficha-cientifica` | `c3bf34fcfbac` | `R+M` (17/2) | Ponto nuclear MMP-2/MMP-9 + B01/B02 PASS (`8196793376`) | Sem auditoria linha a linha integral; ressalva estatística B02 encerrada | `em-revisao-documental` |
| 31 | `silva-1996-resina-pu-mamona-construcao.md` | `ficha-academica` | `a6b42ec1fd93` | `C+M` (38/2) | Ponto nuclear Tab. 10 + R1/B07 + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito ao registro histórico já cotejado | `em-revisao-documental` |
| 32 | `silvaneto-2026-paineis-pinus-pet-pu.md` | `ficha-cientifica` | `e277e7d8d212` | `C+M` (97/6) | Ponto nuclear Tab. 17 e inversão resumo + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito a 65/25/10 e MOR/I24h já cotejados | `em-revisao-documental` |
| 33 | `teixeira-kuramae-ramalho-1999-mandibula-sem-caco3.md` | `ficha-cientifica` | `097e709a8349` | `C+M` (9/1) | Ponto nuclear 60 d sem CaCO3 + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito ao contraste sem CaCO3 já cotejado | `em-revisao-documental` |
| 34 | `teixeira-ramalho-1999-mandibula-caco3.md` | `ficha-cientifica` | `31eaa4045a10` | `C+M` (13/0) | Ponto nuclear 120 d com CaCO3 (0 não loc.) + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito ao modelo mandibular com CaCO3 já cotejado | `em-revisao-documental` |
| 35 | `usp-2025-bambu-laminado-colado-pu-mamona.md` | `ficha-academica` | `9b2169e3c4d1` | `C+M` (128/11) | Ponto nuclear Tab. 10/grupos letras + R1/R2 + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral (11 candidatos de triagem não conferidos individualmente); uso na síntese v6 restrito à Tab. 10, cisalhamento e 168 h já cotejados | `em-revisao-documental` |
| 36 | `vianna-1997-pu-mamona-tracao.md` | `ficha-cientifica` | `d4fd1a4b398f` | `R+M` (48/1) | Ponto nuclear tração + B01/B02 PASS (`8196793376`) | Sem auditoria linha a linha integral; ressalva estatística B02 encerrada | `em-revisao-documental` |
| 37 | `wei-et-al-2022-tubos-bambu-espuma-pu.md` | `ficha-cientifica` | `fb79b091fd03` | `C+M` (63/3) | Ponto nuclear ruptura e origem não declarada + B01 PASS (`8196793376`) | Sem auditoria linha a linha integral; uso na síntese v6 restrito ao contraste com colmo natural já cotejado | `em-revisao-documental` |
| 38 | `zaia-et-al-2015-paineis-particulas-bambu-pu-mamona.md` | `ficha-cientifica` | `d1b2ff1f0a3a` | `R+M` (55/4) | Ponto nuclear Tab. 4 AI + B01/B02 PASS (`8196793376`) | Sem auditoria linha a linha integral; ressalva estatística B02 encerrada | `em-revisao-documental` |
| 39 | `certificado-ul94-imperveg-2010.md` | `laudo-ou-certificado-de-ensaio` | `75778cc42d5b` | `C+M` (6/0) | Ponto nuclear V-2 amostra LCP100267 (0 não loc.) + B01 PASS (`8196793376`) | Classe própria (`laudo-ou-certificado-de-ensaio`); sem extrapolação fora da amostra ensaiada | `em-revisao-documental` |
| 40 | `fda-k091382-kryptonite.md` | `documento-institucional` | `bf2214532d8e` | `C` (8/1) | Ponto nuclear 510(k) + delta R3/R4 (`8189723429`, `8194094587`) | Classe própria (`documento-institucional`); advertência histórica p. 3 já cotejada | `em-revisao-documental` |
| 41 | `ficha-tecnica-imperveg-ug132a.md` | `ficha-tecnica-de-produto` | `522a4ecb5d32` | `C+M` (9/1) | Ponto nuclear declaração fabricante + B01 PASS (`8196793376`) | Classe própria (`ficha-tecnica-de-produto`); sem equiparação a validação científica | `em-revisao-documental` |
| 42 | `ficha-tecnica-mamonex-rd70.md` | `ficha-tecnica-de-produto` | `bc0a117cd7eb` | `C+M` (8/2) | Ponto nuclear 70 kg/m³ indicativos + R2 + B01 PASS (`8196793376`) | Classe própria (`ficha-tecnica-de-produto`); sem equiparação a validação científica | `em-revisao-documental` |
| 43 | `patente-us-8338498-kryptonite.md` | `documento-de-patente` | `548f64f0a7fa` | `R+M` (26/8) | Leitura visual PDF pp. 21–22 (`8194094587`) + B01 PASS + B03 residual L124/L138 sanado neste commit | Aguarda conferência pontual do delta B03 residual (L124, L138); classe própria (`documento-de-patente`) | `em-revisao-documental` |
