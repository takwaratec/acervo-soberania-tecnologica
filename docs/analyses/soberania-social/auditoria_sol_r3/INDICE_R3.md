---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Soberania Social — rodada Sol R3: índice do pacote (consultoria editorial)"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-18
---

# Rodada Sol R3 — o que o auditor recebe

Pedido do soberano (18/12/2026, áudio): *fazer um pacote para a editoria Sol e pedir uma
consultoria editorial do corpus que será publicado no Release 2, tendo a soberania social como
um desses eixos; o que a editoria acha interessante que se cite nessa frente, a fim de
direcionar o leitor ao acervo científico contido no repositório.*

## Entrada

- `BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md` — o pedido, com P1–P5, critério de
  cada pergunta, mapa do corpus do Release 2 e defeitos conhecidos (esta rodada).
- Objeto de leitura editorial: `ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V12.md` (link relativo à gaveta)
  (78.602 B, sha256 `50c6d06da444e693…`), cópia congelada em
  `material/PUBLICADO_prosa.md` (mesmos bytes e sha256).
- Derivado: `ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V12.html` (88.075 B, `a3a47e1fb01e021f…`),
  cópia em `material/PUBLICADO_leitura.html`; gerador determinístico
  versionado na gaveta (`gerar_html_estado_da_arte_soberania.py`, confere o sha do fonte).

## Material de consulta (no pacote)

- `material/fichas/*.md` — as 41 fichas das obras citadas na v12 (cópia do estado de 18/12/2026);
- `material/MANIFESTO_FONTES_SOL.json` — 46 PDFs em custódia privada: obra, arquivo, bytes,
  sha256, gaveta, ficha (cópia idêntica à de `auditoria_sol_r1/MANIFESTO_FONTES_SOL.json`);
- `material/CONFERENCIA_DE_CUSTODIA_20261218.md` — conferência da custódia da frente (46 de
  46 arquivos com sha em igualdade ao manifesto em 18/12/2026), cópia no pacote;
- `material/REVISITA_FRENTES_20261218.md` — estado medido das gavetas citadas, cópia no pacote;
- `material/os-tupinamba-em-rouen-e-o-horror-de-montaigne.md` — nota que entrou na v12 em
  18/12/2026 (cópia no pacote para o link interno da v12 resolver).

## Linha do tempo das rodadas

- **R1** — 2026-12-16, objeto 72.085 B `97eb4c04…`, parecer `CORRIGIR_ANTES` (F01–F10, cinco
  referências, uma contradição metodológica); correções na v12 (`auditoria_sol_r1/`).
- **R2** — 2026-12-16, brief e índice sobre o objeto corrigido (`auditoria_sol_r2/`), 76.050 B
  `59610a72…`; sem parecer registrado no repositório.
- **R3** — esta: consultoria editorial sobre o corpus do **Release 2**, com a soberania social
  como um dos eixos. A v12 evoluiu em 18/12/2026 (Graeber resolvido no Drive; nota de Montaigne
  incorporada): o objeto da R3 é 78.602 B `50c6d06d…`.

## O que o auditor NÃO deve esperar encontrar, e por que não pode estar lá

- **PDFs de terceiros não viajam no repositório.** Vivem em custódia privada, referenciados por
  sha256; o que o repositório publica é a ficha com âncora e página. A custódia é a pasta do
  Drive `<remoto>:CustodiaAcervo/soberania-social-auditoria-20261206/pdf/` (origem histórica;
  canônico `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/soberania-social-auditoria-20261205/pdf/`).
- **Não há inventário de programas públicos.** O corpus é de obras.
- **A v12 está em revisão documental**; a consultoria editorial não é homologação. Homologação
  é reservada ao autor.

## Auditoria interna do pacote (Teco/Luna)

Quatro rodadas — `auditoria_teco/` (briefs, pareceres e `AUDITORIA_TECO_R3.md` com o acatamento):
T1 e T2 `CORRIGIR_ANTES_PACOTE` (material ausente; prefixos; contradição sobre `fundamentos`),
T3 `CORRIGIR_ANTES_PACOTE` (contagem do mapa), **T4 `OK`** — pacote fechado para encaminhar ao Sol.
