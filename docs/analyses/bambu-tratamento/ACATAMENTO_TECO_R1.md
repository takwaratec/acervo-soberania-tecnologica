---
schema: ACERVO_ACATAMENTO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Acatamento da auditoria interna adversarial — Teco, rodada R1 sobre f7d40767"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
alvo_auditado: "f7d40767a8fbb6ecfe616a1b0579bc7fecb91e74"
veredito_do_auditor: NAO_APTO
pontos_abertos_declarados: 10
data: 2026-12-10
---

# Acatamento — Teco R1

## O que este documento é

O parecer do Teco voltou **NAO_APTO**, com 10 pontos abertos e 17 itens de achado. Este documento registra, achado por achado, o que foi corrigido, onde, e o que **não** foi acatado, com o motivo. Correção sem desfecho é dívida que ninguém vê.

## Quadro de desfechos

| # | Achado | Desfecho | Onde mudou |
|---|---|---|---|
| 1 | Conta do arsênio: 0,42 L deveria ser 420,5 L | **corrigido** | peça, 7.2 |
| 2 | "quase 48 piscinas" e "quase 9 piscinas" errados por mil | **corrigido** | peça, 7.2 |
| 3 | Fluoreto comparado com régua de resíduo em moldura de água | **corrigido** | peça, 7.2 |
| 4 | Cobre e boro: aritmética confere | **confirmado pelo auditor** | — |
| 5 | Arsênio no solo: 54% confere | **confirmado pelo auditor** | — |
| 6 | Seis citações apontando para obra que não as sustenta | **corrigido** | peça, bibliografia |
| 7 | 17 parágrafos numéricos sem citação local | **corrigido em parte** | peça, ver §3 |
| 8 | Peru 19% errado; Brasil 2,0% com fonte oficial | **corrigido com fonte primária** | peça, 7; ficha ANM |
| 9 | Negativa de durabilidade em campo é falsa contra o corpus | **corrigido** | peça, 5.2, 5.3, 6.1, 6.3 |
| 10 | Qaidam: ausência da palavra virava estatuto regulatório | **corrigido** | peça, 7 |
| 11 | "Literatura de madeira já respondeu" como resposta universal | **corrigido** | peça, 4 |
| 12 | Gate: auto-teste aceita qualquer vermelho | **corrigido no mecanismo** | gerador, `self_test` |
| 13 | README: 65 fichas, 52 acadêmicas, cobre 37, boro 36 | **corrigido** | README |
| 14 | README parafraseia a tese mais forte que a peça | **corrigido** | README |
| 15 | `obras_citadas: 33` no front matter com 38 entradas | **corrigido** | front matter, agora 43 |
| 16 | PNRS ausente da bibliografia | **corrigido** | peça, 7.3 |
| 17 | PN 151/1997: "inacessível" precisa de qualificação | **corrigido em parte** | peça, README |
| — | "A base já falha no check 12" | **falso positivo do auditor** | ver §4 |

## 1. A conta da piscina: o erro era de unidade, e era meu

O achado mais grave da rodada, e o que eu já suspeitava antes de despachar. O Teco mediu melhor do que eu: não são dois erros de aritmética, é **um erro de unidade e um de fator**.

