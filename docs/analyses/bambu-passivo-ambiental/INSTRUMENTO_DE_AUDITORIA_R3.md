---
schema: ACERVO_INSTRUMENTO_AUDITORIA_R1
titulo: "Instrumento de auditoria externa (R3) — Bambu: passivo químico e responsabilidade ambiental"
gaveta: bambu-passivo-ambiental
frente: BAMBU-PASSIVO-AMBIENTAL
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
manifest_id: BAMBU-PASSIVO-AMBIENTAL-AUDITORIA-EXTERNA-20261223-R3
auditor_destinatario: Sol (auditor externo)
responsavel: Fabio F. Resck
responsavel_curadoria: Fabio F. Resck
assistencia_documental: agente de IA, sujeito a revisao humana
data_revisao: 2026-12-24
instrumento_anterior: "INSTRUMENTO_DE_AUDITORIA_R2.md (alvo 72ab15aa; SUPERSEDIDA por este)"
pacote_anterior: "selo R2 sobre 72ab15aa (manifesto caef869e…); objeto corrigido e novo selo sobre d9bb8cfa"
---

# Instrumento de auditoria externa (R3) — Bambu: passivo químico

**Para:** auditor externo (Sol).

O pacote está selado no commit de conteúdo `d9bb8cfa` (branch `hermes/bambu-passivo-ambiental-r5-20261224`,
PR #477). O manifesto e a resposta de hashes foram publicados depois, no commit de empacotamento:

```
git log --all --format=%h -- docs/analyses/bambu-passivo-ambiental/AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_MANIFEST_R1_d9bb8cfa.json
```

## 1. O que mudou nesta rodada

- **Correção do vínculo autoral** (achado da reavaliação da PR #475): o elo do manual IStructE com o
  caso filipino de 2022 é L.-F. Lopez; S. Kaminski é autor da TGN03/Arup (A5.11), não do estudo.
- **Paginação A5.4.2**: p. 59 (não 60).
- **WBO aprofundada**: anúncios e relatos de Sumatra 2025/2026 e Veneza 2026 (o que dizem e o que
  não dizem sobre currículo e tratamento).
- **Auditoria interna Teco R3**: APROVADO COM RESSALVAS; notas de nível BAIXO, sem defeito de conteúdo.

## 2. Onde está o material

| artefato | caminho no repositório |
|---|---|
| Estado da arte | `docs/analyses/bambu-passivo-ambiental/estado-da-arte-passivo-bambu.md` |
| Edição de leitura (md/html) | `LEITURA_estado-da-arte-passivo-ambiental.md` / `.html` |
| Fichas | `docs/analyses/bambu-passivo-ambiental/ficha-*.md` (12) |
| Matriz de continuidade | `MATRIZ_CONTINUIDADE_LOTE0_20261223.csv` (37 linhas) |
| Custódia e pendências | `CUSTODIA_LOTE0_20261223.json`, `CUSTODIA_R3_20261223.json`, `PENDENCIAS_AQUISICAO_R3_20261223.json` |
| Manifesto R3 | `AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_MANIFEST_R1_d9bb8cfa.json` (sha256 0f4a4538596d71be…) |
| Resposta de hashes R3 | `AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_HASHES_RESPONSE_R1_d9bb8cfa.json` (sha256 3c6a3e1b5c4a54f9…) |
| Mapa da custódia privada | `MAPA_CUSTODIA_SOL_R3_d9bb8cfa.md` |
| Selos | `SELOS.md` (3 selos) |
| Auditoria interna Teco | `auditoria_interna_teco/BRIEF_R3.md`, `PARECER_TECO_R3.md`, `MANIFESTO_SHA256_R3.txt` |

## 3. Onde está a custódia privada (15 PDFs)

- `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-passivo-ambiental-auditoria-20261223/pdf/`
- link: https://drive.google.com/open?id=1mJn-TavoSzCUAvIOBrG5oRzGTPvFyoAm
- conferência em 2026-12-24: 15 arquivos baixados do remote, sha256 recalculado, 15/15 iguais ao
  manifesto (0 divergentes, 0 ausentes); total 45.357.698 B.
- comandos: `rclone lsf <remote>/pdf` e `rclone cat <remote>/pdf/<arquivo> | shasum -a 256`.

## 4. Perguntas e blocos

As mesmas quatro perguntas da rodada R2 (fidelidade à fonte, número e sujeito, ausência delimitada,
limites declarados), com os blocos A–D; contagens derivadas do manifesto: 27 fontes (12 documentos
no repositório + 15 PDFs privados).

## 5. Defeitos conhecidos

F1–F3 (selo R1), F4–F7 (R4/matriz), F8 (vínculo autoral) e F9 (A5.4.2) — todos corrigidos e
declarados no campo `erro_anterior_declarado` do config; a auditoria Teco R3 não achou defeito de
conteúdo.

## 6. O que esta auditoria não homologa

a correção científica das fichas; a homologação interna (ato do soberano); o runtime R4; o mérito
das normas citadas; e — quanto às páginas públicas da WBO — a conferência do que não está
custodiado em `_texto/`.
