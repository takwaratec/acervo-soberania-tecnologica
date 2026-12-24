---
schema: ACERVO_FECHAMENTO_GAVETA_R1
tipo_documental: instrumento-de-pesquisa
titulo: "Fechamento e custódia da gaveta bambu-carbono — medição de 24/12/2026"
gaveta: bambu-carbono
frente: BAMBU-CARBONO
estado_documental: em-revisao-documental
homologacao_automatica: false
data_revisao: 2026-12-24
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisão humana"
declaracao_ia: "conferência de custódia e contagem medida por script em 24/12/2026; conferência humana pendente"
---

# Fechamento e custódia — bambu-carbono (24/12/2026)

> **O que este documento é.** O roteiro de custódia e fechamento da gaveta `bambu-carbono`, seguindo o
> procedimento do `ROTEIRO_GAVETAS_BAMBU_20261126.md` e do handoff de custódia: cada número veio de
> medição no disco e em `origin/main`, não de memória. Fechar a gaveta é declarar o que ela sabe e o que
> não sabe; **não** é homologar ficha.

## 1. O que a gaveta contém (medido em `origin/main`, 24/12/2026)

- **58 arquivos `.md`** na gaveta: 52 fichas em `fichas/` (44 do acervo *Advances in Bamboo Science* — 25 do
  recorte R1 e 19 do recorte pelo corpo (24/12/2026) —, 4 de
  fontes externas e 4 normas/metodologias de certificação), 4 fichas herdadas na raiz da gaveta, o `index.md`,
  a edição de leitura (`LEITURA_estado-da-arte-carbono.md`), a versão para leitor leigo
  (`LEITURA_carbono_para_leitor-leigo.md`), este documento e o `CONFERENCIA_BUSCA_EXTERNA_20261220.md`.
- **52 fichas em `fichas/`**, todas `estado_documental: em-revisao-documental`, `homologacao_automatica: false`.
  A distribuição por sublinha (um número por obra, podendo uma obra ter mais de uma sublinha):
  estoque 11 · produto 8 · produto+biochar 2 · biochar/produtos de carbono 2 · estoque+produto+biochar 1 ·
  estoque+produto 1 · biochar+norma 1 · biochar+estoque 1 · crédito 1 · produto+combustível 1 ·
  crédito+norma e certificação 4.
- **4 fichas externas** (Chambers 2025, Matarru e Shin 2025, Rodrigues 2023, EBC v10.4E 2024), todas
  `em-revisao-documental`.
- **4 fichas de certificação** (Verra VM0044 v1.2 e VM0047 v1.1; Gold Standard PARC v1.0; Puro.earth
  Biochar Edition 2025 v2), custodiadas no lote `bambu-carbono-certificacoes-20261224`, todas
  `em-revisao-documental`; lidas na busca externa de 24/12/2026. Onde cada uma foi obtida (campo
  `url_fonte` da ficha): VM0044 `https://verra.org/wp-content/uploads/2025/06/VM44_v1.2_clean-1.pdf`;
  VM0047 `https://www.silvicarbon.nl/documents/verra-vm0047-v1.1.pdf`; Gold Standard PARC
  `https://globalgoals.goldstandard.org/standards/471_V1.0_PAA-M400-16_Production-and-Application-for-the-Removal-Carbon-via-Biochar-PARC.pdf`;
  Puro.earth `https://7518557.fs1.hubspotusercontent-na1.net/hubfs/7518557/Puro%20Biochar%20Methodology%20-%20Edition%202025%20(version%202)%20-%20For%20Publication.pdf`;
  EBC v10.4E `https://european-biochar.org/media/doc/2/version_en_10_4.pdf`. As normas estão em
  `_privado/fontes-documentais/bambu-carbono-certificacoes-20261224/` com `MANIFESTO_SHA256.txt`.
- **4 fichas herdadas** de outras gavetas (migradas em 20/12/2026): Matarru e Shin (2025), Maia e outros (2021),
  Martins (2004) e Brancher (2010).
- **Edição de leitura** [`LEITURA_estado-da-arte-carbono.md`](LEITURA_estado-da-arte-carbono.md) e o HTML derivado
  [`LEITURA_estado-da-arte-carbono.html`](LEITURA_estado-da-arte-carbono.html), gerados por
  [`gerar_leitura_carbono.py`](gerar_leitura_carbono.py) no molde editorial da casa (o mesmo da prévia de
  bambu-tratamento e da leitura do passivo). 13 seções, 7 checks verdes no gate do gerador, 44.055 bytes.
- Manifestos e recortes: `LOTE_R4_20261220_LEITURA_INTEGRAL_MANIFESTO.json`,
  `LOTE_R4_20261220_MANIFESTO.json`, `RECORTE_BAMBU-CARBONO_R1.json`, `RENOMEACAO_MIGRACAO_20261220.json`;
  scripts em `registro/`.

## 2. Custódia — a conferência feita em 24/12/2026

**PDFs das 52 fichas.** Todos os caminhos declarados em `pacote_fonte_privado` resolvem no disco, e o
sha256 de cada PDF confere com o campo `hash_sha256` do front matter: **52/52**, zero divergências.
- 44 fichas do acervo *Advances in Bamboo Science*: PDFs em `_privado/fontes-documentais/advance-bamboo-science-collection/`
  (volumes 1–16), extrações em `_privado/governanca-operacional/extracoes/advance-bamboo-science/lote_producao_final_2026-08-27/`.
- 4 fichas de fontes externas: PDFs em `_privado/fontes-documentais/bambu-carbono-fontes-externas-20261220/`,
  extrações EN em `_privado/governanca-operacional/extracoes/bambu-carbono-fontes-externas-20261220/`.
