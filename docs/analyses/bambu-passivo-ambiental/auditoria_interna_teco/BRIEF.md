# BRIEF — auditoria Teco do lote 1 da gaveta BAMBU-PASSIVO-AMBIENTAL

Cópia congelada (sem `.git`, sem remoto) do Diretório `gaveta/` no commit `026d8465e2437f321e37557b694c6fde3100beab`
do repositório acervo-soberania-tecnologica (branch hermes/bambu-passivo-ambiental-lote1-20261223). Não há
remoto; não rode `git fetch`. `MANIFESTO_SHA256.txt` traz o sha256 de cada arquivo em `gaveta/`. As fontes
extraídas estão em `_texto/` (uma por PDF custodiado, com marcador `=== PAGE_PDF n ===`).

## O que auditar

Auditoria de **forma e coerência** (não de suficiência de corpus) das peças de `gaveta/`:

1. **Citações contra a fonte**: para cada passagem entre aspas nas fichas `ficha-*.md`, verificar se ela
   existe no arquivo de `_texto/` correspondente (D04→`D04*.txt`, D08→`D08*.txt`, D10→`D10*.txt`,
   D11→`D11*.txt`, D19→`D19*.txt`, D23→`D23*.txt`, D28→`D28*.txt`, D29→`D29*.txt`, W03→`W03*.txt`,
   W04/W05→linhas separadas) e se o marcador de página citado é aquele em que a passagem aparece.
   Obs.: a extração é OCR e traz hífens suaves/artefatos de linha; a conferência deve ser por palavras
   normalizadas (ignorar quebras de linha, hífens de fim de linha e aspas tipográficas). Se a passagem
   estiver na extração mas o número de página citado na ficha estiver errado, reprovar o item.
2. **Citações composta por trechos separados**: nas fichas WBO prospecto e Bharat Skills, as citações
   foram separadas em blocos próprios; verificar que cada bloco é literal.
3. **Coerência de contagens**: o `estado-da-arte-passivo-bambu.md` afirma a distribuição de 17 linhas da
   matriz (7 T/P + 1 T/O + 2 O/P + 2 A + 5 E). Conferir contra `MATRIZ_CONTINUIDADE_LOTE0_20261223.csv`.
4. **Registros de custódia**: `CUSTODIA_LOTE0_20261223.json` lista 20 itens (14 novos, 6 reaproveitados);
   verificar que os caminhos de `_texto` citados existem e que D27 está corretamente identificado como
   resenha FAO de outro livro (não do Compendium de bambu).
5. **Inconsistências internas**: contradições entre fichas, número atribuído sem fonte, afirmação de
   "não há menção" sem que a busca textual correspondente tenha sido feita (registrar se a afirmação é
   sustentada).

## Itens que devem voltar INCONCLUSIVO por desenho

- A conferência visual da imagem da página (não há imagem nesta cópia; só texto).
- Autoria/data de D04 (falta página de rosto) e data de D06/D02 (atribuição externa).
- Julgamento do que "a obra permite afirmar" (§8 das fichas) como questão de valor: auditar apenas se
  há contradição com o texto da própria ficha.

## Saída

Devolva o parecer na mensagem final (NÃO escreva arquivo próprio). Estrutura:
- VEREDITO (APROVADO / APROVADO COM RESSALVAS / REPROVADO)
- um item por achado com arquivo, linha/seção e o que corrigir;
- o que esta rodada não prova.

`AGENTS.md` e `AGENTS_LOCAL.md` do repositório estão em `AGENTS_contexto/` para consulta de regras.
