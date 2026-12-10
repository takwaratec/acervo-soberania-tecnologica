---
schema: ACERVO_REVISAO_R4
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Fechamento do corpus da gaveta bambu-tratamento: as quatro fichas fora da bibliografia, pela régua R4"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
data: 2026-12-11
---

# Quatro fichas, uma régua

As quatro fichas que a peça não cita na bibliografia foram revisadas por **N1 (dez itens obrigatórios) e N2 (conferência visual seletiva)**, contra o **PDF custodiado** e não contra a extração. Todas passaram de `ACERVO_FICHA_R1` para `ACERVO_FICHA_R4`, subiram de `versao: 1` para `versao: 2` e ganharam uma seção de revisão que registra o que foi olhado, o que mudou e o que não fechou.

## O quadro

| Ficha | Fonte | Hash | N1 | N2 | Direitos | Pode entrar na peça? |
|---|---|---|---|---|---|---|
| `ficha-BAM-146-percepcao-artesaos.md` | 2.965.945 B, 7 p. | confere | **completo** | p. 3, 5 e 6 na imagem | **CC BY-NC-ND 4.0**, lida no rodapé | **sim**, com citação curta e atribuição |
| `ficha-ufes-tcc-tratamento-bambu.md` | 703.401 B, 31 p. | confere | **completo** | p. 18 e 25 na imagem | **não declarados no objeto** | **sim**, com citação curta |
| `ficha-beraldo-2014-pirolenhoso.md` | 305.177 B, 10 p. | confere | **completo** | tabelas 1 a 4 na íntegra | **não declarados no artigo** | **sim**, com citação curta |
| `ficha-inbar-bamboo-building-material.md` | 1.872.909 B, 117 p. | confere | **completo, com identidade pendente** | p. 14 e 24 na imagem | **não declarados no objeto** | **sim**, com citação curta — e depois de mover a cópia |

## O que a revisão achou de substantivo

**A fonte do INBAR existia.** A ficha apontava para um caminho que **não resolve no disco** — e por isso eu tinha declarado bloqueio. A cópia está no diretório de estágio do lote, com o hash exato declarado (`86adc39a…`, 117 páginas). **O bloqueio era de caminho, não de fonte.** Falta movê-la para a custódia definitiva, e isso é uma tarefa de arquivo, não de pesquisa.

**A BAM-146 não tinha erro número a número.** Os 28 valores da ficha foram procurados no PDF: todos conferem, inclusive os três coeficientes da Tabela 1. O que a revisão acrescentou foi caminho — a página 3 e a página 5 passam a estar declaradas como lidas na **imagem renderizada**, e a Tabela 1 entra com os três pares coeficiente/Wald/p explícitos.

**A UFES tinha um erro de tipografia que interessa a quem for reproduzir.** A Tabela 6 imprime as posições 3, 4 e 5 como "1,10**cm**", "1,65**cm**" e "2,10**cm**" da base — são metros. Quem ler o impresso ao pé da letra trata uma peça de 2,20 m como se tivesse 2 cm. Registrado, sem corrigir a fonte.

**A Beraldo tinha uma omissão útil.** A ficha registrava que a concentração não influencia o módulo de ruptura (F = 2,05; p = 0,0894) e não registrava o efeito que domina o ensaio: **solo, F = 42,54; p = 0,0000**. O que a obra mede, no fim, é o ambiente — e agora a ficha diz isso com o número.

## O que a revisão prova sobre a régua

**Nenhuma das quatro fichas tinha número inventado.** O defeito que a régua R4 encontrou não foi precisão de cifra: foi **caminho de fonte**, **licença não verificada** e **número relevante ausente**. Isso é o que separa uma ficha em R1 de uma ficha em R4 — não a conferência do número que já estava lá, mas o que ela obriga a procurar.

## O que falta para fechar o corpus

1. **Direitos.** Só uma das quatro declara licença impressa: a BAM-146, **CC BY-NC-ND 4.0**, lida no rodapé. As outras três não trazem licença no objeto — o que **não as impede de ser citadas**, e impede é a reprodução. O uso na peça é de citação curta com referência, e é isso que o registro declara.
2. **Custódia da cópia do INBAR** — mover do estágio para o destino definitivo e corrigir o caminho no front matter.
3. **Identidade do manual do INBAR** — autor e ano continuam não declarados no objeto, e a atribuição a Janssen e Jayanetti segue externa.
4. **Só depois disso**: acrescentar as quatro à bibliografia da peça — e isso desloca a numeração de todas as 53 entradas e obriga a reconferir as 170 citações.

## Estado

`em-revisao-documental`, `homologacao_automatica: false`. Nenhuma das quatro homologada. A peça (PR #256) continua **sem merge**, como o titular determinou, até o corpus fechar.
