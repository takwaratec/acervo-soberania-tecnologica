---
schema: ACERVO_ACATAMENTO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Auditoria interna adversária do corpus (Teco) — TRATAMENTOS-NATURAIS: r1 FAIL, r2 FAIL, r3 FAIL, r4 PASS"
frente: TRATAMENTOS-NATURAIS
gaveta: tratamentos-naturais
data_revisao: 2026-12-20
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "pareceres do auditor (codex gpt-6-luna, read-only) sobre copia congelada; acatamento redigido pelo executor"
---

# Auditoria interna adversária do corpus — Teco (testemunho de 20/12/2026)

Quatro rodadas do Teco (codex `gpt-6-luna`, sandbox read-only) sobre uma cópia congelada da gaveta
`tratamentos-naturais` (29 arquivos: md + html da LEITURA) com os 19 textos-fonte extraídos. Os pareceres
integrais estão nesta pasta: `PARECER_R1.md`, `PARECER_R2.md`, `PARECER_R3.md`, `PARECER_R4.md`.

## Veredito por rodada

| rodada | veredito | achados |
|---|---|---:|
| R1 | FAIL | 9 (link do html ausente da cópia; contagem 18 vs 19; escopo temporal da IN; Valentim com formulação causal; índice sem dizer 19; tentativa de fidelidade — nenhuma falha numérica; suficiência com ramos sem ficha; inconclusivas a manter; falta cobertura) |
| R2 | FAIL | 5 (título «Fichas — 18»; item 6 da conferência ainda com «18» e «não custodiada»; ficha IN — ressalva editorial; Valentim OK; **superlativo na LEITURA**: «É um estudo que a literatura não tem»; links externos sem alvo na cópia) |
| R3 | FAIL | 1 aberto (os dois links externos sem alvo no material); contagem 19, LEITURA md/html, ressalva IN: sanados |
| R4 | **PASS** | «nenhum achado»; links externos conferidos contra os `README.md` das duas gavetas |

## O que foi acatado (e onde)

1. A cópia da auditoria de R1 levava só `.md` — o `index.md` aponta o `.html` da LEITURA; a rodada passou a levar
   os 29 arquivos (md + html). Nada a corrigir no repositório; falha da cópia do pacote.
2. Contagem: `index.md` passou a «## Fichas — 19 (20/12/2026)» e diz que a IN 103 foi fichada depois da leva;
   `CONFERENCIA_FONTES_ADICIONAIS_20261220.md` ganhou a «Atualização» no item 2b e no item 3, e o item 6 passou a
   dizer «Na foto desta conferência…» + «as 18 fichas desta leva (e a da IN 103, anexada depois)».
3. IN 103: a síntese identifica a tabela republicada de 29/10/2021; o Limite diz que as INs posteriores (até a 459,
   de 22/07/2026) não foram incorporadas; e a custódia diz que é reprodução de terceiro. O auditor considerou
   explícito o suficiente.
4. Valentim 2025: «Interpretação: comprometimento imune induzido» → «Interpretação dos autores — associação com
   comprometimento imune relacionado à exposição (estudo observacional; não é prova de causalidade)»; a síntese
   diz «Os autores interpretam … (estudo observacional)».
5. LEITURA (Parte 5): «É um estudo que a literatura não tem, e a revisão das fontes devolve três coisas.» →
   «Nas fontes consultadas até aqui não apareceu esse estudo (a busca não o localizou; isso não autoriza afirmar
   que ele não existe), e a revisão das fontes devolve três coisas.» — trocada no `.md` **e** no `.html` (literal,
   porque o gerador não roda nesta base: `gerar_previa_tratamento` sem `refmap`).
6. Links externos do índice (`../bambu-tratamento/README.md`, `../bambu-tratamento-sustentavel/README.md`): a
   R4 levou os dois `README.md` dessas gavetas e a rodada confirmou os alvos. No repositório os dois arquivos
   existem.

## O que ficou declarado e NÃO virou correção de corpus

- Ramos sem ficha (suficiência): catalisador Imperveg, adesivo de poliol 100 % vegetal, caule de banana como
  preservante, pirolenhoso nesta gaveta, aditivo no vapor saturado, barbatimão — declarados como lacuna de busca,
  não como ausência provada. O auditor concordou que estão nomeados e não apresentados como cobertos.
- O `NAO_PROVA` da R4: a rodada não prova que os estudos ausentes não existam, não autentica a reprodução da
  IN 103 contra o DOU certificado, não valida as extrações automáticas, não homologa o corpus.

## Limite declarado da auditoria

O Teco leu uma **cópia congelada** (sem `.git`); a correspondência «cópia ↔ repositório» é pelo `shasum` dos
objetos no momento da montagem do pacote. O parecer não substitui a decisão do soberano sobre publicar.
