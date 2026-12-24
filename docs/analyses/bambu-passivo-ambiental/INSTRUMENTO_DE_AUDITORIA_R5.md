---
schema: ACERVO_INSTRUMENTO_AUDITORIA_R1
titulo: "Instrumento de auditoria externa (R5, pacote final) — Bambu: passivo químico e responsabilidade ambiental"
gaveta: bambu-passivo-ambiental
frente: BAMBU-PASSIVO-AMBIENTAL
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
manifest_id: BAMBU-PASSIVO-AMBIENTAL-AUDITORIA-EXTERNA-20261224-R5-FINAL
auditor_destinatario: Sol (auditor externo)
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
data_revisao: 2026-12-24
instrumento_anterior: "INSTRUMENTO_DE_AUDITORIA_R4.md (alvo 5f582296; SUPERSEDIDA por este)"
pacote_anterior: "selo R4 sobre 5f582296 (manifesto a7fc3966…); objeto avancado para 74ad64b7 com o fechamento da frente"
---

# Instrumento de auditoria externa (R5, pacote final) — Bambu: passivo químico

**Para:** auditor externo (Sol). **Pacote final de fechamento da frente BAMBU-PASSIVO-AMBIENTAL**
(ordem do soberano, 2026-12-24). Depois deste parecer a frente entra em fechamento editorial.

