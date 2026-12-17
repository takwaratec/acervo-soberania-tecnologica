---
tipo_documental: instrumento-de-pesquisa
titulo: "Acatamento da rodada 1 do Teco sobre a v6 do estado da arte estrutural"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-17
responsavel_curadoria: Fabio Takwara
identificador: "acatamento Teco v6 — rodada 1 (parecer REPROVADO, 6 achados)"
declaracao_ia: "achados adjudicados contra as fontes e as contas; as edições foram aplicadas nos fragmentos geradores e o texto foi regerado"
---

# Acatamento — parecer Teco da v6 (rodada 1, esforço high)

Parecer: `conferencia/PARECER_TECO_V6_20261217.md` (veredito REPROVADO; 6 achados: 3 maiores, 3 menores; amostra
numérica 26 conferidas, 25 fecharam). Todos os seis foram acatados. O que mudou em cada um:

| # | Achado | Decisão | O que mudou no texto |
|---|---|---|---|
| A01 | 54 − 5 = 49, não 48 | acatado, com a conta medida | A lista de triagem tem 54 linhas para **53 obras distintas**: o DOI `10.1016/j.bamboo.2023.100015` (Fabiani 2023) aparece duas vezes. A conta fecha: 53 − 5 duplicidades = 48. "Como o lote novo foi lido" e "Aritmética de entrada do lote novo" agora dizem isso. |
| A02 | "72 das 100 com auditoria" contradiz os status | acatado | `fidelidade_fontes` passou a "100 das 100 com marca de fidelidade (52 da v5: 33 PASS, 17 REVISAO, 2 área vizinha; 48 Advances: 42 FIEL, 6 FIEL_COM_RESSALVA)". O 72 era erro de conta; 52 + 48 = 100. |
| A03 | "O corpus não mede transferência entre espécies" sobreviveu à v6 | acatado | O parágrafo virou "**O corpus mede comparações pontuais entre espécies, não transferência entre elas**": cita as duas obras novas (Rivera-Segura, Vasconcelos) e mantém que não há validação de transferência. |
| A04 | "densidade relativa" com unidade g/cm³ | acatado | O texto agora diz "densidade" (o bloco `=== p. 4 ===` da fonte traz *densities* em g cm⁻³). Observação registrada: a ficha `sarmah-2025-...` usa "densidade relativa" e herda a expressão; a ficha fica com a anotação para correção própria, fora desta rodada. |
| A05 | a frase do sismo promete lacuna global e cita ensaio de escala real em seguida | acatado | "O que falta, **dentro deste corpus**, não é equipamento…" e a frase aponta que a busca externa logo abaixo mostra ao menos um sistema em escala real, ainda sem leitura integral. |
| A06 | jargão de curadoria e de modelagem na prosa do leitor; histórico operacional da auditoria no fluxo | acatado | (i) o bloco "O que a auditoria Teco mediu e o que ela não mede" foi **retirado** da parte do leitor (histórico operacional não é texto de público); (ii) "aderência ao eixo" e "FIEL_COM_RESSALVA" saíram da prosa, reescritos ("vinte medem…"; "42 passaram sem ressalva e 6 com ressalva anotada"); (iii) "CF, cin = 0" e "cex = cin" viraram "haste engastada na base e livre no topo" e "quando o afunilamento interno acompanha o externo". |

Fonte e página do A04: bloco `=== p. 4 ===` do texto extraído de Sarmah, "densities" de 1,47 a 0,652 g cm⁻³.

Depois dos acatamentos: `guarda_contagem_v5.py` → `entradas 102 · marcas {'PASS': 81, 'REVISAO': 17, 'ÁREA VIZINHA':
2, 'EXTERNA': 2} · contagens consistentes`; `mkdocs build --strict` exit 0. Rodada 2 despachada em seguida, sobre
este texto.
