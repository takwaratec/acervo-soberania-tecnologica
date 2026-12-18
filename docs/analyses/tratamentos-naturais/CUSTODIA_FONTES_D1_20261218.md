---
schema: ACERVO_REGISTRO_DE_CUSTODIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Custódia das fontes do Aprofundamento D1 — tratamentos naturais do bambu: 19 documentos no Drive, 14 não obtidos"
frente: TRATAMENTOS-NATURAIS
gaveta: tratamentos-naturais
data_revisao: 2026-12-18
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "registro de aquisicao e conferencia de hash executadas em 18/12/2026"
---

# Custódia das fontes do D1 — tratamentos naturais do bambu

Primeira custódia binária da frente `TRATAMENTOS-NATURAIS`: em 18/12/2026 as fontes abertas
listadas no [Aprofundamento D1](APROFUNDAMENTO_D1_20261216.md) foram buscadas uma a uma no
endereço citado, e as que responderam documento foram guardadas no `_privado/` e enviadas ao Drive.
Isto responde à linha "TRATAMENTOS-NATURAIS — sem custódia" da
[Conferência das frentes](../../bambu-tratamento/CONFERENCIA_CUSTODIA_FRENTES_20261218.md) (18/12).

**Custódia não é homologação.** O que está aqui é a cópia do que o endereço devolveu na data; o
status (VERIFICADO, PISTA, INCONCLUSIVO) do D1 não muda, e nada aqui virou ficha.

## Resultado medida a medida

| passo | contagem |
|---|---:|
| URLs do D1 tratadas como alvo | 33 |
| documentos obtidos e custodiados | **19** |
| — PDF | 11 |
| — página HTML do artigo/registro (sem PDF aberto) | 7 |
| — texto completo PMC em XML | 1 |
| não obtidos (causa registrada) | 14 |
| bytes obtidos | 93.683.403 |

Busca feita com `curl` e UA de navegador, **sem login, sem contornar paywall nem desafio anti-bot**;
PDF identificado por magic `%PDF`. Onde o registro publicava PDF, o PDF substituiu a página HTML do
mesmo registro.

## Obtidos (19)

- **PDF (11):** Kaur 2016 BioResources; Kaur 2016 tese IIT Delhi (bitstream); Priadi 2010 (IPB);
  ICFRE 2017 *Bamboo: Conservation, Management and Utilisation in India* (72.166.602 B); Gauss 2021
  *Constr. Build. Mater.* (repositório Waikato); Colli 2007 *Floresta e Ambiente*; Zhang 2026
  *Forests*; Sain 2024 IOP; IEMA NTO 01/2023 (PDF); RBEpid 2022 (SciELO); Nature 2025 (Unioeste/PR).
- **HTML (7):** Hapsari 2012 (Undip); Assis 2025 (repositório UFSCar); Indian Forester 2023
  (modificação térmica); IN 103/2021 (Imprensa Nacional/DOU); Pesthama "about"; Bello Bamboo;
  Life with Bamboo.
- **XML (1):** Comparative evaluation… banana stem syrup (2024), texto completo PMC11153178 via
  `eutils` (sítio do PMC servia desafio reCAPTCHA).

## Não obtidos (14) — causa registrada

- **Endereço não resolve:** Chandra 2016 (*Indian Forester* — o DOI do D1 dá 404 no doi.org e no
  Crossref); Xavier 2004 (UFRRJ — `if.ufrrj.br` não respondeu); Weerakoon 2020 (ICACT — PDF 404);
  Freemite (domínio não respondeu).
- **Bloqueio do sítio / anti-bot:** Yamaguchi 2002 e Li 2020 (Springer/SpringerOpen devolveram página
  de desafio de 3.038 B); Ray 2024 (capítulo sem OA; desafio); Sommerauer 2025 (RSC 403);
  ATSDR (403); SciELO SP 2022 (403); ACS ES&T 2024 (403, paywall); ArchiExpo (403).
- **Login/paywall:** Sommerauer 2019 (*Holzforschung* — De Gruyter fechado, handles de Pádua com
  desafio, CIRAD/Agritrop 401); J. Bamboo Rattan 2025 (doi 400; sem OA no OpenAlex).

## Onde está

- Local: `_privado/governanca-operacional/extracoes/tratamentos-naturais/d1-fontes-20261218/`
  (19 documentos + `_REGISTRO_AQUISICAO.json`, 14.196 B).
- Drive: `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/tratamentos-naturais-20261218/` —
  **21 arquivos / 93.709.966 bytes** (19 documentos, o registro de aquisição e o recibo).
- Recibo: `RECIBO_CUSTODIA_TRATAMENTOS_NATURAIS_20261218.json` (12.367 B, sha256
  `d7c32e64760c0d8db3a32c9c3b5e3d647fb3df9087fee16a9e1d54653fde24e3`); cópia local em
  `_privado/custodia-backup-001/`.

## Como foi conferido

- `rclone copy --checksum` (sem `sync`), sonda de escrita antes (apagada em seguida);
- `rclone hashsum SHA256` do provedor = sha256 local nos **19/19** objetos; recibo e registro também
  com hash do provedor conferido;
- round-trip de um PDF (Kaur 2016, 664.073 B) baixado de volta com sha igual;
- 21 arquivos / 93.709.966 B medidos no Drive contra 20 arquivos locais (19 + registro) + o recibo.

## O que segue em aberto

1. Os 14 da lista acima: quatro precisam de endereço novo (o do D1 caiu ou é 404); os outros estão
   atrás de editora ou de bloqueio de sítio e só entram por outra via (repositório/instituição, ou
   cópia paga — decisão do titular).
2. O D1 marca como VERIFICADO também os que só tiveram o **resumo** lido; ter a cópia agora não é
   ter lido o texto completo.