Selo sobre o commit de conteúdo `74ad64b7` (branch `hermes/bambu-passivo-valorizacao-r1-20261224`,
PR #483), com manifesto e resposta de hashes publicados depois, no commit de empacotamento
(`git log --all --format=%h -- docs/analyses/bambu-passivo-ambiental/AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_MANIFEST_R1_74ad64b7.json`).

## 1. O que mudou desde o selo R4 (5f582296)

Histórico das rodadas anteriores, todas na mesma frente (selos preservados em `SELOS.md`):

| selo | alvo | o que entrou | estado |
|---|---|---|---|
| 1 (R1) | `1acb0ce2` | 11 fichas, estado da arte e LEITURA de lote 1 | objeto superado |
| 2 (R2) | `72ab15aa` | correção substantiva (R2) e edição de leitura | superado |
| 3 (R3) | `d9bb8cfa` | custódia R3 (7 fontes: Liese 1980/2019, IStructE 2025, Kouyoumji 2022, WBO), ficha IStructE; correção do vínculo autoral e da p. A5.4.2; parecer Teco R3 | superado |
| 4 (R4) | `5f582296` | 4 fichas de valorização (Bertolini 2011/2014, Zaia 2015, Lopes 2021), custódia R4, quadro comparativo, matriz V01–V04, LEITURA seção 11, hipótese autoral, curadoria reatribuída a Fabio Takwara | superado |
| **5 (R5, este)** | **`74ad64b7`** | configuração do pacote final: pergunta, limites (lote V01–V04 sem rodada Teco; páginas WBO não custodiadas), pendências e reprodução; mapa da custódia | **objeto auditado** |

O diff do objeto (`5f582296..74ad64b7` em `docs/analyses/bambu-passivo-ambiental/`): só
`pacote_sol_config.json` e documentos de pacote — nenhum texto científico ou ficha mudou desde o
selo R4.

## 2. Objeto auditado (o que ler)

| artefato | caminho |
|---|---|
| Estado da arte em prosa (195 linhas) | `docs/analyses/bambu-passivo-ambiental/estado-da-arte-passivo-bambu.md` |
| Edição de leitura (prosa, 216 linhas; 15 seções) | `LEITURA_estado-da-arte-passivo-ambiental.md` |
| Edição de leitura (HTML derivado) | `LEITURA_estado-da-arte-passivo-ambiental.html` |
| Gerador | `gerar_leitura_passivo_ambiental.py` |
| 16 fichas (uma por obra/edição) | `ficha-*.md` |
| Matriz de continuidade (41 linhas) | `MATRIZ_CONTINUIDADE_LOTE0_20261223.csv` |
| Quadro comparativo da valorização | `QUADRO_COMPARATIVO_VALORIZACAO_PU_VEGETAL_20261224.csv` |
| Custódia (lote 0: 20; R3: 7; R4: 4) | `CUSTODIA_LOTE0_20261223.json`, `CUSTODIA_R3_20261223.json`, `CUSTODIA_R4_20261224.json` |
| Pendências | `PENDENCIAS_AQUISICAO_20261223.json`, `PENDENCIAS_AQUISICAO_R3_20261223.json`, `PENDENCIAS_VALORIZACAO_20261224.json` |
| Notas de rodada | `NOTA_R2_CONFERENCIA_20261223.md`, `NOTA_R3_FECHAMENTO_20261223.md`, `NOTA_R4_ALINHAMENTO_20261223.md`, `NOTA_R5_VALORIZACAO_20261224.md` |
| Handoff a PU-VEGETAL | `HANDOFF_PU-VEGETAL_20261224.md` |
| Manifesto e resposta (R5) | `AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_MANIFEST_R1_74ad64b7.json` · `…_HASHES_RESPONSE_R1_74ad64b7.json` |
| Mapa da custódia privada | `MAPA_CUSTODIA_SOL_R5_74ad64b7.md` |
| Selos | `SELOS.md` (5 selos, 0 órfãos) |
| Auditoria interna | `auditoria_interna_teco/` (`PARECER_TECO_R3.md` cobre `d9bb8cfa`) |

## 3. Custódia privada (19 PDFs)

- Remote: `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-passivo-ambiental-auditoria-20261223/pdf/`
- Link: https://drive.google.com/open?id=1mJn-TavoSzCUAvIOBrG5oRzGTPvFyoAm
- 19 PDFs, 53.690.252 B no total (15 das rodadas anteriores + 4 do lote R4); todos os 19 existem no
  disco com sha256 igual ao manifesto; o remote lista 19 arquivos.
- `rclone lsf …/pdf` e `rclone cat …/pdf/<arquivo> | shasum -a 256`.

## 4. Perguntas (as quatro, com blocos A–D)

1. **Fidelidade:** cada citação literal das fichas e da LEITURA existe na obra custodiada e a página
   declarada é a página em que aparece (bloco A)?
2. **Número e sujeito:** cada número do texto é o da fonte citada, com o mesmo sujeito (bloco B)?
3. **Ausência delimitada:** onde a ficha diz que a obra não trata de um tema, a afirmação está
   restrita aos termos efetivamente buscados (bloco C)?
4. **Limites declarados:** o que não foi medido está declarado (bloco D)?

Critério de resposta: uma linha por achado com arquivo, seção, linha e gravidade (ALTO/MÉDIO/BAIXO),
e o que a rodada não provou. "Aprovado com ressalvas" é resposta aceitável; elogio não é resposta.

## 5. Defeitos conhecidos (declarados antes de você procurar)

F1–F10 em `erro_anterior_declarado` do config (correções já feitas nas rodadas R2–R4); F8 =
vínculo autoral (só Lopez) e F9 = A5.4.2 p. 59, corrigidos na leitura que precedeu o selo R4; F10 = atribuição de curadoria
corrigida para Fabio Takwara em toda a gaveta (commit 5f582296). O parecer Teco R3 registrou notas
BAIXO sem defeito de conteúdo sobre `d9bb8cfa`.

## 6. Limites declarados do pacote final

- O lote de valorização (V01–V04: Bertolini 2011/2014, Zaia 2015, Lopes 2021) entrou depois das
  rodadas Teco; não tem parecer interno próprio (o executor conferiu citações contra a extração).
- As páginas públicas da WBO (anúncios de Sumatra e Veneza) não estão em `_texto/`; a verificação
  delas é contra o URL, não contra PDF custodiado.
- Obras de mesmo tema em `bambu-tratamento` e `pu-vegetal` não entram neste pacote (ver handoff).
- Os PDFs são de terceiros; a ausência no repositório público é ausência de acesso, não de pesquisa.

## 7. Como reproduzir

```
git clone https://github.com/takwaratec/acervo-soberania-tecnologica
git checkout 74ad64b7
```

1. Leia `LEITURA_estado-da-arte-passivo-ambiental.md` de ponta a ponta.
2. Para cada citação, abra a ficha em `docs/analyses/bambu-passivo-ambiental/` e confira contra o
   PDF no `caminho_privado` (ver `MAPA_CUSTODIA_SOL_R5_74ad64b7.md`).
3. Confira a matriz (41 linhas) e as custódias contra as fichas.
4. Regenere a LEITURA: `python3 docs/analyses/bambu-passivo-ambiental/gerar_leitura_passivo_ambiental.py`.

## 8. O que esta auditoria não homologa

a correção científica das fichas; a homologação interna (ato do soberano); o runtime R4; o mérito
das normas citadas (EPA, OMS, WBO, IStructE); e a decisão editorial de fechar a frente — o parecer
é insumo dessa decisão, não a decisão.
