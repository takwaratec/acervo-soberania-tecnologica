---
schema: ACERVO_REGISTRO_EDITORIAL
tipo_documental: sintese-critica
titulo: "Inclusão das quatro fichas na bibliografia da peça — versão 9"
estado_documental: em-revisao-documental
homologacao_automatica: false
versao: 1
data_revisao: 2026-12-10
responsavel_curadoria: Fabio F. Resck
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
---

# Inclusão das quatro fichas na bibliografia — versão 9

O autor autorizou incluir na redação as quatro obras que estavam fichadas e fora da bibliografia, **com citação, página e fonte**. Este registro diz o que entrou, onde entrou, e o que o remanejamento de numeração obrigou a refazer.

## O que entrou, e em que posição

A numeração das referências segue a **ordem da primeira citação no texto**, e é essa regra que fixa o lugar de cada entrada nova — não a ordem em que as fichas foram revisadas.

| Pos. | Obra | Ano | Ficha | Onde é citada no corpo |
|---|---|---|---|---|
| [1] | Ferreira, *Tratamento preservativo de bambu: CCB em Bambusa vulgaris* (TCC UFES) | 2010 | `ficha-ufes-tcc-tratamento-bambu.md` | 7.3, duas citações: p. 1 (escopo: mede penetração, não retenção) e p. 18 (penetração 2,27 na base e 0,33 a 2,10 m) |
| [2] | Matsuoka e Beraldo, *Pirolenhoso contra fungos em bambu* (Floresta 44(1)) | 2014 | `ficha-beraldo-2014-pirolenhoso.md` | Parte 6, p. 8: solo F = 42,54 (p = 0,0000) contra concentração F = 2,05 (p = 0,0894); 10% por 90 min |
| [3] | Mwanja et al., *Perception of artisans towards bamboo preservation* | 2023 | `mwanja-2023-percepcao-artesaos-preservacao-bambu.md` | Parte 4 (custo: pp. 1 e 6) e 4.4 (prática: p. 3) |
| [4] | INBAR, *Bamboo as a building material* | 1994 | `ficha-inbar-bamboo-building-material.md` | 4.4, p. 14: vasos em 5 a 10% da seção transversal; pouco caminho radial |

Cada entrada declara, no corpo da referência, **o limite da fonte** — o que ela sustenta e o que não autoriza concluir —, como as outras 53 já faziam.

## O que o remanejamento obrigou a refazer

Toda citação da peça é numérica (`{{[n], p. x}}`), e inserir quatro obras no começo desloca **todas** as entradas. A operação foi feita como substituição uniforme sobre o corpo inteiro e sobre a bibliografia, seguida de conferência de consistência:

1. **176 citações remapeadas** e conferidas contra a bibliografia — nenhuma citação aponta para entrada inexistente, e a única entrada sem uso é a CONAMA 420/2009, que está no glossário e no texto por nome, não por número.
2. **Ordem de primeira citação restabelecida** depois do remanejamento: as 57 entradas estão em ordem crescente de primeira aparição no corpo, como a cabeça da bibliografia exige.
3. **A regra vale para o gate também.** O gerador da prévia lê a bibliografia para escrever o `(Autor, ano, p. x)` de cada citação. O gate 3 reprovou duas vezes durante esta rodada, e as duas por motivos reais: uma entrada sem ano no texto da referência (o manual do INBAR, cuja edição não está datada no exemplar) e um nome institucional que não estava na lista de siglas e saía como "International".
4. **A obra de 1994 é a mesma que já era citada.** A peça já citava o manual do INBAR pela posição antiga do deslocamento por gravidade (Rao, 2001). O que entra agora é o **manual em si**, com ficha própria — duas obras distintas da mesma instituição, e é por isso que a entrada nova não substitui a antiga.

## O que este registro não afirma

- **Não houve leitura integral nova das quatro obras nesta rodada.** As páginas citadas foram conferidas contra os PDFs custodiados, e a revisão R4 das fichas (N1 e N2) está no registro próprio.
- **A numeração mudou, e isso é visível para quem leu a versão 8.** Quem citar a peça por número de referência precisa usar a versão 9. O texto passou de 53 para 57 obras.
- **O manual do INBAR continua sem autor e ano declarados no objeto.** O ano de 1994 vem do registro da instituição, não da folha de rosto — que o exemplar não tem. A ficha registra a ausência; a referência adota o ano do registro.

## Gates desta versão

- `gerar_previa_tratamento.py` — 47 seções, 176 citações, 57 obras, 15.519 palavras, 152.698 bytes; **todos os checks verdes**; `--self-test` cruza 14 defeitos e todos caem no check que devia acusá-los.
- `conferir_contas_72.py` — consistência aritmética OK (verificação parcial, não gate de verdade).
- `conferir_numeros_readme.py` — todos os números conferem.
- `validate_frontmatter.py` — 99 arquivos, zero erro.
