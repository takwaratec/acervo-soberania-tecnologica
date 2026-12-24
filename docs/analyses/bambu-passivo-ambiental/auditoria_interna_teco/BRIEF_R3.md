# BRIEF — auditoria interna Teco (R3) do estado atual da gaveta BAMBU-PASSIVO-AMBIENTAL

Cópia congelada (sem `.git`, sem remoto), montada em 2026-12-24 a partir do estado da branch
`hermes/bambu-passivo-ambiental-r5-20261224` (PR #477) do repositório acervo-soberania-tecnologica.
Não há remoto; não rode `git fetch`. A pasta `gaveta/` traz os documentos da gaveta; `_texto/` traz
as extrações textuais dos PDFs custodiados (marcador `===== PDF p. N =====` no arquivo da IStructE;
`=== PAGE_PDF n ===` nos demais, quando houver); `MANIFESTO_SHA256.txt` lista o sha256 de cada
arquivo da gaveta. O que não estiver aqui é limite declarado, não impedimento.

## Escopo desta rodada

O estado atual da gaveta, resultado das rodadas R2 (correção substantiva), R3 (custódia de novas
fontes), R4 (alinhamento) e R5 (correções cirúrgicas). Reauditar todos os itens do modo que a
auditoria Teco já adotou: citações literais contra a extração (com normalização de OCR), páginas
declaradas, números e sujeitos, coerência interna das seções, contagens da matriz/custódia e limites
declarados das afirmações de ausência.

## Pontos a verificar com atenção

1. `ficha-istructe-2025-manual-iso22156.md`: citações das seções A5.4, A5.6, A5.7.1, A5.7.3 contra
   `_texto/ISTRUCTE_2025_Manual-for-the-design-of-bamboo-structures_ISO22156.txt`, inclusive a
   página declarada de cada trecho (A5.4.2 deve ser p. 59; A5.4.3 e A5.4.4 p. 60; A5.7.1 p. 62;
   A5.7.3 p. 63). A autoria do manual (Trujillo, Harries, Kaminski, Lopez) e a relação com o caso
   filipino de 2022 (Kouyoumji, Heisel, Lopez — só Lopez é elo autoral; Kaminski é autor da TGN03
   citada como A5.11).
2. `LEITURA_estado-da-arte-passivo-ambiental.md` seção 9 ("O que o manual de 2025 escreve") e
   `estado-da-arte-passivo-bambu.md` linhas 2025, 2004 (INBAMBU) e 1980–1981: conferir que o que
   se afirma sobre o manual tem lastro na extração, e que as datas de 1980 e de maio de 2004 não
   afirmam mais do que os documentos sustentam.
3. Aprofundamento WBO: as frases novas sobre Sumatra 2025/2026 e Veneza 2026 vêm de páginas
   públicas não custodiadas em `_texto`; se não puderem ser conferidas nesta cópia, registre como
   limite declarado — não as trate como falha do texto.
4. `MATRIZ_CONTINUIDADE_LOTE0_20261223.csv` (37 linhas com cabeçalho) e os registros de custódia
   conferem com o que as fichas e a LEITURA dizem.

## Saída

Parecer na mensagem final (NÃO escrever arquivo próprio). Estrutura: VEREDITO — APROVADO /
APROVADO COM RESSALVAS / REPROVADO; um item por achado com arquivo, seção e linha, gravidade
(ALTO/MÉDIO/BAIXO) e o que sustenta o achado; o que esta rodada não prova.
