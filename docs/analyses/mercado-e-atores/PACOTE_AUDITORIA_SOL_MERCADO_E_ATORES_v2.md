---
schema: ACERVO_PACOTE_AUDITORIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Pacote de auditoria externa GPT Sol (v2) — frente MERCADO-E-ATORES (29/12/2026)"
frente: MERCADO-E-ATORES
gaveta: mercado-e-atores
versao: 2
data_revisao: 2026-12-29
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisão humana"
declaracao_ia: "instrumento preparado para auditoria externa independente pelo GPT Sol; hashes e contagens medidos por script em MEDICAO_AUDITORIA_SOL_V2_20261229.json"
---

# Pacote de auditoria externa GPT Sol (v2) — frente `MERCADO-E-ATORES`

Este pacote atualiza e substitui operacionalmente o pacote v1 (selado em 15/12/2026 sob `BAMBU-POLITICA`, alvo `117c84a5`) para submissão exclusiva à auditoria externa independente pelo **GPT Sol**, após o saneamento documental R4, a adequação ao Manual de Redação Takwara vigente na `origin/main` e a incorporação de 4 fichas incrementais (2024–2026).

## 1. Escopo do saneamento aplicado nesta rodada (v2)

1. **Unificação de governança (`frente: MERCADO-E-ATORES`):** todas as peças ativas da gaveta foram unificadas sob `MERCADO-E-ATORES` (eliminando referências legadas a `VARREDURA-ATORES`, `VARREDURA-EDITAIS` e `BAMBU-POLITICA` nos documentos de conteúdo; registros históricos da rodada de 14–25/12 preservados sem reescrita).
2. **Identidade autoral:** padronização de `responsavel_curadoria: Fabio Takwara` nas peças ativas (Manual de Redação Takwara R1.3 §2.1).
3. **Hierarquia documental limpa:** reclassificação das quatro peças temáticas (`patentes-de-bambu-p1.md`, `plastico-de-bambu-p2.md`, `tabocal-em-concessao-florestal-p4.md` e `broto-de-bambu-p5.md`) para `tipo_documental: instrumento-de-pesquisa`, removendo jargão de bastidor nos títulos/aberturas e mantendo **um único `estado-da-arte` canônico** ([estado-da-arte-mercado-e-atores.md](estado-da-arte-mercado-e-atores.md), v2).
4. **Correção de contradições internas:**
   - [comex-2020-2025-bambu-por-ncm.md](comex-2020-2025-bambu-por-ncm.md): corrigida a divergência `16 × 18 NCM` em §5 e §7 e registrada ressalva auditável na linha residual da tabela de 2025 (US\$ 2.786.261) para conferência direta contra `BAMBU_POR_NCM_2020_2025.csv`.
   - [raio-x-entidades-bambusc-bambubr-rbb.md](raio-x-entidades-bambusc-bambubr-rbb.md) e [index.md](index.md): alinhamento ao conjunto consolidado de **5 entidades** (BambuSC, BambuBR, RBB, AproBambu/ABRAFIBRAS e Ebiobambu).
5. **Integridade de referências e hashes:** inserção de `hash_sha256` verificados contra `MAPA_DE_CUSTODIA_PARA_O_SOL.md` nas peças com fonte custodiada direta e adição de seção `## Referências` nas peças saneadas e incrementais.

## 2. Quatro fichas incrementais adicionadas (2024–2026)

| Arquivo | Tema | O que altera no Estado da Arte v2 | Limite declarado para o GPT Sol |
|---|---|---|---|
| [grupo-joao-santos-pgfn-incra-terras-2026.md](grupo-joao-santos-pgfn-incra-terras-2026.md) | Acordo PGFN–INCRA–MDA (Decreto 11.995/2024) sobre 28 imóveis (72.505,69 ha, 33 assentamentos no MA e PB) do Grupo João Santos | Abre pista fundiária concreta sobre o destino das terras da antiga Itapagé S/A (MA) | Não comprova sobreposição por matrícula nem cobertura vegetal atual; atos integrais DOU/PGFN pendentes de custódia em PDF |
| [bioenergia-industrial-bambu-mato-grosso-fs.md](bioenergia-industrial-bambu-mato-grosso-fs.md) | Cultivo de ~13 mil ha de *Bambusa vulgaris* pela FS (MT) para caldeiras de etanol de milho | Corrige a leitura de que a escala industrial privada teria desaparecido no Brasil; mostra migração para biomassa cativa invisível no Comex Stat | Baseado em imprensa setorial e comunicação corporativa; relatório anual de sustentabilidade auditado pendente de custódia |
| [normalizacao-abnt-iso-inbar-mercado-bambu.md](normalizacao-abnt-iso-inbar-mercado-bambu.md) | ABNT NBR 16828-1/2:2020, NBR 17043:2023, ISO/TC 296, INBAR e ponte com `bambu-estrutural/louredo-2025` | Substitui "nenhum documento no corpus" por diagnóstico de assimetria normativa (há normas estruturais; faltam normas alimentares, de carga vegetal e NCM/CNAE) | Normas ABNT/ISO pagas não adquiridas; PDF integral INBAR pendente de custódia |
| [fomento-credito-rural-camara-setorial-2024-2026.md](fomento-credito-rural-camara-setorial-2024-2026.md) | Audiência Câmara (2025), Câmara Setorial MAPA, Pronaf Floresta, BNDES e parâmetros da Chamada CNPq 66/2013 | Detalha faixas (R\$ 700 mil–R\$ 1,3 mi) e data de resultado (22/11/2013) da Chamada 66/2013 e canais atuais de crédito | Lista nominal da Chamada 66/2013 e volume contratado por cultura no Pronaf/BNDES seguem sem série pública aberta |

