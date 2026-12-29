---
schema: ACERVO_ATA_HOMOLOGACAO_CANDIDATA_R4
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Ata candidata de homologação documental nominal — frente MERCADO-E-ATORES (29/12/2026)"
frente: MERCADO-E-ATORES
gaveta: mercado-e-atores
data_revisao: 2026-12-29
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisão humana e ato soberano"
declaracao_ia: "ata candidata produzida em cumprimento ao GOAL PR574_MERCADO_E_ATORES_SANEAMENTO_HOMOLOGACAO_TERMINAL_R4; não promove documentos automaticamente"
---

# Ata candidata de homologação documental nominal — `MERCADO-E-ATORES`

**GOAL:** `PR574_MERCADO_E_ATORES_SANEAMENTO_HOMOLOGACAO_TERMINAL_R4`  
**Autoridade soberana:** Fabio Takwara  
**Auditoria externa independente:** Editoria Geral (GPT Sol)  
**Regra:** nenhuma peça é promovida por atacado ou automaticamente. Esta ata separa nominalmente (1) o lote de custódia canônica, (2) as peças aptas ao ato soberano após conferência residual do delta e (3) as peças deliberadamente mantidas em `em-revisao-documental`.

## 1. Lote de custódia canônica reconciliado (`gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4`)

1. **Base Comex Stat (`00_CUSTODIA_R4/comex-bambu-2020-2025/`):** **15/15 objetos** presentes e reconciliados, incluindo `SERIE_BAMBU_2020_2025.json` (`sha256: dce667d1f8a97682076cb6d65db274891c8fdcde03ef07b07e935d1a92cc9c8c`) e confirmação por script de 12 meses completos em `IMP_2025.csv`.
2. **Lote de auditoria externa (`00_CUSTODIA_R4/mercado-e-atores-sol-20261214/`):** **12/12 objetos** + `MANIFESTO_CUSTODIA.json` migrados da origem histórica (que deixa de receber novos arquivos) e reconciliados por `rclone hashsum sha256`.
3. **Pendência de redação na custódia restrita:** `pdf/prestacao-contas-progrupos-16102020-REDIGIDA.txt` apresentou 1 padrão residual de CPF e 1 de e-mail em verificação automática (nenhum dado pessoal exposto aqui). O arquivo segue restrito e sua substituição redigida é pré-requisito para eventual homologação futura de `verbas-progrupos-ifb-unb.md`.

## 2. Peças aptas ao ato soberano (após conferência residual do delta pela Editoria Geral)

| Arquivo | Tipo documental | Lastro principal reconciliado |
|---|---|---|
| [estado-da-arte-mercado-e-atores.md](estado-da-arte-mercado-e-atores.md) | `estado-da-arte` (v2) | Saneamento integral B01–B05 + acabamento Manual de Redação R1.3 |
| [abertura-executiva.md](abertura-executiva.md) | `sintese-critica` (v2) | Reconciliada com Comex 2025 (17 NCM IMP, 0,47% peso) e CNAE misto |
| [sintese-achados-mercado-e-atores.md](sintese-achados-mercado-e-atores.md) | `sintese-critica` | Reconciliada (4 CNPJs localizados, Art. 14, cronologia 2005/2014–2016/2017) |
| [comex-2020-2025-bambu-por-ncm.md](comex-2020-2025-bambu-por-ncm.md) | `ficha-cientifica` | Reconciliada por script sobre `BAMBU_POR_NCM_2020_2025.csv` (`sha256: 32ab18a4...`) e `IMP_2025.csv` |
| [celulose-e-papel-de-bambu-nordeste.md](celulose-e-papel-de-bambu-nordeste.md) | `ficha-cientifica` | Capacidades declaradas em 2005 distinguidas de produção medida; cronologia corrigida |
| [lima-2019-panorama-iniciativas-bambu.md](lima-2019-panorama-iniciativas-bambu.md) | `ficha-cientifica` | Tese Unicamp 2019 (campo 2014–2016) |
| [raio-x-entidades-bambusc-bambubr-rbb.md](raio-x-entidades-bambusc-bambubr-rbb.md) | `instrumento-de-pesquisa` | Alinhado às 5 entidades; ligação AproBambu/ABRAFIBRAS como provável |
| [registro-publico-entidades-cnpj-cnae.md](registro-publico-entidades-cnpj-cnae.md) | `instrumento-de-pesquisa` | API CNAE IBGE (1.332 subclasses), IPEA OSC, Art. 14 delimitado |
| [editais-federais-do-bambu.md](editais-federais-do-bambu.md) | `instrumento-de-pesquisa` | Editais CNPq 25/2008 (`sha256: 07419beb...`), Finep CT-Agro 2024, Acre 2017, Embrapii 2020 |
| [escopo-do-eixo.md](escopo-do-eixo.md) | `instrumento-de-pesquisa` | Escopo e limites do eixo |
| [mapa-de-lacunas.md](mapa-de-lacunas.md) | `instrumento-de-pesquisa` | Reconciliado com as 4 pistas incrementais e limites declarados |
| [index.md](index.md) | `indice` | Atualizado para 5 entidades, peças ativas e links completos |

