---
schema: ACERVO_INSTRUMENTO_AUDITORIA_R1
titulo: "Instrumento de auditoria externa (R6, fechamento do acatamento) — Bambu: passivo químico e responsabilidade ambiental"
gaveta: bambu-passivo-ambiental
frente: BAMBU-PASSIVO-AMBIENTAL
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
manifest_id: BAMBU-PASSIVO-AMBIENTAL-AUDITORIA-EXTERNA-20261224-R6
auditor_destinatario: Sol (auditor externo)
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
data_revisao: 2026-12-24
instrumento_anterior: "INSTRUMENTO_DE_AUDITORIA_R5.md (alvo 74ad64b7; SUPERSEDIDA por este)"
pacote_anterior: "selo R5 sobre 74ad64b7 (manifesto 997159a0…); objeto avancado para ac067bce com o acatamento do parecer R5"
---

# Instrumento de auditoria externa (R6) — Bambu: passivo químico

**Para:** auditor externo (Sol). **Rodada de fechamento do acatamento** do parecer R5
(APROVADO COM RESSALVAS, `auditoria_sol_r5/PARECER_SOL_R5.md`).

Selo sobre o commit de conteúdo `ac067bce` (acatamento pontual F01–F05), com manifesto e resposta
de hashes publicados depois, no commit de empacotamento
(`git log --all --format=%h -- docs/analyses/bambu-passivo-ambiental/AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_MANIFEST_R1_ac067bce.json`).

## 1. O que mudou desde o selo R5 (74ad64b7)

O parecer Sol R5 (alvo 74ad64b7) aprovou com ressalvas e recomendou conferência pontual, sem sexta
rodada integral. Os cinco achados foram acatados em `ac067bce`:

| achado | gravidade | o que entrou em `ac067bce` |
|---|---|---|
| F01 | ALTO (bloqueava homologação) | `ficha-bertolini-2011-…`: Tabela 31 transcrita (p. 91 impressa, PDF p. 94) — CrO₃ 4,7→4,1; CuO 2,1→1,6; B 0,7→0,4 kg/m³; total 7,5→6,1; a divergência 19 % declarada (PDF p. 95) × 42,9 % calculada fica registrada sem escolha; limites dizem que não é balanço de massa fechado nem comprovação de emissão |
| F02 | MÉDIO | envelhecimento ASTM G155 (Atlas Weather-Ometer, equivalente a 1 ano) incorporado à ficha; distinção físico-mecânico × liberação de contaminantes |
| F03 | MÉDIO | LEITURA e estado da arte: programa WBO lançado 20/01/2026; Sumatra abr/2026 = «World Bamboo Certified Training»; jul/2025 anterior, reconhecimento não confirmado |
| F04 | BAIXO | «sem preservante» → «sem preservante declarado» (estado da arte, quadro V03/V04, LEITURA §11, handoff) |
| F05 | BAIXO | nota de contagem no README: 35 objetos documentais = 16 fichas + 19 PDFs; não são 35 obras distintas |

Documentos novos: `auditoria_sol_r5/PARECER_SOL_R5.md` (parecer íntegro) e
`NOTA_R6_CORRECAO_SOL_20261224.md` (acatamento item a item). LEITURA HTML regerada (15 seções, 41
links, checks verdes).

## 2. Objeto auditado (o que ler)

