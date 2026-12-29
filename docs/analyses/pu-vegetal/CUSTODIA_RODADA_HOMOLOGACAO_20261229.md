---
schema: ACERVO_REGISTRO_DE_CUSTODIA
gaveta: pu-vegetal
frente: PU-VEGETAL
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
data_revisao: 2026-12-29
responsavel_curadoria: "Fabio Takwara"
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "registro de medicao, varredura local, busca recente OpenAlex 2024-2026, custodia no Drive pessoal por rclone hashsum sha256 e reprocessamento R4 de 21 fichas; nao e homologacao"
titulo: "Custodia, varredura local, busca recente e fechamento R4 das 21 fichas — PU-VEGETAL — 29/12/2026"
versao: 1
---

# Rodada de fechamento R4 e custódia — PU-VEGETAL, 29/12/2026

## 1. Fechamento das 21 fichas herdadas sem âncora e saneamento de estado

Na abertura do reprocessamento (`MAPA_DE_REPROCESSAMENTO_PU_VEGETAL_20261216.md` e `RECORTE_PU_VEGETAL_R1.json`), o recorte herdado de 36 fichas registrava **21 fichas sem âncora de página** e **2 fichas marcadas indevidamente como `homologado-documentalmente`** (`chen-tai-2018-castor-oil-polyurethane-bamboo-charcoal.md` e `mohd-radzi-ali-et-al-2026-bamboo-fibre-polyurethane-foam.md`).

Nesta rodada (29/12/2026), todas as **21 fichas** foram lidas diretamente contra os PDFs originais custodiados em `_privado/` via PyMuPDF (`fitz`), ampliadas ao Método R4 (`docs/metodologia.md`), ancoradas com paginação verificada (`p. X` / `pp. X–Y`) e alinhadas ao Manual de Redação Takwara vigente na `main`:

- **Fichas do recorte R1 com âncora de página:** 36 de 36 (antes: 15 de 36; zeradas as 21 pendências).
- **Fichas marcadas indevidamente como `homologado-documentalmente`:** 0 (as 2 fichas foram corrigidas para `em-revisao-documental` e reescritas integralmente a partir dos PDFs de 12 e 17 páginas).
- **Correções factuais críticas reveladas pela conferência direta nos PDFs:**
  - `leithold-2015-biodegradacao-bioespumas.md`: corrigidos título real, curso/campus (Química Tecnológica, UTFPR Curitiba), orientação (Profa. Dra. Juliana Kloss Weber) e duração real do ensaio ASTM G160 (30, 60 e 90 dias, não apenas 30 dias).
  - `silvaneto-2026-paineis-pinus-pet-pu.md`: identificada inversão no Resumo/Abstract ("10% PET e 25% PUR") frente à Metodologia e Conclusão (**65% Pinus, 25% PET e 10% PUR**).
  - `wei-et-al-2022-tubos-bambu-espuma-pu.md` e `mohd-radzi-ali-et-al-2026-bamboo-fibre-polyurethane-foam.md`: demarcado explicitamente que os PDFs **não declaram a origem do poliol/espuma** (sem converter ausência de declaração de mamona em prova de origem petroquímica, nem em evidência de PU vegetal).
  - `melo-2023-composto-reparo-madeira.md`: registrado achado de preservante CCA no FRX/DRX e anomalias metrológicas da fonte original (densidade 31,25–62,50 g/cm³, `n = 1` nas peças de madeira).

## 2. Varredura de diretórios locais por fontes perdidas

Foram varridos `_privado/`, `Acervo_Takwara_Custodia/`, `TRIAGEM BRUTA/`, `UnB/`, `fabrica-modelo/`, `Zenodo/`, `BambuBR/` e `TakwaraTec-Laboratorio-Editorial/`:

- **Recuperada e custodiada como fonte primária (nova ficha):**
  - `Cangemi, Santos & Claro Neto (2010)` — *A Revolução Verde da Mamona*, *Química Nova na Escola*, v. 32, n. 1, pp. 3–8 (localizada em `UnB/Mulheres_Bioeconomia_Amazonia/docs/Arquivo Takwara/06_REFERENCIAS/pdfs/2010 - ReoluçãoVerdeMamona.pdf`, coautoria de Salvador Claro Neto, IQSC-USP São Carlos).
- **Integrada a partir de extração local já custodiada (nova ficha):**
  - `Rocha et al. (2013)` — *Síntese de poliuretanos modificados por óleo de mamona empregados em materiais energéticos*, *Química Nova*, v. 36, n. 6, pp. 793–799 (já em `_privado/governanca-operacional/extracoes/pu-vegetal/mamona-20261216/` e no Drive `pu-vegetal-20261218/`).
