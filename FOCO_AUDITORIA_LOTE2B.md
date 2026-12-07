FOCO — AUDITORIA LOTE 2, SEGUNDA PASSADA, COM OS BINARIOS DISPONIVEIS

Esta e a segunda passada. A primeira deu FAIL nas cinco fichas e as correcoes foram feitas. O defeito da primeira
passada foi do auditor e do executor, nao das fichas: os binarios estavam FORA do checkout e voce nao conseguiu
abri-los. Agora estao dentro, em _privado/fontes-documentais/ neste mesmo diretorio, e sao legiveis.

Voce pode e deve abrir os binarios. Use python com PyMuPDF (import fitz) para os PDFs e zipfile para os ZIPs.
Confirmar numero contra o original e a tarefa principal desta passada.

BINARIOS, caminhos relativos a este checkout
  _privado/fontes-documentais/povos-indigenas-2026-12-06/funai-demonstracoes-2024.pdf     14 p.
  _privado/fontes-documentais/povos-indigenas-2026-12-06/critica-warwick.pdf              16 p.
  _privado/fontes-documentais/povos-indigenas-2026-12-06/bgu-2024.pdf                    361 p.
  _privado/fontes-documentais/bem-viver-2026-12-06/mgi-rgi-2023.pdf                      149 p.
  _privado/fontes-documentais/dados-abertos-servidores-2026-12-06/portal-transparencia-servidores-siape-202412.zip
  _privado/fontes-documentais/dados-abertos-servidores-2026-12-06/201912_Servidores_SIAPE.zip
  _privado/fontes-documentais/dados-abertos-servidores-2026-12-06/202112_Servidores_SIAPE.zip
  _privado/fontes-documentais/dados-abertos-servidores-2026-12-06/202312_Servidores_SIAPE.zip
  _privado/fontes-documentais/dados-abertos-servidores-2026-12-06/202512_Servidores_SIAPE.zip
  _privado/fontes-documentais/dados-abertos-servidores-2026-12-06/MANIFESTO.json

FICHAS
  docs/analyses/povos-indigenas/funai-2024-demonstracoes-contabeis.md
  docs/analyses/povos-indigenas/gane-2024-critica-tecnofeudalismo.md
  docs/analyses/bem-viver/servidores-federais-2024-cargos-comissionados.md
  docs/analyses/bem-viver/serie-postos-comissionados-2019-2025.md
  docs/analyses/bem-viver/mgi-2023-relatorio-gestao-integrado.md

CORRECOES JA FEITAS NA PRIMEIRA PASSADA, para voce conferir se ficaram boas
  FUNAI   "executou" trocado por "pagou" no titulo e na sintese, com a distincao entre empenhado, liquidado e pago
          declarada; a secao 4 deixou de dizer que o documento prova aparato caro ou resultado escasso.
  GANE    removida a frase que tratava a critica como "a unica que sobrevive a um parecer".
  SERIE   39,4% corrigido para 39,5% (a conta da 39,460471%); a quarta parcela, R$ 51.497.810,20 e n=4.610, foi
          declarada e a claim c10c demonstra a soma exata das quatro; a secao 4 deixou de atribuir a evolucao dos
          postos ao avanco tecnologico e passou a falar de variacao simultanea.
  MGI     "economia produzida" e "o governo mede o ganho" reescritos como valor DECLARADO; localizadores
          especificados; o metodo de contagem declarado de forma reproduzivel.
  BASES   nota_de_classificacao acrescentada nas duas fichas de base de dado.

SOBRE A CLASSIFICACAO, um ponto que voce errou na primeira passada
  Voce disse que o tipo instrumento-de-pesquisa nao consta da taxonomia. Ele consta, na linha 64 de
  scripts/validate_frontmatter.py, no conjunto TIPOS_DOCUMENTAIS, e o validador roda com zero erros. O problema
  real e outro e voce tinha razao na substancia: a taxonomia nao tem tipo proprio para microdado, e por isso a
  excecao foi registrada em nota_de_classificacao nas duas fichas. Confirme se a nota resolve.

O QUE FAZER AGORA, em ordem
  1. Abra cada binario e confira TODO claim numerico das cinco fichas contra o original, na pagina ou na linha
     declarada. Diga o valor que a fonte imprime e o valor que a ficha escreve.
  2. Recompute do CSV as contagens da serie e da ficha de 2024: sigilosos, vinculos, as quatro categorias por
     sigla, e as somas de remuneracao. Diga se fecha.
  3. Verifique se a secao 3 de cada ficha ainda e contrariada pelo corpo, depois das correcoes.
  4. Verifique se os localizadores que restam sao suficientes para um leitor achar o numero sozinho.

SAIDA: PASS ou FAIL por ficha, com o valor impresso na fonte ao lado do valor da ficha, e a lista do que ainda
bloqueia. Se estiver tudo conferido e correto, de PASS explicitamente; nao invente defeito para parecer rigoroso.
