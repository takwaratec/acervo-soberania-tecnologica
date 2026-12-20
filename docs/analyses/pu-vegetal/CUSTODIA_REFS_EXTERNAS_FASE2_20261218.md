---
schema: ACERVO_REGISTRO_DE_CUSTODIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "PU-VEGETAL — busca externa, segunda rodada: 8 documentos novos (4 dos 11 não obtidos + Travancore + resumo do SAE); 5 seguem fechados (18/12/2026)"
gaveta: pu-vegetal
frente: PU-VEGETAL
ano: 2026
data_revisao: 2026-12-18
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "registro da busca, dos downloads e da conferencia de hash do provedor"
---

# PU-VEGETAL — busca externa, segunda rodada

Depois da [primeira rodada](CUSTODIA_REFS_EXTERNAS_20261218.md) (17 obtidos, 11 não obtidos), o
titular perguntou se havia chance nos que faltavam. Havia em 4 deles e no Travancore: **8
documentos novos**, no Drive em `00_CUSTODIA_R4/pu-vegetal-20261218-refs2/` (9 arquivos /
135.858.820 B com o recibo). Rota: snapshot público do Wayback Machine, archive.org (domínio
público), repositório OA e site de origem. Sem login e sem contorno de paywall.

## Obtidos agora (8)

| arquivo | fonte | o que fecha |
|---|---|---|
| `mda-cartilha-pnpb.pdf` (9.836.899 B, 48 p.) | cartilha do PNPB (MDA) via Wayback, snapshot 16/04/2026 | as frases do §4: "Em 2008 ... 13 mil hectares ... 5,8 mil toneladas do grão. Em 2009 ... 46 mil hectares e 24 mil toneladas" — conferidas no PDF |
| `ana-caderno-comissao-agroenergia-2011.pdf` (1.602.465 B, 98 p.) | agroecologia.org.br | "não há até hoje biodiesel feito de mamona" (p. 59 impressa; PDF p. 60) — conferida. **Ressalva:** o documento é da **Articulação Nacional de Agroecologia** (não da Agência Nacional de Águas), Caderno da Comissão de Agroenergia, **setembro de 2011** (o capítulo dizia "balanço de 2012") |
| `iranica-lighting-equipment-and-heating-fuel.html` (404.437 B) | Wayback, snapshot 06/12/2026 | o artigo "LIGHTING EQUIPMENT AND HEATING FUEL" — traz "čerāḡ-e muši" (mousy lamp) e o óleo de mamona (badanjir) |
| `miniaci-et-al-2018-arts-of-making-ancient-egypt.pdf` (8.835.684 B, 288 p.) | Sidestone, edição OA | Miniaci et al. (2018): o capítulo de Moreno García sobre castor oil e as passagens das lâmpadas (doações de óleo de mamona; Deir el-Medina) |
| `travancore-state-manual-vol1.pdf` (33.061.129 B) | archive.org (domínio público) | v. 1: *Ricinus communis* — Avanakku (o castor) |
| `travancore-state-manual-vol2.pdf` (54.337.224 B) | archive.org | v. 2 |
| `travancore-state-manual-vol3.pdf` (27.711.903 B) | archive.org | v. 3, cap. XXII "Industries" (p. 515): os óleos são usados "mostly as illuminants" e Kattavanakku (mamona) está na lista. **A frase literal** "comumente usado como óleo de lamparina" **não foi localizada**; o que há é essa passagem geral |
| `sae-810849-pagina-do-editor-resumo.html` (62.815 B) | Wayback, snapshot 04/08/2024 | só a página do editor com o resumo do SAE 810849 — **não** o artigo |

## O que segue não obtido (5) — e por quê

- **Copley et al. 2005** (doi:10.1039/B500403A): fechado (OpenAlex: `oa_status: closed`); RSC 403.
- **Lansdown & Lee**, *Aviation Lubricants*, cap. 11: fechado (Springer, sem OA).
- **SAE 810849**, texto do artigo: paywall SAE; só a página-resumo foi custodiada.
- **Tridge**, castor oil: sem snapshot no Wayback; página atrás de guarda.
- **GlobalStatsX**, castor beans: 403 e sem snapshot no Wayback.

O **bulk FAOSTAT** (33,9 MB) segue conferido localmente e **não enviado** ao Drive — decisão do
titular se sobe.

## Contagem e conferência

- `rclone copy --checksum` (sem `sync`), sonda de escrita apagada antes; `rclone hashsum SHA256`
  do provedor = local **8/8**; round-trip do `travancore-state-manual-vol3.pdf`.
- Destino: `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/pu-vegetal-20261218-refs2/` —
  **9 arquivos / 135.858.820 B** (8 documentos + recibo).
- Recibo: `RECIBO_CUSTODIA_PU_VEGETAL_REFS2_20261218.json` (6.176 B, sha
  `4505bfd46822cdc3255b64fb4f5a74c30a26570f56df8a815b1236b7da16b88d`), no Drive e em
  `_privado/custodia-backup-001/`.
- Da rodada 1, 17 documentos continuam no Drive em `pu-vegetal-20261218-refs/`.

**Nota posterior (19/12/2026).** Cópia local dos 8 em `_privado/fontes-documentais/pu-vegetal-refs2-20261218/`; as oito fichas estão no [index](index.md) §5. O bulk FAOSTAT subiu ao Drive — ver [CUSTODIA_FAOSTAT_BULK_20261219.md](CUSTODIA_FAOSTAT_BULK_20261219.md).
