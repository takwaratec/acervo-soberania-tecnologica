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
declaracao_ia: "reconciliacao nominal terminal v6 apos ato soberano de homologacao PR #571 (issuecomment-8201315873; B01-B03 PASS); registra os 45 objetos citados (40 cientificos/academicos + 5 classes proprias) e os 2 Markdown da sintese v6 homologados, preservando byte a byte as 2 homologacoes previas e os HTMLs historicos"
titulo: "Reconciliação nominal de homologação documental — PU-VEGETAL — Fechamento Terminal v6 (29/12/2026)"
versao: 6
---

# Reconciliação nominal de homologação documental — PU-VEGETAL (Fechamento Terminal v6, 29/12/2026)

Este instrumento registra o fechamento documental terminal da gaveta `docs/analyses/pu-vegetal/` sob autorização soberana expressa de Fabio Takwara em `GOAL=PR571_PU_VEGETAL_REGULARIZACAO_NOMINAL_HOMOLOGACAO_V6_TERMINAL_R4` (`issuecomment-8201315873`), após encerramento independente de **B01, B02 e B03 (`RESULT_AUDITORIA_RESIDUAL=PASS_B01_B02_B03`)** pela Editoria Geral (Sol/ChatGPT).

**Competência e limites preservados:**
- **Duas homologações anteriores legítimas preservadas byte a byte:** `napolitano-2024-paineis-sanduiche-bambu-pu-mamona-umidade.md` (`a200913ab0cb`) e `jose-beraldo-2010-bambusa-vulgaris-pu-ricino.md` (`236dc3b7adef`).
- **Síntese canônica v6 e espelho determinístico homologados documentalmente com corpo inalterado byte a byte (`e12be07c14f2`):** `LEITURA_estado-da-arte-pu-vegetal.md` (`fe4e40a4635a`) e `estado-da-arte.md` (`abb109db3e12`).
- **Artefatos HTML históricos preservados byte a byte:** `LEITURA_estado-da-arte-pu-vegetal.html` e `PACOTE_PU_VEGETAL_HTML.html` não foram gerados nem modificados.
- **Destinação e limites:** `DESTINACAO=ALMANAKÊ_VOLUME_1_DEZEMBRO_2026` | `ZENODO=EXCLUSIVO_HERMES_PR572` | `STOP=ANTES_DE_MERGE_PUBLICACAO_WEB_DEPLOY_ZENODO`.

---

## 1. Saldo nominal terminal reconciliado (45 objetos-fonte + 2 Markdown da síntese v6)

| Universo / Classe documental | Homologados (`homologado-documentalmente`) | Em revisão (`em-revisao-documental`) | Total | Fundamento |
|---|---:|---:|---:|---|
| **A. Fichas científicas e acadêmicas citadas (40)** | **40** | **0** | **40** | 2 prévias preservadas byte a byte (`napolitano-2024`, `jose-beraldo-2010`) + 38 regularizadas sob ato soberano `8201315873` (matriz `8194094587`, B01–B03 PASS, triagem numérica conferida) |
| **B. Fontes não científicas citadas (5)** | **5** | **0** | **5** | Homologadas **exclusivamente em suas classes documentais próprias** (`documento-de-patente`, `documento-institucional`, `laudo-ou-certificado-de-ensaio`, `ficha-tecnica-de-produto`), sem equiparação a validação científica |
| **Subtotal — Universo dos 45 objetos-fonte citados (A + B)** | **45** | **0** | **45** | 100% custodiados no Drive (SHA-256 conferido), 100% ancorados e regularizados sem divergências materiais pendentes |
| **C. Síntese canônica v6 + espelho determinístico** *(fora dos 45)* | **2** | **0** | **2** | `LEITURA_estado-da-arte-pu-vegetal.md` (`fe4e40a4635a`) e `estado-da-arte.md` (`abb109db3e12`), corpo idêntico byte a byte (`e12be07c14f2`), homologados sob `8201315873` |
| **D. Fichas comerciais/rótulos não citadas (lote Boomes)** *(fora dos 45)* | 0 | 3 | 3 | Não são condição para a síntese; mantidas em `em-revisao-documental` |
| **E. Instrumentos, índice, mapas, agenda, Art. 11.9 e pacote Sol** *(fora dos 45)* | 0 | 18 | 18 | Instrumentos operacionais/de pesquisa (fora da contagem de fontes) |
| **F. Pareceres da auditoria interna Teco** *(fora dos 45)* | 0 | 3 | 3 | `auditoria_interna_teco/{BRIEF,PARECER,PARECER_PU-VEGETAL_R1}.md` (sem frontmatter) |
| **Total geral de arquivos `.md` na gaveta** | **47** | **24** | **71** | 68 `.md` com frontmatter validado (`--strict`: 0 erros) + 3 em `auditoria_interna_teco/` |

