# BRIEF — auditoria interna Teco (read-only)

Frente: PU-VEGETAL. PR 482. Data: 2026-12-24.

Audite os dois arquivos deste diretório:

1. PLANO_PU-VEGETAL_REIVINDICACAO_20261224.md — nota de reivindicação da gaveta
   `docs/analyses/pu-vegetal`, recebimento do handoff da frente BAMBU-PASSIVO-AMBIENTAL (PR 480,
   merge 1a886801), estado da custódia do recorte R1 e fila declarada.
2. VARREDURA_BAMBOO_SCIENCE_254_PU_VEGETAL_20261224.json — resultado da varredura dos 254 PDFs do
   lote `_privado/fontes-documentais/advance-bamboo-science-collection` por citação de PU vegetal.

O que verificar, na ordem:

a) O JSON têm campos numéricos consistentes entre si (totais declarados × achados listados).
b) As citações literais do achado primário (Napolitano et al. 2024) têm página declarada e parecem
   compatíveis com o texto extraído; aponte qualquer citação cuja página não bata.
c) A nota de plano não promete estado/homologação; checar a regra: nenhum artefato pode afirmar
   homologação automática.
d) A nota não altera escopo de outra frente (nada de BAMBU-PASSIVO-AMBIENTAL além do recebimento do
   handoff).

Formato: PARECER com veredito APROVADO / APROVADO COM RESSALVAS / REPROVADO, lista numerada de
achados com severidade (ALTO/MEDIO/BAIXO) e o que é sugestão. Não escreva arquivos.
