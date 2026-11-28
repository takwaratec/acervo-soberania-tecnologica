---
tipo_documental: sintese-critica
titulo: "Consolidação do corpus bambu — fichas, elos e ponteiros medidos em 2026-11-28"
autores: "Curadoria BAMBU-SCIENCE (Hermes)"
ano: 2026
estado_documental: em-revisao-documental
data_revisao: 2026-11-28
responsavel_curadoria: Fabio Takwara
---

# Consolidação do corpus bambu — o que está medido

Este documento existe para a auditoria de consolidação: ele mede **cada** ficha do eixo — não amostra —
e declara o que cada ponteiro faz quando é resolvido. A regra adotada é a única que resiste a auditoria:
**elo não se prova por presença de chave, se prova resolvendo o caminho, lendo o arquivo, refazendo o
sha256 e comparando os bytes.**

## Números

| grupo | fichas | elo resolvido e hash conferido | seção de limites | observação |
|---|---|---|---|---|
| bambu-estrutural | 49 | 49 | 49 | fonte primária custodiada, números conferidos |
| boro/fichas | 22 | 22 | 22 | 17 correções de fidelidade aplicadas |
| cobre/fichas | 12 | 12 | 12 | elo estava dentro de campo de texto (corrigido) |
| boro/fichas-relacionadas | 4 | 3 | 3 | 1 cópia declarada, 3 com elo próprio |
| **total** | **87** | **86** | **86** | |

A única sem elo próprio é a **cópia** de `rusch-2023` em `fichas-relacionadas/`, que declara
`copia_de:` apontando a canônica — cópia não recebe elo, para não fabricar duas fontes onde há uma.

## Três formas de elo falso encontradas nesta frente

1. **Chave dentro de outro campo.** Nas 12 de cobre, `fonte_lida`/`hash_sha256`/`fonte_bytes` estavam
   colados ao fim do texto do campo `nota_de_retificacao` (bloco YAML `>`). `grep` contava 12; o schema
   via 0. Corrigido por quebra de linha, sem refazer hash.
2. **Hash de outra coisa.** Em 7 fichas da estrutural, o `fonte_lida` apontava para a **renderização
   HTML da própria ficha** ("Gerado de ficha-….md") ou para outra ficha candidata. Elo retirado, estado
   `nao-custodiada` até a fonte entrar no acervo.
3. **Hash certo, caminho errado.** Em `oliveira-2025`, o hash era do **PDF do SciELO** e o caminho era o
   HTML da ficha: cada campo provava um objeto diferente.

## Duplicatas e eleições

| obra | cópias | eleição |
|---|---|---|
| Rusch 2023 (CCB, 5 anos) | `boro/fichas/` (8.233 b, com elo) e `boro/fichas-relacionadas/` (6.430 b) | canônica = `fichas/`; a outra é cópia de referência com `copia_de:` |
| Araujo 2025 (ACV) | `bambu-estrutural/`, `boro/fichas/` e duas cópias de PDF no `_privado` | canônica = `bambu-estrutural/`; a de boro mantém elo próprio ao mesmo PDF |
| Ferrarini 2012 | `boro/fichas-relacionadas/` e a canônica em `_privado/fichas/gaveta_preservantes_metalicos/` | ficha de referência recebeu elo e limites |
| Ferrarini 2012 (PDF) | dois PDFs do mesmo artigo: 253.785 b e 233.144 b | não eleita — **aberto** |
| Araujo 2025 (PDF) | três arquivos idênticos no `_privado` | canônico = `fontes-academicas/revisao-89/2025-araujo-et-al-…` |
| Oliveira 2025 (PDF) | dois arquivos idênticos | canônico = `fontes-academicas/2025-ac-tratamentos-termicos-durabilidade/` |

**Duas das sete fontes que eu disse "ausentes" já estavam custodiadas** (Araujo, com duas cópias, e
Oliveira): o que faltava era o ponteiro, não o arquivo. Custodiar sem procurar o que já existe produz
duplicata — e duplicata é o defeito que esta consolidação existe para não ter.

## Inventário

