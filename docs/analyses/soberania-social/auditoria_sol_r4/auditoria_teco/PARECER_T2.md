---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Parecer Teco — pacote Sol R4, T2"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-20
---

VEREDITO: CORRIGIR_ANTES

T1 = OK — O brief cita o pedido do soberano e concede liberdade para reformular, suprimir, reordenar e discordar da tese (linhas 20–28). Delimita a apreciação como editorial, sem prometer homologação (linhas 114–124). Não encontrei contradição material entre essa liberdade e a instrução para não alterar números e fontes.

T2 = OK — Os hashes e tamanhos declarados conferem para v13 MD, HTML e ZIP; `PUBLICADO_prosa.md` e `PUBLICADO_leitura.html` são byte a byte iguais às versões correspondentes. Os 75 itens do manifesto conferem em tamanho e SHA-256: nenhum ausente ou extra; total 75. O HTML dentro do ZIP também coincide com o HTML publicado. Evidência: manifesto e comparação local dos arquivos.

T3 = PROBLEMA — Os arquivos do material citados no brief e no índice existem; o gerador empacotado reproduziu byte a byte o HTML. Porém, o índice também aponta para `auditoria_sol_r1/`, `auditoria_sol_r2/` e `auditoria_sol_r3/material/` como referências de histórico (linhas 46–50), e esses caminhos não estão no pacote. Isso contraria o critério de que nenhum caminho citado no brief/índice fique ausente. O índice deve identificar essas referências como externas ao pacote ou remover os caminhos.

T4 = OK — O material contém 75 arquivos, 44 fichas e soma 1.751.267 bytes; os 18 pareceres estão presentes. O brief contém as perguntas A–E. Não encontrei `_privado/` nem caminho `g:/` no brief ou índice, nem links locais quebrados para `material/`.

T5 = OK — O brief define R4 como apreciação editorial da v13 e diz explicitamente que não é reauditoria de fidelidade (linhas 143–149). A apreciação não é homologação nem determina o estado da frente (linhas 114–124). O índice apresenta R1–R3 como histórico e descreve o escopo atual como R4 (linhas 43–53).

**ACHADOS NOVOS**

- `INDICE_R4.md`, linhas 46–50: caminhos de rodadas anteriores (`auditoria_sol_r1/`, `auditoria_sol_r2/`, `auditoria_sol_r3/material/`) são citados, mas não constam nesta cópia. Evidência: comparação dos caminhos com os arquivos e diretórios presentes no pacote.

**NAO_CONSEGUI_CONFERIR**

- Custódia privada dos 46 PDFs e a conferência original de seus hashes: os registros estão no pacote, mas os binários estão fora dele e não há remoto nesta cópia.
- Histórico e conteúdo dos diretórios de auditorias anteriores citados no índice: ausentes da cópia, portanto não conferi o destino nem seu conteúdo.

**LIMITE_ACEITO_POR_CORTESIA**

- Aceitei sem confirmar a alegação de que os 46 PDFs foram conferidos em 18/12/2026, com base nos registros empacotados, sem acesso aos binários privados.
- Aceitei sem reauditar a v13 e sem verificar historicamente as afirmações sobre R1–R3, em respeito ao escopo desta rodada e à ausência de histórico remoto.