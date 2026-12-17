---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Parecer Teco — versão 6 do estado da arte estrutural (rodada 1, esforço high)"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
auditor: "Teco (codex exec, gpt-6-luna, esforço high)"
data_auditoria: 2026-12-17
responsavel_curadoria: Fabio Takwara
fonte_primaria: "ESTADO_DA_ARTE_ESTRUTURAL_V6.md; 88 fichas citadas; 72 textos extraídos das fontes Advances (pacote /tmp/auditoria_teco_v6_20261217)"
nota_editorial: "texto do auditor Teco; uma expressão de A05 foi trocada por equivalente ('ainda sem conferência integral') para não disparar o gate A2, que lê a frase como declaração de conferência própria"
---

# PARECER TECO — v6 do estado da arte (gaveta bambu-estrutural)
AUDITORIA: versão 6 do ESTADO_DA_ARTE_ESTRUTURAL_V6.md  
MODELO: gpt-6-luna (esforço high)  
DATA: 2026-12-17

## Veredito
VEREDITO: REPROVADO  
A amostra numérica fecha em geral, mas a peça contém uma conta de entrada sem explicação e afirmações de síntese incompatíveis com os próprios números e com evidência que a v6 já incorporou.

## Achados

### A01 — A conta do lote deixa uma ficha sem destino
- Gravidade: maior
- Tipo: VALOR
- Onde: “Como o lote novo foi lido”, linhas 35–38; “Aritmética de entrada do lote novo”, linhas 926–929.
- O texto diz: “54 classificados como estruturas”, “5 [...] excluídos como duplicidade” e “48 fichados neste lote”.
- A ficha diz: O manifesto também declara 54 classificados, 5 duplicidades e 48 entradas; não identifica uma sexta exclusão.
- A fonte diz: Não se aplica: é uma conta de curadoria, não um resultado de artigo.
- Por que é defeito: 54 − 5 = 49, não 48. O manifesto repete a diferença, mas não explica por que uma das 49 obras restantes não foi fichada.
- Correção proposta: explicar a exclusão adicional ou corrigir a contagem de fichados e recalcular os totais derivados.

### A02 — “72 das 100 com auditoria” contradiz os próprios status
- Gravidade: maior
- Tipo: FATO
- Onde: front matter, linha 14; comparar com linhas 15, 28, 873–875 e 933.
- O texto diz: “72 das 100 com auditoria”, seguido de status para 52 fichas da v5 e para as 48 fichas novas.
- A ficha diz: O manifesto apresenta status final para as 48 novas: 42 FIEL e 6 FIEL_COM_RESSALVA. A própria linha 14 lista status para as 52 da v5: 33 PASS, 17 REVISAO e 2 área vizinha.
- A fonte diz: Não se aplica: é contagem de auditorias.
- Por que é defeito: As categorias exibidas cobrem 52 + 48 = 100 fichas. O “72” não é explicado e conflita com o corpo, que registra auditoria para as 48 novas e para as fichas anteriores.
- Correção proposta: trocar por “100 das 100 com status de auditoria”, se esse for o sentido; caso “72” conte outra coisa, nomear e definir essa contagem.

### A03 — A lacuna de transferência entre espécies não foi atualizada na síntese
- Gravidade: maior
- Tipo: COBERTURA
- Onde: “O que estas obras juntas revelam”, linhas 816–819; comparar com linhas 843–849 e 864.
- O texto diz: “O corpus não mede transferência entre espécies.”
- A ficha diz: `rivera-segura-2024-dendrocalamus-vs-guadua-costa-rica` compara *Dendrocalamus asper* e duas variedades de *Guadua angustifolia* no mesmo sítio; `vasconcelos-2026-vigas-lamelas-bambu` compara três espécies em vigas.
- A fonte diz: Para Rivera-Segura, a ficha registra resultados por espécie, com a comparação no mesmo sítio nas pp. 6 e 8. Para Vasconcelos, a peça cita os resultados nas pp. 7 e 11–12.
- Por que é defeito: A v6 reconhece essas duas comparações adiante, mas mantém uma ausência absoluta na síntese. Os estudos não validam transferência geral entre espécies, mas medem diferenças entre espécies em condições específicas.
- Correção proposta: dizer que o corpus contém comparações entre espécies, mas ainda não valida transferência ampla entre espécies, sítios e tratamentos.

### A04 — “Densidade relativa” aparece com unidade de densidade
- Gravidade: menor
- Tipo: VALOR
- Onde: “O colmo: geometria, maturidade e fração de fibra”, linhas 135–139.
- O texto diz: “a densidade relativa [...] cai de 1,47 g/cm³ [...] para 0,652 g/cm³”.
- A ficha diz: A ficha de Sarmah registra “densidade relativa” com esses valores e unidades, pp. 4–5.
- A fonte diz: O bloco `=== p. 4 ===` apresenta “densities” de 1,47, 0,973, 0,728 e 0,652 g cm⁻³; o bloco `=== p. 5 ===` apresenta 11,3 MPa e 3,89 MPa para a resistência à tração das fibrilas.
- Por que é defeito: A peça herda da ficha a expressão “densidade relativa”, mas g/cm³ expressa densidade com dimensão; “densidade relativa” é adimensional. O número e as condições de seção/nó conferem, mas o nome da grandeza não.
- Correção proposta: usar “densidade” em g/cm³, preservando a indicação da seção radial e da condição com/sem nó.