## 3. O que o GPT Sol deve auditar

1. **Fidelidade factual e aritmética:** conferir todos os números do comércio exterior (`BAMBU_POR_NCM_2020_2025.csv`, incluindo a contagem exata de NCMs com importação positiva em 2025 na linha residual de US\$ 2.786.261), dos editais (CNPq 25/2008, CNPq 66/2013, Acre 2017, Embrapii 2020), da prestação de contas do IFB (PRÓ-GRUPOS) e das 5 entidades.
2. **Coerência entre peças:** verificar se [estado-da-arte-mercado-e-atores.md](estado-da-arte-mercado-e-atores.md) (v2), [abertura-executiva.md](abertura-executiva.md), [mapa-de-lacunas.md](mapa-de-lacunas.md), [index.md](index.md) e as 4 fichas incrementais mantêm disciplina epistêmica (sem extrapolar hipóteses causais nem promover fonte secundária a prova primária).
3. **Veredito estruturado para homologação soberana:** apontar eventuais furos por arquivo e trecho, separar o que está pronto para `homologado-documentalmente` do que exige custódia de PDF primário antes da homologação.

## 4. Regularização de custódia canônica (B01 / A11) e pendências fora do escopo

- **Custódia Drive canônica concluída (`gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4`):**
  - `SERIE_BAMBU_2020_2025.json` (10.045 B, `sha256: dce667d1f8a97682076cb6d65db274891c8fdcde03ef07b07e935d1a92cc9c8c`) sincronizado em `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/comex-bambu-2020-2025/SERIE_BAMBU_2020_2025.json` (15/15 objetos conferidos).
  - Os 12 objetos do lote de auditoria + `MANIFESTO_CUSTODIA.json` foram **migrados da origem histórica** (remoto aposentado que deixa de receber novos arquivos) para `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/mercado-e-atores-sol-20261214/`, com 12/12 hashes SHA-256 conferidos por leitura de retorno (`rclone hashsum sha256`).
  - **Achado de conferência de dados pessoais (sem exposição de conteúdo sensível):** a verificação automática de `prestacao-contas-progrupos-16102020-REDIGIDA.txt` na custódia restrita detectou 1 padrão residual de CPF e 1 padrão de e-mail. Nenhum dado pessoal é reproduzido neste repositório; o item permanece retido na custódia restrita e [verbas-progrupos-ifb-unb.md](verbas-progrupos-ifb-unb.md) permanece em `em-revisao-documental` até substituição do arquivo redigido na custódia autorizada.
- **Navegação (`mkdocs.yml`):** preservada intocada para obedecer estritamente `write_scope: ["docs/analyses/mercado-e-atores/**"]`.
- **Ata candidata e medição de hashes:** ver [ATA_CANDIDATA_HOMOLOGACAO_20261229.md](ATA_CANDIDATA_HOMOLOGACAO_20261229.md) e [MEDICAO_AUDITORIA_SOL_V2_20261229.json](MEDICAO_AUDITORIA_SOL_V2_20261229.json).

## Referências

- ACERVO SOBERANIA TECNOLÓGICA. [MEDICAO_AUDITORIA_SOL_V2_20261229.json](MEDICAO_AUDITORIA_SOL_V2_20261229.json), [MAPA_DE_CUSTODIA_PARA_O_SOL.md](MAPA_DE_CUSTODIA_PARA_O_SOL.md) e [NOTA_REGISTRO_CUSTODIA_STATUS_20261225.md](NOTA_REGISTRO_CUSTODIA_STATUS_20261225.md).
- TAKWARATEC LABORATÓRIO EDITORIAL. *Manual de Redação Takwara (R1.3)*, `origin/main:ops/command-center/metodo/MANUAL_REDACAO_TAKWARA_R4_MINUTA_R1.md`.