- **Handoff do PR #480 (`BAMBU-PASSIVO-AMBIENTAL`) integrado (3 novas fichas):**
  - `Bertolini (2011)` (V01), `Bertolini et al. (2014)` (V02) e `Zaia et al. (2015)` (V03), registrando que a aglutinação de resíduos tratados com CCB/CCA foi ensaiada mecanicamente, mas a neutralização química e a contenção de lixiviação não foram demonstradas, e que a destinação de resíduo tratado compete à frente emissora. `Lopes et al. (2021)` (V04) não foi duplicado, conforme decisão do plano, por derivar de `lopes-2020-osb-residuos-bambu.md` (relação registrada na ficha).
- **Materiais locais triados e mantidos fora do corpus primário:** notas secundárias/relatórios não acadêmicos na pasta `UnB/.../Imperveg/` (`Pesquisa Imperveg 2026.pdf`, `Imperveg_ Brasil vs UEl.pdf`, `Biopolímeros, Bambu e Construções Resilientes.pdf`, notícia `2023-Estudo Propõe Bambu e Mamona na Construção Civil.pdf`) e artigo de resina epóxi-TPU petroquímica em `ago_27_VOCs/` (Liu et al.).

## 3. Consulta à literatura recente (OpenAlex, 2024–2026)

Busca estruturada via API OpenAlex (`title_and_abstract.search` e `title.search` para `"castor oil" polyurethane bamboo`, `"castor oil" polyurethane` e `"Ricinus communis" polyurethane`, 2024–2026):

- **Obtidos em acesso aberto, custodiados localmente e no Drive pessoal, e fichados no Método R4:**
  1. **Nabizadeh, M. (2025)** — *Assessment of glued laminated bamboo (Dendrocalamus asper) using polyvinyl acetate and castor oil-based polyurethane resins for sustainable construction* (Dissertação de Mestrado, FZEA-USP, orientação Prof. Dr. Holmer Savastano Jr., DOI `10.11606/d.74.2025.tde-03092026-115157`).
  2. **Lopes Júnior, W. E. et al. (2026)** — *Assessment of beeswax and castor oil-based polyurethane coatings on the durability and color stability of waste wood OSBs* (*Ciência Florestal*, v. 36, e88003, DOI `10.5902/1980509888003`).
- **Localizados em metadados mas bloqueados por paywall/403/503 (`NAO_MEDIDO`, sem ficha):**
  - *Results in Engineering* (2026), DOI `10.1016/j.rineng.2026.113327` (HTTP 403 ScienceDirect);
  - *Discover Applied Sciences* (2026), DOI `10.1007/s42452-026-09546-5` (HTTP 503 Springer);
  - *RSC Advances* (2026), DOI `10.1039/d6ra02212j` e *ACS Omega* (2025), DOI `10.1021/acsomega.5c02165` (HTTP 403);
  - Artigos fechados 2025–2026 em *Composite Interfaces*, *European Journal of Wood and Wood Products*, *Wood Material Science & Engineering*, *JMEPEG* e *Radiation Physics and Chemistry* (todos sem acesso aberto; registrados como lacuna externa).

## 4. Custódia verificada no Google Drive pessoal (`rclone hashsum sha256`)

Destino remoto: `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/pu-vegetal-20261229/` (além dos 36/36 PDFs já verificados em `pu-vegetal-20261218/`, do lote `bambu-science-r1` para Napolitano 2024 e do lote `bambu-passivo-ambiental-auditoria-20261223` para V01–V03).

| Arquivo no Drive (`pu-vegetal-20261229/`) | Origem | SHA-256 local = SHA-256 Drive |
|---|---|---|
| `cangemi-santos-claro-neto-2010-revolucao-verde-mamona.pdf` | Varredura local (`UnB/.../06_REFERENCIAS/pdfs/`) | `d42921ec451fd8eb981dbf43cd13f2abf67be59d774f688d33f5458fe6a49ab0` |
| `ciencia-florestal-2026-beeswax-castor-pu-osb-durability.pdf` | OpenAlex / *Ciência Florestal* 2026 (OA) | `5869af45c8b8ca4b91ad4f6db93c3e29c4aa461322cfeed93db036d5b87023f0` |
| `jose-beraldo-2010-bambusa-vulgaris-pu-ricino.pdf` | Lote local `pu-vegetal-2026-12-24` (subido ao Drive) | `70c98782643c068ab28759923c6fac4d7ae67a151534b2f568d30ef07cfcc375` |
| `usp-2025-glued-laminated-bamboo-castor-pu.pdf` | OpenAlex / Biblioteca Digital de Teses USP (OA) | `11750fa927f44f1205954f28434f5a0dc09aa7d2f56b5860d5579f8205b6935b` |

## 5. O que este registro não é

Não é homologação, não substitui auditoria independente (Teco/Sol) e não autoriza publicação automática.
