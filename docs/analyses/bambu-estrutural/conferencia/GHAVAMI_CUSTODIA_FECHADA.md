---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Custódia fechada do lote Ghavami: os sete truncados viraram integrais, e o que procurei e não achei"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
declaracao_ia: "custódia e fusão de anexos por script; integridade conferida por sha256 próprio, não por declaração do repositório"
---

# O que eu pensei que faltava, e o que faltava de verdade

## 1. Os sete "truncados" não estavam truncados — estavam partidos

O repositório da PUC-Rio não entrega um PDF por obra. Entrega **um arquivo por capítulo**, numerado — e o
número de capítulos **varia por obra**. O que eu havia baixado era o `_1` — capa, resumo, sumário, listas —
e daí a leitura de "corpo reduzido".

**Primeira correção:** baixei `_2` a `_6` e fundi. **Segunda correção, horas depois:** o número não para em
seis. Sánchez Cruz tem **nove** partes; Rodrigues, também nove; Kravtsova, sete; Rosa, sete. Fichas escritas
na primeira fusão declararam "PDF de 118 de 138 páginas" e "206 de 265" — corretas para o arquivo que leram,
e ambas superadas pela fusão final. O total consolidado:

| Obra | Antes | Agora | Páginas |
|---|---|---|---|
| Sánchez Cruz 2002 (flambagem) | 20 | **134** (9 partes) | +114 |
| Krause 2009 (treliças espaciais) | 17 | **138** (8 partes) | +121 |
| Rosa 2005 (propriedades dinâmicas) | 17 | **103** (7 partes) | +86 |
| Navarro 2011 (reforço de concreto) | 20 | **138** (8 partes) | +118 |
| Rusinque 2009 (tenacidade) | 14 | **70** (7 partes) | +56 |
| Kravtsova 2011 (torção e flexão) | 17 | **141** (7 partes) | +124 |
| Rodrigues 2004 (cinza de casca de arroz) | 20 | **265** (9 partes) | +245 |

As duas obras de doutorado que já eram integrais seguem como estavam: **Azadeh 2018, 224 páginas** e
**Krause 2015, 201 páginas**.

**São 989 páginas onde havia 125** (as nove somam 1.414 com Azadeh e Krause 2015). Os originais partidos ficam preservados em
`original/`; as fusões ficam em `integral/`, com sha256 próprio e o número de partes no manifesto.

Isso muda o que se pode fazer: **as nove obras de Ghavami são ficháveis por inteiro**, sem a ressalva de
corpo parcial que eu ia registrar. A ressalva morreu — mas ficou registrada, porque a etapa importa:
sem ela, eu teria fichado sete obras por 15 % do texto e chamado isso de leitura completa.

## 2. Murad 2007 não existe — o que existe é Murad 2011, e não é dele

O agregador lista "Murad 2007, *Guadua weberbaueri* do Acre, orientação de Ghavami". Fui atrás. Baixei a
tese **integral, 203 páginas**, do repositório da UFF:

- **Murad, José Roberto de Lima. "Estudo experimental das propriedades físicas, mecânicas e aplicações
  estruturais do bambu *Guadua* spp de Assis Brasil – AC". Doutorado, UFF, 2011.**
- **Orientador: Prof. Orlando Celso Longo (UFF)** — não Ghavami.
- A PUC-Rio aparece na banca (Prof. Júlio Jerônimo Holtz Silva Filho), e é provável que daí venha a
  atribuição errada no agregador.

Está custodiada, mas em **gaveta correlata, não em "orientados por Ghavami"** — e com a relação declarada
no manifesto. Ela vale por si: é doutorado de 203 páginas medindo *Guadua* nativa brasileira do Acre, que é
exatamente o tipo de fonte que falta ao lado colombiano do corpus.

## 3. Moreira & Ghavami 2012: localizado, não obtido

O artigo existe e está identificado com precisão:

> Moreira, L. E.; Ghavami, K. **"Limits States Analysis for Bamboo Pin Connections"**. *Key Engineering
> Materials*, v. 517, p. 3–13, 2012. DOI: 10.4028/www.scientific.net/KEM.517.3

**Não baixei porque é pago** (Trans Tech / Scientific.Net), e as cópias em agregadores estão atrás de
proteção anti-bot. Não vou inventar que custodia o que não custodiei.

Ele importa muito: é a análise de estados limites para **ligações com pinos**, que é o gargalo que a tese
aponta e que o acervo ainda não tem com número. Se você tiver acesso institucional, é essa a referência a
pedir.

## 4. E o corpus da coleção Advances, custodiado de uma vez

Pela regra que você fixou — tudo que se fecha vai para a custódia —, os **98 PDFs** que passaram a peneira
estrutural da coleção já estão em:

`_privado/fontes-documentais/advances-bamboo-science-estrutural-20261202/original/`
**982 páginas, 720 MB, sha256 por arquivo**, com manifesto que diz que a seleção é peneira por palavra, não
leitura.

## 5. Estado da frente

| Bloco | Situação |
|---|---|
| 9 obras orientadas por Ghavami | **integrais, custodiadas, prontas para fichar** |
| Murad 2011 (UFF) | custodiada como correlata, relação declarada |
| Moreira & Ghavami 2012 | identificado, **não obtido** (pago) |
| Advances estrutural (98) | custodiado, aguardando triagem de leitura |
| Estado da arte | **em espera**, como você determinou |

Fichamento começa pelas nove de Ghavami, na ordem em que cada uma fecha lacuna do texto: flambagem,
tenacidade, torção, dinâmica, ligação industrializável, calor, lâminas, concreto e cimento.
