---
tipo_documental: estado-da-arte
estado_documental: em-revisao-documental
titulo: "Custódia das fontes web da rodada de 20/12/2026 em duas etapas: 16 capturas (etapa 1) + 10 arquivos de documento primário (etapa 2) — 26 arquivos"
gaveta: reforma-agraria-agrofloresta
frente: REFORMA-AGRARIA
data_revisao: 2026-12-20
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "texto produzido com assistencia de IA; conferencia humana pendente"
---

# Custódia das fontes web da rodada de 20/12/2026 (etapas 1 e 2)

**Total do pacote:** 26 arquivos, 23.280.279 B, em `_privado/fontes-documentais/reforma-agraria-web-20261220/`; Drive `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/reforma-agraria-web-20261220` com **27 objetos** (26 + recibo), `lsjson --hash` = local, **sha256 26/26**; recibo `_privado/custodia-backup-001/RECIBO_CUSTODIA_REFORMA_AGRARIA_WEB_20261220.json` (sha256 `24d3062d…`). Composição: **16 arquivos da etapa 1** (15 páginas em `.md` com texto extraído + 1 PDF de 16 p. do relatório de revisão em sítio da AGA sobre a Warka Water) **mais** **10 arquivos da etapa 2** (5 PDFs de documento primário + 5 `.txt` com o texto extraído de cada PDF).

## Etapa 1 — 16 capturas web (20/12/2026)

As fontes web citadas no `ENCERRAMENTO_DEFICIT_HABITACIONAL_E_BAMBU_20261220.md` e na seção nova do `estado-da-arte.md`: **16 arquivos, 1.557.659 B** (15 `.md` + 1 PDF da AGA). O endereço de origem de cada arquivo está no campo `url` do recibo. Método: `curl -sL` (UA Mozilla), extração HTML→texto por regex, `rclone copy --checksum --transfers 2`, hash do provedor conferido; nada apagado ou renomeado.

## Fichas (16, no mesmo diretório desta gaveta)

`ficha-reporterbrasil-20250224-acampados` · `ficha-reporterbrasil-20250123-assentados-71mil` · `ficha-incra-20260515-credito-instalacao-1bilhao` · `ficha-agenciagov-202605-habitacao-assentamentos` · `ficha-fjp-202606-deficit-habitacional-5773983` · `ficha-colombia-ley-2206-2022-guadua` · `ficha-pnb-costa-rica-habitat-bp617` · `ficha-un-earthsummit5-pnb-costa-rica` · `ficha-warkawater-2026-warkatower` · `ficha-aga-khan-2019-warka-water` · `ficha-boogaali-bikes-uganda` · `ficha-coop-africa-2026-access-mobility` · `ficha-coop-uganda` · `ficha-swissinfo-2022-ecuador-viviendas-bambu` · `ficha-incra-bahia-2021-800-moradias` · `ficha-incra-mt-2026-76milhoes`.

Perfil das 16 da etapa 1: todas `em-revisao-documental`, com `hash_sha256` conferido contra o arquivo custodiado. Tipos: 1 `ficha-cientifica` (Repórter Brasil acampados), 1 `norma-ou-regulamento` (página do MinVivienda com a Ley 2206/2022), 1 `laudo-ou-certificado-de-ensaio` (relatório de revisão em sítio da AGA), 13 `documento-institucional`.

## Etapa 2 (20/12/2026): cinco documentos primários que fecham as lacunas da etapa 1

**Cinco** PDFs que a etapa 1 declarou ausentes foram obtidos e incorporados ao mesmo pacote (10 arquivos: 5 PDFs + 5 `.txt` extraídos), elevando o total a **26 arquivos**; serão 27 objetos no Drive com o recibo. Fichas:

- **Ley 2206/2022, texto integral** (`ley-2206-2022-minvivienda.pdf`, 11 p., 6.489.883 B, sha256 `809e88ff…`) — MinVivienda; art. 10 (crédito/seguro), art. 17 parágrafo (**30%** das novas vivendas rurais de programas de governo no paisagem rural/urbano colombiano e no paisagem cultural cafetero, em guadua e/ou bambu), art. 21 (exclui resguardos indígenas e territórios coletivos). Ficha `ficha-colombia-ley-2206-2022-texto.md`.
- **Relatório FJP — Déficit Habitacional no Brasil 2024** (`fjp-relatorio-deficit-2024.pdf`, 90 p., 4.391.011 B, sha256 `18f52564…`) — Tabela 3: total **5.773.983**; **rural 571.381 (9,9%)**; urbano 5.202.603; Maranhão 44,6% rural, Piauí 40,5%, Pará 28,7%. Ficha `ficha-fjp-deficit-habitacional-2024-relatorio.md`.
- **MNPO MCMV-Rural 2023** (`mnpo-mcmv-rural-2023.pdf`, 49 p., 822.920 B, sha256 `f1b4416e…`) — §3.1.1 c (p. 7): diretriz de priorizar «soluções arquitetônicas que valorizem as características regionais (...) e uso tradicional de técnicas e tecnologias construtivas, desde que cumpridas as normas ABNT»; §3.1.6.3.1 (assentado: basta nome/CPF na relação do INCRA, dispensa CAF/DAP). Ficha `ficha-mnpo-mcmv-rural-2023.md`.
- **NEC-SE-Guadúa (Equador)** (`nec-se-guadua.pdf`, 103 p., 4.967.420 B, sha256 `660d3171…`) — Acuerdo Ministerial 033-16 (26/08/2016), RO 842 (19/01/2017); estruturas de guadua de até dois níveis, carga viva 2,0 kN/m²; referências E 100 (Peru) e NSR-10 (Colômbia). Obtido pelo Wayback Machine (captura 20260321081938) porque `mit.gob.ec` e `habitatyvivienda.gob.ec` deram timeout em 20/12. Ficha `ficha-ecuador-nec-se-guadua.md`.
- **Relatório de Gestão do INCRA 2025** (`incra-relatorio-gestao-2025.pdf`, 164 p., 4.291.372 B, sha256 `ba64f408…`) — foram 104,8 mil famílias no PNRA em 2025; R$ 1 bilhão em Crédito Instalação; Indicador 06 (acampamentos) com superávit de meta **sem o valor absoluto**. Ficha `ficha-incra-relatorio-gestao-2025.md`.

## O que continua não custodiado, e fica declarado

- O **ofício/planilha do Incra** por trás das 145.100 famílias acampadas: não é público — foi obtido pela Repórter Brasil por LAI e não há publicação do documento (outras veículos repetem o número sem publicá-lo). Fica a **notícia** (custodiada) como lastro do número, e a prosa atribui o dado à reportagem; nada além disso é afirmado.
- O **MNPO PNHR V018** (pré-2023): a URL da Caixa segue em laço de redirecionamento; em seu lugar foi custodiado o **MNPO MCMV-Rural 2023**, que é o manual vigente do eixo rural e o que o programa usa hoje.
- A página `ekerbikes.com/about` (404), a da Engineering for Change (403) e `unesco.org/most/centram1.htm` (captcha) — excluídas da conta.
