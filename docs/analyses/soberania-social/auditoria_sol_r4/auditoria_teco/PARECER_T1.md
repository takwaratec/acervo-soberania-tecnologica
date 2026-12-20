---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Parecer Teco — pacote Sol R4, T1"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-20
---

VEREDITO: CORRIGIR_ANTES

T1 = OK — Brief, linhas 17–27 e 81–101, concede liberdade para reformulação, supressão, reordenação e diagramação e delimita a rodada como apreciação editorial. As linhas 114–133 esclarecem revisão documental, papel do parecer e limites sobre dados e fontes. Os sete defeitos conhecidos estão apresentados como defeitos conhecidos, não como promessas de correção.

T2 = OK — Conferi os hashes e tamanhos de `material/PUBLICADO_prosa.md` e `material/PUBLICADO_leitura.html`: 83.551 B / `0ff1d840…` e 93.371 B / `931b926e…`. O manifesto confere byte a byte nos 56 itens; total de material: 1.644.105 B. O ZIP contém HTML idêntico ao publicado. A igualdade das cópias `PUBLICADO_*` com os originais declarados também confere pelos hashes.

T3 = PROBLEMA — Brief, linha 72, aponta os 18 pareceres em `auditoria_v13_teco/`, mas essa pasta não está em `material/` (só está o resumo `AUDITORIA_TECO_V13.md`). Brief, linha 112, também aponta a fonte da situação da lei em `docs/analyses/regulamentacao-lei-bambu/...`, fora de `material/`. Esses caminhos existem nesta árvore de trabalho, mas não fazem parte da pasta do pacote indicada para envio. O gerador reproduz o HTML byte a byte a partir da prosa empacotada.

T4 = PROBLEMA — A contagem de 56 arquivos, 44 fichas e 1.644.105 B confere; perguntas A–E estão presentes; não encontrei `_privado/` nem `g:/` nos arquivos do pacote. O link local para a fonte da lei citado no brief aponta para caminho fora da pasta do pacote, então não está disponível ao destinatário caso receba somente essa pasta. Os links locais `material/...` verificados existem.

T5 = OK — Brief, linhas 44–49 e 96–101, situa R1–R3 como contexto e define R4 como apreciação editorial da v13; não pede reauditoria da v12. Linhas 114–124 dizem que o parecer não homologa nem determina estado de frente.

## ACHADOS NOVOS

- `BRIEF_SOL_R4_APRECIACAO_V13.md`, linha 72: lista os pareceres R1–R18 em `auditoria_v13_teco/`, mas eles não estão na pasta do pacote `auditoria_sol_r4/material/`; o pacote contém apenas o resumo Teco. Quem receber só a pasta não consegue consultar os pareceres citados.
- `BRIEF_SOL_R4_APRECIACAO_V13.md`, linha 112: a fonte da situação da lei é indicada por um caminho fora da pasta do pacote, sem cópia em `material/`. Ela existe na árvore de trabalho, mas não acompanha a pasta isolada.
- `INDICE_R4.md`, linhas 66–67: repete a referência à pasta `auditoria_v13_teco/` “na gaveta”, fora do material enumerado como parte do pacote.

## NAO_CONSEGUI_CONFERIR

- Não conferi o histórico remoto nem a custódia no Drive, conforme o escopo e a cópia sem remoto.
- Não validei independentemente os relatos históricos sobre rodadas anteriores e conferências: aceitei os registros internos apresentados nesta cópia como contexto, sem acesso ao histórico de origem.

## LIMITE_ACEITO_POR_CORTESIA

- **LIMITE_ACEITO_POR_CORTESIA** — Aceitei como declarações registradas, sem confirmação independente, os relatos sobre o pedido do soberano, a auditoria Teco R18, as rodadas Sol anteriores e a conferência de custódia de 46 PDFs.

A cópia dos artefatos centrais está íntegra; antes de considerar a pasta fechada para um destinatário isolado, resolva ou declare as duas referências que dependem de arquivos externos ao pacote.