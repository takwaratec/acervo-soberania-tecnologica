# LOTE 1 — Custódia das fontes da frente CIENCIA-CIDADA

Data da captura: 2026-12-16. Método: curl -sSL com UA AcervoTakwara/1.0. Estado: documental, não homologado.

| id | fonte | URL | estado | motivo/uso |
|---|---|---|---|---|
| L1-01 | ECSA — Ten Principles (página oficial) | https://www.ecsa.ngo/10-principles | CUSTODIADO | sustenta princípios 1–10 |
| L1-02 | ECSA — registro Zenodo 5127534 (API) | https://zenodo.org/api/records/5127534 | CUSTODIADO | existência/data do documento |
| L1-03 | UNESCO Open Science (página) | https://www.unesco.org/en/open-science | BLOQUEADO | 403 administrativo; evidência em _quarentena |
| L1-03b | UNESCO Recommendation (unesdoc PDF) | https://unesdoc.unesco.org/ark:/48223/pf0000379949 | BLOQUEADO | 403; evidência em _quarentena |
| L1-04 | ORCID — artigo what-is-my-ORCID-iD | https://support.orcid.org/hc/en-us/articles/360006897334-What-is-my-ORCID-iD-and-how-should-I-use-it- | BLOQUEADO | Cloudflare "Just a moment"; evidência em _quarentena |
| L1-04b | ORCID — página institucional | https://info.orcid.org/ | CUSTODIADO | genérica; NÃO sustenta gratuidade/abertura a qualquer pessoa |
| L1-05 | Zenodo — Policies | https://about.zenodo.org/policies/ | CUSTODIADO | depósito aberto, preservação, 50 GB |
| L1-06 | Zenodo — DOI versioning | https://zenodo.org/help/versioning | CUSTODIADO | DOI por versão + DOI-conceito |
| L1-07 | Senado — e-Cidadania, como funciona | https://www12.senado.leg.br/ecidadania/comofuncionaideia | CUSTODIADO | ideia → SUG; quórum e prazo a conferir no texto |
| L1-08 | Câmara — Sugestão Legislativa (CLP) | https://www.camara.leg.br/sugestao-legislativa | CUSTODIADO | exigência de entidade + documentos |
| L1-09 | ICMJE — autoria e contribuidores | https://www.icmje.org/recommendations/browse/roles-and-responsibilities/defining-the-role-of-authors-and-contributors.html | CUSTODIADO | 4 critérios; sem exigência de vínculo |
| L1-10 | CNS Res. 466/2012 (BVS, html) | https://bvsms.saude.gov.br/bvs/saudelegis/cns/2013/res0466_12_12_2012.html | CUSTODIADO | pesquisador sem vínculo → CONEP indica CEP |
| L1-11 | CNS Res. 510/2016 (BVS, html) | https://bvsms.saude.gov.br/bvs/saudelegis/cns/2016/res0510_07_04_2016.html | CUSTODIADO | dispensas do sistema CEP/CONEP |
| L1-12 | Bonney et al. 2009 (página OUP) | https://doi.org/10.1525/bio.2009.59.11.9 | CUSTODIADO | registro + resumo; texto integral paywall, NÃO custodiado |
| L1-13 | Zenodo API — recorde 21777146 | https://zenodo.org/api/records/21777146 | CUSTODIADO | dataset Edição 2026.1, metadados |
| L1-14 | OpenAlex — obras do ORCID | https://api.openalex.org/works?filter=author.orcid:0000-0001-8815-3885&per-page=100 | CUSTODIADO | 12 resultados em 29/11/2026; base muda |
| L1-15 | COPE — caso independent researchers | https://publicationethics.org/guidance/case/can-researchers-no-institutional-affiliation-be-authors | BLOQUEADO | Cloudflare; evidência em _quarentena |
| L1-16 | CNS Res. 466/2012 (gov.br, PDF) | https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2012/resolucao-no-466.pdf | CUSTODIADO | binário %PDF, 117127 bytes; par do L1-10 |
| L1-17 | ORCID — registro público 0000-0001-8815-3885 | https://pub.orcid.org/v3.0/0000-0001-8815-3885/record | CUSTODIADO | identidade verificável do pesquisador |
| L1-18a | ECSA — Ten Principles (PDF inglês, 1 p.) | https://zenodo.org/api/records/5127534/files/ECSA_Ten_Principles_of_CS_English.pdf/content | CUSTODIADO | texto integral; citação canônica 2015 |
| L1-18b | ECSA — Dez princípios (PDF português, 1 p.) | https://zenodo.org/api/records/5127534/files/ECSA_Ten_principles_of_CS_Portuguese.pdf/content | CUSTODIADO | trad. Patrícia Tiago; base das fichas |

Consequência para a peça: trechos sustentados por L1-03 (UNESCO), L1-04 (gratuidade/abertura ORCID) e L1-15 (COPE) estão sem custódia — a reescrita com custódia declarada deve rebaixá-los a apontamento com lacuna ou removê-los até desbloqueio. Nada segue para ficha sem binário custodiado.

## Fichas produzidas (padrão R4, 9 seções + nota de régua)

12 fichas em `fichas/`, estado `em-revisao-documental`, sem homologação: ecsa-2015-dez-principios-ciencia-cidada · zenodo-sd-politicas-repositorio · zenodo-sd-versionamento-doi · senado-sd-ideia-legislativa-ecidadania · camara-sd-sugestao-legislativa-clp · icmje-sd-criterios-autoria · cns-2012-resolucao-466-etica · cns-2016-resolucao-510-etica-chs · bonney-2009-citizen-science-bioscience (registro, sem integral) · zenodo-2026-acervo-soberania-2026-1 · openalex-2026-obras-orcid (retrato 11 em 16/12) · orcid-2026-registro-pesquisador. Gate de fidelidade: 44 literais «» conferidos contra custódia, 0 divergências (2026-12-16). UNESCO e COPE: sem ficha (fonte bloqueada, item de lacuna). Divergência de ORCID do dataset (0009-0002-6044-2583 vs 0000-0001-8815-3885) registrada nas fichas como pendência.
