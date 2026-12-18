---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Parecer Teco — pacote Sol R3, T4"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-18
---

VEREDITO: OK

T1 = OK — O manifesto tem 48 entradas e `total_material` = 48; todos os 50 objetos verificados (objeto, derivado e material) conferem em bytes e SHA-256. A lista coincide com os 48 arquivos em `material/`, sem sobras. Evidência: `MANIFESTO_AUDITORIA_SOL_R3.json`; inventário e comparação de hashes.

T2 = OK — Objeto e cópia da prosa conferem: `50c6d06d…`, 78.602 B. O HTML confere: `a3a47e1f…`, 88.075 B. O gerador reproduziu o hash do HTML; após a execução, `material/` continuou conforme o manifesto. Evidência: hashes e bytes medidos; gerador em `material/gerar_html_estado_da_arte_soberania.py`.

T3 = OK — O brief pede consultoria editorial para o Release 2, trata soberania social como um dos eixos e apresenta P1–P5 com critérios. O mapa explicita 1.216 `.md` na `main` antes do pacote e 1.263 na cópia; medi 31 gavetas, 47 `.md` no pacote e as contagens declaradas por `tipo_documental`. Evidência: `BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md`, linhas 52–61 e 106–140; contagem local da árvore.

T4 = OK — Os caminhos locais indicados no índice existem; os prefixos e tamanhos do objeto e derivado conferem. A linha do tempo R1/R2 é compatível com os registros disponíveis na cópia. Evidência: `INDICE_R3.md`, linhas 20–51; manifesto R3, registro R2 e resposta/manifestações R1.

T5 = OK — As 41 fichas do pacote têm cópias idênticas nas gavetas; gerador, nota de Montaigne, conferência, revisita e manifesto de fontes também coincidem com suas cópias de origem. Não há PDF em `material/`. Evidência: comparação por bytes e `MANIFESTO_FONTES_SOL.json`.

T6 = OK — O brief delimita a tarefa como consultoria editorial, diz que o auditor externo não determina estados de frente e distingue consultoria de homologação. Evidência: `BRIEF_SOL_R3_CONSULTORIA_EDITORIAL.md`, linhas 152–165; `INDICE_R3.md`, linhas 53–61.

T7 = OK — Frente, rodada e data são coerentes entre brief, índice e manifesto. Evidência: front matter dos três arquivos; manifesto, campos `frente`, `rodada` e `data`.

**ACHADOS NOVOS** — Nenhum.

**NAO_CONSEGUI_CONFERIR** — Não confirmei o histórico Git nem o ref `main` informado: esta cópia não contém `.git`. As comparações históricas ficam limitadas aos registros e artefatos incluídos.

**LIMITE_ACEITO_POR_CORTESIA** — Aceitei como declarado o estado da `main` em 18/12/2026 e a associação ao commit `47000cfc`; o histórico não está disponível nesta cópia.