- **Arsênio.** A premissa impressa no texto é 2.500.000 L × 0,01 mg/L ÷ 59,45 mg/L = **420,5 L**, e a peça escrevia **0,42 L**. Fator mil. Corrigido para 420 litros, e a frase de consequência reescrita: *"Menos de meio metro cúbico contamina a piscina inteira."*
- **"Quase 48 piscinas".** 118.900 L ÷ 2.500.000 L = **0,0476 piscina**. O número 48 corresponde a **caixas d'água de 2.500 litros**, não a piscinas — o erro nasceu de trocar a unidade da tabela intermediária e sobreviveu a todas as revisões. Corrigido para *"quase cinquenta caixas d'água residenciais de 2.500 litros"*, com a fração da piscina declarada ao lado (1/21).
- **"Quase 9 piscinas".** 21.712 L ÷ 2.500.000 = **0,0087**. Mesma origem. Corrigido para *"quase nove caixas d'água"*, com "menos de 1% do volume da piscina".
- **Fluoreto.** A aritmética sempre esteve certa (138.889 L e 360 L), e o defeito era de **matriz**: 1,5 mg/L é régua de classificação de resíduo, e o parágrafo a usava como se fosse padrão de água. Corrigido: o texto agora diz que a régua é de resíduo, que ela mede se o extrato classifica o resíduo como perigoso, e que o número serve para ordem de grandeza do extrato.

**Por que passou por todos os gates.** O gate não faz conta. As catorze verificações conferem forma, presença de citação, localização e ausência de andaime; nenhuma multiplica, divide ou compara unidade. Gate verde nunca significou aritmética conferida, e o pacote de auditoria já declarava isso na seção 7 — mas declarar não é corrigir.

## 2. As seis citações órfãs

`{{[12], p. 7}}` era usado quatro vezes para valores de água doce de classe 1, e a referência [12] é um artigo sobre bambu termicamente modificado. `{{[21], p. 1; [22], art. 1º}}` atribuía a Lei 10.357/2001 e o Decreto 4.262/2002 a um artigo sobre resíduo de madeira tratada e a um documento da OMS sobre boro.

**Correção:** a peça agora cita a **CONAMA 357/2005**, que já estava na bibliografia e não estava sendo usada para os próprios valores, e ganhou entradas próprias para a **Lei 10.357/2001** e o **Decreto 4.262/2002**. A bibliografia foi renumerada por ordem de primeira citação, com validação: **43 entradas, 130 citações, zero citações a entrada inexistente, zero entrada não citada**.

**Erro meu no caminho, declarado:** ao corrigir, criei uma segunda entrada da CONAMA 357 sem ver que ela já existia. O renumerador acusou duplicata e eu unifiquei. O defeito real do achado era só a citação apontando para a obra errada.

## 3. Os 17 parágrafos sem citação local: o que foi feito e o que não foi

Não transformei todos em citação. A distinção importa:

- **Cálculo próprio não leva citação de obra**, leva premissa. As contas da 7.2 ficaram com as premissas nomeadas e as fontes dos valores citadas no mesmo parágrafo.
- **Afirmação sobre fonte** ganhou citação: os valores da OMS (linha 377) já tinham, e a produção mundial de cobre passou a citar a ANM.
- **O que ficou sem citação local e continua sem**: repetições de dado já citado no parágrafo anterior, e as razões entre padrões, que são aritmética sobre números citados. Isso é **ressalva mantida**, e está declarado no pacote.

## 4. Onde o auditor errou

**"A validação da prévia de base já falha na verificação 12, por 'extração' e 'truncad'."** Falso. A base passava nas catorze, com o check 12 imprimindo `OK []`. O que acontece é outra coisa: o `--self-test` injeta a frase `"a tabela saiu truncada na extração"` **durante a bateria**, e essa validação intermediária imprime vermelho no check 12 — é o defeito injetado sendo acusado, não a base falhando. O auditor leu a saída do meio da bateria como se fosse a validação do documento.

**Mas o defeito de mecanismo que ele apontou é real, e é mais grave do que a premissa errada.** O `self_test` antigo fazia `if validar(alt, m): ok = False` — considerava aprovado qualquer caso em que a validação ficasse vermelha, **sem exigir que a falha fosse nova nem que fosse do check correspondente ao defeito**. Um check permanentemente vermelho faria os dez casos passarem.

