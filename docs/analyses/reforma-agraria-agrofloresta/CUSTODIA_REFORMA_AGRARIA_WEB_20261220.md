---
tipo_documental: estado-da-arte
estado_documental: em-revisao-documental
titulo: "Custódia das 16 fontes web da rodada de 20/12/2026 (habitação, acampados, bambu internacional)"
gaveta: reforma-agraria-agrofloresta
frente: REFORMA-AGRARIA
data_revisao: 2026-12-20
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "texto produzido com assistencia de IA; conferencia humana pendente"
---

# Custódia das 16 fontes web da rodada de 20/12/2026

As fontes web citadas no `ENCERRAMENTO_DEFICIT_HABITACIONAL_E_BAMBU_20261220.md` e na seção nova do `estado-da-arte.md` foram **capturadas em 20/12/2026**, extraídas em texto e custodiadas.

- **Local:** `_privado/fontes-documentais/reforma-agraria-web-20261220/` — 16 arquivos, 1.557.659 B (15 páginas em `.md` com o texto extraído + 1 PDF de 16 p. do relatório de revisão em sítio da AGA sobre a Warka Water). O endereço de origem de cada arquivo está no campo `url` do recibo.
- **Drive:** `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/reforma-agraria-web-20261220` — 17 objetos (16 + recibo), 1.562.628 B; `lsjson --hash` do provedor = local, **16/16 em sha256**.
- **Recibo:** `_privado/custodia-backup-001/RECIBO_CUSTODIA_REFORMA_AGRARIA_WEB_20261220.json` (4.969 B, sha256 `32068d50d695…`).
- **Método:** `curl -sL` (UA Mozilla), extração HTML→texto por regex, `rclone copy --checksum --transfers 2`, hash do provedor conferido; nada apagado ou renomeado.

## Fichas (16, no mesmo diretório desta gaveta)

`ficha-reporterbrasil-20250224-acampados` · `ficha-reporterbrasil-20250123-assentados-71mil` · `ficha-incra-20260515-credito-instalacao-1bilhao` · `ficha-agenciagov-202605-habitacao-assentamentos` · `ficha-fjp-202606-deficit-habitacional-5773983` · `ficha-colombia-ley-2206-2022-guadua` · `ficha-pnb-costa-rica-habitat-bp617` · `ficha-un-earthsummit5-pnb-costa-rica` · `ficha-warkawater-2026-warkatower` · `ficha-aga-khan-2019-warka-water` · `ficha-boogaali-bikes-uganda` · `ficha-coop-africa-2026-access-mobility` · `ficha-coop-uganda` · `ficha-swissinfo-2022-ecuador-viviendas-bambu` · `ficha-incra-bahia-2021-800-moradias` · `ficha-incra-mt-2026-76milhoes`.

Perfil: todas `em-revisao-documental`, com `hash_sha256` conferido contra o arquivo custodiado. Tipos: 1 `ficha-cientifica` (Repórter Brasil acampados), 1 `norma-ou-regulamento` (página do MinVivienda com a Ley 2206/2022), 1 `laudo-ou-certificado-de-ensaio` (relatório de revisão em sítio da AGA), 13 `documento-institucional`.

## O que não está custodiado, e fica declarado

- O **ofício/planilha do Incra** por trás das 145.100 famílias acampadas (a reportagem atribui o dado à LAI, mas não o traz);
- o **PDF da Ley 2206/2022** (só a página do MinVivienda foi capturada; os artigos citados no estado da arte — crédito, seguro, cota de 30% — seguem sem leitura do texto da lei);
- o **MNPO PNHR V018** (a URL da Caixa entra em laço de redirecionamento), e o **relatório FJP 2024 com o corte rural** (só a série 2016–2019 foi lida);
- a norma **NEC-SE-Guadua** e a página do MIDUVI (não responderam do lado de fora em 20/12); a página `ekerbikes.com/about` (404) e a da Engineering for Change (403);
- as páginas `unesco.org/most/centram1.htm` (captcha) — excluídas da conta.
