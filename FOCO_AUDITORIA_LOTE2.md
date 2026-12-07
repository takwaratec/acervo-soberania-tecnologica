FOCO DA AUDITORIA TECO — LOTE 2, fichas de custo e de aparato estatal (2026-12-06)

Auditar as CINCO fichas novas que ainda nao foram auditadas. O lote 1 (CIMI, CPT, Gudynas, Equador,
Bolivia, Free 2014, Jordao) ja foi auditado e corrigido; nao repetir aquilo.

ARQUIVOS SOB AUDITORIA
  docs/analyses/povos-indigenas/funai-2024-demonstracoes-contabeis.md
  docs/analyses/povos-indigenas/gane-2024-critica-tecnofeudalismo.md
  docs/analyses/bem-viver/servidores-federais-2024-cargos-comissionados.md
  docs/analyses/bem-viver/serie-postos-comissionados-2019-2025.md
  docs/analyses/bem-viver/mgi-2023-relatorio-gestao-integrado.md

BINARIOS, em _privado/fontes-documentais/
  povos-indigenas-2026-12-06/funai-demonstracoes-2024.pdf        14 p.
  povos-indigenas-2026-12-06/critica-warwick.pdf                 16 p.
  povos-indigenas-2026-12-06/bgu-2024.pdf                       361 p.
  bem-viver-2026-12-06/mgi-rgi-2023.pdf                         149 p.
  dados-abertos-servidores-2026-12-06/*.zip   cinco pacotes SIAPE (12/2019, 12/2021, 12/2023, 12/2024,
                                             12/2025) + MANIFESTO.json com sha256 de cada um

O QUE CONFERIR, EM ORDEM DE RISCO

1. TODA CONTA ARITMETICA DAS FICHAS, refeita por voce contra o binario ou contra os numeros que a propria ficha
   declara. Isto e o risco numero um deste lote, porque e a segunda rodada em que o executor errou conta de
   dinheiro. Confira especialmente:
     - "78,6 por cento" de crescimento do cargo comissionado, de 10.991 para 19.627.
     - "18,6 por cento" da funcao comissionada, de 59.461 para 70.517.
     - "68,6 por cento" no bienio 2021 a 2023, de 11.280 para 19.019.
     - "-0,4 por cento" nos vinculos, de 742.474 para 739.383.
     - as somas de tres categorias: 91.899 em 2019, 92.918 em 2021, 93.547 em 2023, 97.258 em 2024, 99.681 em 2025.
     - R$ 8.218.012.447,18 de verbas remuneratorias, e R$ 8.826.931.358,28 com indenizatorias.
     - a soma das quatro categorias fechando exato no total (e o que prova que nenhuma linha ficou fora).
     - medias de 15.490,92, 21.603,71, 19.716,20 e a diferenca de "39,4 por cento".
     - FUNAI: 735.516.315,00 inicial, 1.085.839.595,00 atualizada, 1.095.210.173,96 empenhado,
       754.991.457,10 liquidado, 707.781.547,63 pago, 192.671.927,16 e 103.854.377,14 de restos a pagar,
       e os "47,6 por cento" de suplementacao.
   Se algum nao fechar, diga qual e qual e o valor correto.

2. ANCORA. Cada claim numerico tem pagina ou arquivo. Abra o binario e confirme. Atencao: no arquivo SIAPE a
   contagem e por LINHA de CSV, nao por pessoa, e o mesmo individuo pode aparecer em mais de um orgao. Verifique
   se as fichas declaram isso onde precisam declarar.

3. CONCLUSAO QUE A FONTE NAO AUTORIZA. Este e o defeito que a auditoria do lote 1 encontrou em cinco fichas.
   Leia a secao 3 de cada ficha e verifique se o corpo respeita o que a propria secao 3 proibe. Riscos
   especificos deste lote:
     - a ficha da serie nao pode afirmar causalidade entre avanco tecnologico e tamanho do aparato;
     - a ficha do MGI nao pode converter "inteligencia artificial com zero ocorrencias no texto" em "o orgao nao
       usa inteligencia artificial";
     - a ficha do MGI nao pode tratar os R$ 3,30 bilhoes como economia comprovada, porque o documento nao traz
       metodologia;
     - a ficha da FUNAI nao pode transformar 707,8 milhoes pagos em custo de demarcacao;
     - a ficha de Gane nao pode apresentar a critica como veredito sobre o tecnofeudalismo.

4. CLASSIFICACAO DE TIPO DOCUMENTAL. As fichas de base de dado (servidores e serie) estao como
   "instrumento-de-pesquisa" porque a taxonomia do validador nao tem tipo proprio para base de dado. Verifique
   se isso e aceitavel ou se mascara a natureza do documento.

5. O QUE FALTA DECLARADO. Cada ficha tem secao final de pendencias. Verifique se alguma pendencia esconde uma
   lacuna que deveria estar na secao 3 e nao esta.

NAO AUDITAR
  O estado da arte v10, a PR #199, os registros de frente e a custodia no Drive. Ja foram conferidos por outros
  gates nesta rodada.

SAIDA ESPERADA
  PASS ou FAIL por ficha, com o numero ou trecho exato que sustenta cada veredito, e a lista do que precisa ser
  corrigido antes de ir ao Sol. Nao reescreva a ficha. Aponte o defeito.
