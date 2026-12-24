---
schema: ACERVO_INSTRUMENTO_AUDITORIA_R1
titulo: "Instrumento de auditoria externa — plástico de bambu (BAMBU-PLASTICO)"
gaveta: bambu-plastico
frente: BAMBU-PLASTICO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
manifest_id: BAMBU-PLASTICO-AUDITORIA-EXTERNA-20261223-R1
auditor_destinatario: Sol (auditor externo)
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
data_revisao: 2026-12-23
---

# Instrumento de auditoria externa — plástico de bambu

**Para:** auditor externo (Sol), com acesso ao repositório público no GitHub.

O pacote está selado no **merge commit `1fddd4ddbefc84302e141d4e7daf9cf91d358d2f`** (squash do PR #474) na
`main`. O manifesto R2 (`AUDITORIA_SOL_BAMBU-PLASTICO_MANIFEST_R2_1fddd4dd.json`) e a resposta de hashes R2
foram publicados depois, no commit de empacotamento. Ele traz `caminho_privado`, `sha256` e `bytes` para cada uma das 26 fontes custodiadas (`fontes`) e das 21
extrações de texto (`textos_extraidos`); o diretório de custódia privada é
`_privado/fontes-documentais/bambu-plastico-20261223` (relativo à raiz do acervo; fora do GitHub).

## O que se pede

1. **A fonte sustenta a afirmação?** Cada citação literal entre aspas nas 12 fichas existe na fonte custodiada
   e a página declarada é a página em que ela aparece? (HTML: paginação INCONCLUSIVO por desenho.)
2. **Cada número diz o que a fonte diz?** Limites de formaldeído (15 mg/kg) e melamina (2,5 mg/kg); 748
   casos / 644 / 104 / 580 / 21 países; um terço vs 15% e 60×; 3 de 20 e 333/266/191 mg/kg; 35,90% / 2,33% /
   0,00% e 0,17 / 0,07 / <0,01 mg/dm²; 0,2 mg/dm²; 30/05/2025 e 01/06/2026; US$ 18.243.698 / 156.833 /
   317.752 e ~5,3×.
3. **As ausências param onde a busca para?** «0 ocorrências de bambu» em RDC 56/2012, RDC 589/2021 e Q&A
   2020; «nenhuma fonte nomeia sacola». Ausência de termo não pode ser lida como proibição expressa.
4. **A custódia fecha?** 12 fichas; 26 capturas (11 PDFs, 12 HTML, 3 JSON); 27 linhas no manifesto do
   diretório privado; sha256 declarados.

## Onde está o material

| artefato | caminho no repositório |
|---|---|
| Índice da gaveta | `docs/analyses/bambu-plastico/index.md` |
| Custódia do tópico P2 | `docs/analyses/bambu-plastico/CUSTODIA_P2_20261223.md` |
| As 12 fichas | `docs/analyses/bambu-plastico/ficha-*.md` |
| Auditoria interna Teco (brief, parecer, transcript) | `docs/analyses/bambu-plastico/auditoria_interna_teco/` |
| Acatamento | `docs/analyses/bambu-plastico/NOTA_TECO_R1_ACATAMENTO.md` |
| Manifesto (R2, corrente) | `docs/analyses/bambu-plastico/AUDITORIA_SOL_BAMBU-PLASTICO_MANIFEST_R2_1fddd4dd.json` |
| Resposta de hashes (R2) | `docs/analyses/bambu-plastico/AUDITORIA_SOL_BAMBU-PLASTICO_HASHES_RESPONSE_R2_1fddd4dd.json` |
| Índice de selos | `docs/analyses/bambu-plastico/SELOS.md` |

As fontes primárias (11 PDFs, 12 HTML e 3 JSON) e 21 extrações de texto são de terceiros e ficam em custódia
privada, cada uma com `caminho_privado`, `sha256` e `bytes` no manifesto R2; o `MANIFESTO_SHA256.txt`
privado tem 27 linhas (26 capturas + o registro). O auditor que só lê o GitHub confere os hashes declarados e
as citações na extração; para abrir o binário, pede o diretório privado a Fabio.

## O que esta auditoria não é

Não é avaliação de política pública, não pede minuta nem parecer jurídico, e não audita runtime, código ou
governança. «Aprovado com ressalvas» é resposta aceitável. Elogio não é resposta.
