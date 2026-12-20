---
schema: ACERVO_CONFERENCIA_FONTES
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Conferência de fontes adicionais (Drive e BAMBU-SCIENCE) e das 19 capturas do D1 — 18 fichas produzidas, 1 captura sem texto"
frente: TRATAMENTOS-NATURAIS
gaveta: tratamentos-naturais
data_revisao: 2026-12-20
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "medicoes executadas em 2026-12-20 sobre o Drive (rclone) e sobre origin/main do acervo; conferencia humana pendente"
---

# Conferência de fontes adicionais (Drive e BAMBU-SCIENCE) e das 19 capturas do D1

Ordem do soberano (20/12/2026): produzir as fichas da frente `TRATAMENTOS-NATURAIS` e **conferir fontes
adicionais no Drive e na BAMBU-SCIENCE**. Resultado medido: **18 fichas novas** (uma por documento
custodiado) na gaveta `docs/analyses/tratamentos-naturais/`, mais os achados de custódia abaixo.
O diretório privado e o Drive **não foram alterados**.

## 1. As 19 capturas do D1 — conferência de integridade no Drive (2026-12-20)

`rclone hashsum SHA256 gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/tratamentos-naturais-20261218/`

| medida | valor |
|---|---:|
| arquivos no Drive | 21 (19 documentos + `_REGISTRO_AQUISICAO.json` + recibo) |
| objetos com sha256 = registro local | **19 / 19** |
| divergências | 0 |

As 19 capturas são a fonte das 18 fichas (uma, a IN 103/2021, não virou ficha — item 3). Cada ficha leva
`hash_sha256`, `fonte_bytes`, `hash_verificado_em: 2026-12-20`, `fonte_lida`, `fonte_primaria` e `url`.

## 2. Duas achados de custódia (o registro da custódia de 18/12 precisa de errata)

**(a) `hapsari2012-undip.html` não é Hapsari.** O D1 (16/12) citava «Hapsari, Budi e colegas (2012)» para o
artigo indonésico do extrato de neem. O HTML custodiado é da página de **outro artigo**:
**Nurkertamanda, Andreina e Widiani (2012)**, *Pemilihan Parameter Pre Treatment Pada Proses Pengawetan Bambu
Laminasi*, J@ti Undip 6(3):155-160, DOI 10.12777/jati.6.3.155-160 — com os mesmos números (200 g/L por
30 min: 21,55%; 300 g/L efetivo). A ficha foi feita com a autoria lida no HTML; o nome antigo do arquivo
permanece (`hapsari2012-undip.html`), declarado no limite da ficha. O registro de aquisição usa o id
`hapsari2012-undip` — não foi edito (é custódia; correção fica registrada aqui).

**(b) `in103-2021-dou.html` não contém a IN 103/2021.** A URL pedida
(`https://in.gov.br/en/web/dou/-/instrucao-normativa-in-n-103-de-19-de-outubro-de-2021-353322900`) terminou em
`https://www.gov.br/imprensanacional/pt-br` — a página inicial do portal da Imprensa Nacional. A conferência de
conteúdo: 0 ocorrências de «bórico», «103», «preservativo», «A16» e «Instrução»; 2.052 caracteres de texto de
navegação. É **casca, não a norma**. Portanto **não foi ficha** (não há fonte para citar): na foto desta conferência, a IN
103/2021 seguia **não custodiada**. (**Mais tarde em 20/12/2026** ela foi recapturada — ver a atualização ao fim
do item 3 e `CUSTODIA_IN103_20261220.md`; a afirmação do D1 sobre ácido bórico (A16) e bórax (A16.1) passou a ter
arquivo, na ficha da IN.)

## 3. O que ficou fichado e o que não

| tipo | quantidade | documentos |
|---|---:|---|
| ficha-cientifica | 10 | Kaur 2016 (revisão BioResources); Nurkertamanda 2012; Gauss 2021; Colli 2007; Zhang 2026; Sain 2024; Shukla 2023; Khandoker 2024; Silva 2022 (RB Epid); Valentim 2025 (Sci Rep) |
| ficha-academica | 3 | Kaur 2016 (tese IITD, sinopse); Priadi 2010 (IPB); Assis 2025 (tese UFSCar) |
| documento-institucional | 5 | ICFRE 2017; IEMA NT 01/2023; Pesthama about; Bello Bamboo; Life with Bamboo |
| **total fichado** | **18 de 19** | falta **1**: IN 103/2021 (captura sem texto — item 2b) |

Os tipos do quadro são os declarados no front matter de cada ficha; a soma fecha em 18.

**Atualização (mais tarde em 20/12/2026):** a IN 103/2021 foi recapturada em reprodução de terceiro e ganhou
ficha própria — `anvisa-2021-in103-relacao-ingredientes-ativos-preservativos-madeira.md` (`documento-institucional`)
e `CUSTODIA_IN103_20261220.md`. O estado atual da gaveta é **19 fichas** (18 desta leva + a da IN 103): os
números acima são a foto da conferência e valem para as 18 fichas da leva original.

## 4. Fontes adicionais no Drive (outras frentes) — inventário do que existe

O Drive tem outros lotes de tratamento que **não são desta frente** e não foram absorvidos nem fichados aqui:

| pasta no Drive (`00_CUSTODIA_R4/`) | arquivos | bytes | frente declarada |
|---|---:|---:|---|
| `tratamentos-bambu/` | 80 | 165.555.020 | BAMBU-TRATAMENTO (inclui Liese 1986, Kumar 1994 INBAR, IEMA 2023, IBAMA/Tanalith CCA, IPBC, RED Cobre EPA; `2024_REGISTRO_DE_BUSCA_20261213.json`) |
| `tratamentos-bambu-20261208/` | 307 | 619.011.225 | BAMBU-TRATAMENTO (`MANIFESTO.json` — consolidação de 08/12 sobre 19 raízes; `fontes/`) |
| `tratamentos-liese-20261207/` | 10 | 10.863.259 | BAMBU-SCIENCE/BAMBU-ESTRUTURAL (primeiro material do eixo; Liese 1986, 1994, INBAR; MANIFESTO) |
| `boro-20261218/` | 21 | 50.646.999 | (lote do boro) |
| `bambu-science-r1/` | 255 | 1.438.485.104 | BAMBU-SCIENCE (corpus de PDFs) |

Leitura: aqueles lotes **já estão formalmente de outra frente**; nada aqui os reivindica. Se a frente quiser
incorporar algum ao eixo dos tratamentos naturais, é ato de escopo próprio (o `write_scope` desta frente é
`docs/analyses/tratamentos-naturais/**`).

## 5. Fontes adicionais na BAMBU-SCIENCE (docs em `origin/main`)

Varredura em `docs/analyses/bambu-estrutural/` (parte do write_scope da BAMBU-SCIENCE) por fichas sobre
tratamento/preservação. 15 existem e são **fonte adicional de referência, não desta gaveta** — foram listadas
para não duplicar trabalho e para apontar o que ler:

| ficha (arquivo em bambu-estrutural/) | tipo | estado | ano | DOI/identificador |
|---|---|---|---:|---|
| adier-2023-propriedades-tratamento-bambu | ficha-cientifica | em-revisao-documental | 2023 | 10.3390/buildings13102449 |
| costa-2015-tratamento-termico-dendrocalamus | ficha-academica | em-revisao-documental | — | ausente-na-fonte |
| embrapa-2007-extrato-pirolenhoso | documento-institucional | em-revisao-documental | 2007 | Embrapa Clima Temperado, Circular Técnica |
| fabiani-2023-tratamento-chama-macarico-retratado | ficha-cientifica | **retirado-da-publicacao** | 2023 | 10.1016/j.bamboo.2023.100015 |
| gauss-2020-tratamento-preservativo-modificacao-quimica | ficha-academica | em-revisao-documental | 2020 | 10.11606/T.74.2020.tde-12042021-165453 |
| gauss-2023-tratamentos-bambu-palestra | material-didatico-institucional | em-revisao-documental | 2023 | — |
| godoy-junior-2024-pretratamento-alcalino-densificacao | ficha-academica | em-revisao-documental | 2024 | 10.11606/D.74.2024.tde-29072024-092748 |
| inbar-2001-totem-preservacao-seiva | manual-tecnico | em-revisao-documental | 2001 | sem-doi-registrado |
| kaminski-2016-durabilidade-preservacao-bambu | ficha-academica | em-revisao-documental | 2016 | sem-doi-registrado |
| oliveira-2025-tratamentos-termicos-durabilidade | ficha-cientifica | em-revisao-documental | 2025 | 10.1590/s1678-86212025000100797 |
| pimentel-tratamento-bi-oleo-bambu | ficha-cientifica | em-revisao-documental | s.d. | PUC-Rio (relatório) |
| sa-2022-densificacao-dendrocalamus-asper | ficha-academica | em-revisao-documental | 2022 | 10.11606/D.74.2022.tde-27012023-145720 |
| sa-2023-pele-externa-densificado-dendrocalamus | ficha-academica | em-revisao-documental | 2023 | 10.1016/j.bamboo.2023.100041 |
| scharfenberg-2020-dissertacao-bambu-cobre-boro | ficha-cientifica | em-revisao-documental | 2020 | sem-doi-registrado |
| silva-2011-tratamento-pirolenhoso-bambu | ficha-academica | em-revisao-documental | 2011 | Unicamp/FEAGRI, Mestrado |

Também em `docs/analyses/bambu-tratamento/` (frente BAMBU-TRATAMENTO): 74 fichas (55 `ficha-academica`, 6
`ficha-tecnica-de-produto`) — o corpus do tratamento mercadológico e de risco; não é desta frente.

**Nenhuma duplicata com as 18 fichas desta leva** (comparação por título/DOI; os dois blobs não se repetem; a ficha
posterior da IN 103 também não tem duplicata).

## 6. Limites desta conferência

- O Drive foi conferido por hash dos 19 + leitura das listagens; **não** se baixou de volta cada arquivo
  (o round-trip de um PDF foi feito na custódia de 18/12).
- Nos 15 fichas da BAMBU-SCIENCE leu-se só o front matter (tipo, estado, ano, DOI), não o corpo.
- Na foto desta conferência, a IN 103/2021 seguia não custodiada (o arquivo guardado era página de portal); a
  verificação na Imprensa Nacional não foi tentada nesta rodada. **Mais tarde em 20/12/2026** ela foi recapturada
  em reprodução de terceiro e fichada — ver `CUSTODIA_IN103_20261220.md` e a atualização do item 3.
- Nada homologado: as 18 fichas desta leva (e a da IN 103/2021, anexada depois) estão em `em-revisao-documental`.
