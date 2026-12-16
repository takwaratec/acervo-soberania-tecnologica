---
schema: ACERVO_ACATAMENTO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Acatamento da rodada R2 — Teco sobre acf51ffc: aritmética verificável e o que subdeclarei"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
alvo_auditado: "acf51ffcc0135f48d911022e6b0c2f568f5ff867"
veredito_do_auditor: NAO_APTO
pontos_abertos_declarados: 5
data: 2026-12-10
---

# Acatamento — Teco R2

## O que a R2 fez e o que ela achou

Rodada de fecho sobre o delta. Veredito **NAO_APTO**, cinco pontos. Três eram reais e materiais; um era limite declarado do instrumento; um era falha de registro minha.

## Os cinco pontos, um por um

### P1 — Cobre: 22.500 litros era erro, e não é o que a razão dá

**Acatado, e o erro é meu.** A conta correta para **um litro** de efluente a 1,0 mg/L, diluído até 0,009 mg/L, é 1,0 ÷ 0,009 = **111 litros**. O texto dizia **22.500 litros**, que é 2.500.000 ÷ 111,11 — a conta da piscina aplicada a um litro, isto é, o mesmo erro de unidade da rodada anterior em outro lugar.

Corrigido: *"Um litro de efluente no limite de lançamento exigiria 111 litros de água de classe 1"*, e o balde de 20 litros em 2.222 litros, ou 111 baldes.

**O que mudou no método:** o erro sobreviveu a uma rodada porque eu conferia a conta do balde (2.222 L está certo) e não a do litro. Correção de instância não pega isso; o que pega é o verificador de contas, descrito em P3.

### P2 — Rusch: eu subdeclarei, e o padrão é o que a skill avisa

**Acatado.** Eu corrigi a negativa e, no parágrafo de fecho da 5.2, mantive "custo medido e benefício não medido". Isso é atenuar a evidência para preservar a conclusão: se o ensaio mostra CCB a 3% com deterioração zero em cinco anos contra 80% a 100% no controle, o benefício **está medido** — em um caso.

Corrigido. O parágrafo agora diz o que a fonte sustenta: a norma de aplicação não existe, o resíduo responde pela maior parte do impacto, e o benefício está medido em **um** caso — Rusch, CCB, *D. asper*, cinco anos. O que falta é a generalização, não a medição. *"A conta está aberta no meio, e não no começo."*

**Este é o terceiro aparecimento do mesmo defeito na frente** — negativa, correção mínima que atenua, reaparecimento. A regra que fica registrada: ao corrigir uma negativa, re-derive a conclusão do que a fonte diz, e não do que ainda deixa o argumento anterior de pé.

### P3 — O self-test prova dez exemplos, não a correção factual

**Acatado como crítica, e respondido com instrumento novo.** O auditor está certo: as catorze verificações conferem forma, e nenhuma recalcula número. Um "22.500 litros" passa por todas.

Entrou `conferir_contas_72.py`, que parte das premissas impressas (concentração, limite, piscina de 2.500.000 L, balde de 20 L) e **recalcula as seis contas da 7.2**, com duas exigências por parágrafo: os valores calculados aparecem, e **nenhum número fora do conjunto calculado aparece** — é a segunda que pega um valor errado, e a primeira que pega um valor ausente.

**Provado por mutação:** reintroduzir "22.500 litros" derruba o verificador no Cobre; reintroduzir "0,42 litro" derruba no Arsênio. Restaurado o texto, volta verde.

O que ele **não** faz, e está escrito no cabeçalho do script: não audita a fonte. As premissas vêm do texto. Ele prova que a aritmética fecha, não que a concentração de 59,45 mg/L esteja certa — isso é conferência contra PDF, e é o que o Sol faz com a custódia.

### P4 — A régua de 0,01 mg/L era de água doce de classe 1, não de água de consumo

**Acatado.** O texto dizia "Em água de consumo, 0,01 mg/L {{[24]}}" e [24] é a CONAMA 357, que fixa classe de uso de corpo d'água e **não** padrão de potabilidade. Trocar a régua pelo número é o erro que a própria peça denuncia em outro lugar.

Corrigido nos dois pontos: a 4.4 agora diz que a régua é de **água doce de classe 1**, que é a única que a frente custodia para o arsênio, e declara que água de consumo é norma de outro dono, não custodiada aqui e não usada como régua. A 7.2 passou a dizer "0,01 mg/L de arsênio total em água doce de classe 1".

### P5 — NBR 16143 fora da lista de abertos

**Acatado.** A norma estava declarada como pendência no README e não na seção 8 do acatamento anterior. Registro corrigido: ela entra na lista, com a natureza da limitação — resumo público por decisão de método, texto integral não adquirido.

## O que continua aberto depois da R2

- **NBR 16143:2024** pelo resumo público. Aquisição monetária suspensa por decisão do autor.
- **PN Ibama 151/1997** não obtida por acesso automatizado: endereço oficial 403, cópia do SNIF 503. Bloqueio no caminho, não indisponibilidade do ato.
- **Varredura de corpo inteiro dos 92 objetos do Drive** não feita.
- **Nenhum ensaio de creosoto em bambu** no corpus.
- **Parágrafos numéricos sem citação local** que repetem dado já citado: ressalva mantida, não achado fechado.
- **Nenhuma ficha homologada.**

## Estado

`em-revisao-documental`, `homologacao_automatica: false`. Este documento não homologa e não autoriza merge.