- 4 fichas de certificação: PDFs em `_privado/fontes-documentais/bambu-carbono-certificacoes-20261224/`,
  extrações EN em `_privado/governanca-operacional/extracoes/bambu-carbono-certificacoes-20261224/_texto/`,
  manifesto `MANIFESTO_SHA256.txt` do mesmo lote.

**Drive (rclone check --checksum, 24/12/2026).** `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-carbono-fontes-externas-20261220/`
contra a pasta local: **0 differences found, 5 matching files** (4 PDFs + recibo).

**Citações literais e achados.** O manifesto de leitura integral registra, para as fichas da base,
100 citações literais conferidas no marcador de página da extração e 706 achados do §4 com página
(checagem de 23/12/2026). O manifesto foi conferido contra os arquivos em 24/12/2026: 29/29 fichas com
sha256 e bytes idênticos aos do manifesto. As 4 fichas de certificação tiveram as citações literais
conferidas por script contra os marcadores de página das extrações (0 falhas).

**O que não é conferido ainda.** A leitura humana (chancela) não foi feita — nenhuma ficha homologada;
o parecer Codex/Teco dos 7 lotes antigos e dos lotes das fontes externas foi lido e acatado em parte
(ver §4), mas não há homologação humana; as 4 fichas de certificação ainda não passaram por parecer. A revisão de campo e a leitura página a página das figuras e
tabelas de todas as obras não foram feitas.

## 3. Fronteira e o que a gaveta não tem

- **Fronteira declarada** (26/11/2026): o que vira carbono é desta gaveta; o que queima para gerar calor
  fica em `bambu-alimentacao-e-outros-usos` (Onda 5); o carvão do forno é desta, o forno daquela; polpa e
  celulose ficam fora; ataque biológico em `bambu-fitossanidade`; o desempenho estrutural do colmo em
  `bambu-estrutural`; líquido pirolenhoso e biocidas nas gavetas de tratamento.
- **Cinza — 0 obras no acervo.** Nenhuma das 254 obras tem cinza no título; os estudos de cinza entram por
  fichas de outras gavetas e não há ficha própria.
- **Crédito e MRV — 1 obra científica (revisão narrativa, Ayer 2025) e 4 documentos normativos** (Verra VM0044 e VM0047; Gold Standard PARC; Puro.earth); nenhum estudo primário nem dado brasileiro.
- **Sem medição de campo, tempo de residência ou coluna de reuso** nas obras de adsorção; tudo é
  batelada e solução padrão.
- **Não são desta gaveta:** reprocessar fichas herdadas de outras gavetas (por ora, link) e
  fichar o Caderno 6 autoral (passa por revisão própria quando o corpus estiver finalizado).

## 4. Pareceres lidos e acatados (registro curto)

- **Lotes originais 01–07 (Teco)**: lote 01 saiu FAIL (0 FIEL, 4 DIVERGE) por metadados/autorias de
  4 fichas — corrigidos (títulos completos, autores, atribuições) em 23/12/2026; lotes 02–07 com
  ressalvas de atribuição e enquadramento — acatadas no mesmo dia.
- **Lotes das fontes externas**: Chambers (22/22 p., FIEL_COM_RESSALVA), Matarru–Shin (35/35 p.,
  FIEL_COM_RESSALVA, corrigida a qualificação de "domicílios participantes"), Rodrigues (FIEL),
  EBC (RESSALVA — a origem de 20 % de variação relativa e a citação da p. 21 foram corrigidas).
- **R2 de fechamento**: reconfirmadas as ressalvas de Chambers e Matarru–Shin; 100233 FIEL;
  100242 e 100245 FIEL_COM_RESSALVA; 100249 e 100254 FIEL_COM_RESSALVA.
- **Pendência**: os pareceres individuais pequenos dos lotes novos 02–04 e do R2 03 foram sinalizados
  como "suspeitos de recusa" pelo despacho; os pareceres comuns foram lidos e são os que valem. A
  leitura individual completa continua pendente de registro.

## 5. Critério terminal da frente e seu estado

O critério terminal da frente `BAMBU-CARBONO`, registrado no ledger em 20/12/2026:

1. fichas do carbono herdadas da R2/R3 reprocessadas — **em parte**: as 4 herdadas foram migradas e
   constam por link; não foram reprocessadas em ficha R4 própria;
2. inclusão do que o corpus BAMBU-SCIENCE tem de carbono, biochar, carvão e carvão ativado — **feito**:
   25 obras do acervo fichadas pela R4 de leitura integral;
3. busca externa só para lacunas — **feito**: as 4 fontes do Caderno 6 achadas, custodiadas e fichadas;
4. `index.md` e agenda de pesquisa com as quatro sublinhas — **index feito**; a agenda de pesquisa está
   na Parte 10 da edição de leitura; falta um `agenda-de-pesquisa.md` próprio da gaveta;
5. PR com `FRENTE=BAMBU-CARBONO` passando o gate de escopo — **feita** (PR #455, #461 e o PR deste fechamento).

**O que falta para o fechamento pleno:** o `agenda-de-pesquisa.md` próprio (a Parte 10 da edição de
leitura já contém as perguntas, mas o roteiro pede arquivo próprio) e a chancela humana.

## 6. Próximo passo (uma frase)

Chancela humana das 52 fichas e publicação do `agenda-de-pesquisa.md` próprio, com as cinco perguntas
da Parte 10 já convertidas em rodadas com critério de fracasso; nada disso é novo fichamento.

## 7. Limites

Este documento mede arquivo e custódia; não homologa, não substitui leitura humana e não promove
nenhuma ficha a `homologado-documentalmente`. A ausência de uma fonte continua sendo ausência: onde o
corpus não tem cinza, crédito ou MRV brasileiro, está dito como tal.
