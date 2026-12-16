---
tipo_documental: estado-da-arte
estado_documental: em-revisao-documental
titulo: "Patentes de bambu no INPI: a base aberta responde a porta P1"
data_revisao: 2026-12-16
responsavel_curadoria: Fabio F. Resck
gaveta: mercado-e-atores
frente: BAMBU-POLITICA
gate_do_roteiro: "P1, propriedade intelectual: há depositante brasileiro em bambu no INPI, e a China abriu as patentes?"
publico_alvo: "leitor brasileiro; tomadores de decisão na regulamentação da Lei 12.484/2011"
declaracao_ia: "produção assistida por inteligência artificial, com leitura de base oficial e conferência por script"
---

# Patentes de bambu no INPI: a base aberta responde a porta P1

A porta P1 do roteiro ficou parada porque a busca do pePI derrubava a sessão (6 detalhes lidos de 110).
O caminho certo, como o próprio roteiro apontou, era a base aberta de patentes do INPI. Foi percorrido: os
arquivos de patentes do portal **dadosabertos.inpi.gov.br** (extração de 12/12/2026, 5 arquivos, 1,6 GB)
foram baixados, e o universo inteiro foi lido por script.

## 1. O universo

**909.783 pedidos** no arquivo de conteúdo. Com **"bambu" ou "bamboo" no título**: **91 processos**.

E, ao contrário da coleta anterior, **o depositante de todos os 91 foi lido** (arquivo de depositantes, por
número do pedido), e o **andamento de cada um** (arquivo de despachos: 16.1 é concessão; 9.1 é deferimento;
11.x é arquivamento).

## 2. Quem depositou

| país do depositante | processos | concessões (despacho 16.1) |
|---|---|---|
| **Brasil** | **76** | **21** |
| Estados Unidos | 6 | 1 |
| China | 3 | 2 |
| Alemanha | 2 | 0 |
| Bélgica | 1 | 1 |
| França | 1 | 1 |
| Índia | 1 | 1 |
| Suécia | 1 | 0 |
| **Total** | **91** | **27** |

Os quatro registros sem país informado no arquivo de depositantes (PI8001360, PI8001361, PI8001362 e
PI8700500) foram contados no Brasil: os números são de série PI com o formato brasileiro (80/87), os
depositantes são nacionais (Inst. de Tecnologia de Alimento, Inst. Agronômico, Paulo Eduardo Figueiredo e
Silva). O derivado os marca `BR*`.

**15 processos do total têm número PCT** (entrada nacional de pedido internacional), e **todos os 15 são de depositante estrangeiro**; nenhum processo de depositante brasileiro tem PCT.

**Os depositantes brasileiros por tipo** (regra: depositante cujo nome contém UNIVERSIDADE, FACULDADE ou
INST): 23 processos de **universidades e faculdades** (UFMG, UFSJ, UEL, Unicamp, Unesp, UFPA, Faculdades
Católicas, UFAL, ITAL) e 53 de pessoas físicas ou privados,
com empresas raras: Companhia Indústrias Brasileiras Portela (3 pedidos, 1983-1992), Westrock (1, 2023),
Knorr (1, 2007).

## 3. A base, década por década

| década do depósito | processos | concessões |
|---|---|---|
| 1980 | 7 | 2 |
| 1990 | 13 | 7 |
| 2000 | 19 | 3 |
| 2010 | 30 | 12 |
| 2020 (até 2024) | 22 | 3 |

A concentração recente é real: **9 pedidos em 2024**, 5 em 2023, 22 desde 2020. Mas as **concessões
recentes são raras**, só 3 desde 2020, o que é o tempo de exame.

## 4. A tese da abertura chinesa

A articulação política se apoia na afirmação de que "a China abriu as patentes". A base aberta diz o que
diz:

- **3 processos com depositante chinês** no INPI (2 de **YE, LING**, 1 de **YI ZHANG**), todos via PCT:
  galeria de tubulação de compósito de bambu, tubo de pressão de compósito de areia e bambu, e
  "método de produção limpo para fibras de bambu". **2 deles concedidos** (16.1).
- **6 concessões estrangeiras** no total (Bélgica, França, Estados Unidos, Índia e os 2 chineses).
- **27 concessões, 21 brasileiras.**

Isso **não confirma** a existência de uma política chinesa de abertura: prova que **há 3 pedidos chineses
depositados no Brasil, 2 concedidos**, e que a maioria absoluta da base é brasileira. O argumento de que "a
China patenteia bambu em massa" não se sustenta nos dados do INPI.

## 5. O que o dado ainda não diz

- **Quem são os 91 pelo depósito internacional**: o arquivo cobre o INPI; não mostra o pedido equivalente
  na China (CNIPA) nem no escritório europeu.
- **A CIP (classificação) agregada** foi baixada (seção B, madeira e papel, concentra 161 dos 404 símbolos),
  mas não foi analisada por subclasse.
- **Validade atual**: a concessão é do despacho 16.1; a manutenção (anuidades) não foi conferida.
- **O que a coleta anterior chamava de "nacionalidade não lida" agora está resolvido pelo país do depositante**;
  o campo é país, não nacionalidade de pessoa física.

## 6. Como isto se liga ao decreto

O decreto não precisa inventar o argumento da cooperação: **o INPI já tem 91 processos com bambu no
título**, 76 deles brasileiros, 27 concedidos, e 3 chineses (2 concedidos). O terreno nacional é
universitário e informal; a patente é rara. Um regulamento que trate de transferência de tecnologia ou de
incentivo a patenteamento deveria olhar para esses 91 e não para a tese de "China abriu as patentes".

---

**Fontes custodiadas** (sha256 em `REGISTRO_CUSTODIA_P1.json`, no acervo privado):
INPI Dados Abertos, portal `dadosabertos.inpi.gov.br`, arquivos `PATENTES_CONTEUDO.csv`,
`PATENTES_DADOS_BIBLIOGRAFICOS.csv`, `PATENTES_DEPOSITANTES.csv`, `PATENTES_DESPACHOS.csv`,
`PATENTES_CLASSIFICACAO_IPC.csv`; e o derivado `P1_PATENTES_BAMBU_TITULO.json` (91 processos).
