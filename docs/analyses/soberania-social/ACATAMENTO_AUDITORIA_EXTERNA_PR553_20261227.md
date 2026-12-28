---
tipo_documental: documento-institucional
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Registro de acatamento do produtor — parecer externo sobre o PR #553 (Soberania Social, V13 ampliada)"
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
data_revisao: 2026-12-27
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA (AntiGravity local); o produtor registra acatamento e não assina auditoria independente"
---

# Registro de acatamento — parecer externo sobre o PR #553

Este registro **não é ata de homologação**. Documenta como o produtor tratou os apontamentos B01–B06 do parecer externo independente (ChatGPT, Editoria de Redação MTCC) emitido sobre o HEAD `0b571d29` do PR #553. A V13 ampliada e as fichas listadas permanecem em `em-revisao-documental`, com `homologacao_automatica: false`, até ato expresso do soberano.

## 1. Tratamento dos apontamentos

| Apontamento | Tratamento | Onde |
|---|---|---|
| B01 prazo × ciclo × tempo biológico | Prazo contratual de 37 anos distinto de ciclo de corte; itens 4.5, 4.5.1, 4.5.1.1 e 4.6 (extinção antecipada ao fim do ciclo de exploração; prorrogação até 40 anos; p. 8). Free et al. descrito como modelo individual (10.000 árvores simuladas, consistente com 32 discos): 33–180 anos, mediana 74 anos das árvores de porte comercial, 12,5% de sobrevivência modelada, 70 anos no percentil 75, rotação de 60 anos implícita na regulamentação examinada. Sem inferir reposição plena, inviabilidade ou exploração de mogno na Flona; pergunta autoral preservada. | V13, seção *A bioeconomia e a floresta em pé* e *O que estas obras não autorizam afirmar*; fichas Jatuarana e Free et al. |
| B02 alcance da omissão normativa | Ausência de menção a bambu/taboca/taquara e à Lei 12.484 limitada ao texto do Decreto 12.044/2024; MMA não exclusivo (art. 5º da lei) e presente nos arts. 7º e 10; PNDBio (1º/4/2026) declarado não examinado. | V13; fichas Lei 12.484 e Decreto 12.044 |
| B03 editais e erro territorial | Achado dos editais restrito às peças lidas (proposta de Altamira de 02/09/2026, anexos 1, 2 e 6); sem negativa formal do SFB. Jatuarana localizada em Apuí (AM); eliminada a associação territorial com Jordão (AC); comparação de domicílios com população tratada como não direta; 66/1.916 = 3,4% e 1.805/1.916 = 94,2% preservados. | V13; ficha Jordão |
| B04 variação do feminicídio | 74,3% atribuído à taxa por 100 mil mulheres (1,8 para 3,2); número absoluto 8 para 14 (+75%). | V13; ficha FBSP; recibo de custódia |
| B05 referência [67] | Autores e veículo corrigidos: Silva, Ferreira Junior e Almeida; Anais do Congresso Brasileiro de Processo Coletivo e Cidadania, n. 12, p. 932-951, 2024; par [7]/[67] preservado. A ficha vinculada já registrava a identidade correta. | V13, bibliografia |
| B06 rastreabilidade | Fichas mantidas em revisão; pobreza de 52,9% atribuída ao dado secundário citado pela CPI das ONGs (2023); IDHM ao recorte 2010 e 2021 da base consultada; achados de fogo às áreas e condições do estudo; caminhos locais privados substituídos por nome de arquivo nas fichas tocadas. | V13; fichas tocadas |

## 2. Acatamento residual R2 (`PR553_SANEAMENTO_RESIDUAL_TERMINAL_R2`)

Sobre o parecer externo residual `ACATADO COM RESSALVAS` emitido sobre o HEAD `7602d969`, foram executados os seguintes saneamentos pontuais (sem reabrir pesquisas nem editar arquivos fora do `write_scope` de `SOBERANIA-SOCIAL`):

