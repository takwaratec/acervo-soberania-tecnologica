# Auditar o estado da arte da Gaveta Soberania Social — escopo, sem respostas

Você recebe **duas coisas e só duas**: o repositório (branch indicada) e a pasta de custódia com os
arquivos originais. Não há resumo do que foi feito, nem lista de defeitos corrigidos, nem parecer anterior.
Se algo aqui parecer sugerir uma conclusão, ignore: o objetivo é que você chegue à sua.

## O que está sob auditoria

- Repositório: `takwaratec/acervo-soberania-tecnologica`
- Branch: `hermes/soberania-social-r4-20261204` · PR `#199`
- Documento: `docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL.md`
- Instrumentos no mesmo diretório: `portao_custodia_e_citacao.py`, `provar_citacoes_pagina.py`,
  `conferir_numeros.py`, `construir_registro_de_cobertura.py`, `localizar_numero.py`,
  `gerar_html_estado_da_arte_soberania.py`
- Registros gerados: `REGISTRO_DE_COBERTURA_DO_EIXO.json`, `ALIAS_OBRAS_ESTADO_DA_ARTE.json`,
  `PROVA_CITACOES.json`, `CUSTODIA_PARA_AUDITORIA_EXTERNA.json`
- Custódia publicada no Drive (leitura, com o link): https://drive.google.com/open?id=1Gpfg0LEBVIkPLZSQMEBx9okj5d0huwKc
- Índice da custódia: https://drive.google.com/open?id=1SInAhcGxpGgJB7YBn9I7gU4t5tiWvf3v (arquivo `INDICE_CUSTODIA.json`: obra, arquivo, bytes, sha256 e páginas citadas)

A custódia foi consolidada numa pasta única, com 41 PDFs e 239.730.344 bytes (todos .pdf; nenhum extrato). Cada arquivo foi **baixado de
volta do Drive e teve o sha256 recalculado** (41 de 41 conferem); o índice publicado traz o hash de cada um.

## A regra que o documento se compromete a cumprir

Só entra obra que tenha, ao mesmo tempo: (1) binário existente no caminho declarado; (2) `sha256`
conferido contra o arquivo; (3) pelo menos uma âncora — página impressa ou linha de extrato. Obra fora
disso não aparece no texto, nem para dizer que falta.

## O que se pede de você

1. Escolha você mesmo as obras a conferir, por critério seu, e diga o critério.
2. Para cada verificação, abra o binário e confira **o número e a afirmação na página citada**, não a
   existência da página.
3. Confira se as contagens declaradas no texto e no frontmatter batem com o que os registros medem.
4. Aponte onde o texto afirma mais do que o registro sustenta.
5. Diga o que você não conseguiu conferir e por quê.

## Formato da resposta

```
AMOSTRA_ESCOLHIDA = <obras e páginas, e o critério>
DIVERGENCIA_DE_PAGINA = SIM|NAO (quais)
DIVERGENCIA_DE_NUMERO = SIM|NAO (quais)
CONTAGENS_DECLARADAS_BATEM = SIM|NAO (onde não)
TEXTO_EXCEDE_O_REGISTRO = SIM|NAO (onde)
NAO_CONFERIVEL = <o que e por quê>
VEREDITO_EXTERNO = PASS | PARTIAL | FAIL
```

Não há gabarito. Se você não encontrar defeito, diga que não encontrou e diga o que examinou — isso vale
mais do que um parecer elogioso.
