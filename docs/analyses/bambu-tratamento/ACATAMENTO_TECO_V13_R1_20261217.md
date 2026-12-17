---
tipo_documental: instrumento-de-pesquisa
titulo: "Acatamento da rodada 1 do Teco sobre a v13 do estado da arte do tratamento do bambu"
estado_documental: em-revisao-documental
gaveta: bambu-tratamento
ano: 2026
data_revisao: 2026-12-17
responsavel_curadoria: Fabio F. Resck
identificador: "acatamento Teco v13 — rodada 1 (parecer REPROVADO, 9 achados)"
declaracao_ia: "achados adjudicados contra as fichas e as contas; correções aplicadas à peça e à LEITURA derivada; a LEITURA foi regerada e o HTML público foi regerado"
---

# Acatamento — parecer Teco da v13 do estado da arte do tratamento (rodada 1, esforço high)

Parecer: `PARECER_TECO_V13_R1_20261217.md` (veredito REPROVADO; 9 achados: E01–E09; amostra numérica 34
conferidas, 31 fecharam). Objeto auditado: `estado-da-arte-tratamento-bambu.md` versão 13, sha256
`e5f8e06d22598cdfdcb857b615b6e9f0a73ab4c4d59797d61d3567734fea9d51`, 130 574 bytes.

| # | Achado | Decisão | Medição e ação |
|---|---|---|---|
| E01 | Ano e fonte trocados em citações | **acatado** | `Matsuoka & Beraldo, 2023` → **2014** (2 ocorrências; a obra é de 2014, ficha matsuoka / Floresta v. 44 n. 1, 2014); `Ferreira, 2023` → **2010** (2 ocorrências; TCC UFES de 2010); `(Brasil, 2001, art. 1º; Hossain et al., 2024, art. 1º)` → **`(Brasil, 2001, art. 1º; Brasil, 2002, art. 1º)`** (o Decreto 4.262/2002 cita-se pelo art. 1º; Hossain não é ato normativo); `Polícia Federal, 2022` → **`Polícia Federal, s. d.`** (a ficha registra a lista da PF como s/d; a bibliografia passou a declarar `[S. l.: s. n.], s. d.`). |
| E02 | Limite agrícola de arsênio errado | **acatado** | `30 mg/kg` → **35 mg/kg**; `54% acima` → **32,3% acima**; página `p. 8` → **`pp. 12 e 13`** (ficha Eloy, Tabela 1, PDF p. 12; comparação, PDF p. 13). |
| E03 | Valores de lançamento da CONAMA 357/430 misturados | **acatado** | Classe 1: `p. 1` → **`p. 7`** (Conama, 2005). Lançamento: a Resolução 357/2005 admitia **5,0 mg/L de boro e 0,005 mg/L de cobre** (pp. 13 e 14); o capítulo foi substituído pela **Resolução 430/2011**, que fixa **5,0 mg/L de boro (não se aplica a águas salinas) e 1,0 mg/L de cobre** (p. 4). A frase passou a separar as duas normas e as duas páginas. |
| E04 | Página do fluoreto (Ferrarini) | **acatado** | `p. 2` → **`p. 5`** (4 ocorrências; Tabela 7, PDF p. 5, fólio 1771 — a ficha registra 24 e 27 mg/L como 16 e 18 vezes o limite de 1,5 mg/L). |
| E05 | Bastidor: front matter, "custodiado", "homologação" | **acatado em parte** | Removidos do front matter `versao`, `homologacao_automatica` e `assistencia_documental`; `estado_documental` e `responsavel_curadoria` permanecem (campos obrigatórios do validador de front matter do repositório, `validate_frontmatter.py`), assim como `fontes_custodiadas` (dado de escopo). No corpo e na bibliografia, "custodiado" virou "texto integral lido", "texto oficial", "não obtido em texto integral", "o exemplar", "não do próprio arquivo da obra"; "pedido de homologação" → "pedido de aprovação formal". |
| E06 | Parágrafo de diluição duplicado | **não acatado** | Medido: o parágrafo "E há uma razão normativa, além da física…" aparece **1 vez** no arquivo (contagem direta; §8.2 sem parágrafo repetido, nenhuma frase repetida com mais de 60 caracteres). A duplicação apontada não existe na cópia congelada nem na versão corrigida. |
| E07 | "A maior parte do tratamento no Brasil…" sem base brasileira | **acatado** | Retirada a frase de prevalência. O parágrafo agora diz: "Em unidades rurais e artesanais, com instalação simples e trabalhador sem qualificação técnica específica, Walter Liese registrou que o perigo de dano ambiental é considerável (Liese, s. d., p. 5)…" — sem afirmar "maior parte" nem "no Brasil". |
| E08 | Termos técnicos sem explicação | **acatado** | `full-cell` explicado no primeiro uso: "ciclo full-cell (a peça fica submersa em solução preservante sob vácuo e depois sob pressão)". `NOAEL` e `fator de incerteza` explicados na primeira menção e no verbete do glossário: "NOAEL é o maior nível de dose sem efeito adverso observado; o fator de incerteza é o divisor aplicado ao valor experimental para chegar à dose de referência". |
| E09 | Hierarquia de 6.4 | **acatado** | `## Parte 6.4 — …` → **`### 6.4 O quadro legal do bambu existe, e o que falta é a regulamentação`** (subseção da Parte 6, como 6.1–6.3); `### 6.4.1` a `### 6.4.4` → **`#### 6.4.1` a `#### 6.4.4`**. |

## Verificação depois das correções

- `python3 scripts/validate_frontmatter.py` → `Erros: 0 | Avisos: 47 | Privados em docs/: 0`.
- `LEITURA_estado-da-arte-tratamento-bambu.md` regerada da v13 corrigida (mesma receita de edição de
  leitura: sem bastidor, sem travessão e sem o léxico interno); `gerar_leitura_com_apendices.py` →
  **TODOS OS CHECKS VERDES**.
- Contagens mantidas: 57 obras (37 acadêmicas/técnicas + 20 legais/normativas), 57 entradas na
  bibliografia, 63 fontes custodiadas.

Rodada 2 despachada sobre este texto corrigido.
