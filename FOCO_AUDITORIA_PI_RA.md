FOCO DA AUDITORIA TECO — frentes POVOS-INDIGENAS e REFORMA-AGRARIA (2026-12-06)

Auditar o que foi produzido nesta rodada. Tudo o que se segue esta no repositorio local.

ARQUIVOS SOB AUDITORIA
  governanca/frentes/BEM-VIVER.json
  governanca/frentes/POVOS-INDIGENAS.json
  governanca/frentes/REFORMA-AGRARIA.json
  docs/analyses/povos-indigenas/cimi-2025-violencia-dados-2025.md
  docs/analyses/reforma-agraria-agrofloresta/cpt-2024-conflitos-no-campo.md
  docs/analyses/bem-viver/gudynas-2015-buen-vivir-verbete.md
  docs/analyses/bem-viver/equador-2008-direitos-da-natureza.md
  docs/analyses/bem-viver/bolivia-2009-vivir-bien.md
  docs/analyses/soberania-social/free-et-al-2014-mogno-idade-diametro.md
  docs/analyses/soberania-social/jordao-ac-censo-2022-esgoto.md
  docs/analyses/soberania-social/in-ibama-07-2003-mogno.md

BINARIOS, todos em _privado/fontes-documentais/
  povos-indigenas-2026-12-06/cimi-2025.pdf        253 p.
  povos-indigenas-2026-12-06/cimi-2024.pdf        261 p.
  povos-indigenas-2026-12-06/isa-ti-mapa-2024.pdf   1 p.
  reforma-agraria-2026-12-06/cpt-2024-conflitos-no-campo.pdf   221 p.
  bem-viver-2026-12-06/ (4 arquivos)
  madeira-bambu-politica-2026-12-06/ (6 arquivos)
  saneamento-censo2022-2026-12-06/ (2 arquivos)

O QUE CONFERIR, EM ORDEM DE RISCO

1. ANCORA VAI ACHARA O NUMERO NA PAGINA DECLARADA. Cada claim numerico das fichas tem pagina. Abra o
   binario na pagina impressa declarada e confirme o numero. Atencao medida: no CPT o folio impresso
   nao coincide com o indice do PDF, e a ficha foi corrigida de p. 103 para p. 104. Verifique se os
   demais binarios tem o mesmo desvio e se alguma ficha ficou com a pagina do indice em vez do folio.

2. FICHA DE BINARIO QUE NAO CONFERE. Confira o arquivo_sha256 de cada ficha contra o binario real no
   caminho declarado. Binario trocado e defeito de custodia e reprova o lote.

3. CLAIMS QUE NAO PODEM SER FEITOS. Cada ficha tem secao 3 declarando o que a obra nao autoriza
   concluir. Verifique se ela e suficiente e se nao ha, no corpo, afirmacao que a propria secao 3
   proibe. Risco principal: a ficha do CPT declara que 1.190.441 pessoas NAO e numero de acampados.

4. REGISTRO DE FRENTE. Os tres JSON seguem o molde de SANEAMENTO.json. Verifique o que quebra:
   write_scope apontando para gaveta que nao existe, escopo_declarado_e_nao_medido sem motivo,
   criterio_terminal sem satisfeito_por onde o molde exige, e se algum caminho do write_scope nao e
   gaveta nem custodia privada.

5. CLASSIFICACAO. POVOS-INDIGENAS abre com corpus de 3 obras e alegacao de cobertura de tres eixos
   (fundiario, violencia, urbano). O terceiro eixo, indigena urbano, NAO tem fonte custodiada. Se o
   registro afirma cobertura que nao existe, isso e FAIL.

6. FORMA DECLARADA. Duas fichas novas declaram forma B (obra de extracao). Verifique se o piso da
   forma B foi cumprido ou se a ficha e forma A disfarcada.

NAO AUDITAR
  O estado da arte v10 e a PR #199 nao entram nesta rodada; serao auditados junto com o artigo.

SAIDA ESPERADA
  Parecer com veredito PASS ou FAIL por item, com o numero ou trecho que sustenta cada veredito, e
  lista do que precisa ser corrigido antes de ir ao Sol. Nao reformule a ficha; aponte o defeito.
