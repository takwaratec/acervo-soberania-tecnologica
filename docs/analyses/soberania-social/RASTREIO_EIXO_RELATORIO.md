---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Rastreio do eixo Soberania Social: o que existe em disco, o que está citado"
fonte_primaria: "varredura de 1.172 PDFs em cinco raizes e 195 fichas das gavetas sociais"
data_revisao: 2026-12-04
responsavel_curadoria: Fabio Takwara
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
---

# Rastreio do eixo: o acervo tem muito mais do que o texto citou

O estado da arte em v4 cita 12 obras. O rastreio abaixo mede o que existe e mostra que o
número 12 mede a **custódia conferida**, não o acervo. São três contas diferentes e nenhuma
substitui a outra:

| conta | número | o que mede |
|---|---|---|
| fichas nas gavetas sociais | **195** | o que a curadoria escreveu |
| fichas com binário casado | **106** | o que tem fonte **e** ficha |
| binários do eixo em disco sem ficha | **77** | o que foi baixado e não virou ficha |
| obras citadas no estado da arte | **12** | o que passou na régua de página de original |

## 1. Dois defeitos de medição que a primeira passada produziu

Os dois estão registrados porque a rodada seguinte os repetiria:

**Filtro por palavra-chave no nome do arquivo perdeu os binários provados.** O primeiro rastreio
classificou 113 de 1.172 PDFs como "do eixo social" por regex no caminho. `original.pdf` não casa
com regex nenhuma, e Wood, Miccolis, Pazos e Marini — todos com custódia provada — ficaram fora da
lista. Corrigido: o índice de casamento cobre os 1.172.

**"Zero fichas com ponteiro de arquivo" era verdade e não era o problema.** Nenhuma das 195 fichas
declara `arquivo_caminho`. Elas declaram `fonte_primaria: PDF integral conferido` em prosa. O
vínculo ficha↔binário não existe em campo nenhum, e é por isso que nenhum programa sabe qual
arquivo abrir. O casamento teve de ser feito por texto.

## 2. Como o vínculo foi medido

Nome de arquivo não carrega a obra. O casamento se faz contra as seis primeiras páginas do PDF,
normalizadas:

- frase contígua do título no PDF (evidência forte, vale em título de qualquer tamanho); ou
- 5+ tokens do título todos presentes, com o sobrenome do autor no texto;
- ano nunca conta como token distintivo.

O autor não está em campo da ficha; lê-se do nome do arquivo (`martins-2004-…`). Onde o PDF é
scan de capa sem camada de texto, o autor fica como pendência declarada e a frase contígua do
título sustenta o par.

Resultado: **106 fichas com binário casado** (69 por frase contígua, 34 por tokens, 3 documentos
institucionais sem autor pessoal), **4 hipóteses** que exigem conferência humana e **50 sem binário
localizado**. A soma fecha com as 195: 106 + 50 + 35 artefatos + 4 hipóteses = 195.

## 3. As 50 sem binário não são 50 obras perdidas

A contagem bruta mistura ficha de obra com artefato de curadoria:

| classe | quantas | tem PDF? |
|---|---|---|
| referência sem tese (`Registro: AUTOR (ano)`) | 22 | não — é referência, não obra fichada |
| perfil de pesquisador | 9 | não |
| verbete de autor (`Nome — Tema`) | 4 | não |
| artefato interno (índice, mapa, estado da arte) | 35 | não |
| **ficha de obra** | **15** | **é esta a lacuna real** |

As 15 fichas de obra sem binário, com o que fazer com cada uma:

- **arquitetura-vernacular**: `hao-shinohara-2026-dai`, `ma-etal-2025-li-hainan`
- **bioeconomia-amazonica**: `bologna-aquino-2020`, `martins-2004-carbono-matas-ciliares`,
  `souza-et-al-2024-solo-sistemas-integrados`
- **cooperacao-brasil-china**: `abramovay-1985-progresso-tecnico`, `embrapa-relatorio-1999`
- **fundamentos**: `freire-1968-manuscritos-pedagogia-oprimido`
- **reforma-agraria-agrofloresta**: `nair-agroforestry-systems`, `pessoa-1997-revanche-camponesa`,
  `polanyi-1944-grande-transformacao`, `pontes-pereira-2019-mutirao-agroecologico`,
  `reca-ufrrj-indicadores-edaficos`, `telles-2018-economia-invisivel`

Duas dessas têm situação conhecida: Pessoa 1997 tem binário em `_privado/fontes-academicas/1997-pessoa-revanche-camponesa/original.pdf`
— 380 páginas em imagem, sem camada de texto. Freire 1968 é manuscrito; Polanyi 1944 e Nair são
obra sob direitos, provavelmente em regime de leitura humana.

## 4. O que está em disco e não tem ficha: 77 binários, 411 MB

Este é o número que o texto de 12 obras escondia. Por família:

| família | binários | o que é |
|---|---|---|
| `bruto/gaveta-graeber-wengrow` | 19 | corpus Graeber/Wengrow — obra central + artigos dos dois autores |
| `ago_30-HIS-Poder-economico` | 14 | MCMV, financeirização, avaliação de programa habitacional |
| `Expansao_Estrutural_Ciclo_A/Energia_Habitat_Soberania` | 12 | IBGE, EPE, ANA, SGB — série de indicador (dado secundário) |
| `agroecologia-ecovida-20261201` | 8 | certificação participativa, SPG, cartilhas |
| `bruto/soberania-social/fontes-2026-11-26` | 5 | SAFs, quintais produtivos, biochar, sistema bragantino |
| demais (10 famílias) | 19 | avulsos: Belo Monte, Bambu, HIS-ATHIS, pessoa-1997 etc. |

Os 12 de `Energia_Habitat_Soberania` são série de indicador, não obra — entram como dado
secundário com órgão, série e ano, nunca como ficha de obra.

## 5. A pesquisa não processada que o soberano apontou

Está em `~/Takwara/worktrees/TakwaraTec-Laboratorio-Editorial/his-athis-r4-r1/projetos/gaveta-graeber-wengrow`:
**100 arquivos de pesquisa** (índices, mapa conceitual, recepção crítica, verificação de
transcrição, mapa de páginas, fichas de leitura) e **20 PDFs** em
`~/Takwara/bruto/gaveta-graeber-wengrow`. Há um `VERIFICACAO_TRANSCRICAO_ODE.json`, um
`CHECAGEM_CAPITULOS_ODE.json` e um `INDICE_CITACOES_ODE.json` — a obra central está transcrita e
verificada, e nunca virou ficha do acervo.

Isso resolve o "nunca citado" do Graeber/Wengrow por medição: a obra existe, o corpus está em
disco e o processamento está feito. O que falta é a ficha pela régua R4 e a custódia declarada.

## 6. O que este rastreio não mediu

- O conteúdo das obras não fichadas: quantas são do eixo por objeto, e quantas são instrumento,
  norma ou dado de série. A classificação por família é pelo caminho, não pelo texto.
- As 4 hipóteses de vínculo (`PROVAVEL`) não foram conferidas por leitura.
- O Drive não foi varrido; este relatório descreve o disco local.
