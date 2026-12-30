---
schema: ACERVO_REGISTRO_CUSTODIA_R4
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
versao: 2
homologacao_automatica: false
titulo: "Registro de custódia canônica — lote de fontes primárias e complementação F05/F07 (29/12/2026)"
data_revisao: 2026-12-29
responsavel_curadoria: Fabio Takwara
gaveta: mercado-e-atores
frente: MERCADO-E-ATORES
declaracao_ia: "registro de custódia produzido com conferência de SHA-256 por leitura de retorno em gdrive-pessoal-rw"
---

# Registro de custódia canônica — lote `mercado-e-atores-fontes-primarias-20261229`

**Destino canônico:** `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/mercado-e-atores-fontes-primarias-20261229`  
**Manifesto no remoto:** `MANIFESTO_CUSTODIA.json` (10 objetos oficiais, **1.467.412 bytes** no total)  
**Conferência:** 10/10 objetos conferidos por leitura de retorno (`rclone hashsum` / `rclone cat | shasum -a 256`) em 29/12/2026 (7 objetos iniciais do PR `#579` + 3 objetos da complementação dirigida F05/F07).

| Arquivo | Bytes | SHA-256 (conferido por leitura de retorno no Drive) | Papel documental |
|---|---:|---|---|
| `camara_req_243_2025_inteiro_teor_2580060.pdf` | 104.033 | `c454c1dd38c1ab1042ffb96da1b6b1b7b153aadb471ba89a6b93b08dbb23ed9a` | PDF oficial integral do REQ 243/2025 (CAPADR, Dep. Giovani Cherini) |
| `camara_req_243_2025_detalhe_2580060.json` | 1.396 | `7bfecf772b85bfcb1454458119021b3379ace98eb2020b1b398fc4a33af3a1b1` | Metadados oficiais da proposição ID `2580060` (API Câmara) |
| `camara_req_243_2025_tramitacoes_2580060.json` | 2.146 | `a4f92c4c6f0a1e50852d708a0f671115af8b77067d9b33327aa694d2adb01cb6` | Histórico oficial de tramitação (03/11 → 12/11 → 16/12/2025) |
| `camara_audiencia_capadr_20251216_evento_80452.json` | 4.284 | `6013df20f30a560188d9e00e3a2e9f7acad571f2e3eae5ea0b9db281a6661f75` | Registro oficial da Audiência Pública de 16/12/2025 e lista de convidados |
| `camara_audiencia_capadr_20251216_deputados_80452.json` | 10.229 | `de6a728f0f296d0f3386ef5cbed3a621c29c4aee771268d7554dc8002c44b18d` | Lista oficial de 29 deputados com presença registrada no Evento `80452` |
| `camara_audiencia_capadr_20251216_notas_taquigraficas_80452.pdf` | 448.332 | `5326fa0ff6cfbf62f2599fadaa5e8e617529b6ba272e66e4326506d82b664aea` | **F05:** Notas taquigráficas oficiais do Evento `80452` (23 pp., *"Registro oficial sem redação final"*, Escriba/Câmara) |
| `incra_noticia_acordo_ma_pb_5700_familias.html` | 414.968 | `f11bbdc85441a9f32fd9ac1f4d447d22c2240144f420b9b98b36bd372f0c7da2` | **F07:** Notícia oficial INCRA (29/06/2026) — Acordo PGFN/MDA/AGU/INCRA–Grupo João Santos (28 imóveis, 72,5 mil ha, 33 assentamentos, 5.792 famílias) |
| `incra_noticia_pb_470_familias_2026.html` | 411.974 | `8ab68653f6e12ad3ee56470daaa88a97a9563dc6d995ae69ea8fafb98a23119b` | **F07:** Notícia oficial INCRA/PB (23/11/2026) — PAs Arcanjo Belarmino (Portaria nº 2.056/2026) e Orlando Bernardo (Portaria nº 2.060/2026), 6.550 ha / 970 famílias na PB |
| `planalto_decreto_11995_2024_terra_da_gente.html` | 60.769 | `40e504bdea9589b02e92bac0470ce001408ce826b2dbd512a0b2cfcef1145360` | Texto oficial do Decreto nº 11.995/2024 (Planalto — Terra da Gente) |
| `planalto_lei_12484_2011_pnmcb.html` | 9.281 | `11aebb86ff6efa5cbd5e8ffa89ffa0efe932543fc41e5867d8e81ac098e0b5b7` | Texto oficial da Lei nº 12.484/2011 (Planalto — PNMCB) |

## Alvos não adquiridos nesta rodada (restrições técnicas respeitadas)

Em conformidade com as regras de acesso e o encerramento da pesquisa prospectiva, nenhuma barreira anti-bot ou restrição de endpoint foi contornada:

- **Trilogia INBAR 2024 (*Bamboo Market and Value Chain in Brazil*, *Bamboo Roadmap for Brazil* e *Estimation and Analysis of Bamboo Resources and Species Distribution in Brazil*):** a API REST pública do portal `inbar.int` retornou HTTP 405 (*Not Allowed*). Pendente de download manual pelo operador para eventual subida futura à custódia canônica.
- **Relatórios de Sustentabilidade da FS (2023/2024 e 2024/2025):** o portal corporativo `fs.agr.br` apresentou proteção de gateway/Cloudflare e foi descartado automaticamente pela verificação de integridade.
- **Portarias integrais do DOU e matrículas fundiárias dos 31 assentamentos anunciados no Maranhão (Grupo João Santos):** o Decreto nº 11.995/2024 e os dois registros oficiais do INCRA (29/06/2026 e 23/11/2026) já estão custodiados acima; o Termo de Transação Individual integral da PGFN, as portarias individuais do Maranhão e as matrículas/polígonos georreferenciados seguem pendentes de obtenção formal.
