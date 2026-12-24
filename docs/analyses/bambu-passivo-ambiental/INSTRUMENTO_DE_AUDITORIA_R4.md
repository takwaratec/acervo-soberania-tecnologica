---
schema: ACERVO_INSTRUMENTO_AUDITORIA_R1
titulo: "Instrumento de auditoria externa (R4) — Bambu: passivo químico, valoração de resíduos e responsabilidade"
gaveta: bambu-passivo-ambiental
frente: BAMBU-PASSIVO-AMBIENTAL
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
manifest_id: BAMBU-PASSIVO-AMBIENTAL-AUDITORIA-EXTERNA-20261223-R4
auditor_destinatario: Sol (auditor externo)
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
data_revisao: 2026-12-24
instrumento_anterior: "INSTRUMENTO_DE_AUDITORIA_R3.md (alvo d9bb8cfa; SUPERSEDIDA por este)"
pacote_anterior: "selo R3 sobre d9bb8cfa (manifesto 0f4a4538…); objeto avancado para 5f582296"
---

# Instrumento de auditoria externa (R4) — Bambu: passivo químico e valorização

**Para:** auditor externo (Sol).

Selo sobre o commit de conteúdo `5f582296` (branch `hermes/bambu-passivo-valorizacao-r1-20261224`,
PR #478), com manifesto e resposta de hashes publicados depois, no commit de empacotamento
(`git log --all --format=%h -- docs/analyses/bambu-passivo-ambiental/AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_MANIFEST_R1_5f582296.json`).

## 1. O que mudou desde a rodada R3

- **Curadoria atribuída a Fabio Takwara** em todas as fichas e textos da gaveta (antes "Fabio F. Resck").
- **Lote de valorização R4**: aquisição de P01–P04 (Bertolini 2011; Bertolini et al. 2014; Zaia et al.
  2015; Lopes et al. 2021), custódia em `CUSTODIA_R4_20261224.json`, 4 fichas novas
  (`ficha-bertolini-2011-…`, `ficha-bertolini-2014-…`, `ficha-zaia-2015-…`, `ficha-lopes-2021-…`),
  `QUADRO_COMPARATIVO_VALORIZACAO_PU_VEGETAL_20261224.csv`, `PENDENCIAS_VALORIZACAO_20261224.json`.
- **Textos**: estado da arte (subseção de agenda — hipótese autoral de valorização) e LEITURA
  (nova seção 11; a antiga 11 passou a 12; referências 27–30), HTML regerado.
- **Matriz**: linhas V01–V04 (41 linhas no total).

## 2. Onde está o material

- Estado da arte: `docs/analyses/bambu-passivo-ambiental/estado-da-arte-passivo-bambu.md`
- LEITURA: `LEITURA_estado-da-arte-passivo-ambiental.md` / `.html` (15 seções)
- Fichas: 16 (`ficha-*.md`), incluindo as 4 do lote de valorização
- Matriz: `MATRIZ_CONTINUIDADE_LOTE0_20261223.csv` (41 linhas)
- Custódia: `CUSTODIA_LOTE0_20261223.json` (20), `CUSTODIA_R3_20261223.json` (7), `CUSTODIA_R4_20261224.json` (4)
- Pendências: `PENDENCIAS_AQUISICAO_R3_20261223.json`, `PENDENCIAS_VALORIZACAO_20261224.json`
- Manifesto R4: `AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_MANIFEST_R1_5f582296.json` (sha256 `a7fc3966808992cab1a1018556fe041fdbb2309c51e4d9ace8fc84518a9a1516`)
- Resposta : `AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_HASHES_RESPONSE_R1_5f582296.json` (sha256 `123ad6f50e7b27f2dc6df423e15359ff2a9e8b2860977d0c4c791e299a0d0601`)
- Mapa de custódia: `MAPA_CUSTODIA_SOL_R4_5f582296.md`
- Selos: `SELOS.md` (4 selos)
- Auditoria interna: `auditoria_interna_teco/` (R3/Teco sobre d9bb8cfa; o lote de valorização posterior ainda não teve rodada Teco própria)

## 3. Custódia privada (19 PDFs)

- `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-passivo-ambiental-auditoria-20261223/pdf/`
- link: https://drive.google.com/open?id=1mJn-TavoSzCUAvIOBrG5oRzGTPvFyoAm
- 19 PDFs; os 4 novos (V01–V04) foram baixados do remote e conferidos por sha256 (4/4), somando-se ao 15/15 anterior.

## 4. Perguntas e blocos

As mesmas quatro perguntas das rodadas anteriores (fidelidade à fonte; número e sujeito; ausência
delimitada; limites declarados), com os blocos A–D; 35 fontes declaradas no manifesto.

## 5. Defeitos conhecidos

F1–F10 declarados no config (`erro_anterior_declarado`); F10 = atribuição de curadoria corrigida.
O parecer Teco R3 declarou notas BAIXO sem defeito de conteúdo sobre d9bb8cfa. O lote novo (V01–V04)
não passou por rodada Teco própria; as citações das 4 fichas foram conferidas contra a extração pelo
executor.

## 6. O que esta auditoria não homologa

correção científica das fichas; homologação interna (ato do soberano); runtime R4; mérito das normas
citadas; e o que não está nas 35 fontes do manifesto.
