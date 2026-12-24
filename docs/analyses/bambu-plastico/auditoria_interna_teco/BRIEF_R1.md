# BRIEF — auditoria interna Teco do lote BAMBU-PLASTICO (rodada 1)

Cópia congelada (sem `.git`, sem remoto): `material/gaveta/` traz `index.md`, `CUSTODIA_P2_20261223.md` e as
12 fichas `ficha-*.md` da gaveta `docs/analyses/bambu-plastico/`; `material/_texto/` traz a extração de texto
de cada fonte custodiada (PDFs com marcadores `=== PAGE n ===`; HTML em texto corrido). `MANIFESTO_SHA256.txt`
lista sha256 de cada arquivo. Não há remoto; não rode `git fetch`.

## O que auditar

Auditoria de **conferência e coerência** (não de suficiência do corpus):

1. **Citações contra a fonte**: cada passagem entre aspas (`>`) nas 12 fichas existe no arquivo de `_texto/`
   correspondente ao campo `extracao` do front matter, e o número de página declarado é a página em que ela
   aparece? Ignore diferenças de espaço, hífens de fim de linha, aspas tipográficas e ligaduras (ﬁ, ﬂ).
2. **Números e sujeitos**: os números citados nas fichas (15 mg/kg, 2,5 mg/kg, 748, 644, 104, 580, 21
   países, 333/266/191 mg/kg, 3/20 e 15%, 35,90% vs 2,33% vs 0,00%, médias 0,17 / 0,07 / <0,01 mg/dm²,
   0,2 mg/dm², 30/05/2025 e 01/06/2026, US$ 18.243.698 / 156.833 / 317.752, 5,3 vezes) são os da fonte e
   dizem o que a ficha diz que dizem?
3. **Ausências declaradas**: as fichas que dizem "0 ocorrências de 'bambu'" (RDC 56/2012, RDC 589/2021, Q&A
   2020) — a busca é sustentada pela extração? Está escrito o limite da busca (termo buscado)?
4. **Coerência interna**: `index.md` × `CUSTODIA_P2_20261223.md` × fichas — contagem de fichas, contagem de
   arquivos (26 capturados; 27 linhas no manifesto com o registro), sha256 no front matter batem com
   `MANIFESTO_SHA256.txt`? Nomes de fonte e versões são os mesmos?
5. **Divergências registradas**: a ficha da Q&A da ANVISA registra que a P2 citava "p. 40 e 41" e a passagem
   está na p. 41; a ficha da RDC 589/2021 registra o item 13810 com três limites. Estão corretas?

## O que NÃO é objeto

- Não se pede minuta, parecer jurídico nem avaliação de política pública. As fichas são de leitura
  documental; juízo de valor não é objeto.
- Não se audita runtime, código, governança, ledger nem as fontes privadas (ausentes da cópia).
- As capturas de aprofundamento (SIF, FAPESP, INBAR, CEAFLOR, BambuSC, Câmara, BambuBR) estão registradas
  no registro de custódia, mas **não têm ficha**; não são objeto desta rodada.

## Itens que devem voltar INCONCLUSIVO por desenho

- Onde não há camada de texto paginada (HTML de AESAN? não — AESAN é PDF; HTML de FSA UK, LGL, GB 18580,
  RDC 589, CE página): a atribuição de página não se aplica; INCONCLUSIVO para "página", OK para o texto.
- A fatos externos às fontes (ex.: se a ação jurídica existiu, se a norma está em vigor hoje): fora das
  fontes custodiadas.

## Saída

Parecer na mensagem final (NÃO escreva arquivo). Estrutura: VEREDITO (APROVADO / APROVADO COM RESSALVAS /
REPROVADO), lista de achados com ficha:linha e prova, e o que não pôde ser conferido.
