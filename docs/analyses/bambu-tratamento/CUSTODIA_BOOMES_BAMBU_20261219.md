---
schema: ACERVO_REGISTRO_DE_CUSTODIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "BAMBU-TRATAMENTO — custódia do lote útil do drive Boomes.eco: 20 documentos de preservação, pragas, PU-vegetal e carvão (19/12/2026)"
gaveta: bambu-tratamento
frente: BAMBU-TRATAMENTO
ano: 2026
data_revisao: 2026-12-19
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "registro de triagem, upload e conferencia de hash do provedor"
---

# BAMBU-TRATAMENTO — custódia dos PDFs do drive Boomes.eco

O titular indicou o drive novo **Boomes.eco** (`gdrive-boomes`) com duas pastas de bambu e pediu
que se visse se havia PDFs úteis. Há. Da triagem saiu um lote de **20 documentos**, recebido com
ordem explícita de custódia em 19/12/2026; eles estão no Drive em
`00_CUSTODIA_R4/boomes-bambu-20261219/` — **21 arquivos / 23.651.217 B** com o recibo.

## O que as duas pastas tinham

- `BAMBU - Fontes PDF`: 209 arquivos (193 PDF, 9 `.doc`, 4 `.ppt`, 2 `.docx`, 1 `.pps`; 777,9 MB).
- `BAMBU - Imagens`: 1.928 arquivos, dos quais **69 PDF** misturados a JPG (3,07 GB).

O lote puxa o que interessa diretamente às gavetas de tratamento e de PU-vegetal. Ficaram fora
da custódia, por não terem gaveta ou aderência agora, cerca de 180 arquivos (projetos
estruturais, design, arquitetura, ensaios etc.), e as imagens.

## Custodiados nesta rodada (20)

**Preservação e tratamento químico — `bambu-tratamento` (10, com ficha):**

| arquivo | o que é |
|---|---|
| `1994 - Inmunización de la Guadua - J Contreras - 17pg.pdf` | Contreras e Díaz, 1994, versão longa (17 p.) |
| `2004- - Inmunización de la Guadua - J Contreras - 14pg.pdf` | Contreras e Díaz, 2004 (14 p.) — quase o mesmo texto |
| `2003 - Preservación de la Guadua - R García - 10pg.pdf` | García, 2003 |
| `2003 - Difusão por Encharcamento Vertical preservação Bambu - L Garland - 15pg.pdf` | tradução/adaptação EBF do método de Boucherie modificado |
| `2004 - Apresentação Preservação Bambu - P Cano - 59pg.pdf` | apresentação de 59 slides (só 4.176 chars de texto nativo) |
| `Vertical Soak Diffusion_Manual.pdf` | manual EBF, 3.ª ed., out. 2005 |
| `bamboo harvesting and preservation manual.pdf` | UNIDO/KEFRI, Bamboo Training Manual 1, 2012 |
| `bamboo finishing manual.pdf` | UNIDO/KEFRI, Bamboo Training Manual 4, 2012 |
| `2000 - Influência Lua-época-spp ataque Dinoderus minutus - H Sarlo - 63pg.pdf` | dissertação UFV, 2000 |
| `2002 - Parasitismo sobre Dinoderus minutus - L Faroni - 4pg.pdf` | Oliveira, Faroni et al., Neotropical Entomology 31(2), 2002 |

**Sem ficha (2):** `1994 - Conservação do bambu - O Agronômico - 4pg.pdf` (PDF escaneado, zero
caractere de texto — precisa de OCR antes de qualquer ficha) e
`2005 - Informações Tanino de Barbatimão e Acácia - 1pg.doc` (resposta informal de fórum, sem
autoria, sem ano; serve como pista, não como fonte firmada).

**PU-vegetal — `pu-vegetal` (3, com ficha):** `VEGETABLE IMPERVEG POLYURETHANE.pdf`,
`rotulo Resina_Low.pdf` (TAKWARA RAPUY, resina de mamona para impermeabilizar colmos) e
`rotulo Espuma Imperveg_Low.pdf` (PU vegetal expansível para unir/conectar/preencher colmos;
Imperveg, Águaí-SP). Os dois rótulos trazem instruções de uso imprimidas; ficam como
`ficha-tecnica-de-produto`, e não como literatura.

**Aproveitamento energético — sem gaveta própria (4):** `1987 - Carvão Vegetal de Spp e
Variedades de Bambu - A Salgado - 10pg.pdf`, `2003 - Carvão Vegetal de Bambusa vulgaris - T
Costa - 32pg.pdf`, `2008 - Caracterização energética taquaruçu Guada magna - M Arruda - 5pg.pdf`
e `bamboo_charcoal_training_manual.pdf`. Custodiados, sem ficha nesta rodada porque a gaveta
`bambu-tratamento` é de preservante e resíduo, não de energia — é decisão do titular abrir
gaveta própria ou fichá-los como anexo.

## Cópia e verificação

- `rclone copy --checksum` (sem `sync`), sonda de escrita apagada antes; `rclone hashsum SHA256`
  do provedor = local **20/20**.
- Cópia local de trabalho em
  `_privado/fontes-documentais/boomes-bambu-20261219/` (20 arquivos, 23 MB).
- Recibo: `RECIBO_CUSTODIA_BOOMES_BAMBU_20261219.json` (8.194 B, sha
  `a3021fe3380e29d9cb074b26a3f34cdaeab742169f73e17109b8056ad9bb1da4`), no Drive e em
  `_privado/custodia-backup-001/`.
- Duplicata de origem: `Bambu - Preservação - Difusão por Encharcamento Vertical.pdf` na pasta
  `Fontes PDF` tem o mesmo tamanho (1.669.495 B) do Garland já custodiado; entrou uma só.

**Custódia não é homologação.** Os 20 arquivos entram em `em-revisao-documental`, e as fichas
novas também. As 10 fichas de `bambu-tratamento` e as 3 de `pu-vegetal` estão escritas; as 4 de
carvão, o `.doc` de tanino e o PDF escaneado seguem sem ficha, declarado acima.
