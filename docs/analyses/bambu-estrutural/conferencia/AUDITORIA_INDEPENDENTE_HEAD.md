---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Resultado da auditoria independente do HEAD e768210b — veredito APTO_COM_RESSALVA e destino de cada achado"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-01
alvo_auditado: "e768210bf98286829f2aed244a8769fd5666e0f1 (merge do PR #170)"
auditor: "agente independente, contexto isolado, sem acesso a esta reconciliação"
veredito: "APTO_COM_RESSALVA"
responsavel_curadoria: Fabio Takwara
declaracao_ia: "auditoria produzida por agente de IA; destino de cada achado conferido pelo executor contra as fichas e os PDFs"
---

# O que a auditoria independente do HEAD encontrou, e o que foi feito de cada achado

A auditoria pedida depois do merge #170 rodou em contexto isolado, mediu o HEAD `e768210b` e emitiu
**APTO_COM_RESSALVA**. Ela conferiu 36 âncoras contra os PDFs originais (não apenas contra as fichas) e não
achou nenhum número trocado nem unidade trocada.

## Achados materiais e destino

### 1. Frontmatter contraditório — versão 2/3 e head 17da2116 na peça publicada em e768210b

**Procedente.** Corrigido na versão 4, que declara `versao: 4` e `escopo_head_auditado: merge do PR #170 ·
e768210b` — o head que a auditoria mediu.

### 2. `s/p.` em fichas que têm paginação

**Parcialmente procedente.**

- **Reghin** — procedente. A ficha tem 102 marcas de página. O texto agora ancora a densidade em `(p. 75-76)`,
  a compressão em `(p. 77)` e a divergência interna da Tabela 10 em `(p. 79)`.
- **Rusch** — improcedente. A ficha não tem **nenhuma** marca de página (0 ocorrências); `s/p.` é o registro
  honesto.
- **Moreira-Silva** — improcedente. A ficha cita p. 1 e p. 11, mas o exemplo da protensão (122 mm sob 10,73 kN)
  não traz localizador na ficha; `s/p.` continua correto.

### 3. Nove âncoras da revisão de conexões não reproduzíveis do PDF em custódia

**Parcialmente procedente, e o problema é do instrumento, não da âncora.** O extrato tem 18 páginas e traz o
**fólio impresso no alto** de cada uma (714 a 729); a primeira página do arquivo não é numerada. Quem procura
o fólio pelo número da página do PDF não o encontra — daí a divergência. A correspondência e o método ficaram
registrados na própria ficha 30, para que a próxima auditoria reproduza a conferência em vez de repetir a
dúvida.

## Achados menores — conferidos um a um

- **Sá p. 60 (+17,4% citado como 81,3%)** — a versão 4 não cita p. 60 nem esse percentual; a divergência de
  percentuais de Sá já vinha registrada como divergência interna da fonte.
- **Tarverdi 7,15 MPa** — a versão 4 não usa esse valor (a frase sobre cisalhamento saiu na reescrita).
- **Santos p. 146** — **improcedente.** O 146 é a coluna de página da tabela da própria ficha, na linha do
  Refúgio das Borboletas; a âncora está correta.
- **Cordero p. 70** — **procedente e corrigido.** O scan tem duas numerações: a página 70 do PDF traz o fólio
  impresso **52**. A citação passou a `(PDF p. 70; fólio 52)` e a ficha ganhou a seção que explica a divergência.
- **Alves p. 369→378, Mendonça, ESCOPO com "24"/"42" desatualizados** — a versão 4 cita Alves em p. 170, e o
  ESCOPO foi atualizado para 23 fichas e 2.497 páginas.

## O que a auditoria declara não ter verificado

As 83 âncoras restantes foram conferidas contra as fichas, não contra os PDFs; 6 das 36 são juízos e não
números; a "checagem por script" não foi reexecutada por falta do script no caminho; e nenhuma das 15 fichas
derrubadas na R3 foi relida integralmente — só os quatro pontos motivadores.

## Consequência para a homologação

O veredito **APTO_COM_RESSALVA** vale para o HEAD `e768210b`, que não é mais o texto em revisão: a versão 4
reescreveu o documento inteiro em prosa. Ou seja, **a auditoria aprovou um texto que deixou de existir**.

O que se preserva dela é o mais valioso: a fidelidade das âncoras foi medida contra o PDF, não contra a ficha,
e passou. A versão 4 mantém 36 âncoras das mesmas fichas, com as correções acima.

**O que continua sem veredito próprio:** a versão 4. Ela não pode ser certificada por quem a escreveu, e o
padrão de prova que a auditoria aplicou — número conferido no PDF — ainda não foi aplicado a ela.
