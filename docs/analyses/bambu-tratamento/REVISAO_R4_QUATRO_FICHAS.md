---
schema: ACERVO_REVISAO_R4
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Fechamento do corpus da gaveta bambu-tratamento: as quatro fichas fora da bibliografia, pela régua R4"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
data: 2026-12-10
---

# Quatro fichas, uma régua

As quatro fichas que a peça não cita na bibliografia foram revisadas por **N1 (dez itens obrigatórios) e N2 (conferência visual seletiva)**, contra o **PDF custodiado** e não contra a extração. Todas passaram de `ACERVO_FICHA_R1` para `ACERVO_FICHA_R4`, subiram de `versao: 1` para `versao: 2` e ganharam uma seção de revisão que registra o que foi olhado, o que mudou e o que não fechou.

## O quadro

| Ficha | Fonte | Hash | N1 | N2 | Direitos | Pode entrar na peça? |
|---|---|---|---|---|---|---|
| `mwanja-2023-percepcao-artesaos-preservacao-bambu.md` | 2.965.945 B, 7 p. | confere | **completo** | p. 3, 4, 5 e 6 na imagem | **CC BY-NC-ND 4.0**, lida no rodapé | **sim** — 16/16 citações com pé |
| `ficha-ufes-tcc-tratamento-bambu.md` | 703.401 B, 31 p. | confere | **completo** | p. 18 e 25 na imagem | **não declarados no objeto** | **sim**, com citação curta |
| `ficha-beraldo-2014-pirolenhoso.md` | 305.177 B, 10 p. | confere | **completo** | tabelas 1 a 4 na íntegra | **não declarados no artigo** | **sim**, com citação curta |
| `ficha-inbar-bamboo-building-material.md` | 1.872.909 B, 117 p. | confere | **completo, com identidade pendente** | p. 11, 12, 13, 14, 23 e 24 na imagem | **não declarados no objeto** | **sim** — custódia feita em 2026-12-10 |

## O que a revisão achou de substantivo

**A fonte do INBAR existia.** A ficha apontava para um caminho que **não resolve no disco** — e por isso eu tinha declarado bloqueio. A cópia está no diretório de estágio do lote, com o hash exato declarado (`86adc39a…`, 117 páginas). **O bloqueio era de caminho, não de fonte.** Falta movê-la para a custódia definitiva, e isso é uma tarefa de arquivo, não de pesquisa.

**Mwanja et al. (2023) não tinha erro número a número.** Os 28 valores da ficha foram procurados no PDF: todos conferem, inclusive os três coeficientes da Tabela 1. O que a revisão acrescentou foi caminho — a página 3 e a página 5 passam a estar declaradas como lidas na **imagem renderizada**, e a Tabela 1 entra com os três pares coeficiente/Wald/p explícitos.

**A UFES tinha um erro de tipografia que interessa a quem for reproduzir.** A Tabela 6 imprime as posições 3, 4 e 5 como "1,10**cm**", "1,65**cm**" e "2,10**cm**" da base — são metros. Quem ler o impresso ao pé da letra trata uma peça de 2,20 m como se tivesse 2 cm. Registrado, sem corrigir a fonte.

**A Beraldo tinha uma omissão útil.** A ficha registrava que a concentração não influencia o módulo de ruptura (F = 2,05; p = 0,0894) e não registrava o efeito que domina o ensaio: **solo, F = 42,54; p = 0,0000**. O que a obra mede, no fim, é o ambiente — e agora a ficha diz isso com o número.

## O que a revisão prova sobre a régua

**Nenhuma das quatro fichas tinha número inventado.** O defeito que a régua R4 encontrou não foi precisão de cifra: foi **caminho de fonte**, **licença não verificada** e **número relevante ausente**. Isso é o que separa uma ficha em R1 de uma ficha em R4 — não a conferência do número que já estava lá, mas o que ela obriga a procurar.


## A conferência por trecho, que a R4 exigiu antes da escrita

Antes de a ficha ir à peça, cada citação do corpo foi procurada **na página que a ficha declara** — não o número, o trecho. O resultado muda o quadro de uma das quatro.

**Onde tudo está certo.** UFES, Beraldo e INBAR passaram por essa prova por inteiro:

- **UFES:** o deslocamento PDF → fólio foi medido nas **31 páginas** — fólio romano da PDF p. 3 à p. 8, e deslocamento constante de **8** da p. 9 em diante. As 15 citações com fólio conferem com a regra. Nenhum erro de página.
- **Beraldo:** deslocamento constante de **10** da PDF p. 1 à p. 10 (fólio 11 a 20), conferido nas sete citações.
- **INBAR:** o deslocamento **não é constante** — **4** nas páginas 7 a 11, **3** na 12 e nas 14 a 17 e 19 a 22, **2** nas 23 a 34; as páginas 13 e 18 não têm fólio, e os fólios 8, 15 e 20 não aparecem. **Nenhuma das cinco citações da ficha estava errada.** Numa primeira passagem eu concluí que o trecho da fumaça estaria na p. 13 e alterei a citação — **estava errado**: a p. 12 é fólio 9 e tem o trecho. Restaurada. O erro nasceu de ler a extração por regex sem abrir a imagem da página citada.

