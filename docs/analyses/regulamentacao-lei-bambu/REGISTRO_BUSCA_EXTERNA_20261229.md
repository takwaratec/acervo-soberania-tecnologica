---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Registro de busca externa dirigida e parecer de diferenças — BAMBU-POLITICA (v4.1 → v5)"
gaveta: regulamentacao-lei-bambu
frente: BAMBU-POLITICA
data_revisao: 2026-12-29
responsavel_curadoria: Fabio Takwara
escopo: "atualização externa dirigida (junho a 29 de dezembro de 2026), regularização B01–B04 no PR #580 e integração transversal com fichas homologadas de Mercado e Atores (PR #574)"
declaracao_ia: "registro produzido com assistência de IA a partir de consultas dirigidas a canais oficiais e conferência local de fontes custodiadas/homologadas; sujeito a conferência residual e homologação humana"
---

# Registro de busca externa dirigida e parecer de diferenças — `BAMBU-POLITICA` (29/12/2026)

```text
GOAL=PR580_BAMBU_POLITICA_RETIFICACAO_INCREMENTAL_TERMINAL_R4
PR_REFERENCIA=takwaratec/acervo-soberania-tecnologica#580 (comment #8201404765)
DATA_CORTE_BUSCA=2026-12-29
BASE_HOMOLOGADA_PRESERVADA=8b118f055bf794e51b4c71ca652ac02a996a7c3e (v4.1 PT + EN)
PARIDADE_PT_EN_V5=INCLUIDA_NO_PR580 (B04)
```

## 1. Regularização das fontes externas consultadas em 29/12/2026 (B01)

Resultados negativos ficam estritamente delimitados aos canais pesquisados abaixo. Nenhuma restrição de acesso/WAF foi contornada; onde o download direto do HTML/PDF primário por `curl` sofreu timeout/WAF, registra-se a indisponibilidade do binário local sem simular custódia ou SHA-256 inexistente.

| Canal / URL consultada | Objeto verificado em 29/12/2026 | Status de custódia / indisponibilidade |
|---|---|---|
| Portal CSFN/MAPA: `https://www.gov.br/agricultura/pt-br/assuntos/camaras-setoriais-tematicas/fibras-naturais` | Resultados indexados indicaram cancelamento da 46ª RO (19/08/2026) e realização da 47ª RO (25/11/2026), mas os PDFs primários das atas não puderam ser baixados diretamente (timeout/WAF). **Decisão R02:** detalhes da 46ª/47ª RO retirados da prosa pública PT/EN por ausência de conferência primária direta. | Indisponibilidade de download direto do PDF primário registrada; sem custódia simulada e sem afirmação na prosa pública. |
| Planalto (`planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12484.htm`) e DOU (`in.gov.br`) | Nenhum decreto regulamentador da Lei nº 12.484/2011 publicado até 29/12/2026 nos canais consultados. Nota de desambiguação de bastidor: o Decreto nº 12.484/2025 referido em resultados de busca trata de matéria diversa (Programa ARPA), mantido fora da prosa pública por indisponibilidade de captura direta do HTML do Planalto (timeout `curl` 15s). | Indisponibilidade de captura direta via `curl` (timeout); resultado negativo delimitado aos canais consultados. |
| MDA / MAPA / BCB — Plano Safra 2025/2026 (`gov.br`) | Diretrizes públicas confirmam taxa de 3% a.a. no Pronaf Floresta/Bioeconomia mediante CAF ativo e projeto técnico; **não foi localizada série pública desagregada** de contratos e desembolsos do Pronaf especificamente para bambu. Condições detalhadas (tetos R$ 60 mil SAF / R$ 40 mil puro, prazos e carências) são atribuídas na matéria estritamente à declaração de Vanderley Ziger na Audiência nº 80452 (`POL-U37`). | Sem binário normativo novo custodiado; fala atribuída à transcrição custodiada `audi_80452_limpo.txt`. |

## 2. Novas unidades acrescentadas em `UNIDADES_POLITICA.json` (B01 — sem duplicar custódia)

Todas as 6 unidades novas foram conferidas por correspondência literal exata contra a transcrição já custodiada `audi_80452_limpo.txt` (SHA-256 `fd44ccb4c98425b3700c8343b0ff55a3ef9ed27310a3f2928303b865cf3abf6d`), elevando o registro de **72 para 78 unidades** (preservando intactas `POL-U01`–`POL-U38` e `BRC-U01`–`BRC-U34`):