- **B01_RESIDUAL:**
  - DOI de Free et al. (2014) corrigido de `10.1016/j.foreco.2014.05.050` para **`10.1016/j.foreco.2014.05.057`** na referência `[14]` da V13, no campo `identificador` de `free-et-al-2014-mogno-idade-diametro.md` e na seção 6 do corpo do PR #553 (preservando intactos os registros históricos dos pareceres anteriores).
  - V13 (`L219`): conclusão de idade restringida estritamente ao mogno (*Swietenia macrophylla*) e às árvores simuladas de porte comercial (60 cm) — idade mediana de 74 anos no modelo estudado —, sem generalizar para outras espécies e sem confundir idade biológica, ciclo de corte, rotação ou vigência contratual.
  - Ficha `free-et-al-2014-mogno-idade-diametro.md`: intertítulo da seção 3 alinhado ao ciclo de corte legal de 25 a 30 anos na regulamentação brasileira examinada no estudo de 2014, com âncora `p. 52` (e `p. 49` / `p. 46` preservadas).
- **B02_RESIDUAL:**
  - V13 (`L209`): intertítulo substituído por **«O silêncio sobre o bambu no decreto da bioeconomia.»**
  - Ficha `brasil-2024-decreto-12044-estrategia-bioeconomia.md` (`L53`): conclusão ajustada para registrar a ausência de menção e articulação explícita da política nacional de 2011 no **texto do Decreto nº 12.044/2024**.
  - V13 (`L229`): crítica política pessoal de Fabio Takwara formulada como leitura autoral limitada às peças analisadas, mantendo expresso que o PNDBio não foi examinado e sem alegar ausência de ações econômicas com bambu no conjunto da política de bioeconomia.
- **B06_RESIDUAL — Rastreabilidade inter-frentes (Art. 11.9; sem escrita fora do `write_scope`):**

| Enunciado na V13 | Fonte / caminho / versão | Frente regente e categoria | Âncoras verificadas na fonte | Estado documental atual | Pendência real (sem simular fechamento) |
|---|---|---|---|---|---|
| Piso conservador de **161.500 km²** de florestas dominadas por bambus nativos (*Guadua weberbaueri* e *G. sarcocarpa*) no sudoeste da Amazônia (descontado o desmatamento até 2001) e ciclo de vida médio de **27 a 28 anos** (`V13, L221`, ref. `[9]`). | `docs/analyses/bambu-botanica/ficha-carvalho-2013-florestas-bambu-amazonia.md` (revisão `2026-12-16`, curadoria Fabio F. Resck, DOI `10.1371/journal.pone.0054852`, selo MTCC R38 `SELO_2013-carvalho-florestas-bambu-amazonia.pdf.json`, lote `LOTE-MTCC-BAMBU-BOTANICA-20261216-R1`). | `BAMBU-BOTANICA` — candidata do corpus (entrada `[9]`). | `pp. 1 e 3` (`u0021`: 161.500 km², piso conservador); `pp. 1 e 4` (`u0027`: 27–28 anos). | `em-revisao-documental` (não homologada; 10 ACEITA / 67 REVISAR no registro MTCC R38). | Fora do `write_scope` de `SOBERANIA-SOCIAL`. Requer validação pontual do regente de `BAMBU-BOTANICA` e decisão soberana (Art. 11.9) antes da homologação final, ou decisão de Fabio Takwara sobre manter/delimitar a citação. |
| Zero ocorrências de «bambu», «taboca» ou «taquara» na proposta de edital da Flona de Altamira (02/09/2026, anexos 1, 2 e 6) e definição de PFNM no Anexo 6 como derivados de espécies arbóreas ou arbustivas, sem constituir negativa formal do SFB (`V13, L213`, seção *Fontes auxiliares*). | `docs/analyses/mercado-e-atores/tabocal-em-concessao-florestal-p4.md` (revisão `2026-12-16`, curadoria Fabio F. Resck, lastro custodiado referido em `REGISTRO_CUSTODIA_P4_P5.json`). | `BAMBU-POLITICA` (gaveta `mercado-e-atores`) — **fonte auxiliar** (fora das 71 entradas do corpus). | Seções 1, 2 e 4 da nota documental (contagem textual zero; Anexo 6 PFNM arbórea/arbustiva; ausência de resposta formal do SFB). | `em-revisao-documental` (não homologada). | Fora do `write_scope` de `SOBERANIA-SOCIAL`. Requer validação pontual do responsável de `BAMBU-POLITICA` e decisão soberana (Art. 11.9), ou decisão de Fabio Takwara sobre manter/retirar a remissão auxiliar. |