## 3. Peças mantidas deliberadamente em `em-revisao-documental` (pendências reais declaradas)

| Arquivo | Motivo objetivo da manutenção em revisão |
|---|---|
| [verbas-progrupos-ifb-unb.md](verbas-progrupos-ifb-unb.md) | Depende de substituição do arquivo `prestacao-contas-progrupos-16102020-REDIGIDA.txt` na custódia restrita (1 CPF e 1 e-mail residuais detectados) |
| [patentes-de-bambu-p1.md](patentes-de-bambu-p1.md) | Nota histórica preservada em revisão; retirada da demonstração probatória da matéria principal (B05 / PR #573) |
| [tabocal-em-concessao-florestal-p4.md](tabocal-em-concessao-florestal-p4.md) | Nota histórica preservada em revisão; retirada da demonstração probatória da matéria principal (B05 / PR #553) |
| [plastico-de-bambu-p2.md](plastico-de-bambu-p2.md) | Nota local complementar; síntese homologada reside na gaveta `bambu-plastico` (`estado-da-arte-bambu-plastico-unificado-r1.md`) |
| [broto-de-bambu-p5.md](broto-de-bambu-p5.md) | Limite de ausência de norma restrito ao corpus consultado; consulta direta a registros MAPA pendente |
| [grupo-joao-santos-pgfn-incra-terras-2026.md](grupo-joao-santos-pgfn-incra-terras-2026.md) | Pista incremental atribuída; atos integrais DOU/PGFN/INCRA e matrículas pendentes de custódia em PDF |
| [bioenergia-industrial-bambu-mato-grosso-fs.md](bioenergia-industrial-bambu-mato-grosso-fs.md) | Pista incremental atribuída; relatório anual de sustentabilidade auditado da companhia pendente de custódia |
| [normalizacao-abnt-iso-inbar-mercado-bambu.md](normalizacao-abnt-iso-inbar-mercado-bambu.md) | Normas ABNT/ISO pagas não adquiridas; PDF integral INBAR pendente; dependência `louredo-2025` em revisão na gaveta `bambu-estrutural` (Art. 11.9) |
| [fomento-credito-rural-camara-setorial-2024-2026.md](fomento-credito-rural-camara-setorial-2024-2026.md) | Pista incremental atribuída; atas da Câmara, lista nominal CNPq 66/2013 e extratos contratados pendentes |
| Demais peças auxiliares (`ciprandi-e-credito-rural.md`, `dano-comercial-e-ambiental.md`, `ecossistema-do-bambu-relatorio-takwara-2025.md`, `instituicoes-e-empresas-com-bambu.md`, `obras-em-bambu-area-divulgada.md`, `plano-da-varredura.md`) e instrumentos históricos (`NOTA_REGISTRO_CUSTODIA_STATUS_20261225.md`, `PACOTE_AUDITORIA_SOL_*`, `MAPA_DE_CUSTODIA_PARA_O_SOL.md`, `auditoria_interna_teco/*`) | Mantidos em `em-revisao-documental` / registro histórico sem promoção por atacado |

## Referências

- ACERVO SOBERANIA TECNOLÓGICA. [PACOTE_AUDITORIA_SOL_MERCADO_E_ATORES_v2.md](PACOTE_AUDITORIA_SOL_MERCADO_E_ATORES_v2.md) e [MEDICAO_AUDITORIA_SOL_V2_20261229.json](MEDICAO_AUDITORIA_SOL_V2_20261229.json).
