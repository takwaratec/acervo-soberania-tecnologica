---
tipo_documental: instrumento-de-pesquisa
titulo: "Acatamento da rodada 2 do Teco sobre a v6 do estado da arte estrutural"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-17
responsavel_curadoria: Fabio Takwara
identificador: "acatamento Teco v6 — rodada 2 (parecer REPROVADO, 4 achados: B01–B04)"
declaracao_ia: "achados adjudicados contra a ficha e o texto extraído da fonte; correções aplicadas nos fragmentos e no gerador, e texto regerado"
---

# Acatamento — parecer Teco da v6, rodada 2 (esforço high)

Parecer: `conferencia/PARECER_TECO_V6_R2_20261217.md`. Veredito **REPROVADO**. Os seis reparos da rodada 1
fecharam (A01, A02, A03, A04 fechados; A05 fechado quanto ao escopo, com achado novo B03; A06 parcial, com B04). Quatro
achados novos, todos acatados:

| # | Achado | Decisão | O que mudou no texto |
|---|---|---|---|
| B01 | compressão dos anéis atribuída ao painel-sanduíche | acatado, com a fonte | O parágrafo passou a separar os dois ensaios: **anéis** sob compressão vão de 5,7 GPa / 76,0 MPa a **2,8 GPa / 29,1 MPa** em 30 dias a 100 % UR, −78 % (Tabela 5, p. 6); **painéis**: carga máxima de **2.228 N** (8 dias) para **1.112 N** (30 dias) e módulo de flexão de 3,5 para 2,7 GPa (Tabela 7, p. 8); a obra adverte que a queda dos anéis não é a queda do painel (p. 10). A seção de durabilidade e o item de lacuna foram corrigidos na mesma linha (o número de 78 % é dos anéis). |
| B02 | σ33 de Manggapis só com o valor tabulado | acatado | "σ33 = 21,93 MPa nas tabelas (21,92 MPa no texto, divergência da própria fonte, p. 7)". |
| B03 | alegação externa de sismo sem localizador | acatado | A frase agora atribui ao resumo: "segundo o resumo da busca externa logo abaixo, ao menos um sistema em escala real já foi ensaiado fora do corpus (VENGALA; RAO, 2020, pelo resumo), ainda sem leitura integral da fonte". |
| B04 | "fidelidade" na nota de leitura e na bibliografia | acatado | "marcação de fidelidade" virou "uma marca que diz o que foi conferido em cada obra"; "verificação de fidelidade" virou "conferência entre ficha e fonte"; "marca de fidelidade" virou "marca de conferência" (legenda da bibliografia e aritmética). |

Depois dos acatamentos: `guarda_contagem_v5.py` → `entradas 102 · marcas {'PASS': 81, 'REVISAO': 17, 'ÁREA VIZINHA':
2, 'EXTERNA': 2} · contagens consistentes`; `mkdocs build --strict` a rodar; rodada 3 despachada sobre este texto.
