`python3 conferir_pacote.py` retornou **rc=0**.

A chamada sem argumentos de `material/conferir_numeros.py` não encontrou o nome de ficha configurado no script. Com os caminhos existentes no pacote, o resultado foi **rc=0, 707 números conferidos, zero candidatos**.

**(A) INSTRUMENTO_MEDE_O_QUE_DIZ = NAO.** O mapa de numerais por extenso pode dar falso aceite porque procura formas como substrings, sem limites de palavra. Por exemplo, para `100`, `_por_extenso` inclui `cento`, que também aparece em “por cento”; assim, uma porcentagem diferente pode satisfazer a busca. Para decimais como `1,6`, o mapa considera apenas a parte inteira (`um`) e não exige que a parte decimal esteja no trecho citado. Além disso, o programa aceita que o número apareça em qualquer linha do conjunto de citações do parágrafo, não necessariamente junto à afirmação correspondente. O zero do instrumento, portanto, não prova correspondência item a item.

**(B) AMOSTRA_INDEPENDENTE = 10 de 10 conferem.** Conferi os valores diretamente no JSON:

- 37.200 — l. 1070;
- 120 mil e 40 mil — l. 670–671;
- 2,2% — l. 5521;
- 341% e 91% — l. 5545–5546;
- 2,0%, 620 dólares, 2,4% e 225 milhões — l. 9074–9079.

**Divergências na amostra: nenhuma.**

**(C) LIMITES_DECLARADOS = SUFICIENTE.** O front matter explicita que a conferência numérica item a item dos blocos por capítulo não foi concluída e descreve o alcance limitado do instrumento. Isso comunica a limitação relevante ao leitor.

**VEREDITO_CONFERENCIA_6 = FAIL** — o critério definido pelo pedido determina FAIL se (A) = NAO, mesmo com a amostra independente sem divergências.

Nota de procedimento: os documentos obrigatórios `AGENTS_BASE.md`, `AGENTS_LOCAL.md`, `GOVERNANCA_VERSION.yaml`, `REPOSITORY_PROFILE.yaml` e `GOVERNANCA_DOCUMENTAL.md` não estão neste checkout nem no diretório pai pesquisado; considerei as instruções de `AGENTS.md` fornecidas na mensagem.