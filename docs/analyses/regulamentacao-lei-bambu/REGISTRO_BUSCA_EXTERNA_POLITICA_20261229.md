---
schema: ACERVO_REGISTRO_CUSTODIA_R4
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
versao: 1
homologacao_automatica: false
titulo: "Registro de busca externa dirigida e custódia canônica — BAMBU-POLITICA (corte 29/12/2026)"
data_revisao: 2026-12-29
responsavel_curadoria: Fabio Takwara
gaveta: regulamentacao-lei-bambu
frente: BAMBU-POLITICA
declaracao_ia: "busca dirigida e registro de custódia produzidos com conferência de SHA-256 por leitura de retorno em gdrive-pessoal-rw; resultados negativos delimitados exclusivamente aos canais oficiais consultados"
---

# Registro de busca externa dirigida e custódia canônica — `BAMBU-POLITICA` (P01)

**Data de corte da busca:** **29 de dezembro de 2026**  
**Lote próprio de custódia canônica:** `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-politica-atualizacao-20261229/` (7 objetos oficiais novos + `MANIFESTO_CUSTODIA.json`, **284.486 bytes**)  
**Sem duplicação de custódia:** objetos oficiais já custodiados em `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/mercado-e-atores-fontes-primarias-20261229/` (Lei nº 12.484/2011, Decreto nº 11.995/2024, Notas Taquigráficas do Evento 80452 e comunicados do INCRA de 29/06 e 23/11/2026) são consumidos **exclusivamente por referência canônica**.

## 1. Canais oficiais consultados e resultados (junho–dezembro de 2026)

| Canal / Órgão | Consulta realizada em 29/12/2026 | Resultado verificado | Limite / Restrição respeitada |
|---|---|---|---|
| **Planalto (`planalto.gov.br`)** | Verificação do texto oficial vigente da Lei nº 12.484/2011 (`planalto_lei_12484_2011_pnmcb.html`, `sha256: 11aebb86...`, lote canônico compartilhado) | **Zero** anotações de decreto regulamentador ou alteração legislativa até 29/12/2026 | Resultado negativo delimitado ao texto oficial compilado no Planalto na data de corte |
| **Diário Oficial da União (`in.gov.br`)** | Busca dirigida por `"12.484" bambu decreto 2026 site:in.gov.br` | Nenhum decreto federal regulamentador da Lei nº 12.484/2011 localizado | Resultado negativo delimitado à busca pública indexada do DOU |
| **Câmara dos Deputados (API de Dados Abertos v2)** | Consultas diretas: `keywords=bambu&ano=2026`, `keywords=12.484&ano=2026`, `keywords=PNMCB` e acompanhamento do **PL nº 4.248/2023** (ID `2384731`) | **Zero** novas proposições em 2026 com `bambu`, `12.484` ou `PNMCB`. **PL nº 4.248/2023** permanece parado na CCJC (última tramitação em **02/12/2025**: *"Devolvida pelo Relator sem Manifestação"*; situação: *"Aguardando Designação de Relator(a)"*) | Cobertura integral da API v2 de proposições da Câmara até 29/12/2026 |
| **Senado Federal (`senado.leg.br`)** | Busca dirigida por `"Frente Parlamentar" bambu OR "12.484" 2026` | Nenhum ato normativo novo ou decreto localizado; referência principal segue sendo a Lei nº 12.484/2011 | Resultado negativo delimitado à pesquisa web indexada |
| **MAPA / Câmara Setorial de Fibras Naturais (`gov.br/agricultura`)** | Download oficial do diretório `documentos/camaras-setoriais/fibras-naturais/2026` (`sha256: 73228003...`) e busca dirigida por `46ª Reunião Ordinária` | Diretório público de 2026 atualizado em **15/12/2026 (11h11)** exibia *"Atualmente não existem itens nessa pasta"*. Na indexação oficial do Gov.br, a **46ª RO** (agendada para **19/08/2026**) constou com **Aviso de Cancelamento** | A página direta `camaras-setoriais-tematicas/f-1/fibras-n` retornou resposta truncada de 26 bytes ao download automatizado; restrição respeitada sem contorno |
| **Banco Central / CMN / MDA (Pronaf Floresta — MCR 10-7)** | Consulta à API de normativos do BCB para a Resolução CMN nº 5.324/2026 e busca dirigida sobre ciclo **2026/2027** | Busca aberta aponta atualização de parâmetros do Pronaf Floresta (MCR 10-7) no ciclo 2026/2027 (Resolução CMN nº 5.324/2026, taxa de 2% a.a. e teto SAF até R\$ 110 mil); **não há série pública desagregada** de contratos ou desembolsos específicos para bambu | Endpoint `sitebcb/normativos` retornou erro *"Requisição Inválida!"*; íntegra da Resolução CMN nº 5.324/2026 mantida como pendente de custódia primária |

## 2. Objetos oficiais novos custodiados neste lote (`bambu-politica-atualizacao-20261229`)

| Arquivo | Bytes | SHA-256 | Papel documental |
|---|---:|---|---|
| `camara_pl_4248_2023_busca.json` | 680 | `19266483e39adb4f9e7846112dad924cf016cdd33170c27f2f7a14735b1141f5` | Localização oficial do PL nº 4.248/2023 (ID `2384731`) na API da Câmara |
| `camara_pl_4248_2023_detalhe_2384731.json` | 1.556 | `55df8c900511b72e6ba1f3a42ed57be8d4554d6c33df3500cb61c99de32a173d` | Situação atualizada em 29/12/2026: parado na CCJC desde 02/12/2025 |
| `camara_pl_4248_2023_tramitacoes_2384731.json` | 17.202 | `9755c5781d3219f26b70137404f7eb546690a00c138ccbf2e2a6164e11208920` | Histórico integral de 39 tramitações do PL nº 4.248/2023 |
| `camara_proposicoes_12484_2026.json` | 134 | `b6cbdfd31060d7bf2335a0f2b4c0dc5adb998e086d3a6ad2d42079312a84e401` | Prova negativa API Câmara (2026, `keywords=12.484`): `"dados": []` |
| `camara_proposicoes_bambu_2026.json` | 158 | `8da9c04ee3d8856029d00eae92ddef132e186b5ca2ca2273e54eeff202fc6bad` | Prova negativa API Câmara (2026, `keywords=bambu`): `"dados": []` |
| `camara_proposicoes_pnmcb.json` | 124 | `013d797faeb46ee9ae9897353b952d30051fd22e95b42f642280204d350b560d` | Prova negativa API Câmara (`keywords=PNMCB`): `"dados": []` |
| `mapa_csfn_documentos_2026.html` | 264.632 | `732280036664037216cfc1ccd98938038f3bcb7df01e628874c6d5465741b693` | Página oficial do diretório 2026 da CSFN/MAPA (atualizada em 15/12/2026 11h11, sem itens listados) |
