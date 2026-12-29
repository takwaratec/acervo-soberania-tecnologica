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
declaracao_ia: "reconciliacao nominal auditavel dos objetos da gaveta PU-VEGETAL no PR #571; nao substitui auditoria independente nem realiza conversao automatica de estado"
titulo: "Reconciliação nominal de homologação documental — PU-VEGETAL — 29/12/2026"
versao: 1
---

# Reconciliação nominal de homologação documental — PU-VEGETAL (29/12/2026)

Este instrumento reconcilia nominativamente todos os arquivos Markdown da gaveta `docs/analyses/pu-vegetal/` em atendimento ao `GOAL=PR571_PU_VEGETAL_SANEAMENTO_HOMOLOGACAO_TERMINAL_R4` (decisão soberana no PR #571), separando rigorosamente classes documentais, cobertura de auditoria independente e impedimentos materiais residuais.

## 1. Contabilidade reconciliada por classe documental

| Classe documental | Quantidade | Estado documental atual | Elegibilidade e fundamento |
|---|---:|---|---|
| Fichas científicas com auditoria independente Teco + ressalvas fechadas | 2 | `homologado-documentalmente` | Ato soberano no PR #571 sobre evidência binária local + pareceres Teco (`PARECER_PU-VEGETAL_R1.md`, `PARECER.md`) + conferência da Editoria Geral |
| Fichas científicas e acadêmicas aguardando auditoria independente residual sobre binários `_privado/` | 38 | `em-revisao-documental` | PDFs custodiados localmente e no Drive pessoal, âncoras de página verificadas e B01–B05 sanados; pendente auditoria independente local (sem autoauditoria) |
| Documentos regulatórios, patente e laudo laboratorial | 3 | `em-revisao-documental` | Conservados nas classes próprias (`documento-institucional`, `documento-de-patente`, `laudo-ou-certificado-de-ensaio`), fora da contagem de fichas científicas |
| Fichas técnicas e rótulos comerciais de fabricante | 5 | `em-revisao-documental` | Conservados na classe `ficha-tecnica-de-produto` (declarações de fabricante, não validação científica) |
| Síntese canônica única em Markdown + espelho determinístico | 2 | `em-revisao-documental` | `LEITURA_estado-da-arte-pu-vegetal.md` (canônico, SHA-256 `6c146b1a8ede4c53...`) e `estado-da-arte.md` (espelho determinístico, corpo idêntico `ddf3d337b6642c7a...`). Homologação da síntese condicionada à regularização R4 das 38 fichas científicas citadas e da dependência interfrentes em `MAMONA-AGROENERGIA` |
| Instrumentos de pesquisa, índice, mapas, agenda, encaminhamento Art. 11.9, pacote Sol e tese autoral | 18 | `em-revisao-documental` | Instrumentos de governança, custódia, pacote Sol (`PACOTE_AUDITORIA_SOL_PU_VEGETAL_20261229.md`), encaminhamento interfrentes (`ENCAMINHAMENTO_ART11_9_MAMONA_AGROENERGIA_20261229.md`) e agenda autoral |
| Pareceres da auditoria interna Teco (fora do esquema de frontmatter) | 3 | `evidencia-de-instrumento` | `auditoria_interna_teco/{BRIEF,PARECER,PARECER_PU-VEGETAL_R1}.md` |
| **Total de arquivos `.md` na gaveta** | **71** | — | 68 com frontmatter validado (`validate_frontmatter.py --strict`: 0 erros) + 3 instrumentos em `auditoria_interna_teco/` |

**Artefatos HTML históricos (não modificados nesta etapa):** `LEITURA_estado-da-arte-pu-vegetal.html` e `PACOTE_PU_VEGETAL_HTML.html` permanecem como registros históricos anteriores à unificação canônica em Markdown e **não representam** a versão canônica atual até futura integração autorizada.

## 2. Relação nominal — objetos homologados documentalmente (2)

1. `napolitano-2024-paineis-sanduiche-bambu-pu-mamona-umidade.md` (`ficha-cientifica`) — PDF verificado no lote `MANIFESTO_BAMBOO_SCIENCE_254.json` (Drive `bambu-science-r1`); auditoria independente Teco em `auditoria_interna_teco/PARECER_PU-VEGETAL_R1.md` (ressalva ALTO 0,4 mm sanada no PR #485) e `PARECER.md` (PR #523); conferência da Editoria Geral no PR #571.
2. `jose-beraldo-2010-bambusa-vulgaris-pu-ricino.md` (`ficha-cientifica`) — PDF verificado localmente e no Drive pessoal (`pu-vegetal-20261229/jose-beraldo-2010-bambusa-vulgaris-pu-ricino.pdf`, SHA-256 `70c98782...`); auditoria independente Teco em `auditoria_interna_teco/PARECER.md` (ressalvas sanadas nos PRs #490 e #523); conferência da Editoria Geral no PR #571; incremento mínimo de R2 na linha 29 (substituição de «estatisticamente equivalentes» por formulação fiel ao teste de Tukey reportado pelos autores) registrado para conferência residual exclusiva do delta pelo Sol.

## 3. Relação nominal — 38 fichas científicas/acadêmicas em revisão documental (impedimento material: ausência de auditoria independente local sobre binários)

- **13 fichas científicas/acadêmicas da R1 com âncora prévia (biomédicas + Barbirato, Marinho, Silva 1996):** `araujo-1992-pu-oleoquimicos.md`, `barbirato-2022-osb-bambu-pu.md`, `dontos-2005-fio-lifting-biologico.md`, `frascino-braile-2003-cranioplastia.md`, `gurgel-et-al-2011-orbital-reconstruction.md`, `ignacio-et-al-2002-falha-ossea-caes.md`, `kubrusly-et-al-2012-coracoes-artificiais.md` (B01 sanado), `marinho-pu-mamona-bambu-polimeros.md`, `saran-2011-osteogenese.md`, `saran-et-al-2014-mmp2.md`, `silva-1996-resina-pu-mamona-construcao.md`, `teixeira-kuramae-ramalho-1999-mandibula-sem-caco3.md`, `teixeira-ramalho-1999-mandibula-caco3.md`.
- **18 fichas científicas/acadêmicas reprocessadas e ancoradas nesta rodada (dos 21 itens R1; os outros 3 são UL 94, UG 132 A e MAMONEX RD70, listados nas classes próprias):** `carvalho-2023-paineis-casca-mamona-pu.md`, `cazella-2022-paineis-pinus-pet-pu.md`, `chen-tai-2018-castor-oil-polyurethane-bamboo-charcoal.md`, `costa-2022-propriedades-eletricas-pu-mamona.md`, `dias-2024-absorcao-fibras-compostos.md`, `ficha-pibit-lucas-aciole-painel-acustico.md`, `kamaruddin-et-al-2022-tratamento-alcalino-capim-limao.md`, `leithold-2015-biodegradacao-bioespumas.md`, `lopes-2020-composto-bagaco-cana.md`, `lopes-2020-osb-residuos-bambu.md`, `medeiros-2023-compositos-pu-quitosana.md`, `melo-2023-composto-reparo-madeira.md`, `mohd-radzi-ali-et-al-2026-bamboo-fibre-polyurethane-foam.md` (B05 sanado), `naccache-tratamentos-bambu-concreto.md`, `oliveira-2019-paineis-eucalipto-couro-pu.md`, `silvaneto-2026-paineis-pinus-pet-pu.md`, `vianna-1997-pu-mamona-tracao.md`, `wei-et-al-2022-tubos-bambu-espuma-pu.md` (B05 sanado).
- **7 novas fichas científicas/acadêmicas criadas nesta rodada:** `bertolini-2011-paineis-pinus-ccb-pu-mamona.md` (B04 sanado), `bertolini-et-al-2014-paineis-pinus-cca-pu-mamona.md` (B04 sanado), `cangemi-santos-claro-neto-2010-revolucao-verde-mamona.md`, `ciencia-florestal-2026-revestimento-pu-mamona-osb.md` (B03 sanado), `rocha-et-al-2013-pu-mamona-materiais-energeticos.md`, `usp-2025-bambu-laminado-colado-pu-mamona.md` (B02 sanado), `zaia-et-al-2015-paineis-particulas-bambu-pu-mamona.md`.

## 4. Classes não científicas conservadas em suas categorias próprias (8)

- **Regulatório, patente e laudo (3):** `fda-k091382-kryptonite.md`, `patente-us-8338498-kryptonite.md`, `certificado-ul94-imperveg-2010.md`.
- **Fichas técnicas e rótulos de fabricante (5):** `ficha-tecnica-imperveg-ug132a.md`, `ficha-tecnica-mamonex-rd70.md`, `ficha-imperveg-vegetable-polyurethane.md`, `ficha-takwara-rapuy-rotulo-resina-mamona.md`, `ficha-takwara-rapuy-rotulo-espuma-expansivel.md`.

## 5. Encaminhamento interfrentes (Art. 11.9) e impedimento à homologação da síntese canônica

- **Frente `MAMONA-AGROENERGIA`:** o arquivo `docs/analyses/mamona-agroenergia/CAPITULO_MAMONA_GRAXAS_COMBUSTIVEL_RICINA_20261216.md` permanece em `em-revisao-documental`. Sem extrapolar o `write_scope` de `PU-VEGETAL`, encaminha-se ao titular da frente `MAMONA-AGROENERGIA` a validação pontual das séries econômicas e de comércio exterior da mamona citadas na seção *A cadeia da mamona e o limite da soberania* (FAOSTAT 2023–2024, IBGE/PAM 2025, Comex Stat 2022–2026). Enquanto pendente, os números seguem datados e atribuídos às fontes originais, sem homologação por extensão.
- **Impedimentos objetivos para homologar `LEITURA_estado-da-arte-pu-vegetal.md` e `estado-da-arte.md`:** (1) conclusão da auditoria independente local (Teco/Sol sobre os PDFs em `_privado/`) das 38 fichas científicas/acadêmicas acima; e (2) regularização pontual da referência interfrentes em `MAMONA-AGROENERGIA` (ou supressão/delimitação explícita caso a dependência não seja regularizada).
