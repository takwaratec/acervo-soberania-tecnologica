---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
gaveta: bem-viver
frente: BEM-VIVER
forma: B
forma_motivo: "base de dado recortavel — volta a ser consultada para outros meses, outros orgaos e outras siglas"
titulo: "Servidores civis do Executivo Federal, competência 12/2024 — quantitativo de cargos e funções comissionadas"
autoria: "Ministério da Gestão e da Inovação em Serviços Públicos, via Portal da Transparência"
ano: 2025
veiculo: "Base de dados abertos Servidores Civis e Militares do Executivo Federal, competência 12/2024, arquivo Cadastro"
identificador: "202412_Servidores_SIAPE"
arquivo_caminho: "/Users/fabiotakwara/Documents/GitHub/acervo-soberania-tecnologica/_privado/fontes-documentais/dados-abertos-servidores-2026-12-06/portal-transparencia-servidores-siape-202412.zip"
arquivo_sha256: "07b9504249e9140db1b6f413db3787b2ba03bb02ae277950391a95d68ae0bccc"
arquivo_paginas: 0
ancoragem: "tabela"
natureza_da_evidencia: "microdado individual de servidor, com cargo, funcao comissionada, orgao e situacao de vinculo"
regime_de_custodia: "base aberta do governo federal; copia em custodia privada do eixo, 82,3 MB"
data_revisao: 2026-12-06
responsavel_curadoria: Fabio Takwara
nota_de_classificacao: "base de dado aberto, nao obra: nao tem autor nem pagina, e a contagem e recomputada e declarada na ficha. O tipo instrumento-de-pesquisa consta da taxonomia do validador (validate_frontmatter.py, TIPOS_DOCUMENTAIS) e foi escolhido por descrever o uso da base, porque a taxonomia nao tem tipo proprio para microdado. Excecao registrada aqui para nao passar por ficha de leitura."
nota_de_arquivo: "base de dado, nao obra: nao tem autor nem pagina. A contagem e recomputada na ficha e o recibo declara o denominador"
---
# 19.349 cargos comissionados e 68.741 funções comissionadas em dezembro de 2024

> **Síntese:** em dezembro de 2024 a folha civil do Executivo Federal tinha 711.300 vínculos não sigilosos, dos
> quais 97.258 ocupavam algum posto comissionado: 19.349 em cargo comissionado pelas siglas CD, CCX, CCT e CCD,
> 68.741 em função comissionada de sigla iniciada por F, e 9.168 em outras siglas de gratificação
> (recomputado do arquivo Cadastro, 12/2024; a soma das três parcelas fecha exatamente 97.258).

## 1. O que a base é

Microdado aberto do Portal da Transparência, competência dezembro de 2024, arquivo `202412_Cadastro.csv` com
746.358 linhas, dentro de um pacote de 82.293.559 bytes que também traz Afastamentos, Observações e Remuneração.
Cada linha é um vínculo, com cargo, sigla da função comissionada, órgão de exercício e situação do vínculo.

## 2. As afirmações materiais

**Claims, com o recibo da contagem.**

- **c1** — O arquivo tem 746.358 linhas brutas, das quais 35.058 têm situação de vínculo registrada como
  Sigiloso (Cadastro, 12/2024).
- **c2** — Excluídos os sigilosos, sobram 711.300 vínculos com identificação de cargo disponível (mesmo arquivo).
- **c3** — Desses, 97.258 ocupavam posto comissionado de algum tipo (mesmo arquivo).
- **c4** — 19.349 ocupavam cargo comissionado, pelas siglas CD com 8.919, CCX com 7.902, CCT com 2.488 e CCD
  com 40 (mesmo arquivo).
- **c5** — 68.741 ocupavam função comissionada, por siglas iniciadas em F, sendo FEX com 28.787, FG com 26.066,
  FUC com 12.072 e FGR com 1.492 (mesmo arquivo).
- **c5b** — 9.168 ocupavam outras siglas de gratificação, entre elas GF com 4.641, RMA com 1.517, CGE com 587 e
  RGA com 526, que não são nem cargo nem função comissionada em sentido estrito (mesmo arquivo).
- **c5c** — A soma das três parcelas, 19.349 mais 68.741 mais 9.168, fecha em 97.258, que é o total de vínculos
  com posto comissionado na competência (recomputado; fecha exato).
- **c6** — A maior sigla isolada é FEX, com 28.787 ocupantes, seguida de FG com 26.066, FUC com 12.072, CD com
  8.919 e CCX com 7.902 (mesmo arquivo).

**Denominadores.** Contagem de vínculos, não de pessoas: o mesmo indivíduo pode aparecer em mais de um órgão.
O recorte é o Executivo Federal civil no SIAPE em uma competência, e não inclui militares, empresas estatais nem
outros Poderes. 35.058 vínculos sigilosos estão fora de toda contagem por sigla, e isso é limite, não zero.

## 3. O que a base NÃO autoriza concluir

- Não autoriza dizer que são 19.349 pessoas nomeadas por indicação política. Cargo comissionado de direção e
  assessoramento pode ser ocupado por servidor de carreira, e a base não separa a origem da nomeação.
- Não autoriza somar os 19.349 aos 68.741 e chamar o total de «assessoria». Função comissionada é gratificação
  por função exercida por servidor efetivo, e misturar as duas categorias é o erro que a lei distingue. Pior:
  somar os 97.258 inclui 9.168 gratificações de outra natureza, que nem cargo nem função comissionada são.
- Não autoriza calcular o custo em reais. O custo está no arquivo de Remuneração, que não foi extraído nesta
  rodada, e a remuneração inclui vencimento base, gratificações e vantagens pessoais.
- Não autoriza série temporal. Esta ficha mede uma competência, dezembro de 2024. Afirmar crescimento exige
  baixar e recomputar as demais competências, e isso não foi feito.
- Não autoriza dizer que o número é excessivo. Não existe, nesta base, parâmetro de comparação com setor
  privado ou com outros países, e o juízo depende desse parâmetro.
- Não autoriza relacionar o quantitativo ao avanço tecnológico. A base mede estoque de postos em uma data, e
  não produtividade, nem substituição de trabalho por sistema.

## 4. Por que serve ao eixo

A pergunta sobre o aparato de assessoria precisava de número com denominador, e não de matéria de jornal. Esta
base dá o estoque de postos comissionados, com a distinção entre cargo e função que a Constituição faz no artigo
37, inciso V. É o ponto de partida verificável para a discussão sobre custo e necessidade, e não a sua conclusão.

## 5. O que fica pendente, e por qual caminho

O custo em reais exige extrair o arquivo de Remuneração da mesma competência, que está no mesmo pacote e não foi
processado. A série histórica exige baixar as competências anteriores e recomputar com o mesmo filtro. Ambos são
executáveis com o binário já custodiado, sem nova aquisição.