---

## 2. Desfecho da conferência dirigida da triagem numérica (item 1 do GOAL `8201315873`)

A verificação dirigida das fichas com maior número de candidatos não normalizados na triagem inicial (`8194094587`) diretamente contra os PDFs custodiados em `_privado/` confirmou **zero erro material remanescente** na síntese v6 e nas fichas:
- **`barbirato-2022` (8/8):** falsos positivos de formatação (separador de milhar `.` em português vs. `1845`..`8393` sem separador no PDF).
- **`leithold-2015` (10/10):** falsos positivos de formatação (números de onda FTIR em $\text{cm}^{-1}$ com `.` de milhar vs. `1230`..`3080` no PDF).
- **`saran-2011` (17/17):** títulos de seção (`5.1`..`6.3`) e arredondamentos de 2 casas decimais dos percentuais do PDF (`20,67`..`65,67%`, `1,37`..`2,88%`).
- **`usp-2025` (9/9):** arredondamentos exatos de 2 casas da **Tabela 9 (PDF p. 64)**: 0 s água `73.799 → 73,80°`, PU `76.904 → 76,90°`, PVA `74.3975 → 74,40°`; 60 s PU `16.718 → 16,72°`, PVA `31.738 → 31,74°`; 180 s água `2.389 → 2,39°`, PU `12.684 → 12,7°`, PVA `30.5955 → 30,60°`.
- **`dias-2024` (valores citados na síntese v6):** confirmados na **Figura 68 (PDF p. 120)** — fração de vazios de `28,91%` (`28,9%`, PU/piaçava) a `40,58%` (`40,6%`, PU/malva) — e na **p. 123** (PU puro `0,24%` após 168 h).
- **`naccache` (10/10):** derivações curatoriais explicitamente assinaladas na ficha (`~17,6%–19,0%`, `~21,4%–24,6%`, `~1,5%–1,7%`, `~1,5%–2,7%` sobre a tabela de massas da p. 7; volume geométrico `15 × 3 × 1,5 cm = ~67,5 cm³` na p. 10).
- **`oliveira-2019` (7/7) e `silvaneto-2026` (9/9):** separador de milhar `.`, malha de peneira `4,36 mm`, densidade `952,1 kg/m³` e variações derivadas explicitamente anotadas a partir da Tabela 17 (`+0,72 p.p.`, `−1,56 p.p.`, `−3,82 p.p.`, `+33,7%`, `+46,6%`, `+84,1%`).

---

## 3. Objetos preservados byte a byte como `homologado-documentalmente` (2 de 45)

| # | Arquivo | Classe documental | Selo SHA-256 (12) | Parecer / Ato aplicável | Estado efetivo |
|---:|---|---|---|---|---|
| 1 | `napolitano-2024-paineis-sanduiche-bambu-pu-mamona-umidade.md` | `ficha-cientifica` | `a200913ab0cb` | Teco `PARECER_PU-VEGETAL_R1.md` + `PARECER.md`; atos PR #571 (`8174470480`..`8201315873`) | `homologado-documentalmente` |
| 2 | `jose-beraldo-2010-bambusa-vulgaris-pu-ricino.md` | `ficha-cientifica` | `236dc3b7adef` | Teco `PARECER.md`; atos PR #571 (`8174470480`..`8201315873`) | `homologado-documentalmente` |

---

## 4. Nominata dos 43 objetos regularizados e homologados sob `issuecomment-8201315873`

