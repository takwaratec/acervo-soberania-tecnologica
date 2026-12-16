---
schema: ACERVO_ACATAMENTO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Acatamento da rodada R4 — Teco sobre 09af0c19: as premissas agora saem do texto"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
alvo_auditado: "09af0c19b413594910c8cabec752a0d5dd769058"
veredito_do_auditor: NAO_APTO
pontos_abertos_declarados: 1
data: 2026-12-10
---

# Acatamento — Teco R4

Rodada de fecho sobre o delta da R3. O cobre fechou. O verificador não: o auditor achou o furo que eu não tinha nomeado, e ele era o pior dos dois.

## P1 — cobre: fechado

O auditor conferiu com a conta na mão: 1,0 ÷ 0,009 = 111,11 L de volume final; subtraído o litro inicial, 110,11 L de água limpa; para o balde, 2.222,22 L finais e 2.202,22 L acrescentados. As grandezas estão separadas no parágrafo. **Fechado.**

## P3 — o furo que eu não declarei: as premissas estavam codificadas

**Acatado, e é o achado mais útil das quatro rodadas.** Eu tinha escrito no cabeçalho que o script "parte das premissas impressas no documento". Era falso: as premissas (59,45, 0,01, 27, 1,5, 1,0, 0,009, 5,0, 0,5) estavam **dentro do script**, e ele só procurava se os resultados apareciam no texto. Consequência: quem trocasse uma premissa por outro valor que estivesse no vocabulário não teria o cálculo refeito, e o script continuaria verde.

Isso é pior que o furo do "20 dias", porque o "20 dias" é limitação de método e este era **afirmação falsa sobre o instrumento**.

**Correção de verdade, não de redação.** O script agora:

- extrai **concentração e limite** do próprio parágrafo, pelo padrão `<número> mg/L` (e `mg/kg` no caso do solo);
- extrai o **volume da piscina** das dimensões escritas na seção (50 × 25 × 2 m) e o **volume do balde** da frase "balde comum de construção tem 20 litros";
- refaz a conta com o que leu, e compara numericamente com tolerância de ~1% (para acomodar arredondamento de redação, como 420 para 420,5 e "139 mil" para 138.889);
- mantém o vocabulário de números apenas como **detector de valor inventado**, e não como fonte das premissas.

**Provado contra mutação, três casos, todos derrubando:**

| Mutação | Efeito medido |
|---|---|
| "111 litros de volume final" → "222 litros" | FALHA, `NÚMERO NÃO CALCULADO: ['222']` |
| limite 0,009 → 0,05 no parágrafo do cobre | FALHA, a razão recalculada muda e três grandezas ficam sem valor calculado |
| limite 0,01 → 0,05 no parágrafo do arsênio | FALHA, mesma coisa |

## O que continua declarado como limite

O furo do "20 dias" continua, e não é sanável por vocabulário: ele está escrito no cabeçalho do script, com esse exemplo. O que mudou é que o cabeçalho **não afirma mais** que as premissas vêm do texto como se o script as lesse — agora ele as lê.

Também continua declarado: o script não audita a fonte (uma concentração errada na origem produz conta que fecha e número errado), e cobre apenas as contas da 7.2.

## O que continua aberto depois da R4

- **NBR 16143:2024** pelo resumo público.
- **PN Ibama 151/1997** não obtida por acesso automatizado (403 no oficial, 503 no SNIF).
- **Varredura integral dos 92 objetos do Drive** não feita.
- **Nenhum ensaio de creosoto em bambu** no corpus.
- **Verificador de contas:** verificação parcial, com dois limites nomeados.
- **Nenhuma ficha homologada.**

## Estado

`em-revisao-documental`, `homologacao_automatica: false`. Não homologa, não autoriza merge.
