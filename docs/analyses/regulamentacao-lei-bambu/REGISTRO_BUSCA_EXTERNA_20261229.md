---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Registro de busca externa dirigida e parecer de diferenças — BAMBU-POLITICA (v4.1 → v5)"
gaveta: regulamentacao-lei-bambu
frente: BAMBU-POLITICA
data_revisao: 2026-12-29
responsavel_curadoria: Fabio Takwara
escopo: "atualização externa dirigida (junho a 29 de dezembro de 2026) e integração transversal com Mercado e Atores (PR #574 e subsídios F01–F16)"
declaracao_ia: "registro produzido com assistência de IA a partir de consultas dirigidas a canais oficiais e leitura de fontes homologadas/custodiadas no acervo; sujeito a conferência e homologação humana"
---

# Registro de busca externa dirigida e parecer de diferenças — `BAMBU-POLITICA` (29/12/2026)

```text
GOAL=BAMBU-POLITICA-ATUALIZACAO-EXTERNA-INCREMENTAL-R4
PR_ORIGEM=takwaratec/acervo-soberania-tecnologica#567 (comment #8201105751)
DATA_CORTE_BUSCA=2026-12-29
BASE_HOMOLOGADA_PRESERVADA=8b118f055bf794e51b4c71ca652ac02a996a7c3e (v4.1 PT + EN)
PARIDADE_EN=PENDENTE_DE_AUTORIZACAO_SOBERANA (traducao EN v4.1 preservada sem alteracao)
```

## 1. Consultas externas dirigidas (P01)

Data efetiva de corte: **29 de dezembro de 2026**. Resultados negativos ficam estritamente delimitados aos canais pesquisados abaixo (nenhuma restrição de acesso/WAF foi contornada).

| Canal / Domínio | Consulta dirigida | Resultado verificado em 29/12/2026 |
|---|---|---|
| Planalto (`planalto.gov.br`) | `"12.484" bambu decreto regulamentacao 2025 OR 2026` | Nenhum decreto regulamentador da Lei nº 12.484/2011 publicado. Observação de desambiguação: o Decreto nº 12.484, de 3 de junho de 2025, refere-se a tema distinto (Programa ARPA). |
| DOU (`in.gov.br`) | `"12.484" OR "Política Nacional de Incentivo ao Manejo Sustentado e ao Cultivo do Bambu" decreto 2025 OR 2026` | Sem publicação localizada de decreto regulamentador da PNMCB na janela consultada. |
| MAPA / CSFN (`gov.br/agricultura`) | `"Câmara Setorial de Fibras Naturais" bambu regulamentação 2026 memória reunião ordinária` e `"47ª Reunião Ordinária" "Fibras Naturais" "Guilherme Korte" OR "bambu" 2026` | Portal oficial `https://www.gov.br/agricultura/pt-br/assuntos/camaras-setoriais-tematicas/fibras-naturais` registra: **46ª RO (19/08/2026)** cancelada em virtude do falecimento do então presidente Wilson Galvão Andrade; **47ª RO (25/11/2026)** realizada em Brasília com transição da condução assumida por Guilherme Korte, aprovação da memória da 45ª RO, calendário 2027 e pautas sobre potencial industrial das fibras naturais (incluindo bambu e taboca). |
| MDA / MAPA / BCB (`gov.br`) | `"Pronaf Floresta" bambu "Plano Safra" 2025 2026 MDA OR MAPA OR BCB` | Diretrizes oficiais do Plano Safra da Agricultura Familiar 2025/2026 confirmam taxa de **3% ao ano** no Pronaf Floresta/Bioeconomia mediante CAF ativo e projeto técnico; **não foi localizada série pública desagregada** de contratos e desembolsos do Pronaf especificamente para bambu. |
| Câmara dos Deputados (`camara.leg.br`) | `"12.484" bambu regulamentação 2026 OR "Frente Parlamentar" bambu 2026` | Repercussões parlamentares sobre a cobrança de regulamentação da Lei nº 12.484/2011; nenhuma lei alterando ou regulamentando a PNMCB localizada no período. |