- `POL-U39` (linhas 288–290): Nery Luiz Auler da Silva — relato pontual sobre ausência operacional do termo bambu na lista do Banco do Brasil em Soledade/RS.
- `POL-U40` (linhas 295–301): Vanderley Ziger (SAF/MDA) — resposta sobre Manual do Crédito Rural, insegurança de agentes financeiros e proposta de diálogo com a superintendência do Banco do Brasil no RS.
- `POL-U41` (linhas 89–91): Guilherme Korte (ABRAFIBRAS) — defesa de taxação de importados e isenção fiscal interna.
- `POL-U42` (linha 164): Carlos Antônio Ciprandi (Associação Gaúcha dos Produtores de Bambu) — discordância explícita sobre taxar importados antes da cadeia formada; defesa de incentivos à indústria e importação de máquinas.
- `POL-U43` (linha 241): Vanderley Ziger (SAF/MDA) — declaração sobre condições do Pronaf Floresta (3% a.a., tetos R$ 60 mil SAF / R$ 40 mil puro, prazos e carências).
- `POL-U44` (linha 232): Vanderley Ziger (SAF/MDA) — declaração sobre o Cadastro Nacional da Agricultura Familiar (CAF).

## 3. Integração transversal e achados descartados da prosa pública (B02–B03)

- **Fichas homologadas de `MERCADO-E-ATORES` referenciadas diretamente (PR #574):**
  - `comex-2020-2025-bambu-por-ncm.md` (18 códigos NCM no recorte 2020–2025 / união dos fluxos de 2025; **17 com importações positivas em 2025** e 16 com exportações; `4418.91.00` só exportação; US$ 42,4 mi importados vs. US$ 483,3 mil exportados; 96,2% do **valor** em bens transformados; 27.160 t de **peso líquido de mercadorias**, não biomassa pura; incorporada a reflexão autoral sobre possível importação de passivo ambiental).
  - `registro-publico-entidades-cnpj-cnae.md` e `raio-x-entidades-bambusc-bambubr-rbb.md` (CNAE 2.3 com 1.332 subclasses, apenas `1629-3/02` mista; 5 entidades / 4 CNPJs sem quadro social/atas/prestação de contas localizados nas fontes abertas consultadas).
  - `lima-2019-panorama-iniciativas-bambu.md` (pp. 195–201 e 233: campo 2014–2016; 18 das 22 iniciativas entrevistadas sem financiamento/incentivo/subsídio; percepção de baixa influência da lei, sem generalização nem causalidade única).
- **Achados descartados da matéria pública v5 (mantidos apenas como lacuna de bastidor):**
  - **Grupo João Santos / Decreto nº 11.995/2024** (`grupo-joao-santos-pgfn-incra-terras-2026.md` e PRs #578/#579): retirado da prosa pública por permanecer em revisão documental e sem conferência de matrícula/georreferenciamento vinculando imóveis adjudicados aos antigos plantios de bambu.
  - **Decreto homônimo nº 12.484/2025 (ARPA):** retirado da prosa pública por indisponibilidade de captura direta do texto integral no Planalto nesta rodada.

## 4. Mapa de seções alteradas (PT e EN — paridade v5)

| Seção (PT / EN) | Alteração aplicada no delta v5 |
|---|---|
| Metadados / Nota de leitura | Corte atualizado para 29/12/2026; `afirmacoes_ancoradas: 78`; `estado_documental: em-revisao-documental`; paridade PT/EN registrada. |
| Audiência Pública nº 80452 | Prosa contínua incorporando divergência Ciprandi/Korte (`POL-U41`/`U42`) e contraponto Pronaf Floresta / CAF / ponta bancária Ziger/Nery (`POL-U39`/`U40`/`U43`/`U44`). |
| Agenda CSFN 2026 | Ausência de decreto nos canais oficiais consultados até 29/12/2026; atas posteriores à 45ª RO sem download primário direto ficam fora da evidência pública (R02). |
| Provocação (regra antes da cadeia) | Prosa contínua integrando Comex 2025 (17/18 NCM, valor vs. peso, demanda atendida por importações sem extrapolar sobre produção nacional, reflexão de passivo ambiental importado / *environmental liabilities*), CNAE `1629-3/02`, entidades e Lima (2019, pp. 195–201, 233). Grupo João Santos removido. |
| Conclusões, Recomendações, Glossário e Bibliografia | CNAE/NCM e séries desagregadas de crédito rural; desambiguação de **CAF** (MDA vs. Chinese Academy of Forestry) no glossário; links diretos às 4 fichas homologadas de Mercado e Atores e ao portal CSFN 2026. |
