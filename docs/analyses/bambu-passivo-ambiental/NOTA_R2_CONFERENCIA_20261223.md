---
schema: NOTA_DE_TRABALHO_V1
tipo_documental: sintese-critica
titulo: "Nota de conferência R2 — correção do estado da arte e da edição de leitura do passivo ambiental do bambu"
frente: BAMBU-PASSIVO-AMBIENTAL
gaveta: bambu-passivo-ambiental
estado_documental: em-revisao-documental
homologacao_automatica: false
data: 2026-12-23
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
---

# Nota de conferência R2

## 1. O que entrou

As duas redações candidatas R2 foram aplicadas como vieram, sem reescrita: `estado-da-arte-passivo-bambu.md`
e `LEITURA_estado-da-arte-passivo-ambiental.md` (que passa a se chamar, no corpo, "Bambu preservado: a
história de um problema ambiental que atravessa gerações"). O HTML da edição de leitura foi regerado pelo
mesmo gerador da gaveta, que passou a ler o subtítulo do front matter e a converter os links markdown em
âncoras externas.

O gate de conteúdo do lote 1 (lista de termos proibidos, zero travessão, zero hash) não se aplica à
redação R2, que cita o Acervo, as fichas e permalinks do repositório, e usa travessão. Ele saiu do gate;
os checks estruturais permanecem (arquivo único, índice com âncora resolvida, sem tarja de cabeçalho,
sem markdown cru, sem caminho de máquina, estrutura HTML, uma âncora por seção).

## 2. Conferências feitas nesta rodada

1. **FAO 1959 (relatório 1106).** A página histórica da FAO `x5398e09.htm` respondeu HTTP 200 e traz
   "Ref. No 1106 Bamboo Preservation and Soft Rot - 1959 W. Liese". Cópia em `R2_20261223/` da custódia
   privada (sha256 `006776155046641251eb0390e4cb456af59bba9f92846ed15589ae333f986c88`).
2. **Bibliografia anotada (TU/e).** `pure.tue.nl/ws/files/4331252/758395.pdf` respondeu HTTP 200, 111 p.
   (cópia na custódia, sha256 `ae5ffb7bea3a3d0bfec9972ea3e02c4bb7d67c324967074f81d14160509faf11`). Confere:
   p. 30 (PDF p. 39) — Liese 1959, FAO-EPTA 1106, 47 p.; Liese 1963, FAO/WTC/63/WP/11, 11 p.;
   p. 31 (PDF p. 40) — Liese 1968, consultoria Reinbek, 32 p.; Liese 1980, In: Bamboo Research in Asia,
   IDRC Singapore; Liese 1981, Gate (1): 9-11; p. 20 — Liese 1985, GTZ 180 e Liese 1986, IUFRO Ljubljana,
   pp. 11-16.
   - **Divergência de paginação anotada:** a bibliografia da TU/e dá a Liese 1980 o intervalo 165–178;
     a redação R2 registra 165–172 "segundo Kumar et al.". A ficha não escolhe entre as duas; o cotejo
     da edição está na pendência.
3. **Liese e Grover 1961.** Confirmada a citação no corpo de Kumar et al. (1994), PDF p. 8: "Liese and
   Grover, 1961".
4. **Resenha da FAO do Compendium.** `https://www.fao.org/4/y5189e/y5189e13.pdf` respondeu HTTP 200
   (209.052 B, 7 p.; sha256 `53bac5254cc18f76353163d2a55ee810df6ab14c755a9982bdfdc16896795cd6`),
   p. 82 impressa (p. 7 do PDF): "How to treat bamboo for wider use", resenha do *Bamboo preservation
   compendium* (Liese e Kumar, 2003), que "looks at (...) safety procedures, environmental impacts and
   the economics of bamboo preservation". A versão HTML (`y5189e14.htm`) traz o mesmo texto.
   A primeira tentativa de coleta do PDF devolveu 502; a repetição trouxe o arquivo íntegro.
5. **Perfil de Jean-Luc Kouyoumji na WBO.** HTTP 200; a página diz que ele serviu como "vice-chair of
   the World Bamboo Congress 2015 in Damyang, Korea" e que, desde 2015, é "a World Bamboo Ambassador".
   Confere com a redação R2.

## 3. O que não foi conferido nesta rodada

- Liese (2019), *A Glimpse on 65 Years*: `mrforum.com` respondeu 403 ao pedido de download.
- Registro Smithsonian do volume de 1980: 403.
- Os originais de 1959–2003 continuam por adquirir; a conferência deles é bibliográfica, não de texto.
- Bamboo U (ementa), IStructE 2025, INBAR 2022, BamCraft 2012, Arup 2018 e van der Lugt e King 2019
  continuam pendentes de coleta.
- A auditoria interna adversarial (Teco R1/R2) vale para a redação anterior; não cobre a redação R2.

## 4. O que mudou nos índices e pendências

- `MATRIZ_CONTINUIDADE_LOTE0_20261223.csv`: de 17 para 36 linhas (antecedentes 1959–2003 e itens
  pendentes; categoria de evidência na coluna CONTINUIDADE: B, D, F, E, P).
- `PENDENCIAS_AQUISICAO_20261223.json`: 20 itens; a resenha da FAO passou a resolvida (custodiada); o bloco
  LIESE-HIST foi detalhado por obra; acrescentados LIESE-2019, LIESE-GROVER-1961, LIESE-1963-1968,
  LIESE-1980, LIESE-1985-87, LIESE-2002-ESA, ISTRUCTE-2025 e BAMBOO-U-EMENTA.
- Custódia privada: `_privado/fontes-documentais/bambu-passivo-ambiental-20261223/R2_20261223/` com os
  três arquivos baixados nesta rodada (resenha FAO, bibliografia TU/e, página da FAO).
- `CUSTODIA_LOTE0_20261223.json` não foi tocado (está hasheado no manifesto selado do lote 1).
