---
tipo_documental: instrumento-de-pesquisa
titulo: "Pedido de auditoria externa — Cúpulas geodésicas, edição de leitura (R2)"
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
versao: 1
data_revisao: 2026-12-06
estado_documental: em-revisao-documental
responsavel_curadoria: Fabio Takwara
---

# Pedido de auditoria externa — edição de leitura das cúpulas geodésicas

## O que se submete

A **edição de leitura** da gaveta de cúpulas geodésicas: um texto de leitura corrida sobre a geometria das cúpulas, o canteiro de montagem, a física que as governa e o sistema construtivo que o autor vem desenvolvendo com bambu e poliuretano vegetal de mamona.

O que se pede não é aprovação. É exame.

## Por onde começar

Pela linha de entrada da gaveta, que traz a ordem de leitura numerada e a tabela de "o que conferir, e onde está":

`docs/analyses/cupulas-geodesicas/COMO_LER_ESTA_GAVETA.md`

O texto auditado é `17-cupulas-geodesicas-edicao-de-leitura.md`, e a peça HTML é gerada dele pelo script do repositório.

## Ordens de leitura, por artefato

1. `COMO_LER_ESTA_GAVETA.md` — mapa e ordem.
2. `17-cupulas-geodesicas-edicao-de-leitura.md` — o objeto.
3. `INSTRUMENTO_DE_AUDITORIA.md` — o que foi medido, com as sete unidades em `REVISAR` nomeadas.
4. `fichas/` — quinze fichas, uma por obra.
5. `unidades/` — 104 unidades ancoradas com página, em quinze arquivos.
6. `FONTES_ADICIONAIS.md` — os dezenove identificadores citados sem ficha, com o regime de cada um.
7. `TRAJETORIA_AUTORAL_REGISTROS.md` — a trajetória do autor em registro.
8. `recorte-do-eixo.json` — o recorte registrado por ficha, com caminho e sha256.

## Duas coisas que esta peça não tem, por decisão

**Não tem imagem.** A peça é textual por escolha do autor. Onde a compreensão normalmente dependeria de uma figura, o texto descreve a cena, para que o leitor a construa mentalmente. Julgar se a descrição basta é objeto legítimo desta auditoria (Q10 do manifesto), e analogia fisicamente errada é furo material mesmo quando a conclusão está certa.

**Não tem citação de página em toda frase.** A marca de âncora aparece onde há dívida com a fonte; a leitura corrida não é ficha.

## O que já se sabe, e está escrito no pacote

A seção `erro_anterior_declarado` do manifesto lista onze defeitos, com o estado de cada um. Cinco foram corrigidos nesta rodada, e são eles que mais interessam ao auditor:

- o texto generalizava a cúpula monolítica como casca de concreto;
- o texto atribuía a montagem de 2014 a um artifício de subida que não existiu;
- o texto afirmava um número fixo de arestas por vértice, que varia dentro da mesma malha;
- o texto datava a concepção da conexão semiflexível em 2014 e admitia antecedência que não houve;
- a nota do glossário atribuía a origem do princípio a uma patente anterior.

Declarar o que se corrigiu não é pedir desconto. É dizer onde olhar.

## O que o auditor NÃO deve esperar encontrar

Nenhuma fonte primária em PDF. Os PDFs são de terceiros e não entram em repositório público; o que se publica é o índice de custódia com `sha256` por obra. Ausência do PDF é ausência de acesso, não de pesquisa.

Nenhuma ficha homologada. As quinze estão em `em-revisao-documental`, e a homologação é ato de quem responde pela curadoria, não do auditor e não do executor.

## A pergunta

Está no manifesto, campo `pergunta`, e se desdobra em dez perguntas fechadas (`parte_1_perguntas`), cada uma com o arquivo onde se verifica e o critério de decisão.

## O que veta o avanço

Se o número de afirmações sem lastro na fonte for maior que zero, o veredito é `FAIL` e o material não avança para publicação definitiva. Imprecisão de âncora declarada, limite de material e diferença de estilo não vetam.

## Formato da resposta

Os campos obrigatórios estão no manifesto, campo `formato_resposta`. Não há teto de furos: relate tudo o que sustentar com arquivo, trecho e gravidade.

Se você não encontrar furo material, diga o que examinou, e o `PASS` vale para o que você declarar ter aberto.