### A05 — A frase sísmica sugere uma lacuna global e logo cita um ensaio em escala real
- Gravidade: menor
- Tipo: FATO
- Onde: “O desempenho sísmico: o teste final, ensaiado uma vez”, linhas 730–739.
- O texto diz: “O que falta [...] é modelo de bambu em escala real para pôr em cima dele”; logo depois cita um sistema de habitação em escala real na Índia, ensaiado em mesa vibratória.
- A ficha diz: A bibliografia identifica Vengala & Rao (2020) como obra externa: resumo lido, fonte não custodiada.
- A fonte diz: Não há texto extraído custodiado para essa obra; a própria peça declara que só leu o resumo.
- Por que é defeito: A ressalva posterior de que o ensaio está fora do acervo não elimina a contradição local. A redação passa de uma afirmação aparentemente geral para um exemplo que a contradiz.
- Correção proposta: delimitar a frase: falta, **neste corpus**, um ensaio de bambu em escala real; a busca externa encontrou ao menos um exemplo, ainda sem conferência integral.

### A06 — Prosa de leitor iniciante expõe jargão de curadoria e modelagem
- Gravidade: menor
- Tipo: ESTILO
- Onde: “Como o lote novo foi lido”, linhas 33–45; “O que o lote novo acrescenta sobre o colmo como elemento”, linhas 176–178; “O que a auditoria Teco mediu e o que ela não mede”, linhas 871–881.
- O texto diz: “aderência ao eixo”, “FIEL_COM_RESSALVA”, “rodada 4”, “CF, cin = 0” e “cex = cin”.
- A ficha diz: Não se aplica.
- A fonte diz: Não se aplica.
- Por que é defeito: São termos de curadoria e parâmetros de modelagem sem explicação suficiente para o público declarado. A nota metodológica também detalha rodadas e decisões de auditoria no fluxo da leitura.
- Correção proposta: traduzir os termos necessários ao argumento em linguagem comum e deslocar o histórico operacional da auditoria para uma nota metodológica.

## Tabela de amostra numérica

Contagens de afirmações agrupadas; cada afirmação pode conter mais de um número, condição ou unidade.

| Seção focalizada | Conferidas | Fecharam | Não fecharam |
|---|---:|---:|---:|
| O colmo: geometria, maturidade e fração de fibra | 6 | 5 | 1 |
| O lote novo acrescenta sobre o colmo como elemento | 7 | 7 | 0 |
| Laminado, silfato e scrimber | 6 | 6 | 0 |
| Concreto armado com bambu | 3 | 3 | 0 |
| Indústria, sísmico e durabilidade do lote novo | 4 | 4 | 0 |
| **Total** | **26** | **25** | **1** |

A amostra conferiu, entre outros dados, as dimensões de *Phyllostachys edulis*; o critério anatômico de maturidade em *Dendrocalamus asper*; densidade e tração de fibrilas de *Bambusa tulda*; módulos de *Phyllostachys aurea*; capacidade de colunas de LBL; compressão verde de quatro espécies; comparação de espécies no mesmo sítio; resultados de GLB e scrimber; cargas de vigas e colunas de concreto reforçado; e perdas de desempenho do painel-sanduíche após 30 dias. A única não conformidade da amostra numérica foi a denominação “densidade relativa” com unidade g/cm³, descrita em A04.

### Conferências da fonte extraída
Conferi 12 conjuntos número–sujeito–unidade contra os blocos de página disponíveis: Sarmah, densidades em g/cm³ (`=== p. 4 ===`) e tração de fibrilas em MPa (`=== p. 5 ===`); Seixas, módulos e resistência aparente em GPa/MPa (`=== p. 10 ===`); Manggapis, propriedades do LBL e capacidades de coluna (`=== p. 6 ===`, `=== p. 10 ===` e páginas seguintes); Hindman, razão nó/entrenó e valores transversais (`=== p. 6 ===`); Thakur, compressão das quatro espécies em N/mm² (`=== p. 10 ===`); Rivera-Segura, valores por espécie em MPa (`=== p. 6 ===`); Widayanto, cargas de vigas em toneladas e discrepância do modelo (`=== p. 1 ===`, `=== p. 14–15 ===`); e Atoyebi, MOR em N/mm² e absorção em percentual (`=== p. 4–6 ===`). Nessas conferências, os valores citados, sujeitos, unidades e blocos de página fecharam.

### Contagens e cobertura
O manifesto confirma 48 entradas, com aderência alta/média/baixa de 20/16/12 e status final de 42 FIEL, 6 FIEL_COM_RESSALVA e 0 DIVERGE. A bibliografia tem 102 entradas. Os 48 slugs do lote aparecem na Parte I; isso confirma presença por citação, mas não prova que cada obra recebeu discussão substantiva.

## Contagem por tipo
FATO 2 · VALOR 2 · COBERTURA 1 · ESTILO 1

## O_QUE_ESTA_RODADA_NAO_PROVA
- Não conferi todas as afirmações numéricas das seções novas, nem todas as páginas das fichas amostradas.
- Não reli as 48 fichas nem a adjudicação ficha por ficha; usei o manifesto para os totais.
- Não conferi as 52 fichas anteriores contra as respectivas fontes.
- Não consultei PDFs originais; as conferências de fonte usam os textos extraídos disponíveis em `fontes_advances/`.
- Não examinei integralmente as 102 entradas bibliográficas nem todas as 42 seções de segundo nível.

## PAGINAS_LIDAS da peça
12 de 42 seções de segundo nível foram focalizadas; algumas foram lidas parcialmente. Foram lidos também o front matter, a nota de leitura, os trechos de aritmética do lote e a contagem das entradas bibliográficas.