| Nº | Arquivo | Classe documental | Selo final SHA-256 (12) | Matriz `8194094587` | Fundamento documental e evidência | Estado final |
|---:|---|---|---|---|---|---|
| 1 | `araujo-1992-pu-oleoquimicos.md` | `ficha-academica` | `bc01ae027425` | `C+M` | Ponto nuclear + p. 21 imp. (B02 R3) + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 2 | `barbirato-2022-osb-bambu-pu.md` | `ficha-cientifica` | `8f01d4d4023f` | `C` | Tab. 3–4 + delta R3 B03; 8/8 candidatos numéricos confirmados como separador de milhar (`.`) | `homologado-documentalmente` |
| 3 | `bertolini-2011-paineis-pinus-ccb-pu-mamona.md` | `ficha-academica` | `ab20f404f855` | `C+M` | Ponto nuclear retenção CCB ≠ lixiviação + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 4 | `bertolini-et-al-2014-paineis-pinus-cca-pu-mamona.md` | `ficha-cientifica` | `e8429395e6b1` | `C+M` | Ponto nuclear CCA ≠ neutralização + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 5 | `cangemi-santos-claro-neto-2010-revolucao-verde-mamona.md` | `ficha-cientifica` | `6bff5b386380` | `C+M` | Ponto nuclear dados 2009/composição + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 6 | `carvalho-2023-paineis-casca-mamona-pu.md` | `ficha-academica` | `fd2c8effc3a7` | `C+M` | Ponto nuclear conformidade parcial NBR 14810 + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 7 | `cazella-2022-paineis-pinus-pet-pu.md` | `ficha-academica` | `11299b1e19c6` | `R+M` | Tab. 22 (0 não loc.) + B01/B02 PASS definitivo (`8196793376`) | `homologado-documentalmente` |
| 8 | `chen-tai-2018-castor-oil-polyurethane-bamboo-charcoal.md` | `ficha-cientifica` | `f2c1b061fe76` | `C+M` | Ponto nuclear Tab. 4 + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 9 | `ciencia-florestal-2026-revestimento-pu-mamona-osb.md` | `ficha-cientifica` | `1d2dba47562f` | `C+M` | Tab. 2 EN 300 + R1/R2 + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 10 | `costa-2022-propriedades-eletricas-pu-mamona.md` | `ficha-academica` | `9a0e9d4e80df` | `C+M` | PUR/PZT/MWCNT (0 não loc.) + B07 + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 11 | `dias-2024-absorcao-fibras-compostos.md` | `ficha-academica` | `640fe171ebdd` | `C+M` | PU 0,24±0,04% (168 h) + Fig. 68 p. 120 conferida (`28,91%` PU/piaçava a `40,58%` PU/malva) + B01 PASS | `homologado-documentalmente` |
| 12 | `dontos-2005-fio-lifting-biologico.md` | `ficha-academica` | `f048788e3afb` | `C+M` | Camundongos/série clínica (0 não loc.) + B07 + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 13 | `ficha-pibit-lucas-aciole-painel-acustico.md` | `ficha-cientifica` | `b81af636606b` | `C+M` | Tab. 7 NRC + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 14 | `frascino-braile-2003-cranioplastia.md` | `ficha-cientifica` | `c8522652bf46` | `C+M` | 31 coelhos/24 semanas (0 não loc.) + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 15 | `gurgel-et-al-2011-orbital-reconstruction.md` | `ficha-cientifica` | `fd1309ebcbdf` | `C+M` | 2 casos/24 meses (0 não loc.) + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 16 | `ignacio-et-al-2002-falha-ossea-caes.md` | `ficha-cientifica` | `d6f778ee376e` | `C+M` | 18 cães/ausência osteointegração + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 17 | `kamaruddin-et-al-2022-tratamento-alcalino-capim-limao.md` | `ficha-cientifica` | `1d4a55ec85fa` | `C+M` | Referência metodológica correlata + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 18 | `kubrusly-et-al-2012-coracoes-artificiais.md` | `ficha-cientifica` | `09efcb6b5c25` | `R` | R3 B01 + R4 Poliquil/50 g + B02 PASS definitivo (`8196793376`) | `homologado-documentalmente` |
| 19 | `leithold-2015-biodegradacao-bioespumas.md` | `ficha-academica` | `99a466f3b8b6` | `C+M` | ASTM G160 30–90 d + B07 + B01 PASS; 10/10 candidatos confirmados como bandas FTIR com `.` de milhar | `homologado-documentalmente` |
| 20 | `lopes-2020-composto-bagaco-cana.md` | `ficha-cientifica` | `dd2d9f749359` | `C` | Ponto nuclear + higiene R3 B07 (`8189723429`, `8194094587`) | `homologado-documentalmente` |
| 21 | `lopes-2020-osb-residuos-bambu.md` | `ficha-cientifica` | `21ba6c67b916` | `C` | Tab. 9 + higiene R3 B07 (`8189723429`, `8194094587`) | `homologado-documentalmente` |
| 22 | `marinho-pu-mamona-bambu-polimeros.md` | `ficha-cientifica` | `dccdcfee6e9a` | `C` | Tab. 1 (0 não loc.) + delta R3 B03 (`8189723429`, `8194094587`) | `homologado-documentalmente` |
| 23 | `medeiros-2023-compositos-pu-quitosana.md` | `ficha-cientifica` | `b77084d5b3b8` | `C` | Tab. 26 + delta R3 B05/B07 (`8189723429`, `8194094587`) | `homologado-documentalmente` |
| 24 | `melo-2023-composto-reparo-madeira.md` | `ficha-cientifica` | `4e7879007708` | `C` | Tab. 12 FRX + delta R3/R4 (`8189723429`, `8194094587`) | `homologado-documentalmente` |
| 25 | `mohd-radzi-ali-et-al-2026-bamboo-fibre-polyurethane-foam.md` | `ficha-cientifica` | `b04c46b5b50e` | `C+M` | Origem poliol não declarada + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 26 | `naccache-tratamentos-bambu-concreto.md` | `ficha-cientifica` | `20336c206c94` | `C+M` | Absorção 96 h + B01 PASS; candidatos numéricos confirmados como derivações curatoriais explícitas (pp. 7, 10) | `homologado-documentalmente` |
| 27 | `oliveira-2019-paineis-eucalipto-couro-pu.md` | `ficha-cientifica` | `b91387fe6007` | `C+M` | MOE e desvio −7,06% + B01 PASS; 7/7 candidatos conferidos no PDF (separador `.` + malha 4,36 mm + 952,1 kg/m³) | `homologado-documentalmente` |
| 28 | `rocha-et-al-2013-pu-mamona-materiais-energeticos.md` | `ficha-cientifica` | `6d5cd243a45a` | `C+M` | Caracterização de bancada + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 29 | `saran-2011-osteogenese.md` | `ficha-academica` | `bce689ceacce` | `C+M` | Leito ósseo/MMP + B01 PASS; 17/17 candidatos confirmados (títulos de seção + arredondamentos de 2 casas no PDF) | `homologado-documentalmente` |
| 30 | `saran-et-al-2014-mmp2.md` | `ficha-cientifica` | `101dbcdb11ba` | `R+M` | MMP-2/MMP-9 + B01/B02 PASS definitivo (`8196793376`) | `homologado-documentalmente` |
| 31 | `silva-1996-resina-pu-mamona-construcao.md` | `ficha-academica` | `e0575aad5fe4` | `C+M` | Tab. 10 + R1/B07 + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 32 | `silvaneto-2026-paineis-pinus-pet-pu.md` | `ficha-cientifica` | `361f8e97a58e` | `C+M` | Tab. 17 + B01 PASS; 9/9 candidatos confirmados (separador `.` + deltas derivados explícitos na Tab. 17) | `homologado-documentalmente` |
| 33 | `teixeira-kuramae-ramalho-1999-mandibula-sem-caco3.md` | `ficha-cientifica` | `73039e3e0ab7` | `C+M` | 60 d sem CaCO3 + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 34 | `teixeira-ramalho-1999-mandibula-caco3.md` | `ficha-cientifica` | `ebecf05ae8f2` | `C+M` | 120 d com CaCO3 (0 não loc.) + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 35 | `usp-2025-bambu-laminado-colado-pu-mamona.md` | `ficha-academica` | `6b93a5f1d73c` | `C+M` | Tab. 10 + Tab. 9 p. 64 conferida (`73,799→73,80`, `74,3975→74,40`, `12,684→12,7`, `30,5955→30,60`) + B01 PASS | `homologado-documentalmente` |
| 36 | `vianna-1997-pu-mamona-tracao.md` | `ficha-cientifica` | `4b1545cbe917` | `R+M` | Tração + B01/B02 PASS definitivo (`8196793376`) | `homologado-documentalmente` |
| 37 | `wei-et-al-2022-tubos-bambu-espuma-pu.md` | `ficha-cientifica` | `319575b2dd0b` | `C+M` | Ruptura e origem não declarada + B01 PASS (`8196793376`) | `homologado-documentalmente` |
| 38 | `zaia-et-al-2015-paineis-particulas-bambu-pu-mamona.md` | `ficha-cientifica` | `63fe085126f3` | `R+M` | Tab. 4 AI + B01/B02 PASS definitivo (`8196793376`) | `homologado-documentalmente` |
| 39 | `certificado-ul94-imperveg-2010.md` | `laudo-ou-certificado-de-ensaio` | `745bc333713d` | `C+M` | Classe própria (`laudo-ou-certificado-de-ensaio`): amostra LCP100267 (0 não loc.) + B01 PASS | `homologado-documentalmente` |
| 40 | `fda-k091382-kryptonite.md` | `documento-institucional` | `d4b07ff4cc87` | `C` | Classe própria (`documento-institucional`): 510(k) + delta R3/R4 (`8189723429`, `8194094587`) | `homologado-documentalmente` |
| 41 | `ficha-tecnica-imperveg-ug132a.md` | `ficha-tecnica-de-produto` | `e760ad200731` | `C+M` | Classe própria (`ficha-tecnica-de-produto`): declaração de fabricante + B01 PASS | `homologado-documentalmente` |
| 42 | `ficha-tecnica-mamonex-rd70.md` | `ficha-tecnica-de-produto` | `c3beb6ff972f` | `C+M` | Classe própria (`ficha-tecnica-de-produto`): 70 kg/m³ indicativos + R2 + B01 PASS | `homologado-documentalmente` |
| 43 | `patente-us-8338498-kryptonite.md` | `documento-de-patente` | `d68f2ba3e13e` | `R+M` | Classe própria (`documento-de-patente`): leitura visual pp. 21–22 + B01/B03 PASS definitivo (`8201315873`) | `homologado-documentalmente` |
