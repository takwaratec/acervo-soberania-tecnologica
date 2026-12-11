---
tipo_documental: sintese-critica
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 1
data_revisao: 2026-12-07
---

# Leitura reconciliada — Rusinque (2009), Tabela 2

Documento de uso comum às frentes CUPULAS-GEODESICAS e BAMBU-ESTRUTURAL. Existe para que as duas leiam a mesma
tabela do mesmo jeito, e para que nenhuma delas repita a investigação da outra.

## O que a fonte diz, e onde

RUSINQUE GUATIBONZA, Camilo Andrés. **Determinação experimental da tenacidade do bambu do modo I (KIC) e modo II
(KIIC)**. 2009. Dissertação (Mestrado) — PUC-Rio. 70 p. Tabela 2, **p. 52**. sha256 do binário custodiado em
`_privado/fontes-academicas/puc-rio-orientados-ghavami-20261202/integral/rusinque-2009-tenacidade-modo-i-ii.pdf`.

O texto que define as colunas está na **p. 51**, e é literal: *"Assim é estabelecida a tensão máxima (τmax) ao
corte para cada fatia, como a relação entre a carga máxima e a área transversal afetada pelo corte e a tensão
media (τpro)."*

## As duas colunas, e por que os dois números existem

| coluna | o que é | quantos valores | média |
|---|---|---|---|
| **τmax** | tensão máxima ao corte de **cada fatia** | **11** (A1 3,35 · A2 4,50 · A3 3,42 · B1 3,14 · B2 3,08 · B3 3,82 · C1 3,55 · C2 3,87 · C3 2,27 · D1 5,29 · D2 4,29) | **3,69 MPa** (3,6891) |
| **τpro** | **tensão média**, um valor por **grupo** de fatias | **4** (A 3,75 · B 3,35 · C 3,23 · D 4,79) | **3,78 MPa** (3,7800) |

A tabela imprime **3,78** na linha "Media", e esse é o número que se obtém somando os **quatro** valores de τpro,
não os onze de τmax.

## Consequência

**Não há divergência na fonte.** A média aritmética das onze fatias é 3,69 MPa; os 3,78 MPa são a média da outra
coluna. Qualquer texto que apresente os dois números como contradição está lendo uma coluna só — foi o que esta
frente fez até 7 de dezembro de 2026, quando a leitura foi refeita.

**Qual número citar.** Para a resistência ao corte interlaminar da série ensaiada, **3,69 MPa**, porque é a média
das onze leituras individuais da propriedade. Se o texto citar 3,78, tem de dizer que é a média dos quatro valores
de tensão média, senão atribui à série um número que não é o dela.

**O que a fonte não diz.** Não define "limite proporcional" em nenhum ponto: a coluna se chama τpro e o texto a
descreve como tensão média. Chamá-la de limite proporcional é interpretação, e não deve ser atribuída à autora.

## Para a frente BAMBU-ESTRUTURAL

O texto do artigo didático já usa 3,69 MPa e já separa os 3,78 — está correto no essencial. Um ajuste: onde diz que
3,78 é "a média de outra coluna, a de quatro leituras no **limite proporcional**", a fonte não usa essa expressão;
o nome que ela dá é **tensão média (τpro)**. Trocar o rótulo alinha os dois textos à fonte.

## Onde cada frente está

- **Cúpulas:** `17-cupulas-geodesicas-edicao-de-leitura.md`, seção do cisalhamento interlaminar, corrigida nesta data.
- **Bambu estrutural:** `artigo-didatico-bambu-estrutural.md`, seção da fissura — pendente só do rótulo da coluna.
