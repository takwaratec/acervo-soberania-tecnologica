---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Soberania Social — rodada Sol R4: índice do pacote (apreciação editorial da v13)"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-20
---

# Rodada Sol R4 — o que o auditor recebe

Pedido do soberano (20/12/2026, áudio): *«fechar o pacote sol para apreciação do conteúdo com
liberdade para reformulação, revisões, adequação de texto, diagramação e outros apontamentos».*

## Entrada

- `BRIEF_SOL_R4_APRECIACAO_V13.md` — perguntas A–E e limites.
- Objeto: `ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md` (83.551 B, sha256 `0ff1d840e67906b2…`),
  cópia congelada em `material/PUBLICADO_prosa.md` (mesmos bytes e sha256).
- Derivado: `ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.html` (93.371 B, `931b926e20491204…`),
  cópia em `material/PUBLICADO_leitura.html`.
- ZIP `ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.zip` (34.843 B, `bdbb8c2c…`) fica na gaveta, não
  no material; contém o mesmo HTML.
- Gerador determinístico copiado em `material/gerar_html_estado_da_arte_soberania.py`.

## Material de consulta (no pacote, 75 arquivos, 1.751.267 B)

- `material/fichas/*.md` — 44 fichas: as 41 da R3 mais as três novas de 20/12/2026
  (UnB História, UnB Notícias 2017, Jornal da Unicamp 2026);
- `material/fontes-web-20261220/*.md` — texto das três capturas web novas;
- `material/biografias-dos-autores-fontes.md` — fontes e hashes das capturas;
- `material/AUDITORIA_TECO_V13.md` e `material/auditoria_v13_teco/` (18 pareceres) — auditoria interna Teco/Luna da v13 (18 rodadas, R18 OK);
- `material/estado-da-arte-regulamentacao-lei-bambu.md` — fonte da situação "sem decreto";
- `material/MANIFESTO_FONTES_SOL.json` — 46 PDFs em custódia privada (sha256, ficha, gaveta);
- `material/CONFERENCIA_DE_CUSTODIA_20261218.md` — conferência de custódia (46 de 46);
- `material/REVISITA_FRENTES_20261218.md` — estado medido das gavetas citadas;
- `material/os-tupinamba-em-rouen-e-o-horror-de-montaigne.md` — nota citada na v12/v13.

## Linha do tempo das rodadas

- **R1** — 2026-12-16, objeto v12 72.085 B `97eb4c04…`, `CORRIGIR_ANTES` (F01–F10);
  correções registradas em `auditoria_sol_r1/` (na gaveta, fora deste pacote).
- **R2** — 2026-12-16, brief e índice sobre o objeto corrigido (`auditoria_sol_r2/`), 76.050 B
  `59610a72…`; sem parecer registrado no repositório (na gaveta, fora deste pacote).
- **R3** — 2026-12-18, consultoria editorial do corpus do Release 2; objeto v12 78.602 B
  `50c6d06d…`; 48 arquivos em `auditoria_sol_r3/material/` (na gaveta, fora deste pacote); auditoria interna Teco T1–T4, T4 OK.
- **R4** — esta: apreciação editorial do conteúdo da v13 (a porta de entrada do Almanakê Takwara
  e da regulamentação da Lei do Bambu), com liberdade para reformulação, revisões, adequação de
  texto, diagramação e outros apontamentos.

## O que o auditor NÃO deve esperar encontrar, e por que não pode estar lá

- **PDFs de terceiros não viajam no repositório.** Vivem em custódia privada, referenciados por
  sha256; o que o repositório publica é a ficha com âncora e página. A custódia é a pasta do
  Drive `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/soberania-social-auditoria-20261205/pdf/`
  (46 de 46 conferidos em 18/12/2026).
- **Não há inventário de programas públicos.** O corpus é de obras.
- **A v13 está em revisão documental**; a apreciação editorial não é homologação. Homologação
  é reservada ao autor.

## Auditoria interna da v13 (Teco/Luna)

18 rodadas — `auditoria_v13_teco/` copiada para `material/auditoria_v13_teco/`: R1–R17
`CORRIGIR_ANTES`, **R18 `OK`** (V1–V5 todos OK). O resumo está em `material/AUDITORIA_TECO_V13.md`.

## Auditoria interna do pacote (Teco/Luna)

Três rodadas — `auditoria_teco/` (T1 e T2 `CORRIGIR_ANTES`: pareceres/fonte da lei fora do
material; histórico de rodadas anteriores citado sem marcar que está na gaveta; T3 **`OK`**,
nenhum achado novo). O pacote está fechado para encaminhar ao Sol.
