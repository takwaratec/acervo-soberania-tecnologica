---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Parecer Teco — pacote Sol R3, T2"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-18
---

VEREDITO: CORRIGIR_ANTES_PACOTE

T1 = OK — O manifesto lista 48 itens; conferi os 48 arquivos: bytes e SHA-256 batem, sem arquivo listado ausente nem arquivo extra em `material/`. Evidência: `MANIFESTO_AUDITORIA_SOL_R3.json`, campo `total_material` (linha 265), e verificação recursiva do diretório.

T2 = PROBLEMA — `PUBLICADO_prosa.md` tem 78.602 bytes e SHA-256 `50c6d06d…`, conforme o objeto declarado. O HTML do pacote tem 88.075 bytes e SHA-256 `a3a47e1f…`. Porém, não consegui confirmar a reprodução pelo gerador: a execução tentou gravar em `/tmp/gerado.html` e recebeu `PermissionError`; o arquivo já existente nesse caminho tinha o hash esperado, mas isso não demonstra que a execução o gerou. Evidência: erro de escrita do script na linha 248. A cópia congelada impediu a verificação de que o pacote permaneceu inalterado depois da execução.

T3 = PROBLEMA — O brief apresenta uma contradição sobre `fundamentos`: o mapa do corpus diz que a gaveta foi absorvida pela SOBERANIA-SOCIAL, mas o defeito conhecido 5 diz que a absorção ainda é futura e que `fundamentos` continua no repositório. Evidência: `BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md`, parágrafos “Gavetas sem estado da arte” e “Defeitos conhecidos”, item 5.

T4 = PROBLEMA — O índice ainda aponta caminhos sem o prefixo `material/`: `auditoria_sol_r3/material/PUBLICADO_prosa.md` e `auditoria_sol_r3/material/PUBLICADO_leitura.html` (linhas 27 e 29), e `auditoria_sol_r1/MANIFESTO_FONTES_SOL.json` como se integrasse o pacote (linha 35). No pacote, os caminhos são `material/PUBLICADO_prosa.md` e `material/MANIFESTO_FONTES_SOL.json`. A linha 40, por sua vez, já usa o prefixo correto para o manifesto. Os tamanhos e hashes truncados da v12 conferem. A linha do tempo cita os valores de R1 e R2; o índice da R2 confirma `76.050 B` e `59610a72…`, e o índice R3 registra R1 como `72.085 B` e `97eb4c04…`.

T5 = OK — Há 48 entradas, 41 fichas, nenhum PDF e os três materiais citados estão presentes. As duas notas de 18/12 são idênticas em SHA-256 às cópias em `docs/analyses/soberania-social/`; o manifesto de fontes é idêntico ao de `auditoria_sol_r1/`. Evidência: comparação dos hashes e contagem dos arquivos.

T6 = OK — O brief define a rodada como consultoria editorial, diz que não é auditoria de fidelidade e explicita que o auditor externo não determina estado de frente nem homologa conteúdo. Evidência: `BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md`, abertura e seção “O que este pacote é e o que não é”.

T7 = OK — Frente SOBERANIA-SOCIAL, rodada `SOL-R3-CONSULTORIA-EDITORIAL` e data `2026-12-18` constam no manifesto; brief e índice identificam a rodada R3 e a data de revisão `2026-12-18`. Evidência: campos iniciais de `MANIFESTO_AUDITORIA_SOL_R3.json`, `BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md` e `INDICE_R3.md`.

**ACHADOS NOVOS**

- `docs/analyses/soberania-social/auditoria_sol_r3/INDICE_R3.md`, linhas 27, 29 e 35: referências a materiais do pacote sem o prefixo `material/`; esses caminhos não correspondem à estrutura entregue. Evidência: listagem dos arquivos de R3.
- `docs/analyses/soberania-social/auditoria_sol_r3/BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md`, mapa do corpus e defeitos conhecidos, item 5: afirmações conflitantes sobre se `fundamentos` já foi absorvida. Evidência: as duas passagens do próprio brief.
- `docs/analyses/soberania-social/auditoria_sol_r3/material/gerar_html_estado_da_arte_soberania.py`, linha 248: a execução solicitada não concluiu, pois o ambiente somente leitura bloqueou a gravação em `/tmp/gerado.html`. O hash esperado encontrado no arquivo preexistente não prova reprodução.

**NAO_CONSEGUI_CONFERIR**

- Reprodução do HTML pelo gerador: o ambiente negou a escrita em `/tmp/gerado.html`. Não atribuo ao gerador a saída já presente nesse caminho.
- Integridade de `material/` após a execução: a escrita falhou antes de alterar o pacote, mas não foi possível verificar a condição posterior solicitada por meio de uma execução concluída.

**LIMITE_ACEITO_POR_CORTESIA**

- Corpo da PR e histórico Git não conferidos, conforme limite declarado e exclusão explícita do escopo.
- Custódia no Drive não reconferida; aceitei os registros incluídos no pacote.
- Citações por página não conferidas, conforme exclusão explícita do escopo.