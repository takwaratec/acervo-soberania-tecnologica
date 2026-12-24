---
schema: ACERVO_NOTA_R1
tipo_documental: sintese-critica
gaveta: bambu-passivo-ambiental
frente: BAMBU-PASSIVO-AMBIENTAL
titulo: "Nota R6 — acatamento pontual do parecer Sol R5 (F01–F05)"
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-24
---

# Nota R6 — acatamento pontual do parecer Sol R5

Parecer externo: `auditoria_sol_r5/PARECER_SOL_R5.md` (PR #484, alvo `74ad64b7`), veredito
**APROVADO COM RESSALVAS**. A auditoria recomendou conferência pontual, sem sexta rodada integral.
Cinco achados; todos acatados nesta rodada.

## F01 — ALTO (bloqueia homologação) — Bertolini (2011), Tabela 31

Fonte: `_texto/V01_bertolini-2011.txt`, Tabela 31 (p. 91 impressa; PDF p. 94) e leitura (p. 92
impressa; PDF p. 95). Valores conferidos pelo executor nesta rodada: CrO₃ 4,7 → 4,1; CuO 2,1 → 1,6;
B 0,7 → 0,4 kg/m³; total 7,5 → 6,1. A autora declara perda de «13% de CrO₃, 24% de CuO e 19% de B».
Cálculo aritmético sobre os valores impressos: 12,8 % / 23,8 % / **42,9 %** — a divergência do boro
existe na fonte.

Acatamento: `ficha-bertolini-2011-ccb-pinus-particulas.md` passou a registrar os valores e as duas
informações (19 % declarado × 42,9 % calculado), sem escolher uma delas; nos limites, ficou dito que
a diferença não é balanço de massa fechado nem comprovação de emissão ambiental.

## F02 — MÉDIO — envelhecimento ASTM G155

Fonte: §4.4.4 (PDF pp. 101–107; conclusões p. 104 impressa). Amostras B e G envelhecidas em câmara
Atlas Weather-Ometer (ASTM G155, 1999) por período equivalente a um ano não mostraram defeitos
aparentes nem perda de MOR/MOE à flexão; peças impermeabilizadas deram MOR superior, atribuído à
possível plastificação da resina de mamona.

Acatamento: acrescentado à ficha (método na §3 e resultado na §4), com a distinção explícita de que é
desempenho físico-mecânico, não medida de liberação de boro.

## F03 — MÉDIO — cronologia da certificação WBO

Acatamento: LEITURA (§ WBO) e estado da arte passam a dizer que o programa foi lançado em 20/01/2026,
que a edição de Sumatra de abril de 2026 é reconhecida como «World Bamboo Certified Training» (WBO e
organizador local) e que a edição de julho de 2025 é anterior ao lançamento e seu reconhecimento
institucional **não foi confirmado** — consta como evento realizado, não como edição certificada.

## F04 — BAIXO — terminologia

«sem preservante» → «sem preservante declarado» no estado da arte, no quadro comparativo (V03/V04),
na LEITURA (§ 11) e no handoff PU-VEGETAL.

## F05 — BAIXO — denominador

Nota de contagem no `README.md`: 35 = 16 fichas (derivadas) + 19 PDFs (obras custodiadas); não são
35 obras distintas.

## O que ficou fora

- Regeração do HTML substitui a prosa antiga? Não: a LEITURA .md foi editada e o HTML regerado pelo
  próprio gerador; checks verdes.
- Nenhuma nova aquisição de obra; pendências seguem em `PENDENCIAS_*`.
- A conferência das pp. 91–92 (inspeção visual sem sucesso no parecer) foi feita pelo executor sobre
  a camada de texto do PDF custodiado (pp. 94–95 do PDF, lidas com extrator) e sobre a extração
  `V01_bertolini-2011.txt`; os valores coincidem.
