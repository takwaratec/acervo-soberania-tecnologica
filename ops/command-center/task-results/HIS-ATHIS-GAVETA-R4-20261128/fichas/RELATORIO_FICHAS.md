# Fichas do corpus HIS/ATHIS — 50 obras

## Números medidos (contados dos arquivos, não escritos à mão)

| Medida | Valor |
|---|---|
| Fichas | **50** |
| Achados quantitativos | **1497** |
| Achados qualitativos | **1037** |
| Citações totais | **2534** |
| Citações reprovadas | **0** |
| Riscos declarados (não bloqueiam) | **104** |

## O que o validador exige

1. JSON válido, objeto na raiz, campos obrigatórios presentes.
2. `obra` igual ao nome do arquivo.
3. **Todo `unidade_id` existe no lote** — citação órfã reprova.
4. **Página da citação igual à página da unidade.**
5. Achado quantitativo **só de unidade `ACEITA`**, com o **valor literal** no texto da unidade.
6. **Todo ano citado na afirmação existe no trecho citado** — ano de memória reprova.
7. **Denominador exige `denominador_literal`**, a frase exata do texto.
8. `claims_que_nao_podem_ser_feitos` não vazio.

## O que o validador NÃO prova — declarado, não escondido

- Que a frase âncora **declare mesmo** a base do percentual: ela é trecho literal, mas o vínculo semântico
  é leitura humana. Há **104** casos em que a frase não ecoa as palavras do
  denominador e ficam registrados como risco.
- Que os dados de terceiros citados pela obra sejam verdadeiros: o corpus prova que a obra os afirma na
  página indicada, não que o IBGE, o Incra ou a FGV estejam certos.

## Distribuição

- Escopo: ATHIS 27, HIS 16, ATER 5, outro 2.
- Tipos: 37 dissertações, 8 artigos, 5 teses.
- Anos: 2010 a 2026. 44 obras sem DOI/URL declarado pela própria obra.
