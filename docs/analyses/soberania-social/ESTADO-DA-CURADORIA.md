---
tipo_documental: sintese-critica
titulo: "Curadoria das obras custodiadas — estado e método"
estado_documental: em-revisao-documental
responsavel_curadoria: Fabio Takwara
frente: SOBERANIA-SOCIAL
gaveta: soberania-social
data_revisao: 2026-11-30
---

# Curadoria das obras custodiadas — estado e método

Frente SOBERANIA-SOCIAL · aberto em 2026-11-30 · substitui a ficha curta por leitura integral

## O que este lote é

Sete obras custodiadas, das quais Furtado já está fichado (PR #162, mergeado). As seis restantes somam
**1.987.912 caracteres de corpo** — quase quatro vezes a obra de Furtado. Aplicar o mesmo critério da
ficha de Furtado a todas significa: **leitura integral, capítulo por capítulo, âncora em cada
afirmação, e verificação medida contra o extrato.**

## O critério, resumido

1. **ler o texto todo**, não amostra nem busca por palavra-chave;
2. **ancorar cada afirmação** (`l. NNN` para texto plano, `p. NNN` para PDF);
3. **separar as camadas**: o que a fonte diz, o que a fonte interpreta, o que a curadoria infere;
4. **medir, não confiar**: âncora existente, faixa não invertida, citação localizada, número presente
   na fonte (este último é novo — ver abaixo);
5. **declarar o limite** de edição, de base estatística e de vocabulário de época.

## Duas réguas, porque são duas naturezas

- **obra teórica** (Rousseau, Marini): a ficha expõe o raciocínio e cita a linha onde o autor o faz.
  Método em `MANIFESTO_EXTRACAO_ANCORADA_R1.json` e no PR da ficha de Furtado.
- **dado secundário** (Atlas da Violência, Ipea): a ficha **não** converte número em tese. Cada valor
  citado carrega fonte primária, série, recorte, denominador e natureza do dado (registro, estimativa
  ou projeção). Régua completa em `REGUA-DADO-SECUNDARIO.md`.

A distinção não é formal: uma ficha de Atlas que diga "confirma a tese de Furtado" comete os dois erros
ao mesmo tempo — transforma dado em tese e descarta a metainformação sem a qual o número não vale.

## O defeito do lote anterior, e o que mudou

Na ficha de Furtado, o marcador `Capítulo XIV` (13 caracteres) foi classificado como `fragmento` pelo
extrator e **excluído do arquivo de leitura**; sem o marcador, o leitor deslocou a numeração e um
capítulo inteiro desapareceu.

Correção estrutural: `preparar_leitura.py` trata marcador de estrutura como intocável, **qualquer que
seja a classe atribuída**, e declara no cabeçalho de cada bloco quais marcadores caem na faixa. Neste
lote foram **521 marcadores preservados e declarados** — 105 no Contrato Social, 316 no Atlas 2026.

## Verificação: quatro programas, cada um pega o que o anterior não pega

| programa | o que mede |
|---|---|
| `preparar_leitura.py` | divide a obra preservando marcadores e declara a estrutura |
| `consolidar_ficha_obra.py` | âncora de linha, faixa invertida, sobreposição, citação localizada |
| `consolidar_ficha_mista.py` | idem + âncora de página + **número citado presente na fonte** |
| `gerar_ficha_longa_html.py` | índice navegável, âncora visível, **aborta se sobrar marcação crua** |

O terceiro nasceu de um achado: `(l. 4938–2946)` — faixa que anda para trás. As duas pontas existem no
livro, então passa por qualquer checagem de existência; o intervalo é que não significa nada.

## Distribuição da leitura

```
ROUSSEAU-1762  Contrato Social      4 blocos   l.   3–794
ROUSSEAU-1755  Discurso Desigualdade 4 blocos   l.   1–254
MARINI-1973    Dialéctica           3 blocos   p.   2–79
IPEA-POLITICAS Como construir       5 blocos   p.   1–242
IPEA-ATLAS-2024 Atlas 2024          5 blocos   p.   1–132
IPEA-ATLAS-2026 Atlas 2026          6 blocos   p.   1–172
```

Cada bloco de leitura recebe instrução explícita de **ler só o seu arquivo** — a falha do lote
anterior foi um leitor que abriu o livro do início e entregou nove capítulos já cobertos por outro,
relatando "zero âncoras inventadas", que era verdade e não provava nada.

## Estado

- [x] Furtado — ficha integral, PR #162 mergeado
- [x] estrutura das seis obras mapeada
- [x] 28 arquivos de leitura preparados, 521 marcadores preservados
- [x] consolidador com verificação de número validado (zero problemas no teste com Furtado)
- [ ] Rousseau Contrato Social — 4 blocos
- [ ] Rousseau Discurso — 4 blocos
- [ ] Marini — 3 blocos
- [ ] Ipea Políticas — 5 blocos
- [ ] Atlas 2024 — 5 blocos
- [ ] Atlas 2026 — 6 blocos