| grupo | ficha | elo | limites | bytes | estado |
|---|---|---|---|---|---|
| bambu-estrutural | `adier-2023-propriedades-tratamento-bambu` | OK | S | 13028 | em-revisao-documental |
| bambu-estrutural | `alves-2025-bambu-engenheirado-clb` | OK | S | 7009 | em-revisao-documental |
| bambu-estrutural | `bjb-2023-antimicrobiano-guadua-amazonia` | OK | S | 17785 | em-revisao-documental |
| bambu-estrutural | `bjb-2023-coleobrocas-bambusa-amazonia-meridional` | OK | S | 14179 | em-revisao-documental |
| bambu-estrutural | `bussinger-2024-bambu-sistemas-estruturais` | OK | S | 16756 | em-revisao-documental |
| bambu-estrutural | `carvalho-2013-florestas-bambu-sudoeste-amazonico` | OK | S | 11817 | em-revisao-documental |
| bambu-estrutural | `cerne-2021-minijardim-clonal-bambusa-vulgaris` | OK | S | 20173 | em-revisao-documental |
| bambu-estrutural | `china-bamboo-connections-review-2019` | OK | S | 6569 | em-revisao-documental |
| bambu-estrutural | `chung-wang-2017-peeling-steam-bamboo` | OK | S | 7751 | em-revisao-documental |
| bambu-estrutural | `cordero-1990-casa-paineis-bambu-argamassa` | OK | S | 5358 | em-revisao-documental |
| bambu-estrutural | `costa-2015-tratamento-termico-dendrocalamus` | OK | S | 10411 | em-revisao-documental |
| bambu-estrutural | `fadrique-2021-fenologia-ciclo-florestas-bambu` | OK | S | 12739 | em-revisao-documental |
| bambu-estrutural | `ferreira-kalliola-ruokolainen-2020-bambu-clima-uso-florestal` | OK | S | 13339 | em-revisao-documental |
| bambu-estrutural | `ficha-acv-bambu-unesp-araujo2025` | OK | S | 11759 | em-revisao-documental |
| bambu-estrutural | `ficha-chen-2015-cu-moso-fitorremediacao` | OK | S | 9411 | em-revisao-documental |
| bambu-estrutural | `ficha-desempenho-sismico-bambu-concreto-puma-2014` | OK | S | 5489 | em-revisao-documental |
| bambu-estrutural | `ficha-efecto-humedad-guadua-gutierrez-2014` | OK | S | 7411 | em-revisao-documental |
| bambu-estrutural | `ficha-effects-heat-treatment-bamboo-scrimber` | OK | S | 7795 | em-revisao-documental |
| bambu-estrutural | `ficha-heat-treatment-pdms-bamboo` | OK | S | 15254 | homologado-documentalmente |
| bambu-estrutural | `ficha-high-temperature-saturated-steam-moso-bamboo` | OK | S | 7329 | em-revisao-documental |
| bambu-estrutural | `ficha-liu-2015-pb-moso-fitorremediacao` | OK | S | 7978 | em-revisao-documental |
| bambu-estrutural | `ficha-rocket-stove-cfd` | OK | S | 6614 | em-revisao-documental |
| bambu-estrutural | `gauss-2020-tratamento-preservativo-modificacao-quimica` | OK | S | 5815 | em-revisao-documental |
| bambu-estrutural | `godoy-junior-2024-pretratamento-alcalino-densificacao` | OK | S | 22720 | em-revisao-documental |
| bambu-estrutural | `laroque-2022-liquido-pirolenhoso-pinus` | OK | S | 3214 | em-revisao-documental |
| bambu-estrutural | `lima-2019-bambus-nativos-cadeia-conservacao` | OK | S | 5989 | em-revisao-documental |
| bambu-estrutural | `marcal-2018-normas-internacionais-bambu` | OK | S | 10689 | em-revisao-documental |
| bambu-estrutural | `martins-2017-licor-pirolenhoso-antifungico` | OK | S | 3138 | em-revisao-documental |
| bambu-estrutural | `martins-2021-industrializacao-bambu-laminado` | OK | S | 6977 | em-revisao-documental |
| bambu-estrutural | `mendonca-2018-substituicao-cimento-cinzas-bambu` | OK | S | 5343 | em-revisao-documental |
| bambu-estrutural | `miranda-silva-2020-floracao-regeneracao-taboca-gigante` | OK | S | 12096 | em-revisao-documental |
| bambu-estrutural | `neotropical-bamboo-review-2024` | OK | S | 6966 | em-revisao-documental |
| bambu-estrutural | `oliveira-2025-tratamentos-termicos-durabilidade` | OK | S | 17563 | em-revisao-documental |
| bambu-estrutural | `pena-2013-coleopteros-banisteriopsis` | OK | S | 3351 | em-revisao-documental |
| bambu-estrutural | `pereira-2012-projeto-bambu` | OK | S | 4774 | em-revisao-documental |
| bambu-estrutural | `pimentel-tratamento-bi-oleo-bambu` | OK | S | 3246 | em-revisao-documental |
| bambu-estrutural | `reghin-2018-bambu-laminado-colado` | OK | S | 3920 | em-revisao-documental |
| bambu-estrutural | `resenha-beraldo-bambu-pirolenhoso` | OK | S | 7757 | em-revisao-documental |
| bambu-estrutural | `rmat-2024-bioconcreto-particulas-bambu` | OK | S | 19157 | em-revisao-documental |
| bambu-estrutural | `ruggiero-2021-estruturas-reticuladas-bambu-laminado` | OK | S | 5964 | em-revisao-documental |
| bambu-estrutural | `rusch-2019-paineis-bambu-laminado` | OK | S | 3597 | em-revisao-documental |
| bambu-estrutural | `sa-2022-densificacao-dendrocalamus-asper` | OK | S | 17786 | em-revisao-documental |
| bambu-estrutural | `santos-2020-composito-bambu-residuos-industriais` | OK | S | 18494 | em-revisao-documental |
| bambu-estrutural | `santos-2023-polpa-celulosica-bambu` | OK | S | 21280 | em-revisao-documental |
| bambu-estrutural | `santos-2024-poetica-narrativa-tectonica-bambu` | OK | S | 18398 | em-revisao-documental |
| bambu-estrutural | `silva-2011-tratamento-pirolenhoso-bambu` | OK | S | 3773 | em-revisao-documental |
| bambu-estrutural | `silveira-2015-controle-dinoderus` | OK | S | 3853 | em-revisao-documental |
| bambu-estrutural | `tarverdi-2024-paineis-bambu-achatado-colado` | OK | S | 7643 | em-revisao-documental |
| bambu-estrutural | `van-doninck-2020-ciclos-floracao-landsat` | OK | S | 17774 | em-revisao-documental |
| boro/fichas | `aga-khan-2010-green-school-manutencao` | OK | S | 6212 | em-revisao-documental |
| boro/fichas | `anvisa-2006-agua-boricada-3` | OK | S | 5552 | em-revisao-documental |
| boro/fichas | `araujo-2025-acv-bambu-acre-93-hct` | OK | S | 8788 | em-revisao-documental |
| boro/fichas | `atsdr-2026-boro-perfil-toxicologico` | OK | S | 6749 | em-revisao-documental |
| boro/fichas | `ema-2021-boro-excipientes-pde` | OK | S | 5575 | em-revisao-documental |
| boro/fichas | `hongkong-2025-andaime-bambu-nao-tratado` | OK | S | 6858 | em-revisao-documental |
| boro/fichas | `inbar-2019-bambu-economia-circular` | OK | S | 5856 | em-revisao-documental |
| boro/fichas | `kaminski-2016-durabilidade-bambu-tabela` | OK | S | 6764 | em-revisao-documental |
| boro/fichas | `lei-12305-2010-pnrs-residuo-bambu` | OK | S | 5497 | em-revisao-documental |
| boro/fichas | `lei-12484-2011-pnmcb-bambu-sem-residuo` | OK | S | 5843 | em-revisao-documental |
| boro/fichas | `liese-preservacao-bambu-em-servico` | OK | S | 6192 | em-revisao-documental |
| boro/fichas | `liu-2023-bambu-acido-borico-borax` | OK | S | 6857 | em-revisao-documental |
| boro/fichas | `mee-2023-inspecao-qaidam-salares-china` | OK | S | 5657 | em-revisao-documental |
| boro/fichas | `nih-ods-2026-boro-suplemento` | OK | S | 5605 | em-revisao-documental |
| boro/fichas | `niosh-2026-boratos-limites-forma` | OK | S | 6148 | em-revisao-documental |
| boro/fichas | `niosh-mheta-80-109-borax-boron-california-1983` | OK | S | 5412 | em-revisao-documental |
| boro/fichas | `rusch-2023-ccb-bambu-5-anos-campo` | OK | S | 8233 | em-revisao-documental |
| boro/fichas | `turker-2016-kirka-arsenio-efluente-mina` | OK | S | 5705 | em-revisao-documental |
| boro/fichas | `ue-2023-clp-repr-1b-h360fd` | OK | S | 5153 | em-revisao-documental |
| boro/fichas | `usgs-2026-boro-commodity-summary` | OK | S | 6286 | em-revisao-documental |
| boro/fichas | `who-2009-boro-agua-consumo` | OK | S | 7124 | em-revisao-documental |
| boro/fichas | `who-2022-boro-ficha-quimica` | OK | S | 5553 | em-revisao-documental |
| boro/fichas-relacionadas | `australia-victoria-2026-descarte-madeira-tratada` | OK | S | 5184 | em-revisao-documental |
| boro/fichas-relacionadas | `china-2021-gbt40245-residuo-madeira-preservada` | OK | S | 5511 | em-revisao-documental |
| boro/fichas-relacionadas | `ferrarini-2012-residuo-cca-boro-fluor-nbr10004` | OK | S | 6464 | em-revisao-documental |
| boro/fichas-relacionadas | `rusch-2023-ccb-bambu-5-anos-campo` | cópia declarada | N | 6430 | em-revisao-documental |
| cobre/fichas | `ficha-abpm-fg4mad-destinacao-residuo-madeira-tratada` | OK | S | 6386 | em-revisao-documental |
| cobre/fichas | `ficha-blog-tsc-como-tratar-bambu` | OK | S | 7157 | em-revisao-documental |
| cobre/fichas | `ficha-embrapa-cot110-tratamento-madeira-propriedade-rural` | OK | S | 9737 | em-revisao-documental |
| cobre/fichas | `ficha-espaconaturalmente-bambu` | OK | S | 5723 | em-revisao-documental |
| cobre/fichas | `ficha-iema-es-nt01-2023-preservacao-madeira` | OK | S | 8494 | em-revisao-documental |
| cobre/fichas | `ficha-in05-92-ibama-destinacao-final-residuos` | OK | S | 8601 | em-revisao-documental |
| cobre/fichas | `ficha-nmba-2006-preservation-of-bamboo-manual` | OK | S | 9117 | em-revisao-documental |
| cobre/fichas | `ficha-pi292-89-registro-preservativos-madeira` | OK | S | 8513 | em-revisao-documental |
| cobre/fichas | `ficha-pn151-97-ibama-risco-ambiental` | OK | S | 6178 | em-revisao-documental |
| cobre/fichas | `ficha-scharfenberg-2020-bambu-cb-fitotoxicidade` | OK | S | 8317 | em-revisao-documental |
| cobre/fichas | `ficha-ufmg-mom-tratamento-com-borax` | OK | S | 5794 | em-revisao-documental |
| cobre/fichas | `ficha-ufsm-2025-cca-moiroes-contaminacao-solo` | OK | S | 7117 | em-revisao-documental |

## Aberto

- **Ferrarini 2012:** dois PDFs do mesmo artigo com bytes diferentes (253.785 × 233.144), ambos de 5
  páginas. Falta eleger a cópia canônica.
- **Tarverdi:** divergência interna da fonte (7,015 × 7,15).
- **Guadua 2014:** "10 colmos" (total × por região).
- **Sá 2022:** §7 contradiz a §8.
- **Laroque 2022:** *Pinus elliottii* — fora do eixo bambu.
- **Custódia externa:** `drive:` em `invalid_grant`; nada deste corpus foi para
  `TakwaraTec_Acervo/00_CUSTODIA_R4/`.