## 3. Fechamento terminal R3 — delimitação de Altamira (`PR553_FECHAMENTO_B06_DELIMITACAO_ALTAMIRA_TERMINAL_R3`)

Conforme autorização expressa de **Fabio Takwara** e [GOAL terminal R3](https://github.com/takwaratec/acervo-soberania-tecnologica/pull/553#issuecomment-8138711323), após o encerramento dos dois despachos interfrentes e das buscas exaustivas de custódia:

- **Despacho 1 (`BAMBU-BOTANICA` / Carvalho et al., 2013 — [comment-8138284678](https://github.com/takwaratec/acervo-soberania-tecnologica/pull/553#issuecomment-8138284678)):** correspondência material **validada pontualmente (`AFIRMACOES_VALIDACAO=PASS`)** por leitura direta no PDF custodiado (`2013-carvalho-florestas-bambu-amazonia.pdf`, SHA-256 `7ecbd734…`, DOI `10.1371/journal.pone.0054852`, selo MTCC R38 `cu0003`/`cu0021`/`cu0027`, pp. 1, 3 e 4). Trecho e entrada `[9]` **preservados integralmente na V13**. Mantém-se expressa a distinção entre validação pontual de evidência e homologação integral da ficha (`em-revisao-documental`, dependente de ato soberano e requisitos R4).
- **Despacho 2 (`BAMBU-POLITICA` / Flona de Altamira — [comment-8138442149](https://github.com/takwaratec/acervo-soberania-tecnologica/pull/553#issuecomment-8138442149)), busca no Drive pessoal ([comment-8138596306](https://github.com/takwaratec/acervo-soberania-tecnologica/pull/553#issuecomment-8138596306)) e busca nas custódias institucionais ([comment-8138685846](https://github.com/takwaratec/acervo-soberania-tecnologica/pull/553#issuecomment-8138685846)):** comprovada a indisponibilidade de `REGISTRO_CUSTODIA_P4_P5.json` e dos quatro PDFs primários da Flona de Altamira no conjunto efetivamente verificado (`_privado` local, `gdrive-pessoal-rw:`, `gdrive-custodia:`, `gdrive-takwaratec:`).
- **Fechamento de B06 por delimitação do corpus (Altamira):** retirados exclusivamente na V13 o parágrafo sobre a Flona de Altamira (antiga `L213`) e o item auxiliar correspondente (antiga `L473`). A nota original `docs/analyses/mercado-e-atores/tabocal-em-concessao-florestal-p4.md` permanece **intacta** em sua gaveta, com pendência de custódia registrada, para eventual reintegração futura mediante validação primária. As **71 referências bibliográficas** da V13 permanecem intactas.
- **Ajustes editoriais soberanos adicionais na abertura da V13 (determinação direta de Fabio Takwara em 28/12/2026):** removidas da prosa narrativa as datas operacionais da edição de leitura (`L28`, preservando apenas a identificação editorial e o link para o Markdown integral) e da formulação do conceito (`L32`), mantendo datas de revisão/edição nos metadados documentais.

## 4. Decisões humanas e pendências formais restantes (antes do ato soberano)

- **Homologação complementar na gaveta `soberania-social`:** a V13 ampliada, as 4 novas fichas R4 (`brasil-2011-lei-12484-pnmcb.md`, `brasil-2024-decreto-12044-estrategia-bioeconomia.md`, `fbsp-2026-anuario-seguranca-publica-20ed.md`, `ibge-pnud-idhm-estados-1991-2021.md`), a ficha atualizada `ibge-censo-2022-caracteristicas-domicilios.md` e as 4 fichas pré-R4 tocadas (`edital-jatuarana`, `free-et-al-2014`, `jordao-ac`, `silva-et-al-2017`) permanecem em `em-revisao-documental` (`homologacao_automatica: false`), aguardando ato expresso de **Fabio Takwara** (Art. 11.9).
- **Ficha de Carvalho et al. (2013) (`BAMBU-BOTANICA`):** evidências pontuais validadas (`PASS`), mas a ficha permanece em `em-revisao-documental` (e sem `drive_id` declarado no selo R38), aguardando decisão soberana sobre sua homologação complementar na frente de origem.
- **Fichas pré-R4:** Jatuarana, Free et al., Silva et al. (2017) e Jordão seguem no formato anterior ao Método R4, ajustadas apenas nos pontos afetados; eventual reestruturação integral fica como decisão humana pendente.
- **Binários em custódia privada no Drive:** não foram reabertos nem duplicados; nenhuma declaração de verificação independente adicional no Drive.

## 5. Selos efetivos (bytes e SHA-256 da versão final R3)

| Arquivo | Bytes | SHA-256 | Alterado em R3? |
|---|---:|---|---|
| `ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md` | 128.219 | `d795e43193827b93867b53558371fcf39f96d55b86d77cb22a767aa39485e44e` | Sim |
| `brasil-2011-lei-12484-pnmcb.md` | 6.829 | `ba587ebef0c4189ce5f890bf30ad9aee1870e6b96fb79a4e9503e92183288335` | Não |
| `brasil-2024-decreto-12044-estrategia-bioeconomia.md` | 7.089 | `44e1f320f0813c2dad2009be9f4492f52e13f05856003d288751ed3948eda4c6` | Não |
| `fbsp-2026-anuario-seguranca-publica-20ed.md` | 8.834 | `12aded10752a34e713c7634ed681e5f82aaab381a58a6a0b272c567bee35a083` | Não |
| `ibge-pnud-idhm-estados-1991-2021.md` | 6.172 | `9f269a1ee9eee149383eea80465daf51f6fe436d205d1b359c4cf2cf244bc2c9` | Não |
| `ibge-censo-2022-caracteristicas-domicilios.md` | 5.229 | `36d138a1c360d5eee495a98f852eff1702744082bcf155f1efaf10421d245881` | Não |
| `edital-jatuarana-2025-concessao-florestal.md` | 4.281 | `15579afcda327336d2a65109b01a9cb3cc273f2ea71852be15a8a5c52ecdf3e7` | Não |
| `free-et-al-2014-mogno-idade-diametro.md` | 4.825 | `d86059b12f076e83fb9fe11f71646575dfddf6779257f44556a246bc6b9396d6` | Não |
| `jordao-ac-censo-2022-esgoto.md` | 4.749 | `cac40a5ed995cb816b15ef5447638d56aeb6c78dddcc121594f182a58dbbfea3` | Não |
| `silva-et-al-2017-incendios-dominancia-bambu.md` | 4.696 | `2827d99e4c1faf70b56c3b13f7e842c10fbe946f93132b18766f6a394e75da61` | Não |
| `RECIBO_CUSTODIA_BIOECONOMIA_ACRE_20261227.json` | 4.994 | `e1d4b93e17c72e96da59854b2abb09b937035d66dd042b39f6738a4ff4e29f49` | Não |

As seis fichas seladas em `ATA_DE_HOMOLOGACAO_20261227.md` e o snapshot histórico da V13 (110.902 bytes, `e013ec59…`) permanecem intactos, sem diff.
