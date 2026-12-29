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
declaracao_ia: "reconciliacao nominal auditavel dos objetos da gaveta PU-VEGETAL no PR #571 (despacho R3); nao estende aceite automaticamente a versoes modificadas"
titulo: "Reconciliação nominal de homologação documental — PU-VEGETAL — R3 (29/12/2026)"
versao: 2
---

# Reconciliação nominal de homologação documental — PU-VEGETAL (R3, 29/12/2026)

Este instrumento reconcilia nominativamente todos os arquivos Markdown da gaveta `docs/analyses/pu-vegetal/` após o despacho `GOAL=PR571_PU_VEGETAL_FECHAMENTO_DOCUMENTAL_TERMINAL_R3` (`issuecomment-8188808246`), separando objetos já homologados (versões inalteradas após a auditoria externa da Editoria Geral) dos objetos modificados neste delta R3 (mantidos em `em-revisao-documental` para conferência residual exclusiva do delta e gate soberano).

**Retificação de competência (Fabio Takwara):** a competência do AntiGravity encerra-se na homologação documental de `PU-VEGETAL` (`ZENODO=FORA_DO_ESCOPO_ANTIGRAVITY`; `HANDOFF=EDITORIA_GERAL_APOS_HOMOLOGACAO`). A preparação do pacote coletivo do Volume 1, metadados, DOI e integração ORCID–Zenodo competem exclusivamente ao agente Hermes (`ORCID-ZENODO-R1`, PR #572).

## 1. Saldo nominal reconciliado (45 objetos citados + síntese + instrumentos)

| Classe documental | Homologados | Em revisão (delta R3 / instrumentos) | Total | Observação |
|---|---:|---:|---:|---|
| Fichas científicas e acadêmicas (universo de 40) | **33** | **7** | 40 | 2 prévias (`napolitano-2024`, `jose-beraldo-2010`) + 31 inalteradas aprovadas na auditoria externa R3; 7 modificadas em B01/B03/B05/B06/B07 aguardam conferência residual do delta |
| Fontes não científicas citadas (universo de 5) | **4** | **1** | 5 | 4 inalteradas aprovadas em suas classes próprias (`patente-us-8338498`, `certificado-ul94`, `ficha-tecnica-imperveg-ug132a`, `ficha-tecnica-mamonex-rd70`); 1 modificada em B04 (`fda-k091382`) aguarda conferência residual |
| Fichas comerciais/rótulos não citadas (lote Boomes) | 0 | 3 | 3 | Não são condição para a síntese; mantidas em `em-revisao-documental` |
| Síntese canônica única + espelho determinístico | 0 | 2 | 2 | `LEITURA_estado-da-arte-pu-vegetal.md` (v5, SHA-256 `2aedd9ec930c...`) e `estado-da-arte.md` (corpo idêntico `3ae70cd21263...`); aguardam conferência residual do delta B01–B08 e gate soberano |
| Instrumentos, índice, mapas, agenda, encaminhamento Art. 11.9 e pacote Sol | 0 | 18 | 18 | Fora da contagem de fichas científicas |
| Pareceres da auditoria interna Teco | 0 | 3 | 3 | `auditoria_interna_teco/{BRIEF,PARECER,PARECER_PU-VEGETAL_R1}.md` |
| **Total de arquivos `.md` na gaveta** | **37** | **34** | **71** | 68 com frontmatter validado (`validate_frontmatter.py --strict`: 0 erros) + 3 em `auditoria_interna_teco/` |

**Artefatos HTML históricos (intactos byte a byte):** `LEITURA_estado-da-arte-pu-vegetal.html` e `PACOTE_PU_VEGETAL_HTML.html` não foram gerados nem modificados.

## 2. Relação nominal — 37 objetos homologados documentalmente

- **2 fichas científicas com homologação prévia preservada:** `napolitano-2024-paineis-sanduiche-bambu-pu-mamona-umidade.md`, `jose-beraldo-2010-bambusa-vulgaris-pu-ricino.md` (delta mínimo R2 registrado para conferência residual).
- **31 fichas científicas/acadêmicas inalteradas neste delta R3, homologadas sob ato soberano (`issuecomment-8188808246`):** `araujo-1992-pu-oleoquimicos.md`, `bertolini-2011-paineis-pinus-ccb-pu-mamona.md`, `bertolini-et-al-2014-paineis-pinus-cca-pu-mamona.md`, `cangemi-santos-claro-neto-2010-revolucao-verde-mamona.md`, `carvalho-2023-paineis-casca-mamona-pu.md`, `cazella-2022-paineis-pinus-pet-pu.md`, `chen-tai-2018-castor-oil-polyurethane-bamboo-charcoal.md`, `ciencia-florestal-2026-revestimento-pu-mamona-osb.md`, `costa-2022-propriedades-eletricas-pu-mamona.md`, `dias-2024-absorcao-fibras-compostos.md`, `dontos-2005-fio-lifting-biologico.md`, `ficha-pibit-lucas-aciole-painel-acustico.md`, `frascino-braile-2003-cranioplastia.md`, `gurgel-et-al-2011-orbital-reconstruction.md`, `ignacio-et-al-2002-falha-ossea-caes.md`, `kamaruddin-et-al-2022-tratamento-alcalino-capim-limao.md`, `leithold-2015-biodegradacao-bioespumas.md`, `mohd-radzi-ali-et-al-2026-bamboo-fibre-polyurethane-foam.md`, `naccache-tratamentos-bambu-concreto.md`, `oliveira-2019-paineis-eucalipto-couro-pu.md`, `rocha-et-al-2013-pu-mamona-materiais-energeticos.md`, `saran-2011-osteogenese.md`, `saran-et-al-2014-mmp2.md`, `silva-1996-resina-pu-mamona-construcao.md`, `silvaneto-2026-paineis-pinus-pet-pu.md`, `teixeira-kuramae-ramalho-1999-mandibula-sem-caco3.md`, `teixeira-ramalho-1999-mandibula-caco3.md`, `usp-2025-bambu-laminado-colado-pu-mamona.md`, `vianna-1997-pu-mamona-tracao.md`, `wei-et-al-2022-tubos-bambu-espuma-pu.md`, `zaia-et-al-2015-paineis-particulas-bambu-pu-mamona.md`.
- **4 registros não científicos inalterados neste delta R3, homologados em suas classes próprias (sem equiparação a validação científica):** `patente-us-8338498-kryptonite.md` (`documento-de-patente`), `certificado-ul94-imperveg-2010.md` (`laudo-ou-certificado-de-ensaio`), `ficha-tecnica-imperveg-ug132a.md` (`ficha-tecnica-de-produto`) e `ficha-tecnica-mamonex-rd70.md` (`ficha-tecnica-de-produto`).

## 3. Relação nominal — 8 fichas/registros modificados no delta R3 + síntese canônica v5 (em `em-revisao-documental` para conferência residual do delta)

1. `kubrusly-et-al-2012-coracoes-artificiais.md` — B01 (tempos 7/20/30/40 dias, Wilcoxon/Kruskal-Wallis/binomial, fibrose pp. 396–398, coautores reais da p. 392).
2. `marinho-pu-mamona-bambu-polimeros.md` — B03 (absorção 10%/15%/20% sem amostra livre de resina; distinção de afirmação dos autores sobre COVs vs. evidência medida).
3. `barbirato-2022-osb-bambu-pu.md` — B03 (explicitação de `COV` = coeficiente de variação na §7).
4. `fda-k091382-kryptonite.md` — B04 (limite regulatório histórico de rotulagem sem converter em proibição absoluta de vertebroplastia).
5. `medeiros-2023-compositos-pu-quitosana.md` — B05 (extremos `0,069` e `1,089 MPa` atribuídos corretamente às formulações expandidas `PU75QP25E` e `PU95QP5E` da Tabela 26) + B07 (4 links `file://` removidos).
6. `melo-2023-composto-reparo-madeira.md` — B06 (distinção entre análise elementar/óxidos por FRX e interpretação de compatibilidade com CCA) + B07 (1 link `file://` removido).
7. `lopes-2020-composto-bagaco-cana.md` — B07 (2 links `file://` removidos).
8. `lopes-2020-osb-residuos-bambu.md` — B07 (2 links `file://` removidos).
9. `LEITURA_estado-da-arte-pu-vegetal.md` (v5) e espelho `estado-da-arte.md` — B01–B08 aplicados integralmente, 42 referências ABNT reconciliadas, séries econômicas não validadas de `MAMONA-AGROENERGIA` explicitamente adiadas (Art. 11.9) e jargão de bastidor removido da prosa pública.