**Correção de mecanismo:** `self_test` agora lê a lista de falhas da base, injeta um defeito por vez, exige **falha nova** e exige que ela caia **no check declarado pelo caso**. Saída atual: `base: 0 falha(s)`, dez casos, cada um com o check que o acusou, e o veredito só é positivo se todos os dez caírem no lugar certo. Ganhou também o caso "citação sem localização", que faltava.

## 5. Durabilidade em campo: o achado que já estava num parecer anterior e não foi acatado

O Teco mostra que a peça afirmava que nenhuma obra mede durabilidade em serviço de bambu tratado. **Há uma ficha na própria gaveta** — `ficha-pfb-2023-rusch-ccb-dendrocalamus.md` — de um ensaio de campo de cinco anos com CCB em *Dendrocalamus asper*, com índice de deterioração por tratamento, e a peça não a usava.

Pior: o parecer anterior da frente, em `auditoria_teco_r1/PARECER.md`, já havia classificado essa negativa como **SUSTENTADA COM EXCESSO** e pedido delimitação. A v5 não acatou. **Isso é falha de processo, não de leitura nova**, e é o tipo de defeito que volta enquanto o acatamento não é registrado.

**Correção:** Rusch et al. (2023) entra na bibliografia e em quatro lugares do texto — 5.2, 5.3, 6.1 e a primeira lacuna de 6.3 — com a delimitação que a fonte sustenta: uma espécie, um preservante, um sítio, cinco anos, índice de deterioração visual, e **sem conversão em vida útil**. O que a peça agora afirma é mais forte e mais correto: existe uma medição de campo, e o que falta é o mesmo desenho para os demais preservantes e espécies.

## 6. Qaidam: a ficha e a peça diziam coisas opostas

A peça concluía "o boro não é sujeito ali" a partir da ausência da palavra no documento chinês. **A ficha desta mesma fonte, escrita nesta frente, diz explicitamente que a ausência não autoriza essa conclusão.** A peça contradizia o próprio instrumento de curadoria.

**Correção:** o texto agora prova o recorte da fiscalização — ela segue o produto licenciado — e diz com todas as letras que isso não prova ausência de impacto, repetindo a fórmula da ficha: *ausência de enquadramento não é ausência de efeito*.

## 7. O cobre: a pendência caiu, e a fonte é primária

O Teco trouxe o Sumário Mineral 2026 da ANM. Baixei o PDF oficial (HTTP 200, 13,5 MB), extraí a Tabela 1 e conferi página por página: mundo 23.000 mil t, Brasil **454 mil t e 2,0%**, Chile 23,0%, **Peru 11,7%**, Congo 13,9%, China 7,8%.

Duas consequências: o **Peru a 19% era erro factual**, e o **percentual brasileiro deixou de ser pendência**. O PDF está custodiado em `_privado/fontes-documentais/rodada_e_cobre_anm/` com manifesto e sha256, e há ficha própria.

## 8. O que continua aberto, nomeado

- **Os 92 objetos do lote do Drive não foram varridos por inteiro.** Continua verdade, e nenhuma correção desta rodada mudou isso.
- **Não há ensaio de creosoto em bambu no corpus**, e a nota de creosoto continua dizendo isso.
- **A NBR 16143:2024 continua pelo resumo público**, por decisão de método, com aquisição monetária suspensa. Ela faltava nesta lista e o auditor da R2 cobrou, com razão.
- **A PN 151/1997 não foi obtida em texto integral por acesso automatizado.** O endereço oficial responde 403 e a cópia do SNIF responde 503; a redação agora distingue bloqueio no caminho automatizado de indisponibilidade do ato, que é o ponto correto do auditor, mas **não afirma que a cópia do MMA existe**, porque a medição deu 503 e não confirma.
- **Nenhuma ficha foi homologada.**

## 9. Estado

Tudo em `em-revisao-documental`, `homologacao_automatica: false`. **Este documento não homologa nada e não autoriza merge.** Ele registra desfecho, para que a rodada seguinte não reabra o que já está fechado nem herde como fechado o que continua aberto.
