---
schema: ACERVO_ATA_HOMOLOGACAO_R4
tipo_documental: instrumento-de-pesquisa
estado_documental: homologado-documentalmente
homologacao_automatica: false
homologado_por: "Fabio Takwara (ato soberano expresso em 2026-12-29, PR #574)"
titulo: "Ata de homologação documental nominal — frente MERCADO-E-ATORES (29/12/2026)"
frente: MERCADO-E-ATORES
gaveta: mercado-e-atores
data_revisao: 2026-12-29
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisão humana e ato soberano"
declaracao_ia: "ata lavrada em cumprimento ao GOAL PR574_MERCADO_E_ATORES_FECHAMENTO_AUTORAL_DOCUMENTAL_TERMINAL_R4, sob autorização soberana expressa de Fabio Takwara e parecer da Editoria Geral (GPT Sol)"
---

# Ata de homologação documental nominal — `MERCADO-E-ATORES`

**Data:** 29 de dezembro de 2026  
**GOAL:** `PR574_MERCADO_E_ATORES_FECHAMENTO_AUTORAL_DOCUMENTAL_TERMINAL_R4`  
**Autoridade soberana:** Fabio Takwara  
**Auditoria externa independente:** Editoria Geral (GPT Sol) — parecer `ACATADO_COM_RESSALVAS` (R01–R03 saneadas integralmente neste delta)  
**Destinação editorial:** ALMANAKÊ, Volume 1 (dezembro de 2026), após conferência pontual do delta final e ato de merge.

## 1. Separação entre objetos de custódia e peças documentais

Os objetos de custódia binária/bruta não se confundem com as fichas e sínteses homologadas abaixo:

- **Base Comex Stat (`gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/comex-bambu-2020-2025/`):** 15/15 objetos sincronizados e reconciliados pelo executor (incluindo `SERIE_BAMBU_2020_2025.json`, `sha256: dce667d1f8a97682076cb6d65db274891c8fdcde03ef07b07e935d1a92cc9c8c`, e 12 meses completos verificados em `IMP_2025.csv`).
- **Lote de auditoria externa (`gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/mercado-e-atores-sol-20261214/`):** 12/12 objetos + `MANIFESTO_CUSTODIA.json` migrados da origem histórica (que deixa de receber novos arquivos) e reconciliados por SHA-256.
- **Pendência restrita declarada (sem exposição de conteúdo sensível):** `pdf/prestacao-contas-progrupos-16102020-REDIGIDA.txt` apresentou 1 padrão residual de CPF e 1 de e-mail em verificação automática; permanece restrito e impede a homologação de `verbas-progrupos-ifb-unb.md` nesta rodada.

## 2. Peças homologadas documentalmente (`homologado-documentalmente` — 12 peças elegíveis + esta Ata)

