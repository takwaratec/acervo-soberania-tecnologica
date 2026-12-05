---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Escopo da PR: por que 158 arquivos, e por que em 12 gavetas"
data_revisao: 2026-12-04
responsavel_curadoria: Fabio Takwara
frente: SOBERANIA-SOCIAL
---

# Escopo da PR

A PR muda 158 arquivos de análise, mais `mkdocs.yml` e `INVENTARIO_ACERVO.json`. **Nenhum arquivo de matéria
de outra frente entra.** A distribuição por gaveta, medida:

| gaveta | arquivos |
|---|---|
| reforma-agraria-agrofloresta | 41 |
| fundamentos | 19 |
| cooperacao-brasil-china | 14 |
| politica-habitacional | 14 |
| bioeconomia-amazonica | 11 |
| percecao-social | 8 |
| avaliacao-pos-ocupacao | 4 |
| respaldo-academico | 3 |
| grandes-obras-amazonia | 3 |
| habitacao-social, arquitetura-vernacular, soberania-social | o restante |

## A regra de recorte, e por que ela não é a gaveta

O eixo SOBERANIA-SOCIAL não é uma pasta: é um **recorte temático** — desigualdade, soberania, custódia de
fonte e política pública no Brasil — que atravessa gavetas. Uma ficha sobre reforma agrária mora em
`reforma-agraria-agrofloresta`; uma sobre o contrato social mora em `fundamentos`. As duas são do eixo e
nenhuma das duas é da frente de bambu, de cúpulas ou de cobre.

Ficaram **de fora** desta PR, por serem de outra frente, três arquivos de raiz que estavam no mesmo branch:

- `governanca/frentes/BAMBU-SCIENCE.json`
- `governanca/frentes/MANIFESTO.json`
- `scripts/gerar_html_estado_da_arte_cupulas.py`

## Pendência declarada: 121 fichas sem `frente:` no front matter

Medido: dos 158 `.md` desta PR, **17 declaram `frente: SOBERANIA-SOCIAL` e 121 não declaram `frente` nenhuma**.
Isso significa que o pertencimento ao eixo **não se prova pelo próprio registro** — prova-se pela gaveta e
pelo histórico de quem escreveu (todos os 158 vêm de commits da frente). É frágil, e é dívida do corpus, não
defeito desta PR: preencher 121 campos de metadado muda 121 fichas e merece rodada própria.

Enquanto a dívida existir, a regra é a declarada aqui: **gaveta + autoria**, e qualquer arquivo cuja gaveta
não pertença ao recorte fica fora.