**Um achado falso, que ficou registrado.** Eu afirmei que a ficha de Mwanja atribuía ao artigo duas frases do manual do INBAR e que precisava ser reescrita. **Não era verdade:** a ficha nunca teve essas citações, em nenhuma versão. O erro nasceu de cruzar as duas fichas na memória em vez de procurar as frases no arquivo, e foi reportado ao titular antes de ser conferido. Corrigido, e o registro do erro está na própria ficha.

**O que é verdadeiro:** a ficha do INBAR é a única do corpus que contém as duas frases, e as cita corretamente (PDF p. 14, fólio 11). Não há duplicação entre fichas.

**Cobertura da conferência por trecho:** 16 citações com endereço de página em Mwanja et al., **16 com pé** — uma delas atravessa a virada de página (PDF p. 3–4) e passou a estar declarada assim.

## A auditoria Teco derrubou uma correção minha, e ela estava certa

O parecer `VERDICT=NAO_APTO, PONTOS_ABERTOS=3` reprovou três coisas, e **duas delas eram minhas, não das fichas**:

1. **A "correção" da página do INBAR era falsa.** Eu havia movido a citação do capítulo de preservação de "PDF p. 12; fólio 9" para "PDF p. 13". A p. 12 **é** fólio 9 e **tem** o parágrafo da fumaça; a p. 13 não tem fólio. A citação original estava certa. Restaurada.
2. **A descrição do deslocamento estava com números trocados.** Eu escrevi "2 nas páginas 7 a 11" quando o deslocamento ali é **4**; e "19 a 21" quando o intervalo correto é 19 a 22. Corrigido com a tabela medida página a página.
3. **As datas eram futuras.** Fichas e registro diziam 2026-12-11, e o dia é **2026-12-10**. O manifesto do lote misturava as duas datas. Tudo unificado em 2026-12-10.

**O que a auditoria NÃO derrubou:** os hashes, os números das quatro fichas, o deslocamento constante da UFES (8) e da Beraldo (10), a licença CC BY-NC-ND de Mwanja et al. e o efeito de solo no MOR da Beraldo.

**E o que a auditoria fez cair, além da minha correção:** o *achado* das duas citações cruzadas. Ele **nunca existiu** — a ficha de Mwanja não atribuía ao artigo nenhuma frase do manual do INBAR, e não há duplicação entre as duas fichas. Quem lê este registro precisa ler assim: não houve duplicação a corrigir; houve um erro meu de leitura, registrado na ficha.

**A lição, e é a mesma de sempre nesta frente:** eu conferi a extração e não abri a imagem da página citada, e foi por isso que errei — e a "correção" que fiz quebrou uma citação que estava certa. **Corrigir sem olhar a fonte é tão perigoso quanto não corrigir.**


## O código do lote saiu do nome

A ficha nasceu chamada `ficha-BAM-146-percepcao-artesaos.md`, e `BAM-146` é **código do lote** — diz em que onda o arquivo nasceu, não qual obra ele descreve. No texto publicado, código de lote no lugar do autor faz o leitor ler "segundo BAM-146" onde deveria ler o sobrenome de quem escreveu.

Renomeada pelo protocolo para **`mwanja-2023-percepcao-artesaos-preservacao-bambu.md`** — sobrenome do primeiro autor, ano da obra, tema em kebab. O código não foi apagado: virou campo `codigo_de_lote` no front matter, onde é proveniência. A varredura foi feita nos três lugares onde ele sobrevive — nome do arquivo, prosa dos documentos e campo de registro.

## O que falta para fechar o corpus

1. **Direitos.** Só uma das quatro declara licença impressa: Mwanja et al. (2023), **CC BY-NC-ND 4.0**, lida no rodapé. As outras três não trazem licença no objeto — o que **não as impede de ser citadas**, e impede é a reprodução. O uso na peça é de citação curta com referência, e é isso que o registro declara.
2. **Custódia do INBAR — feito em 2026-12-10:** copiada byte a byte do estágio para `_privado/fontes-documentais/tratamentos-liese-20261207/`, hash reconferido no destino, lote registrado em `MANIFESTO.json` com os quatro arquivos (três deles ainda sem ficha), e o caminho do front matter corrigido.
3. **Identidade do manual do INBAR** — autor e ano continuam não declarados no objeto, e a atribuição a Janssen e Jayanetti segue externa.
4. **Só depois disso**: acrescentar as quatro à bibliografia da peça — e isso desloca a numeração de todas as 53 entradas e obriga a reconferir as 170 citações.

## Estado

`em-revisao-documental`, `homologacao_automatica: false`. Nenhuma das quatro homologada. A peça (PR #256) continua **sem merge**, como o titular determinou, até o corpus fechar.