Todas as 12 peças nominais abaixo cumpriram B01–B05 e R01–R03, passaram em `validate_frontmatter.py --strict`, gate A11, gate de escopo e `mkdocs build --strict`, e passam a `estado_documental: homologado-documentalmente` sob autorização soberana expressa de Fabio Takwara (PR #574):

| # | Arquivo | Tipo documental | Âncora / Lastro principal |
|---|---|---|---|
| 1 | [estado-da-arte-mercado-e-atores.md](estado-da-arte-mercado-e-atores.md) | `estado-da-arte` (v2) | Prosa autoral integral (Manual R1.3, R03), B01–B05 e R01–R02 saneados |
| 2 | [abertura-executiva.md](abertura-executiva.md) | `sintese-critica` (v2) | Reconciliada com a nominata homologada (sem depender de peças em revisão) |
| 3 | [sintese-achados-mercado-e-atores.md](sintese-achados-mercado-e-atores.md) | `sintese-critica` | Reconciliada (R01–R02: 4 CNPJs, Art. 14, cronologia 2005/2014–2016/2017) |
| 4 | [comex-2020-2025-bambu-por-ncm.md](comex-2020-2025-bambu-por-ncm.md) | `ficha-cientifica` | `BAMBU_POR_NCM_2020_2025.csv` (`sha256: 32ab18a4...`), `IMP_2025.csv` (12 meses) |
| 5 | [celulose-e-papel-de-bambu-nordeste.md](celulose-e-papel-de-bambu-nordeste.md) | `ficha-cientifica` | Remade/O Papel (2005), Senado (2006), Folha (2008), TJPE/Movimento Econômico (2025) |
| 6 | [lima-2019-panorama-iniciativas-bambu.md](lima-2019-panorama-iniciativas-bambu.md) | `ficha-cientifica` | Tese Unicamp (2019), campo 2014–2016 (222 confirmadas; 22 entrevistadas) |
| 7 | [raio-x-entidades-bambusc-bambubr-rbb.md](raio-x-entidades-bambusc-bambubr-rbb.md) | `instrumento-de-pesquisa` | Reconciliado com leitura posterior do estatuto BambuBR e negativas delimitadas |
| 8 | [registro-publico-entidades-cnpj-cnae.md](registro-publico-entidades-cnpj-cnae.md) | `instrumento-de-pesquisa` | API CNAE IBGE (1.332 subclasses), IPEA OSC, Art. 14 reconciliado em §§3, 5 e 7 |
| 9 | [editais-federais-do-bambu.md](editais-federais-do-bambu.md) | `instrumento-de-pesquisa` | CNPq 25/2008 (`sha256: 07419beb...`), Finep CT-Agro 2024, Acre 2017, Embrapii 2020 |
| 10 | [escopo-do-eixo.md](escopo-do-eixo.md) | `instrumento-de-pesquisa` | Escopo, perguntas e limites metodológicos do eixo |
| 11 | [mapa-de-lacunas.md](mapa-de-lacunas.md) | `instrumento-de-pesquisa` | Lacunas declaradas e pistas atribuídas separadas de evidência homologada |
| 12 | [index.md](index.md) | `indice` | Navegação local reconciliada para 5 entidades e peças da gaveta |

## 3. Peças deliberadamente mantidas em `em-revisao-documental` (não promovidas)

- **Impedimento de custódia restrita:** [verbas-progrupos-ifb-unb.md](verbas-progrupos-ifb-unb.md) (aguarda substituição redigida na custódia privada).
- **Notas históricas fora da demonstração probatória (B05):** [patentes-de-bambu-p1.md](patentes-de-bambu-p1.md) (PR #573) e [tabocal-em-concessao-florestal-p4.md](tabocal-em-concessao-florestal-p4.md) (PR #553).
- **Notas complementares e 4 pistas incrementais 2024–2026:** [plastico-de-bambu-p2.md](plastico-de-bambu-p2.md) (síntese homologada reside em `bambu-plastico`), [broto-de-bambu-p5.md](broto-de-bambu-p5.md), [grupo-joao-santos-pgfn-incra-terras-2026.md](grupo-joao-santos-pgfn-incra-terras-2026.md), [bioenergia-industrial-bambu-mato-grosso-fs.md](bioenergia-industrial-bambu-mato-grosso-fs.md), [normalizacao-abnt-iso-inbar-mercado-bambu.md](normalizacao-abnt-iso-inbar-mercado-bambu.md) (sinalizada dependência Art. 11.9 de `louredo-2025` em revisão na gaveta `bambu-estrutural`) e [fomento-credito-rural-camara-setorial-2024-2026.md](fomento-credito-rural-camara-setorial-2024-2026.md).
- **Demais peças auxiliares e registros históricos:** `ciprandi-e-credito-rural.md`, `dano-comercial-e-ambiental.md`, `ecossistema-do-bambu-relatorio-takwara-2025.md`, `instituicoes-e-empresas-com-bambu.md`, `obras-em-bambu-area-divulgada.md`, `plano-da-varredura.md`, `NOTA_REGISTRO_CUSTODIA_STATUS_20261225.md`, `PACOTE_AUDITORIA_SOL_*`, `MAPA_DE_CUSTODIA_PARA_O_SOL.md`, `ATA_CANDIDATA_HOMOLOGACAO_20261229.md` e `auditoria_interna_teco/*`.

## Referências

- ACERVO SOBERANIA TECNOLÓGICA. [MEDICAO_AUDITORIA_SOL_V2_20261229.json](MEDICAO_AUDITORIA_SOL_V2_20261229.json) e [PACOTE_AUDITORIA_SOL_MERCADO_E_ATORES_v2.md](PACOTE_AUDITORIA_SOL_MERCADO_E_ATORES_v2.md).