## 2. Integração transversal de `MERCADO-E-ATORES` e `audi_80452_limpo.txt` (P02)

- **Consumo por referência de fontes homologadas (PR #574, `2026-12-29`):**
  - Comércio exterior (Comex Stat 2020–2025, 18 códigos NCM): US$ 42,4 milhões importados (27.160 t de peso líquido de mercadorias, 96,2% em itens transformados) vs. US$ 483,3 mil exportados (razão 87,7:1), com ressalva explícita de que peso líquido não equivale a massa pura de biomassa.
  - Invisibilidade estatística na CNAE 2.3 (1.332 subclasses, apenas a subclasse mista `1629-3/02` para produção).
  - Representação setorial (5 entidades mapeadas, 4 CNPJs, sem quadro social/atas/prestação de contas publicados nas fontes abertas consultadas — sem inferir ilegitimidade nem mandato a partir de presença).
  - Limites de Lima (2019, campo 2014–2016): percepções de entrevistados (18/22 sem financiamento; baixa influência percebida da lei), não causalidade única nem prova de inexistência de linhas públicas.
- **Dependências ainda em revisão documental (PRs #578 e #579, não presumidas homologadas):**
  - Destinação fundiária de imóveis do Grupo João Santos (Decreto nº 11.995/2024, PGFN/MDA/INCRA): registrada estritamente como pista em revisão documental, sem identificar imóveis adjudicados com antigos plantios de bambu na ausência de matrícula e georreferenciamento conferidos.
- **Aprofundamento sem duplicação de custódia em `audi_80452_limpo.txt` (SHA-256 `fd44ccb4c98425b3700c8343b0ff55a3ef9ed27310a3f2928303b865cf3abf6d`):**
  - Divergência econômica explícita entre **Guilherme Korte** (tributar importados + isenção fiscal interna) e **Carlos Antônio Ciprandi** (contrário a barreiras tarifárias antes da formação da cadeia; favorável a incentivos à indústria e importação de máquinas).
  - Contraponto sobre crédito rural entre **Vanderley Ziger** (SAF/MDA — Pronaf Floresta a 3% a.a., até R$ 60 mil SAF / R$ 40 mil puro) e **Nery Luiz Auler da Silva** (ausência operacional do termo bambu na ponta do Banco do Brasil em Soledade/RS).

## 3. Mapa sucinto antes / depois (v4.1 → v5 candidata)

| Seção | v4.1 (homologada `8b118f05`) | v5 (candidata) |
|---|---|---|
| Metadados / Nota de leitura | Corte até junho de 2026 (`homologado-documentalmente`) | Corte atualizado até 29/12/2026 (`em-revisao-documental`, preservando v4.1 e marcando paridade EN pendente) |
| Audiência Pública nº 80452 | Quatro entraves (Cherini), três objetivos (MAPA) e ausência do MEC | Mantém integralmente + incorpora divergência Ciprandi/Korte e contraponto Pronaf Floresta/agência bancária (Ziger/Nery) |
| Agenda CSFN 2026 | Encerrava na 45ª RO (junho de 2026) | Atualiza com cancelamento da 46ª RO (19/08/2026, falecimento de Wilson Galvão Andrade), 47ª RO (25/11/2026, condução de Guilherme Korte) e ausência de decreto até 29/12/2026 |
| Provocação (regra antes da cadeia) | Focava lacuna da cadeia brasileira frente à China | Integra dados homologados de Mercado e Atores (Comex, CNAE, representação, limites de Lima 2019 e pista fundiária Grupo João Santos), evitando reduzir todos os gargalos à falta de decreto |
| Conclusões, Recomendações, Glossário e Bibliografia | 5 decisões, corte junho/2026, adendo UNEP/GlobalABC preservado | Preserva adendo UNEP/GlobalABC + inclui CNAE/NCM, séries desagregadas de crédito rural, portal CSFN 2026, síntese homologada de Mercado e Atores e novas lacunas declaradas |
| Tradução EN | `traducoes/estado-da-arte-regulamentacao-lei-bambu_EN.md` homologada (v4.1) | **Intocada** (atualização pendente de autorização soberana, conforme P03) |
