---
schema: ACERVO_FICHA_R1
tipo_documental: documento-institucional
estado_documental: homologado-documentalmente
homologacao_automatica: false
homologado_por: "Fabio Takwara (ato soberano expresso em 2026-12-28)"
versao: 1
data_revisao: 2026-12-28
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
titulo: "IBGE / PNUD / Ipea (Pesquisa 37): Série histórica do IDHM das 27 Unidades da Federação (1991–2021) — recorte Acre"
titulo_original: "API IBGE Pesquisas — Pesquisa 37 (Índice de Desenvolvimento Humano — IDH/IDHM, Indicador 30255, PNUD/Ipea)"
autores:
  - "Instituto Brasileiro de Geografia e Estatística (IBGE)"
  - "Programa das Nações Unidas para o Desenvolvimento (PNUD)"
  - "Instituto de Pesquisa Econômica Aplicada (Ipea)"
ano: 2021
veiculo: "API oficial do IBGE Cidades@ (servicodados.ibge.gov.br/api/v1/pesquisas/37), série 1991–2021 para as 27 UFs"
identificador: "IBGE Pesquisa 37 / Indicador 30255"
licenca: "dados públicos abertos oficiais do IBGE/PNUD/Ipea"
fonte_primaria: "JSON oficial integral retornado pela API servicodados.ibge.gov.br em 2026-12-27 (27 Unidades da Federação, 1991–2021)"
fonte_url: "https://servicodados.ibge.gov.br/api/v1/pesquisas/37/resultados/11|12|13|14|15|16|17|21|22|23|24|25|26|27|28|29|31|32|33|35|41|42|43|50|51|52|53"
pacote_fonte_privado: "gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/soberania-social-auditoria-20261205/pdf/ibge-pnud-idhm-27ufs-1991-2021.json"
drive_id: "18xEHJcceFhSCoYEj8yWyVhC18T-KxQ8g"
hash_sha256: "400492e3d3ddd24be08c754a84252c1cecbd513cb11be56a61a29314acf4d57e"
hash_verificado_em: "2026-12-27"
arquivo_bytes: 10488
recibo_custodia: "RECIBO_CUSTODIA_BIOECONOMIA_ACRE_20261227.json"
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA; homologação documental conferida por ato soberano de Fabio Takwara em 2026-12-28"
declaracao_ia: "ficha R4 produzida a partir do JSON oficial da API do IBGE custodiado no Drive (SHA-256 conferido em 2026-12-27); homologada documentalmente por ato expresso de Fabio Takwara em 2026-12-28 (ATA_DE_HOMOLOGACAO_20261228.md)"
---

# IDHM das Unidades da Federação (IBGE / PNUD / Ipea, 1991–2021) — recorte Acre

## 1. Identidade documental, proveniência e objeto

**Fato da fonte.** Extrato oficial da **Pesquisa 37 (Indicador 30255 — IDH/IDHM)** disponibilizado pela API pública do IBGE (`servicodados.ibge.gov.br/api/v1/pesquisas/37`), compilando os valores estaduais calculados pelo Programa das Nações Unidas para o Desenvolvimento (PNUD) para os anos censitários (1991, 2000 e 2010) e pelo Ipea/PNUD/FJP para a série anual da PNAD Contínua (2012 a 2021), para todas as **27 Unidades da Federação** (JSON custodiado em 2026-12-27).

## 2. Resultados para o Acre e posição relativa entre as 27 UFs

**Fato da fonte.** Valores extraídos diretamente do indicador `30255` (localidade `12` = Acre) comparados ao conjunto das 27 UFs no mesmo JSON:

| Ano / Recorte | IDHM do Acre | Posição do Acre (entre 27 UFs) | Referência de extremos na mesma base |
|---|---:|---:|---|
| 1991 (Censo) | 0,402 | — | DF 0,616; MA 0,357 |
| 2000 (Censo) | 0,517 | — | DF 0,725; AL 0,471 |
| **2010 (Censo)** | **0,663** | **21ª / 27** | 1º DF (0,824); abaixo do AC: BA (0,660), PB (0,658), PI/PA (0,646), MA (0,639), AL (0,631) |
| 2019 (PNADc) | 0,739 | — | DF 0,859 |
| 2020 (PNADc) | 0,746 | — | DF 0,829 |
| **2021 (PNADc)** | **0,710** | **16ª / 27** | 1º DF (0,814); abaixo do AC: SE (0,702), AM/RO (0,700), RR (0,699), PB (0,698), BA (0,691), PI/PA (0,690), AP (0,688), AL (0,684), MA (0,676) |

**Interpretação curatorial (rigor frente a afirmações superlativas).** Os dados oficiais custodiados mostram uma realidade matizada que impede simplificações inexatas: no Censo de 2010, o Acre ocupava a **21ª posição** entre as 27 UFs (`0,663`, entre os sete piores do país); na série anual da PNAD Contínua até 2021 (ano de queda generalizada pós-pandemia), o Acre aparece em **16º lugar** (`0,710`), ainda na metade inferior do país, mas acima de onze outros estados. Portanto, com base estritamente neste registro oficial custodiado, **não se deve afirmar que o Acre tem o pior IDHM do país em 2021**, mas sim registrar suas posições reais (`21º` no Censo 2010 e `16º` na série 2021) ao lado dos indicadores em que o estado figura efetivamente nos piores patamares nacionais (saneamento no Censo 2022 e feminicídio no Anuário FBSP 2026).

## 3. Limites declarados e condições de transferência

- **Teto temporal desta API (2021):** a API pública do IBGE (`pesquisas/37`) cobre até 2021. Embora haja referência pública a atualizações posteriores do *Radar IDHM* (2012–2024) no portal do PNUD, o PDF dessa edição retornou HTTP 403 na data da coleta e não foi custodiado; por isso, **apenas os valores verificados de 2010 e 2021 do arquivo custodiado entram como dado medido** no estado da arte.
- **Ausência de subíndices no JSON:** o indicador `30255` traz apenas o IDHM composto, sem desagregação de Renda, Longevidade e Educação.

## 4. Relações científicas e destino editorial

- **Relação com o estado da arte [Soberania Social](ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md):** fornece o indicador oficial verificado de desenvolvimento humano do Acre na seção *A bioeconomia e a floresta em pé*, em conjunto com [IBGE (2024)](ibge-censo-2022-caracteristicas-domicilios.md), [Jordão/AC (2022)](jordao-ac-censo-2022-esgoto.md), [Trata Brasil (2024/2025)](trata-brasil-2025-ranking-saneamento.md) e [FBSP (2026)](fbsp-2026-anuario-seguranca-publica-20ed.md).
- **Situação documental:** homologada documentalmente por ato expresso de Fabio Takwara em 28 de dezembro de 2026 (`ATA_DE_HOMOLOGACAO_20261228.md`).

## 5. Referência ABNT e custódia

**Referência ABNT:** INSTITUTO BRASILEIRO DE GEOGRAFIA E ESTATÍSTICA; PROGRAMA DAS NAÇÕES UNIDAS PARA O DESENVOLVIMENTO; INSTITUTO DE PESQUISA ECONÔMICA APLICADA. **Índice de Desenvolvimento Humano Municipal (IDHM) — Unidades da Federação (1991–2021)**. Pesquisa 37, Indicador 30255. Rio de Janeiro: IBGE Cidades@ API, [2021].

**Custódia verificada:** JSON oficial custodiado no Drive pessoal (`drive_id: 18xEHJcceFhSCoYEj8yWyVhC18T-KxQ8g`; SHA-256 `400492e3d3ddd24be08c754a84252c1cecbd513cb11be56a61a29314acf4d57e`, conferido em 2026-12-27; recibo `RECIBO_CUSTODIA_BIOECONOMIA_ACRE_20261227.json`).