| artefato | caminho |
|---|---|
| Estado da arte (prosa) | `docs/analyses/bambu-passivo-ambiental/estado-da-arte-passivo-bambu.md` |
| LEITURA (prosa; 15 seções) | `LEITURA_estado-da-arte-passivo-ambiental.md` |
| LEITURA (HTML derivado) | `LEITURA_estado-da-arte-passivo-ambiental.html` |
| Gerador | `gerar_leitura_passivo_ambiental.py` |
| 16 fichas | `ficha-*.md` |
| Matriz (41 linhas) | `MATRIZ_CONTINUIDADE_LOTE0_20261223.csv` |
| Quadro comparativo | `QUADRO_COMPARATIVO_VALORIZACAO_PU_VEGETAL_20261224.csv` |
| Custódias (20 / 7 / 4) | `CUSTODIA_LOTE0_20261223.json`, `CUSTODIA_R3_20261223.json`, `CUSTODIA_R4_20261224.json` |
| Pendências | `PENDENCIAS_AQUISICAO_20261223.json`, `PENDENCIAS_AQUISICAO_R3_20261223.json`, `PENDENCIAS_VALORIZACAO_20261224.json` |
| Notas de rodada | `NOTA_R2…`, `NOTA_R3…`, `NOTA_R4…`, `NOTA_R5…`, `NOTA_R6_CORRECAO_SOL_20261224.md` |
| Handoff a PU-VEGETAL | `HANDOFF_PU-VEGETAL_20261224.md` |
| Parecer R5 | `auditoria_sol_r5/PARECER_SOL_R5.md` |
| Manifesto e resposta (R6) | `AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_MANIFEST_R1_ac067bce.json` · `…_HASHES_RESPONSE_R1_ac067bce.json` |
| Mapa da custódia privada | `MAPA_CUSTODIA_SOL_R6_ac067bce.md` |
| Selos | `SELOS.md` (6 selos, 0 órfãos) |
| Auditoria interna | `auditoria_interna_teco/` (`PARECER_TECO_R3.md`, alvo d9bb8cfa) |

## 3. Custódia privada (19 PDFs)

- Remote: `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-passivo-ambiental-auditoria-20261223/pdf/`
- Link: https://drive.google.com/open?id=1mJn-TavoSzCUAvIOBrG5oRzGTPvFyoAm
- 19 PDFs, 53.690.252 B; nenhum arquivo novo nesta rodada (custódia a mesma de 2026-12-24).
- `rclone lsf …/pdf` e `rclone cat …/pdf/<arquivo> | shasum -a 256`.

## 4. Perguntas (as quatro, com blocos A–D)

1. Fidelidade das citações literais (bloco A).
2. Número e sujeito (bloco B).
3. Ausência delimitada (bloco C).
4. Limites declarados (bloco D).

Esta rodada é **pontual**: confere o acatamento (F01–F05) e o que os commits `74ad64b7..ac067bce`
tocaram; não reabre os achados anteriores nem exige nova rodada integral.

## 5. Defeitos conhecidos (F1–F15 no config)

F1–F10 das rodadas anteriores (corrigidos, preservados no histórico); F11–F15 = acatamento do parecer
R5 em `ac067bce` (F01–F05). O parecer Teco R3 (alvo d9bb8cfa) declarou notas BAIXO sem defeito de
conteúdo; V01–V04 não têm rodada Teco própria.

## 6. Limites declarados

- O parecer R5 não conseguiu inspeção visual das pp. 91–92 do PDF; o executor conferiu os valores na
  camada de texto do PDF custodiado (pp. 94–95 do PDF) e na extração, e rodou a aritmética.
- Páginas públicas da WBO (anúncios de Sumatra/Veneza) não estão custodiadas; verificação contra URL.
- Obras de mesmo tema em `bambu-tratamento` e `pu-vegetal` não entram neste pacote.

## 7. Como reproduzir

```
git clone https://github.com/takwaratec/acervo-soberania-tecnologica
git checkout ac067bce
```

1. Leia `auditoria_sol_r5/PARECER_SOL_R5.md` e `NOTA_R6_CORRECAO_SOL_20261224.md`.
2. Confira `ficha-bertolini-2011-ccb-pinus-particulas.md` §§ 2–5 contra o PDF custodiado (pp. 94–95).
3. Regenere a LEITURA: `python3 docs/analyses/bambu-passivo-ambiental/gerar_leitura_passivo_ambiental.py`.

## 8. O que esta auditoria não homologa

a correção científica das fichas; a homologação interna (ato do soberano); o runtime R4; o mérito das
normas citadas; e a decisão editorial de fechar a frente — o parecer é insumo dessa decisão, não a
decisão.
