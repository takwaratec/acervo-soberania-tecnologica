---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
responsavel_curadoria: MTCC-MEMORIA-AUTORAL
titulo: Estados epistêmicos por unidade documental — permite e não permite, acesso declarado
data: 2026-12-10
frente: MTCC-MEMORIA-AUTORAL
---

# Estados epistêmicos por unidade documental

**Frente:** MTCC-MEMORIA-AUTORAL · **Data:** 10 de dezembro de 2026
**Medido em:** `4f8515cef823bc5e44b24b6e86998d02e8c46029`
**Critérios da frente que este instrumento atende:** 5 (limites de acesso nomeados, com o comando tentado) e 7 (classificação epistêmica por unidade, com o que permite e o que não permite em campos distintos).

**Fonte dos dados desta página:** `ESTADOS_EPISTEMICOS.json`, na mesma pasta. A tabela do §3 e todos os números dos §§2 e 5 são **gerados do JSON**, não digitados.

---

## 1. Os cinco estados de acesso

| Estado | O que significa |
|---|---|
| `LIDO_INTEGRAL` | texto lido por inteiro; os campos permite e nao_permite derivam do que o documento diz |
| `LIDO_PARCIAL` | lido em parte, com a parte lida declarada em nota; o que ficou de fora não sustenta nada |
| `NAO_LIDO` | existe e foi localizado, mas não foi lido; sustenta nada |
| `NAO_OBTIDO` | procurado e não localizado; sustenta nada |
| `NAO_VERIFICAVEL` | existe, mas o acesso está barrado por decisão ou por bloqueio; sustenta nada |

**A regra, e é a razão de existir deste documento:** `NAO_LIDO`, `NAO_OBTIDO` e `NAO_VERIFICAVEL` **nunca contam como PASS**, e nenhum deles pode ser citado como se fosse fonte. Hoje são **17 de 58 unidades** nessa condição.

## 2. Os dez tipos documentais, e quantas unidades há em cada

| Tipo | Unidades |
|---|---|
| `registro_historico` | 17 |
| `documento_institucional` | 24 |
| `experiencia_empirica_autoral` | 6 |
| `prototipo` | 0 |
| `resultado_experimental` | 1 |
| `pesquisa_academica_colaborativa` | 2 |
| `sintese_curatorial` | 6 |
| `hipotese_autoral` | 1 |
| `memorial_tecnologico` | 1 |
| `advocacy` | 0 |

**Tipos sem nenhuma unidade, e isso é informação:** `prototipo`, `advocacy`.

- `prototipo` — o equipamento **existe como objeto físico**, mas não como documento. O que o corpus tem são os relatórios mensais que o descrevem em construção (U23, U24). Classificar um relatório como protótipo seria dar ao documento o estatuto do objeto.
- `advocacy` — nenhuma peça do corpus é peça de advocacy. O formulário de prêmio (U04) é candidatura, e candidatura não é advocacy.
- `sintese_curatorial` **tem 6 unidades**, e a distinção importa: são as sínteses **pré-existentes no repositório** (anais, cadernos, matrizes de outros eixos), que são corpus porque foram escritas antes desta frente e dizem coisas que as fichas precisam respeitar. As fichas 00–05 desta frente **não** entram como unidades — são o instrumento que lê, e misturar as duas coisas inflaria a contagem e apagaria a diferença entre fonte e leitura.

## 3. Panorama das unidades

| # | Unidade | Tipo | Estado | Registrado em |
|---|---|---|---|---|
| U01 | Inventário CEFET-MG — 767 arquivos em custódia | `registro_historico` | **LIDO_PARCIAL** | 00 §1, §2, §6 |
| U02 | Declaração institucional do IFB — 11/05/2022, assinada no SUAP | `documento_institucional` | **LIDO_INTEGRAL** | 00 §2.1 |
| U03 | Projeto de Proteção da Propriedade Intelectual — 31/10/2023 | `documento_institucional` | **LIDO_INTEGRAL** | 00 §2.2 |
| U04 | Formulário Nature Awards / The Spinoff Prize — 7 e 12/12/2023 | `documento_institucional` | **LIDO_INTEGRAL** | 00 §2.3; 01 §2 |
| U05 | Proposta à incubadora Nascente CEFET-MG — fevereiro/2023 | `documento_institucional` | **LIDO_INTEGRAL** | 00 §2.4 |
| U06 | Comprovante de pagamento à incubadora — 02/02/2024 (GRU R$ … | `registro_historico` | **LIDO_INTEGRAL** | 00 §2.5 |
| U07 | 'Ensaios Destrutivos – 162' — impressão da página do labora… | `registro_historico` | **LIDO_INTEGRAL** | 00 §2.6 |
| U08 | Contrato de incubação Nascente | `documento_institucional` | **NAO_OBTIDO** | 00 §2.5, §4 |
| U09 | Laudo de ensaio destrutivo do bambu tratado | `resultado_experimental` | **NAO_OBTIDO** | 00 §3 (contradição 2); 01 §9 |
| U10 | Financeiro contábil do investimento declarado (~US$ 150 mil) | `registro_historico` | **NAO_VERIFICAVEL** | 00 §3 (contradição 4) |
| U11 | Peça programática São Thomé das Letras, 2023 (65 registros) | `documento_institucional` | **LIDO_INTEGRAL** | 01 §4 |
| U12 | Certificação CEFET-MG prevista para 2025 | `documento_institucional` | **NAO_OBTIDO** | 01 §9 |
| U13 | Material didático previsto — manuais e cartilhas | `memorial_tecnologico` | **NAO_OBTIDO** | 01 §9 |
| U14 | Carga horária e grade curricular do curso | `documento_institucional` | **NAO_OBTIDO** | 01 §9 |
| U15 | Canal 1 — 15 vídeos catalogados, arquivos custodiados | `registro_historico` | **LIDO_INTEGRAL** | 02 §2, §7 |
| U16 | Canal 'Fabio Resck' — 10 vídeos | `registro_historico` | **LIDO_PARCIAL** | 02 §7 |
| U17 | Canal @fabiotakwara693 — 8 na página, 9 no feed | `registro_historico` | **LIDO_PARCIAL** | 02 §7 |
| U18 | Vídeo de 2013 com a geração vegetal (espuma expansiva + res… | `registro_historico` | **NAO_OBTIDO** | 02 §3.2, §6 |
| U19 | Vídeo do domo de 2018 | `registro_historico` | **NAO_OBTIDO** | 02 §3.4, §6 |
| U20 | Depoimento do autor — 05/12/2026 (áudio transcrito) | `experiencia_empirica_autoral` | **LIDO_INTEGRAL** | 02 §3; 00 §3 |
| U21 | Cúpula de 2012 — Jacarepaguá, Rio de Janeiro, na Rio+20 | `experiencia_empirica_autoral` | **NAO_OBTIDO** | 02 §6 |
| U22 | Projeto submetido ao Edital 41/RIFB — 16/11/2018 | `documento_institucional` | **LIDO_INTEGRAL** | 03 §2 (A) |
| U23 | Relatório mensal LaPeCFaS — outubro/2018 | `registro_historico` | **LIDO_INTEGRAL** | 03 §3 (B) |
| U24 | Relatório mensal LaPeCFaS — novembro/2018 | `registro_historico` | **LIDO_INTEGRAL** | 03 §3 (C) |
| U25 | Ementa do curso PEAC 60224 — dezembro/2018 | `documento_institucional` | **LIDO_INTEGRAL** | 03 §2 (D), §6 |
| U26 | Relatório de atividades — Mutirão do Bem Viver, dez/2018–ja… | `registro_historico` | **LIDO_PARCIAL** | 03 §2 (E) |
| U27 | Relatório IFB — abril a maio de 2019 (22 MB) | `registro_historico` | **LIDO_PARCIAL** | 03 §2 (F) |
| U28 | Relatório técnico final do PRO-GRUPOS — 11/05/2021 (ANEXO V… | `documento_institucional` | **LIDO_INTEGRAL** | 03 §2 (G), §4, §5 |
| U29 | 'Relatório Final (PIBITI CNPq)' — mesma peça com capa de 20… | `documento_institucional` | **LIDO_PARCIAL** | 03 §2 (H), §4 |
| U30 | Versão curta da capa PIBITI — 'Relatorio Final Dinailza-Fab… | `documento_institucional` | **LIDO_PARCIAL** | 03 §2 (I) |
| U31 | Carta de ofício Barone Lab — ensaios destrutivos em PU vege… | `documento_institucional` | **NAO_LIDO** | 03 §2 (J), §7 |
| U32 | Contrato ou termo de cooperação UnB × IFB | `documento_institucional` | **NAO_OBTIDO** | 03 §7 |
| U33 | Relatórios LaPeCFaS posteriores a maio/2019 | `registro_historico` | **NAO_OBTIDO** | 03 §7 |
| U34 | Termo de vínculo, bolsa ou designação do autor na UnB | `documento_institucional` | **NAO_OBTIDO** | 03 §6, §7 |
| U35 | Trabalhos de terceiros orientados sem coautoria — Melo (XI … | `pesquisa_academica_colaborativa` | **NAO_LIDO** | 03 §7 |
| U36 | 'Roteiro de Ensaios Validação TTR' — plano de validação lab… | `hipotese_autoral` | **LIDO_PARCIAL** | NENHUMA das fichas 00–03 |
| U37 | Anais da pesquisa 2018–2024 — 'anais-da-pesquisa-2018-2024.md' | `sintese_curatorial` | **LIDO_PARCIAL** | NENHUMA das fichas 00–04 |
| U38 | Caderno 04 — protótipo, conformidade, normas e ensaios | `sintese_curatorial` | **LIDO_INTEGRAL** | NENHUMA das fichas 00–04 |
| U39 | '00-matriz-rastreabilidade-evidencia-agenda-autoral.md' — m… | `sintese_curatorial` | **LIDO_PARCIAL** | NENHUMA das fichas 00–04 |
| U40 | '03_MATRIZ_POR_EIXO.md' — catálogo BAMBUSC | `sintese_curatorial` | **NAO_LIDO** | NENHUMA das fichas 00–04 |
| U41 | 'matriz-entidades-relacoes-r1.md' — governança | `sintese_curatorial` | **NAO_LIDO** | NENHUMA das fichas 00–04 |
| U42 | 'index.md' — índice de visao-do-autor | `sintese_curatorial` | **LIDO_PARCIAL** | NENHUMA das fichas 00–04 |
| U43 | Declaração do autor de 10/12/2026 — correção das identidades | `experiencia_empirica_autoral` | **LIDO_INTEGRAL** | NENHUMA das fichas 00–05 (esta unidade nasce com a declaração) |
| U44 | PIBIT UniCEUB (2020–2021) — Painel Acústico de Baixo Custo … | `pesquisa_academica_colaborativa` | **LIDO_PARCIAL** | 00 §?; 03 §7 (citado sem nome da orientadora) |
| U45 | Cartaz da oficina de 28/04 a 1º/05/2018 — FUP/UnB, realizaç… | `registro_historico` | **LIDO_INTEGRAL** | 2026-12-16 (a partir de documento local; sem hash calculado nesta rodada e fora de contagem anterior) |
| U46 | Depoimento do autor — 16/12/2026 (áudio transcrito) | `experiencia_empirica_autoral` | **LIDO_INTEGRAL** | 2026-12-16 |
| U47 | Proposta de Ação de Extensão SIEX 60015 — UnB/DEX, 26 a 30/… | `documento_institucional` | **LIDO_PARCIAL** | 2026-12-16 |
| U48 | Proposta ao Edital CFDD — 15/10/2018, UnB (arquivo `06a- OU… | `documento_institucional` | **LIDO_INTEGRAL** | 2026-12-16 |
| U49 | Resolução CFDD nº 33, de 04/12/2018 — resultado do primeiro… | `documento_institucional` | **LIDO_INTEGRAL** | 2026-12-16 |
| U50 | Comprovante de deferimento da proposta do CFDD (ata do CFDD… | `documento_institucional` | **NAO_OBTIDO** | 2026-12-16 |
| U51 | Relatório Final de Coordenador de PEAC — PEAC 60224 (SIEX 6… | `documento_institucional` | **LIDO_INTEGRAL** | 2026-12-16 (transcrição local; original `12 - AGO-19 Relatorio final (PEAC 60224)Educacao e Trabalho.docx`) |
| U52 | Relatório de Atividades LaPeCFaS — julho, agosto e setembro… | `documento_institucional` | **LIDO_INTEGRAL** | 2026-12-16 (transcrição local) |
| U53 | Relatório de Atividades LaPeCFaS — dezembro de 2018 a janei… | `documento_institucional` | **LIDO_PARCIAL** | 2026-12-16 (transcrição local) |
| U54 | Relatório do Curso de Capacitação Básica do Manuseio do Bam… | `documento_institucional` | **LIDO_PARCIAL** | 2026-12-16 (transcrição local) |
| U55 | Nota de abertura do curso e proposta SIEX 60015 — de 106 in… | `registro_historico` | **LIDO_PARCIAL** | 2026-12-16 |
| U56 | Depoimento do autor — 17/12/2026: as quatro geodesicas têm … | `experiencia_empirica_autoral` | **LIDO_INTEGRAL** | 2026-12-17 (áudio transcrito) |
| U57 | Depoimento do autor — 17/12/2026: a cúpula do Rio de Janeir… | `experiencia_empirica_autoral` | **LIDO_INTEGRAL** | 2026-12-17 (áudio transcrito) |
| U58 | Aldeia Maracanã em 2012 — contexto verificado: casarão do D… | `registro_historico` | **LIDO_PARCIAL** | 2026-12-17 (web aberta; 8 URLs, títulos e descrições) |

Totais por estado: LIDO_INTEGRAL **24** · LIDO_PARCIAL **17** · NAO_LIDO **4** · NAO_OBTIDO **12** · NAO_VERIFICAVEL **1** — soma **58**.

## 4. Ficha por unidade

Cada unidade traz, em campos separados, **o que permite** e **o que não permite** afirmar. Nenhum item de `permite` vale para outro documento: a permissão é da unidade, não do corpus.

### U01 — Inventário CEFET-MG — 767 arquivos em custódia

**Tipo:** `registro_historico` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** 00 §1, §2, §6

- **Permite afirmar:** que 767 arquivos foram recuperados e custodiados, com contagem por pasta
- **Permite afirmar:** que seis deles mudam o que se pode afirmar sobre o período 2018–2024
- **Não permite:** o conteúdo dos 761 restantes
- **Não permite:** agrupamento por atividade (pendente do Lote 2)
- **Nota:** a contagem por pasta está medida; o agrupamento por atividade não foi feito

### U02 — Declaração institucional do IFB — 11/05/2022, assinada no SUAP

**Tipo:** `documento_institucional` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 00 §2.1

- **Permite afirmar:** participação documentada em projeto de pesquisa e extensão do IFB entre 2018 e 2021, com coordenação de bolsistas e prestação de contas aprovada
- **Permite afirmar:** o nome exato do projeto
- **Não permite:** vínculo empregatício
- **Não permite:** bolsa própria
- **Não permite:** coordenação formal do projeto — a declaração atribui participação
- **Não permite:** resultados técnicos obtidos

### U03 — Projeto de Proteção da Propriedade Intelectual — 31/10/2023

**Tipo:** `documento_institucional` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 00 §2.2

- **Permite afirmar:** que em 31/10/2023 existia projeto de proteção, com escopo e estratégia definidos
- **Não permite:** depósito, exame ou concessão de patente — não há número de pedido, protocolo ou comprovante no corpus

### U04 — Formulário Nature Awards / The Spinoff Prize — 7 e 12/12/2023

**Tipo:** `documento_institucional` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 00 §2.3; 01 §2

- **Permite afirmar:** o que foi submetido em dezembro de 2023, com data e conteúdo preservados
- **Permite afirmar:** a formulação intelectual daquele momento, inclusive a expressão 'our patented pressurized vapor infusion system'
- **Não permite:** patente — a palavra é do formulário, não há lastro documental
- **Não permite:** validação científica concluída
- **Não permite:** que o equipamento fosse pressurizado: o termo 'pressuriz' não ocorre em nenhuma das nove peças do corpus institucional

### U05 — Proposta à incubadora Nascente CEFET-MG — fevereiro/2023

**Tipo:** `documento_institucional` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 00 §2.4

- **Permite afirmar:** o conteúdo da proposta de incubação
- **Permite afirmar:** que houve leitura crítica externa nomeada antes do envio
- **Não permite:** ingresso formal na incubadora

### U06 — Comprovante de pagamento à incubadora — 02/02/2024 (GRU R$ 180,00)

**Tipo:** `registro_historico` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 00 §2.5

- **Permite afirmar:** que houve pagamento de taxa do programa de incubação em fevereiro de 2024 — indício material de ingresso efetivo
- **Não permite:** contrato assinado, prazo, obrigações ou contrapartidas

### U07 — 'Ensaios Destrutivos – 162' — impressão da página do laboratório, 17/04/2023

**Tipo:** `registro_historico` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 00 §2.6

- **Permite afirmar:** que o laboratório foi identificado e suas condições de acesso conhecidas em abril de 2023
- **Permite afirmar:** que a própria página declara limitação para emissão de laudos, por falta de calibração
- **Não permite:** que qualquer ensaio de bambu tenha sido executado ali

### U08 — Contrato de incubação Nascente

**Tipo:** `documento_institucional` · **Estado:** `NAO_OBTIDO` · **Registrado em:** 00 §2.5, §4

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** ingresso formal, prazo, obrigações ou contrapartidas
- **Tentativa:** busca por nome de arquivo em ~/Documents até profundidade 4
- **Comando registrado:** `find ~/Documents -maxdepth 4 -iname "*contrat*" -o -maxdepth 4 -iname "*nascente*" -o -maxdepth 4 -iname "*incuba*"`
- **Nota:** 45 linhas retornadas, todas de outros assuntos (honorários, bolsista, Obsidian); nenhuma do programa Nascente

### U09 — Laudo de ensaio destrutivo do bambu tratado

**Tipo:** `resultado_experimental` · **Estado:** `NAO_OBTIDO` · **Registrado em:** 00 §3 (contradição 2); 01 §9

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** desempenho mecânico, durabilidade ou qualquer medição do bambu tratado
- **Tentativa:** busca por nome de arquivo em ~/Documents até profundidade 4
- **Comando registrado:** `find ~/Documents -maxdepth 4 \( -iname "*laudo*" -o -iname "*ensaio*" \)`
- **Nota:** 29 linhas: normas e notas de Obsidian, um laudo de ultrassom de outro assunto; nenhum laudo de bambu

### U10 — Financeiro contábil do investimento declarado (~US$ 150 mil)

**Tipo:** `registro_historico` · **Estado:** `NAO_VERIFICAVEL` · **Registrado em:** 00 §3 (contradição 4)

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** o valor investido — é declaração autoral, não auditada
- **Tentativa:** não tentada: o financeiro da empresa ficou fora do corpus por decisão do autor
- **Comando registrado:** `NAO_TENTADO_POR_DECISAO`
- **Nota:** acesso barrado por decisão, não por falha técnica — é a definição de NAO_VERIFICAVEL nesta frente

### U11 — Peça programática São Thomé das Letras, 2023 (65 registros)

**Tipo:** `documento_institucional` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 01 §4

- **Permite afirmar:** o desenho de um programa de ensino, com duração de maio a outubro de 2023, módulos e plano operacional
- **Permite afirmar:** que a origem era datada pelo autor em 2011
- **Não permite:** programa executado
- **Não permite:** carga horária validada

### U12 — Certificação CEFET-MG prevista para 2025

**Tipo:** `documento_institucional` · **Estado:** `NAO_OBTIDO` · **Registrado em:** 01 §9

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** se a certificação foi obtida ou não
- **Tentativa:** nenhuma peça de certificação localizada no corpus de 767 arquivos e nas pastas de trabalho
- **Comando registrado:** `NAO_REGISTRADO`

### U13 — Material didático previsto — manuais e cartilhas

**Tipo:** `memorial_tecnologico` · **Estado:** `NAO_OBTIDO` · **Registrado em:** 01 §9

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** que exista material didático pronto — está previsto na proposta, não localizado como artefato
- **Tentativa:** busca por nome de arquivo em ~/Documents até profundidade 4
- **Comando registrado:** `find ~/Documents -maxdepth 4 \( -iname "*cartilha*" -o -iname "*manual*" \)`
- **Nota:** 96 linhas: cartilhas de outros projetos (Soberania das Águas, R3); nenhuma de ensino do bambu

### U14 — Carga horária e grade curricular do curso

**Tipo:** `documento_institucional` · **Estado:** `NAO_OBTIDO` · **Registrado em:** 01 §9

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** currículo formal — o que existe é conteúdo programático em prosa
- **Tentativa:** leitura integral dos 65 registros da proposta de São Thomé e dos 78 do projeto de oficinas, conferida item a item
- **Comando registrado:** `NAO_APLICAVEL_LEITURA_INTEGRAL`

### U15 — Canal 1 — 15 vídeos catalogados, arquivos custodiados

**Tipo:** `registro_historico` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 02 §2, §7

- **Permite afirmar:** id, título, descrição integral, data da página e data do RSS de cada vídeo custodiado
- **Não permite:** o que a imagem mostra — as afirmações são sobre a descrição, não sobre o conteúdo visual

### U16 — Canal 'Fabio Resck' — 10 vídeos

**Tipo:** `registro_historico` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** 02 §7

- **Permite afirmar:** existência e contagem dos vídeos, medidos pela página pública
- **Não permite:** o conteúdo dos arquivos — não custodiados
- **Nota:** medido por página/feed; os arquivos não estão em 00_CUSTODIA_R4/memoria-autoral-20261205

### U17 — Canal @fabiotakwara693 — 8 na página, 9 no feed

**Tipo:** `registro_historico` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** 02 §7

- **Permite afirmar:** existência dos vídeos e a divergência de contagem entre página e feed
- **Não permite:** qual contagem é a correta
- **Não permite:** o conteúdo dos arquivos — não custodiados

### U18 — Vídeo de 2013 com a geração vegetal (espuma expansiva + resina vegetal)

**Tipo:** `registro_historico` · **Estado:** `NAO_OBTIDO` · **Registrado em:** 02 §3.2, §6

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** a existência do vídeo
- **Não permite:** qualquer dado da geração 2 que não venha do depoimento
- **Tentativa:** busca nos três canais, por página pública e feed RSS; declaração do autor em 17/12/2026 (U56) de que o vídeo existe no YouTube
- **Comando registrado:** `NAO_REGISTRADO`
- **Nota:** a geração de 2013 existe apenas por depoimento; não há peça datada | 17/12/2026: o autor declara que o vídeo existe e está publicado no YouTube (U56). O estado NAO_OBTIDO passa a significar 'não baixado neste disco', não 'não existe'.

### U19 — Vídeo do domo de 2018

**Tipo:** `registro_historico` · **Estado:** `NAO_OBTIDO` · **Registrado em:** 02 §3.4, §6

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** a existência do vídeo
- **Não permite:** a data de 2018 por peça
- **Tentativa:** busca nos três canais, por página pública e feed RSS; declaração do autor em 17/12/2026 (U56) de que o vídeo existe no YouTube
- **Comando registrado:** `NAO_REGISTRADO`
- **Nota:** | 17/12/2026: o autor declara que o vídeo existe e está publicado no YouTube (U56). O estado NAO_OBTIDO passa a significar 'não baixado neste disco', não 'não existe'.

### U20 — Depoimento do autor — 05/12/2026 (áudio transcrito)

**Tipo:** `experiencia_empirica_autoral` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 02 §3; 00 §3

- **Permite afirmar:** a posição declarada do autor: gerações, materiais, o que rachou, o que não foi executado
- **Permite afirmar:** a afirmação de que não há patente concedida nem pedido em andamento
- **Não permite:** ser tratado como fato verificado por terceiro — é declaração
- **Não permite:** fidelidade literal da transcrição ao áudio: feita por modelo, não conferida por escuta humana
- **Nota:** o documento marca a transcrição como não conferida por escuta humana; o estado LIDO_INTEGRAL refere-se ao texto transcrito, não ao áudio

### U21 — Cúpula de 2012 — Jacarepaguá, Rio de Janeiro, na Rio+20

**Tipo:** `experiencia_empirica_autoral` · **Estado:** `NAO_OBTIDO` · **Registrado em:** 02 §6

- **Permite afirmar:** que, conforme o autor (U57), a cúpula foi em Jacarepaguá, na Rio+20, e depois levada à aldeia Maracanã
- **Não permite:** a data por peça
- **Não permite:** a data exata da montagem (dia)
- **Não permite:** que a cidade ou o evento estejam em descrição de vídeo ou documento
- **Tentativa:** busca de menção à cidade em descrições, títulos e documentos do corpus
- **Comando registrado:** `NAO_REGISTRADO`
- **Nota:** nenhuma fonte documental cita a cidade | 17/12/2026: o autor reafirma que a geodésica de 2012 é do Rio de Janeiro e que as três têm vídeo no YouTube (U56). | 17/12/2026: o autor declara lugar (Jacarepaguá), evento (Rio+20) e destino (aldeia Maracanã, cacique Afonso Apurinã; batismo 'Takwara Rapuy') — U57.

### U22 — Projeto submetido ao Edital 41/RIFB — 16/11/2018

**Tipo:** `documento_institucional` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 03 §2 (A)

- **Permite afirmar:** a submissão em novembro de 2018 e o objeto proposto
- **Não permite:** execução — submissão não é execução

### U23 — Relatório mensal LaPeCFaS — outubro/2018

**Tipo:** `registro_historico` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 03 §3 (B)

- **Permite afirmar:** que a confecção inicial do forno ocorreu entre 1º e 11 de outubro de 2018, com material descrito
- **Permite afirmar:** existência física datada do equipamento
- **Não permite:** desempenho do equipamento
- **Não permite:** qualquer parâmetro de tratamento

### U24 — Relatório mensal LaPeCFaS — novembro/2018

**Tipo:** `registro_historico` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 03 §3 (C)

- **Permite afirmar:** que a câmara de vapor foi soldada em novembro de 2018, com aquisição de mais seis tambores
- **Permite afirmar:** que a lista de materiais de novembro/2018 nomeia 'caldeira de pressão' acoplada ao queimador Rocket e '2 escotilhas (porta de pressão)' — único ponto do corpus que dá algum apoio à palavra 'pressurizado', e não o dá como sistema
- **Não permite:** temperatura, pressão ou tempo de exposição
- **Não permite:** ensaio de durabilidade
- **Nota:** Relido integralmente na transcrição local em 16/12/2026: traz a lista de materiais (6 tambores de 200 L, barril de chope inox, tubo L inox, 2 escotilhas/porta de pressão, queimador Rocket, carenagem, mangueira de vapor quente, 8 barras de ferro) e registra a 'caldeira de pressão' — sem temperatura, pressão de operação ou tempo de exposição.

### U25 — Ementa do curso PEAC 60224 — dezembro/2018

**Tipo:** `documento_institucional` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 03 §2 (D), §6

- **Permite afirmar:** o conteúdo programático e a lista de facilitadores, com a qualificação declarada de cada um
- **Não permite:** que o curso tenha sido executado na forma da ementa
- **Não permite:** carga horária cumprida

### U26 — Relatório de atividades — Mutirão do Bem Viver, dez/2018–jan/2019

**Tipo:** `registro_historico` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** 03 §2 (E)

- **Permite afirmar:** que houve experimentação em bioconstrução no período, com os elementos descritos
- **Não permite:** resultados medidos
- **Nota:** texto extraído e início lido; não lido integralmente

### U27 — Relatório IFB — abril a maio de 2019 (22 MB)

**Tipo:** `registro_historico` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** 03 §2 (F)

- **Permite afirmar:** o andamento da unidade de tratamento de bambu no IFB no período
- **Não permite:** o conteúdo das imagens — só o texto foi extraído
- **Nota:** 22.240.511 bytes; 6.932 caracteres de texto extraído; as imagens não foram lidas

### U28 — Relatório técnico final do PRO-GRUPOS — 11/05/2021 (ANEXO VII, PDF)

**Tipo:** `documento_institucional` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 03 §2 (G), §4, §5

- **Permite afirmar:** a cadeia institucional declarada (UnB/LaPeCFaS, IFB, IBRAM) e a coordenação atribuída ao autor
- **Permite afirmar:** a data de início declarada em junho/2019
- **Permite afirmar:** que o próprio relatório registra a obstrução da coleta de resultados pela COVID-19
- **Não permite:** resultados medidos — a coleta foi obstruída, por declaração do próprio documento
- **Não permite:** que 'pronta para entrar em operação' seja medição: é afirmação do relatório

### U29 — 'Relatório Final (PIBITI CNPq)' — mesma peça com capa de 2020 (DOCX)

**Tipo:** `documento_institucional` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** 03 §2 (H), §4

- **Permite afirmar:** que o mesmo conteúdo circula em dois enquadramentos, um deles atribuído a bolsista e orientador nomeados
- **Permite afirmar:** sobreposição textual medida: 13 blocos idênticos acima de 400 caracteres
- **Não permite:** qual das duas capas é a correta
- **Não permite:** autoria do corpo do texto
- **Nota:** 45.607 caracteres extraídos; a comparação foi limitada aos primeiros 20 mil de cada versão

### U30 — Versão curta da capa PIBITI — 'Relatorio Final Dinailza-Fabio (1)'

**Tipo:** `documento_institucional` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** 03 §2 (I)

- **Permite afirmar:** existência de uma terceira versão, mais curta (9.810 caracteres)
- **Não permite:** conteúdo próprio: não foi comparada bloco a bloco

### U31 — Carta de ofício Barone Lab — ensaios destrutivos em PU vegetal e bambu

**Tipo:** `documento_institucional` · **Estado:** `NAO_LIDO` · **Registrado em:** 03 §2 (J), §7

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** que qualquer ensaio tenha sido realizado — é intenção declarada de terceiro
- **Tentativa:** busca por nome de arquivo em ~/Documents até profundidade 4 (carta localizada) e leitura da capa apenas
- **Comando registrado:** `ls ~/Documents/CARTA\ BARONE\ LAB.docx`
- **Nota:** listada e não lida em profundidade: contém CPF e telefone de terceiro, e não entra na camada pública — leitura em profundidade deliberadamente não feita nesta rodada

### U32 — Contrato ou termo de cooperação UnB × IFB

**Tipo:** `documento_institucional` · **Estado:** `NAO_OBTIDO` · **Registrado em:** 03 §7

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** que exista instrumento assinado da parceria — ela aparece por menção em relatório
- **Tentativa:** busca por nome de arquivo em ~/Documents até profundidade 4
- **Comando registrado:** `find ~/Documents -maxdepth 4 \( -iname "*unb*" -o -iname "*lape*" -o -iname "*termo*" \)`
- **Nota:** 21 linhas: termos de certificação digital, um TCC de 2015 da UnB citado na bibliografia, e os próprios relatórios LaPeCFaS; nenhum instrumento de cooperação

### U33 — Relatórios LaPeCFaS posteriores a maio/2019

**Tipo:** `registro_historico` · **Estado:** `NAO_OBTIDO` · **Registrado em:** 03 §7

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** continuidade do ciclo mensal depois de maio/2019
- **Tentativa:** busca por nome de arquivo em ~/Documents até profundidade 4
- **Comando registrado:** `find ~/Documents -maxdepth 4 -iname "*lape*"`
- **Nota:** 10 linhas: out/2018, nov/2018, dois relatórios de 2019 e atas de 2018; nenhum posterior a maio/2019

### U34 — Termo de vínculo, bolsa ou designação do autor na UnB

**Tipo:** `documento_institucional` · **Estado:** `NAO_OBTIDO` · **Registrado em:** 03 §6, §7

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** vínculo formal com a UnB — os documentos o nomeiam 'pesquisador associado' e 'coordenador', e isso é o que se pode dizer
- **Tentativa:** mesma busca de U32, acrescida de leitura do relatório final
- **Comando registrado:** `find ~/Documents -maxdepth 4 \( -iname "*unb*" -o -iname "*lape*" -o -iname "*termo*" \)`
- **Nota:** o relatório de 2021 nomeia a Profa. Dra. Tânia Cristina Cruz como quem referendou a participação da UnB/FUP em setembro de 2018 — menção, não designação

### U35 — Trabalhos de terceiros orientados sem coautoria — Melo (XI CBA, 2019) e Aciole (PIBIT CEUB, 2021)

**Tipo:** `pesquisa_academica_colaborativa` · **Estado:** `NAO_LIDO` · **Registrado em:** 03 §7

- **Permite afirmar:** que existem e são declarados pelo relatório de 2021 como orientação sem coautoria
- **Não permite:** que sejam produção própria do autor
- **Tentativa:** busca por nome de arquivo em ~/Documents até profundidade 4
- **Comando registrado:** `find ~/Documents -maxdepth 4 \( -iname "*mel*" -o -iname "*aciole*" -o -iname "*barreira*" \)`
- **Nota:** o relatório PIBIT da barreira acústica CEUB 2021 ESTÁ no disco, em ~/Documents/Documentos/IFB Relatorio Final/; não foi lido nesta rodada

### U36 — 'Roteiro de Ensaios Validação TTR' — plano de validação laboratorial, 20/10/2023

**Tipo:** `hipotese_autoral` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** NENHUMA das fichas 00–03

- **Permite afirmar:** que existia, em outubro de 2023, um plano escrito de validação laboratorial, de autoria declarada no próprio arquivo
- **Não permite:** que qualquer ensaio do plano tenha sido executado
- **Não permite:** resultado, laudo ou medição
- **Tentativa:** busca por nome de arquivo em ~/Documents até profundidade 4
- **Comando registrado:** `find ~/Documents -maxdepth 4 \( -iname "*laudo*" -o -iname "*ensaio*" \)`
- **Nota:** ACHADO DESTA RODADA: 11.842 caracteres em ~/Documents/Obsidian Vault/Roteiro de Ensaios Validação TTR.md, não registrado em nenhuma das quatro fichas. Refina a contradição 2 do 00: a validação não executada tinha plano datado

### U37 — Anais da pesquisa 2018–2024 — 'anais-da-pesquisa-2018-2024.md'

**Tipo:** `sintese_curatorial` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** NENHUMA das fichas 00–04

- **Permite afirmar:** que a cadeia institucional (PEAC 60224, IFB Planaltina, IBRAM/ESECAE) já estava registrada no repositório antes das fichas 00–04
- **Permite afirmar:** que o PEAC 60224 foi financiado por acordo UnB / Ministério Público do Trabalho, com número de PAJ, e que o vínculo de extensão encerrou-se formalmente em 2022
- **Permite afirmar:** que o projeto PROGRUPOS tem identificador de processo administrativo
- **Permite afirmar:** o nome completo de quem referendou a UnB em setembro de 2018 — Profª. Dra. Tânia Cristina da Silva Cruz
- **Permite afirmar:** que a coordenação institucional do projeto no IFB é atribuída ao docente Prof. Dr. Vicente Virgolino de Souza Neto
- **Não permite:** substituir a peça primária: é síntese curatorial, não documento institucional
- **Não permite:** descrever a divisão entre coordenação institucional e coordenação de campo — nenhuma peça do repositório o faz; essa divisão é declaração do autor (10/12/2026)
- **Nota:** 13.987 bytes; lido nas seções institucionais e não integralmente. ESTA unidade já continha, antes da ficha 03, o nome completo da professora da UnB, o acordo de financiamento e a coordenação institucional do IFB

### U38 — Caderno 04 — protótipo, conformidade, normas e ensaios

**Tipo:** `sintese_curatorial` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** NENHUMA das fichas 00–04

- **Permite afirmar:** que a casa já publicou, em 03/08/2026, revisão normativa sobre o caminho do protótipo à conformidade, com DOI 10.5281/zenodo.21780878 (v1.4)
- **Permite afirmar:** que não foi localizada norma única para o colmo natural condicionado, revestido e preenchido na configuração autoral — declaração do próprio caderno, §14
- **Permite afirmar:** que o repositório já praticava a distinção entre o que a evidência sustenta e o que não sustenta (§13.1 e §13.2) antes do instrumento 04 desta frente
- **Permite afirmar:** que o próprio front matter do caderno registra uma decisão do autor de 01/08/2026 sobre a identidade do docente do IFB — decisão que o autor REVOGOU em 10/12/2026 (ver U43)
- **Permite afirmar:** que o caderno foi fichado pela frente em 10/12/2026 — ver 06-fichamento-caderno-04-20261210.md, com os pontos em que ele antecede a régua R4 e os que exigem atualização
- **Não permite:** fornecer a evidência que falta: é revisão normativa, não relatório de ensaio; não há laudo no caderno
- **Não permite:** que o sistema híbrido esteja coberto por alguma norma — o caderno conclui o contrário
- **Não permite:** que a identidade das duas formas de nome seja fato verificado por terceiro: é decisão registrada pelo autor
- **Não permite:** sustentar a identidade entre 'Vicente Virgolino de Souza Neto' e 'Vicente de Paulo Borges Virgolino da Silva' — o autor nega; são pessoas distintas (10/12/2026)
- **Não permite:** ser tomado como conforme à régua R4: foi escrito antes de ela existir, e seu front matter ainda registra a identidade P-01 revogada em 10/12/2026
- **Nota:** 543 linhas, 48.108 bytes, versão 1.4, publicado no Zenodo. Lido por inteiro em 10/12/2026. O front matter contém uma decisão de identidade de 01/08/2026 que o autor revogou em 10/12/2026 — registrada em U43, não apagada

### U39 — '00-matriz-rastreabilidade-evidencia-agenda-autoral.md' — matriz do eixo bambu

**Tipo:** `sintese_curatorial` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** NENHUMA das fichas 00–04

- **Permite afirmar:** que existia matriz de rastreabilidade do eixo bambu antes desta frente — é a estrutura que a nota do registro manda reaproveitar
- **Não permite:** que a matriz transversal do critério 2 já esteja feita: os eixos não são os cinco do contrato
- **Nota:** 69.156 bytes; verificado por busca de âncoras, não lido integralmente

### U40 — '03_MATRIZ_POR_EIXO.md' — catálogo BAMBUSC

**Tipo:** `sintese_curatorial` · **Estado:** `NAO_LIDO` · **Registrado em:** NENHUMA das fichas 00–04

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** nada, enquanto não lido
- **Tentativa:** localizado por listagem do repositório
- **Comando registrado:** `git ls-tree -r --name-only origin/main`
- **Nota:** 6.212 bytes

### U41 — 'matriz-entidades-relacoes-r1.md' — governança

**Tipo:** `sintese_curatorial` · **Estado:** `NAO_LIDO` · **Registrado em:** NENHUMA das fichas 00–04

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** nada, enquanto não lido
- **Tentativa:** localizado por listagem do repositório
- **Comando registrado:** `git ls-tree -r --name-only origin/main`
- **Nota:** 8.133 bytes; trata de entidades e relações, que é matéria do 03

### U42 — 'index.md' — índice de visao-do-autor

**Tipo:** `sintese_curatorial` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** NENHUMA das fichas 00–04

- **Permite afirmar:** que existe índice da pasta e quais cadernos ela declara
- **Não permite:** conteúdo dos cadernos
- **Nota:** 4.166 bytes

### U43 — Declaração do autor de 10/12/2026 — correção das identidades

**Tipo:** `experiencia_empirica_autoral` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** NENHUMA das fichas 00–05 (esta unidade nasce com a declaração)

- **Permite afirmar:** que 'Vicente Virgolino de Souza Neto' e 'Vicente de Paulo Borges Virgolino da Silva' são PESSOAS DIFERENTES, conforme declaração do autor em 10/12/2026
- **Permite afirmar:** que o autor reconhece como coordenador encarregado perante o IFB o Vicente Virgolino (da Silva)
- **Permite afirmar:** que o autor não reconhece a existência de nenhum 'Souza Neto' nessa cadeia — a grafia dos anais é erro a corrigir
- **Não permite:** identificar qual pessoa corresponde ao nome do PN1 que assina a capa PIBITI — a capa traz 'Vicente de Paulo Borges Virgolino da Silva' e a declaração é sobre outro nome
- **Não permite:** que a decisão de 01/08/2026 esteja correta: foi revogada
- **Nota:** declaração em áudio, 10/12/2026. Revoga a nota_editorial P-01 do caderno 04 (decisão de 01/08/2026), que este instrumento NÃO altera — o front matter é do caderno, e mudá-lo é ato do autor

### U44 — PIBIT UniCEUB (2020–2021) — Painel Acústico de Baixo Custo e Impacto Ambiental

**Tipo:** `pesquisa_academica_colaborativa` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** 00 §?; 03 §7 (citado sem nome da orientadora)

- **Permite afirmar:** que houve pesquisa de iniciação tecnológica no UniCEUB entre 2020 e 2021 sobre painel acústico de baixo custo, com prototipagem e apoio técnico da Takwara/Ecolaborativa
- **Permite afirmar:** que o pesquisador bolsista foi Lucas Aciole Vanderlei Pereira e a orientação foi da Profª. Dra. Ludmila de Araújo Correia (UniCEUB)
- **Permite afirmar:** que o painel usou colmos de bambu com resina de PU vegetal (de mamona) e foi ensaiado em tubo de impedância acústica
- **Não permite:** que seja produção própria do autor — é pesquisa de terceiro com apoio técnico
- **Não permite:** resultado ou desempenho acústico: o relatório final PIBIT está em disco e não foi lido nesta rodada
- **Nota:** o relatório está em ~/Documents/Documentos/IFB Relatorio Final/'Relatório Final PIBIT_Barreira Acustica de Baixo Custo e Impacto Ambiental - Padrao CEUB Revisao Final_2021.pdf'. Grafia conferida na fonte do repositório: Profª. Dra. Ludmila de Araújo Correia (uma única forma em toda a peça; a variante 'Ludmilla' veio de transcrição de áudio e é descartada). A ficha 03 §7 citou este trabalho sem nomear a orientadora.

### U45 — Cartaz da oficina de 28/04 a 1º/05/2018 — FUP/UnB, realização Calangarte (arquivo `01- ABR-18 Oficina FUP.pdf`)

**Tipo:** `registro_historico` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 2026-12-16 (a partir de documento local; sem hash calculado nesta rodada e fora de contagem anterior)

- **Permite afirmar:** que houve oficina de cinco dias, de 28/04 a 1º/05/2018, no campus da FUP/UnB, sobre impermeabilização, imunização e colagem com PU vegetal de mamona
- **Permite afirmar:** que a realização foi da Calangarte — Ateliê de Artes Livre e Economia Solidária, com apoio da FUP/UnB
- **Permite afirmar:** que o programa previa, no último dia, montagem de icosaedro regular de 15 faces e 6 m de diâmetro, com tratamento por fogo, ponteiras metálicas e PU expandível
- **Permite afirmar:** que o instrutor é nomeado Fabio Fernandes (Takwara Rapuy), com registro de 'há oito anos' investigando o bambu e de desenvolvimento do primeiro PU vegetal expansível fixador de partes metálicas junto à Imperveg
- **Não permite:** número de alunos: o cartaz não o declara; 'dezenas' vem do depoimento do autor (U46)
- **Não permite:** que a oficina seja a mesma ação da proposta SIEX 60015 (U47): datas e objetos distintos
- **Não permite:** que a realização tenha sido só da Calangarte: o cartaz traz apoio e convite da Faculdade UnB Planaltina e da Universidade de Brasília, não vínculo de extensão
- **Nota:** Subseção 2.4 do estado da arte. Peça lida nesta rodada (16/12/2026) em documento local: o cartaz; a menção do autor (U46) diz 'campus da UNB', o cartaz localiza na FUP/Planaltina. A peça não tem hash calculado nesta rodada e não entra nas contagens anteriores.

### U46 — Depoimento do autor — 16/12/2026 (áudio transcrito)

**Tipo:** `experiencia_empirica_autoral` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 2026-12-16

- **Permite afirmar:** que o autor declara que a oficina do 1º de maio de 2018 com a Calangarte, na UnB, foi realizada em cinco dias direto, com dezenas de alunos
- **Permite afirmar:** que o autor declara que o LaPeCFaS foi contemplado em edital do CFDD que nunca foi liberado, e que há menção do PEAC em frente ligada à CPI das ONGs
- **Não permite:** número exato de alunos, duração constante de peça documental, ou número do PEAC dito de memória
- **Não permite:** que a frente da CPI das ONGs tenha sido verificada nesta rodada
- **Nota:** Declaração do autor. Transcrições de áudio são infiéis nas grafias (ex.: 'Calangarte', 'Lapec faz' = LaPeCFaS, 'PEAC 620' = 60224).

### U47 — Proposta de Ação de Extensão SIEX 60015 — UnB/DEX, 26 a 30/05/2018 (arquivo `02-MAI-18 SIEX-60015.pdf`)

**Tipo:** `documento_institucional` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** 2026-12-16

- **Permite afirmar:** que existiu proposta de ação de extensão registrada no SIEX/UnB sob o número 60015, com coordenação de Tânia Cristina da Silva Cruz, carga horária de 48h, de 26 a 30/05/2018
- **Permite afirmar:** que o título da ação é 'Capacitação básica para manuseio do bambu e criação de uma estrutura arquitetônica icosaedro' e a estimativa é de 75 participantes
- **Não permite:** que a oficina de 28/04 a 1º/05 (U45) seja esta ação — as datas não coincidem
- **Não permite:** que o número de 75 seja o público efetivo de qualquer das duas
- **Nota:** Lido parcialmente (primeiras páginas). Ações distintas: U45 (abril-maio, Calangarte/FUP) e U47 (maio, SIEX 60015, coordenação Tânia Cruz).

### U48 — Proposta ao Edital CFDD — 15/10/2018, UnB (arquivo `06a- OUT-18 Edital CFDD.pdf`, 4 páginas)

**Tipo:** `documento_institucional` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 2026-12-16

- **Permite afirmar:** que existe proposta formal encaminhada ao CFDD, datada de 15/10/2018, esfera federal, eixo I, linha 'Promoção do consumo sustentável e da educação ambiental voltada para a sustentabilidade'
- **Permite afirmar:** que a proposta é da Universidade de Brasília, com coordenação da Profa. Dra. Tânia Cristina da Silva Cruz e representante legal a Reitora Márcia Abrahão Moura
- **Permite afirmar:** que o projeto 'Construções e Fazeres sustentáveis com Bambu: educação ambiental, tecnologia social e sustentabilidade para a promoção do Bem Viver' pedia R$ 7.155.000,00, com duração prevista de 03/2019 a 03/2021
- **Não permite:** deferimento, aprovação ou reconhecimento de mérito: a peça é formulário de proposta, sem qualquer ato de apreciação
- **Não permite:** que o projeto tenha sido incluído no Banco de Projetos ou que exista dotação própria para ele
- **Nota:** Peça de 4 páginas, lida por inteiro em 16/12/2026. É formulário (Anexo II — Formulário — Proposta de Trabalho 2019/2020), sem carimbo, despacho ou número de processo de avaliação.

### U49 — Resolução CFDD nº 33, de 04/12/2018 — resultado do primeiro ciclo de priorização do Banco de Projetos (DOU 05/12/2018, seção 1, p. 39-40)

**Tipo:** `documento_institucional` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 2026-12-16

- **Permite afirmar:** que o CFDD divulgou em 04/12/2018 o resultado do primeiro ciclo de priorização de propostas do poder público ao Banco de Projetos, 'a depender da disponibilidade orçamentária e financeira no ano de 2019'
- **Permite afirmar:** que a lista publicada contém dois projetos da Universidade de Brasília (pesticidas e micotoxinas; centro de investigação de defeitos em veículos) e não contém o projeto de bambu
- **Permite afirmar:** que o chamamento público do Banco de Projetos correu de 17/09 a 28/10/2018 — a proposta de 15/10/2018 (U48) cai dentro desse prazo
- **Não permite:** que a proposta tenha sido recusada no mérito: nenhuma peça localizada aprecia o mérito dela
- **Não permite:** que a proposta tenha sido apresentada ou tramitada em outro ciclo: nada além desta resolução foi encontrado, e os ciclos seguintes não foram varridos
- **Nota:** Verificado por busca pública em 16/12/2026 (bibliotecadigital.mj.gov.br, bitstream 1/2780, RES_CFDD_2018_33; referência de mesmo teor na Base do Conhecimento da CGU, handle 1/3401). O texto declara expressamente que não substitui o original publicado no DOU. A ausência na lista não é decisão de mérito.

### U50 — Comprovante de deferimento da proposta do CFDD (ata do CFDD, processo SEI ou certidão)

**Tipo:** `documento_institucional` · **Estado:** `NAO_OBTIDO` · **Registrado em:** 2026-12-16

- **Permite afirmar:** nada. Esta unidade não sustenta nenhuma afirmação.
- **Não permite:** qualquer afirmação de aprovação, mérito reconhecido ou inclusão no Banco de Projetos — nenhuma peça sustenta a afirmação
- **Não permite:** que se saiba o desfecho da proposta: o único caminho é certidão formal ao CFDD
- **Tentativa:** busca pública em 16/12/2026 e leitura da proposta U48; a página 'Banco de Projetos' do CFDD exige autenticação; o resultado disponível é a Resolução 33/2018 (U49), que não lista o projeto tampouco registra deliberação sobre ele.
- **Comando registrado:** `web_search 'CFDD edital 2018 resultado Construções e Fazeres sustentáveis bambu UnB'; curl https://bibliotecadigital.mj.gov.br/bitstream/1/2780/2/RES_CFDD_2018_33.html (HTTP 200, 54.398 bytes, grep 'bambu'/'Construções' = 0)`
- **Nota:** A frase 'aprovado no mérito técnico pelo Conselho, porém sem alocação orçamentária' é relato do próprio proponente, registrado nos Anais (U37) e no depoimento (U46). Não tem documento de terceiro que a sustente.

### U51 — Relatório Final de Coordenador de PEAC — PEAC 60224 (SIEX 60224), 31/08/2019

**Tipo:** `documento_institucional` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 2026-12-16 (transcrição local; original `12 - AGO-19 Relatorio final (PEAC 60224)Educacao e Trabalho.docx`)

- **Permite afirmar:** que o PEAC 60224 tem Relatório Final de Coordenador, assinado eletronicamente por Fabio 'Takwara' Resck (coordenador executivo) e Tânia Cristina Cruz (coordenadora geral), datado 31/08/2019, sob o edital Acordo UnB/MPT PAJ 000608.2009.10.000/8-01, período de vigência 01/09/2018 a 30/06/2019
- **Permite afirmar:** que o relatório declara objetivos alcançados 'integralmente', metodologia 'integralmente adequada' e parcerias 'integramente' alcançadas — avaliação do coordenador sobre o próprio projeto, sem medir desempenho técnico
- **Permite afirmar:** que as parcerias formalizadas foram IBRAM (ESECAE, Gesileu Darc), IFB campus Planaltina e Imperveg (PU vegetal doado)
- **Permite afirmar:** que o relatório declara que os recursos financeiros NÃO foram suficientes (bolsas, material de consumo, espaço físico, documentação, transporte, alimentação) e que o projeto se manteve 'com os esforços e recursos pessoais do pesquisador/coordenador que assina este relatório'
- **Permite afirmar:** que o relatório declara que a ação de extensão se vinculou aos editais RIFB 40 e 41/2018 (IFB) e que o projeto já estava sendo executado por dois editais do IFB
- **Permite afirmar:** que a repercussão de mídia registrada é TV Justiça (23/02/2019) e TV Brasil Agro Nacional (14/07/2019)
- **Permite afirmar:** que o relatório lista limites: falta de espaço físico, de material de consumo, de docentes, de tempo dos discentes, de bolsas, de recursos financeiros, e 'mora em formalização de parcerias e contratos'
- **Não permite:** eficácia dos tratamentos, durabilidade, autotermia ou qualquer resultado experimental — o relatório não mede
- **Não permite:** que o PEAC tenha sido encerrado em 2022: este relatório cobre a vigência até 30/06/2019; o encerramento de 2022 está nos Anais (U37) e não nesta peça
- **Nota:** Peça de 2019, anterior ao encerramento. A assinatura é eletrônica (duas assinaturas na mesma folha). O campo de avaliação é autoavaliação do coordenador.

### U52 — Relatório de Atividades LaPeCFaS — julho, agosto e setembro de 2018 (arquivo `04- JUL-18 Relatório de atividades.pdf`)

**Tipo:** `documento_institucional` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 2026-12-16 (transcrição local)

- **Permite afirmar:** que o LaPeCFaS foi criado em julho de 2018 como desdobramento do curso de capacitação básica de manuseio do bambu realizado pelo projeto de extensão CalangArte+ na Faculdade UnB Planaltina
- **Permite afirmar:** que em julho de 2018 houve participação na Exposição Banco do Brasil Papel Zero, com estrutura geodésica, escada, pirâmide e suporte de bambu e resina de mamona
- **Permite afirmar:** que de 01 a 24 de agosto de 2018 foi confeccionada, com o coletivo @Mangarandú, uma estrutura geodésica cúbica frequência 2v com 84 peças
- **Permite afirmar:** que nos dias 03–06 de setembro de 2018 houve manejo no bambuzal da ESECAE: cerca de 900 m² cortados de Phyllostachys pubescens, com retirada de ponteiras, e transporte em 19/09/2018 para o laboratório na Bica do DER, gleba D, casa 3
- **Permite afirmar:** que o laboratório ficava em terreno de aproximadamente 1.500 m² alugado em Planaltina-DF, próximo ao IFB, e que se propunha adequar a residência preexistente ao IPTU Verde
- **Não permite:** resultado de qualquer ensaio: os corpos de prova são descritos como algo 'a serem submetidos a testes laboratoriais de resistência e degradação' — planejamento, não resultado
- **Não permite:** que a área de 900 m² cortados seja medição auditada: é número do relatório de campo
- **Nota:** Relatório trimestral do PEAC 60224, sem assinatura escaneada na transcrição. '900 m²' e '1 hectare' da área total do bambuzal vêm do próprio relatório.

### U53 — Relatório de Atividades LaPeCFaS — dezembro de 2018 a janeiro de 2019 (arquivo `10 - Jan -19 Relatório de atividades LaPeCFaS.pdf`)

**Tipo:** `documento_institucional` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** 2026-12-16 (transcrição local)

- **Permite afirmar:** que de 23/12/2018 a 13/01/2019 o LaPeCFaS atuou em parceria com a organização Bem Viver no 3º Mutirão do Bem Viver, território indígena Recanto dos Encantados, Sobradinho (DF)
- **Permite afirmar:** que as estruturas foram seis: banheiros secos, estrutura para caixa d'água de 500 L, encanamento de bambu verde e PET para águas cinzas, círculo de bananeiras, chalé icosaédrico e composteira
- **Permite afirmar:** que as estruturas, exceto o círculo de bananeiras, foram feitas como temporárias e 'serão observadas como estruturas experimentais de pesquisa, para saber o tempo de duração usando os bambus verdes e não tratados' e algumas com resina expansível de mamona
- **Permite afirmar:** que houve 'em média 50 pessoas por dia' no mutirão
- **Não permite:** que a observação de durabilidade tenha sido concluída: o relatório anuncia a observação, não o seu resultado
- **Não permite:** que o 'chalé icosaédrico' seja o domo de 10 m de 2012: é outra estrutura, outra data, outra técnica
- **Nota:** Lido parcialmente (introdução, objetivos, métodos). Os números de participantes ('em média 50 por dia') são estimativa do próprio relatório.

### U54 — Relatório do Curso de Capacitação Básica do Manuseio do Bambu — CalangArte, 29/04 a 02/05/2018 (arquivo `01a- Mai18-Relatorio Curso...docx - Documentos Google.pdf`)

**Tipo:** `documento_institucional` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** 2026-12-16 (transcrição local)

- **Permite afirmar:** que o curso foi realizado pelo coletivo CalangArte de 29/04/2018 a 02/05/2018, na Faculdade UnB Planaltina, orientado por Takwara Rapuy (Fabio Fernandes Resk)
- **Permite afirmar:** que a atividade foi inscrita e certificada pelo DEX/UnB sob a proposta de ação número 60015
- **Permite afirmar:** que o formulário de inscrição teve 106 respostas e que 'de 106 inscrições, mais de 60 pessoas participaram do curso', com taxa de R$ 40 (antecipado) e R$ 60 (no dia), e bolsas para pessoas em vulnerabilidade
- **Permite afirmar:** que, após o curso, a proposta de continuidade foi o PEAC 60224, com 1.500 m² alugados em Planaltina-DF para o laboratório, com a finalidade de 'dar suporte para a confecção das estruturas e corpos de prova a serem submetidos aos testes laboratoriais de resistência e degradação frente às intempéries naturais'
- **Permite afirmar:** que a Imperveg apoiaria o PEAC por 10 meses, fornecendo 50 kg de resina por mês, e que as estruturas foram expostas no 1º Workshop de Cidadania Ambiental do Edifício Sede do BB (Green Towers), iniciativa do BB e da WWF Brasil
- **Não permite:** que os 'mais de 60' participantes sejam medição certificada: é o número do relatório
- **Não permite:** que exista relato de resultado dos testes de resistência: o relatório fala em 'corpos de prova a serem submetidos' — futuro
- **Nota:** Lido parcialmente (abertura, números do curso e encaminhamentos). O relatório diz '29/04 a 02/05', uma datação a mais que o cartaz (28/04 a 01/05).

### U55 — Nota de abertura do curso e proposta SIEX 60015 — de 106 inscrições, 'mais de 60 pessoas participaram' (arquivo `01a`)

**Tipo:** `registro_historico` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** 2026-12-16

- **Permite afirmar:** que o número de participantes da oficina de abril–maio de 2018 foi registrado como 'mais de 60 pessoas' a partir de 106 inscrições
- **Não permite:** que seja exatamente 60, nem que seja 'dezenas' de forma indefinida: há um número oficial
- **Nota:** Dado que responde ao depoimento de 16/12/2026 ('dezenas de alunos'): não era só qualitativo — há um registro quantificado.

### U56 — Depoimento do autor — 17/12/2026: as quatro geodesicas têm vídeo no YouTube; o backstage da confecção está em canal próprio

**Tipo:** `experiencia_empirica_autoral` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 2026-12-17 (áudio transcrito)

- **Permite afirmar:** que, conforme o autor, as quatro gerações de conexão — 2012 (RJ), 2013 (confeção / oficina Tacuara Rapuita), 2014 (cúpula geodésica) e 2018 (a do cubo) — têm vídeo publicado no canal do próprio autor
- **Permite afirmar:** que há backstage da confecção das peças em um dos canais do autor, e que ele dispõe desses arquivos, ainda não custodiados nesta frente
- **Permite afirmar:** que a ausência de vídeo registrada em U18 e U19 (2013 e 2018) é lacuna de busca desta frente, não ausência de peça
- **Permite afirmar:** que o estado de U18 e U19 muda de NAO_OBTIDO para existência declarada pelo autor — o arquivo precisa ser localizado, baixado e custodiado para virar peça datada
- **Não permite:** a data de cada vídeo além do que a página do YouTube disser — o depoimento dá o ano e a existência, não a data exata
- **Não permite:** que o vídeo de 2013 ou o de 2018 já esteja custodiado — os arquivos do segundo e terceiro canais não estão em 00_CUSTODIA_R4/memoria-autoral-20261205
- **Não permite:** que a datação de 2013 e 2018 deixe de ser só depoimento: continua depoimento até o vídeo ser baixado e a data lida na página
- **Tentativa:** depoimento em áudio de 17/12/2026, transcrito; busca nos canais do autor ainda não refeita com o nome 'Tacuara Rapuita' nem com o terceiro e segundo canais
- **Comando registrado:** `cone: transcrição de áudio do usuário (turno de 17/12/2026); busca yt-dlp não executada ainda`
- **Nota:** Corrige U18 e U19: os vídeos existem, afirmados pelo autor. O que falta é localizar, baixar e custodiar. Sem isso, as afirmações sobre a existência ficam como declaração do autor, não como peça datada.

### U57 — Depoimento do autor — 17/12/2026: a cúpula do Rio de Janeiro foi em Jacarepaguá, na Rio+20; levada à aldeia Maracanã, onde o conselho indígena a recebeu; um ancião-professor de línguas indígenas traduziu e o batizou Takwara Rapuy; o cacique Afonso Apurinã o levou ao conselho

**Tipo:** `experiencia_empirica_autoral` · **Estado:** `LIDO_INTEGRAL` · **Registrado em:** 2026-12-17 (áudio transcrito)

- **Permite afirmar:** que, conforme o autor (17/12/2026), a cúpula de 2012 foi montada em Jacarepaguá, no Rio de Janeiro, durante a Rio+20
- **Permite afirmar:** que ela foi depois levada à aldeia Maracanã, apresentada ao conselho indígena presidido pelo cacique Afonso Apurinã, que o levou ao conselho e abriu as portas
- **Permite afirmar:** que o batismo do nome 'Takwara Rapuy' foi dado por um ancião indígena professor de línguas/dialetos indígenas, possivelmente da UFRJ, que devolveu a vara ao autor e sentenciou 'Você agora Takwara Rapuy' — em tupi-guarani, 'Casa de Bambu'
- **Permite afirmar:** que a cidade e a ocasião da cúpula de 2012 deixam de ser 'sem fonte': são declaração do autor com lugar, evento e passagem nomeados
- **Não permite:** o nome do ancião-linguista que deu o batismo — o relato do autor (Takwara-Tech, bem-vindo §2 e Indigenas.md) e a imprensa não o nomeiam; 'possivelmente da UFRJ' é do relato
- **Não permite:** a data exata (dia) da montagem em Jacarepaguá — o depoimento dá o evento (Rio+20, junho de 2012), não o dia
- **Não permite:** que exista peça escrita que registre o batismo fora dos dois relatos do próprio autor (bem-vindo.md §2; Indigenas.md)
- **Não permite:** que a cúpula de 2012 seja confirmada por descrição de vídeo: nenhuma descrição cita cidade nem evento (U21)
- **Não permite:** que o cacique Apurinã tenha dado o batismo — ele levou o autor ao conselho; quem deu o veredito foi o ancião-linguista
- **Tentativa:** depoimento em áudio de 17/12/2026, transcrito; conferência contra o relato maior do autor (Takwara-Tech, Indigenas.md: 'a peça passou de mão em mão… quando a peça chegou às mãos do ancião, ele a entregou a outra figura de respeito, um professor de línguas e dialetos indígenas, possivelmente da UFRJ… devolveu a peça ao seu criador e sentenciou Você agora Takwara Rapuy'; 'tudo liderado por figuras como o cacique Afonso Apurinã') e contra a imprensa (MST-RJ 2012; Agência Pública 2013; El País/Cimi 2015: Xamakiry/Afonso Apurinã); busca na web por linguista indígena professor UFRJ/UERJ não nomeia o ancião
- **Comando registrado:** `transcrição de áudio do usuário (turno de 17/12/2026)`
- **Nota:** Corrigida em 17/12/2026 por ordem do autor: o batismo foi dado por um ancião indígena professor de línguas/dialetos indígenas (possivelmente UFRJ), não pelo cacique; o cacique Afonso Apurinã 'foi quem me abriu as portas para o conselho'. O grau do veredito está no relato maior do autor (Indigenas.md): 'a peça passou de mão em mão… às mãos do ancião, ele a entregou a outra figura de respeito, um professor de línguas e dialetos indígenas, possivelmente da UFRJ… devolveu a peça ao seu criador e sentenciou'. A datação continua depoimento; a peça digitada (vídeo, foto) tem de ser baixada para confirmar. Erro anterior desta frente: grafar 'Purimã' (transcrição) e depois atribuir o batismo a 'Afonso Apurinã' — a não-identidade entre os dois foi inferida sem base. Corrigido em 17/12/2026: Apurinã é do conselho, não do batismo.

### U58 — Aldeia Maracanã em 2012 — contexto verificado: casarão do Duque de Saxe, SPI 1910, Museu do Índio 1953-1977, ocupação 2006, Rio+20 jun/2012, manifestações 2013

**Tipo:** `registro_historico` · **Estado:** `LIDO_PARCIAL` · **Registrado em:** 2026-12-17 (web aberta; 8 URLs, títulos e descrições)

- **Permite afirmar:** que o prédio da aldeia é o antigo Museu do Índio, na Rua Mata Machado, Maracanã, Rio de Janeiro, casarão doado pelo Duque de Saxe à União (Projecto Colabora; Prefeitura do Rio)
- **Permite afirmar:** que ali funcionaram o SPI (criado em 1910, Rondon) e o primeiro Museu do Índio (1953-1977) (Funai; Prefeitura do Rio)
- **Permite afirmar:** que indígenas de várias etnias ocupam o prédio desde 2006 (Funai)
- **Permite afirmar:** que em junho de 2012 a Rio+20 e a Cúpula dos Povos ocorreram no Rio e a aldeia resistia à desocupação (Agência Pública; IHU; Carta Capital)
- **Permite afirmar:** que em fev./mar. 2013 houve manifestações públicas em defesa da aldeia (02/02/2013 em frente ao prédio; 16/03/2013 contra a privatização do complexo; 22/03/2013 em frente à ALERJ) (UOL; Agência Brasil; JB)
- **Permite afirmar:** que o cacique Afonso Apurinã é nomeado na imprensa de 2012–2013 como liderança da aldeia e, no relato do próprio autor (Indigenas.md; bem-vindo.md §2), é quem comunica a proposta ao conselho e o leva ao conselho — 'ele quem me abriu as portas para o conselho'
- **Não permite:** a data exata (dia) da montagem da cúpula na aldeia
- **Não permite:** que exista peça escrita que registre o batismo fora dos relatos do autor — as fontes de imprensa não relatam o batismo
- **Não permite:** que a aldeia tenha sido recebida em consulado: 'consulado indígena' é expressão do relato do autor (Indigenas.md) para o casarão; as fontes achadas citam o prédio do antigo Museu do Índio (casarão), não consulado
- **Não permite:** o nome do ancião-linguista que batizou o autor
- **Tentativa:** web aberta em 17/12/2026: buscas 'Aldeia Maracanã', 'casarão', 'Duque de Saxe', 'manifestação', 'Afonso Apurinã' (que aparece em MST-RJ 20/11/2012, Agência Pública 2013, El País/Cimi 2015)
- **Comando registrado:** `web_search/curl sobre 8 URLs públicas (Projecto Colabora, Funai, Prefeitura do Rio, Agência Pública, IHU, Carta Capital, UOL, Agência Brasil, JB, piauí)`
- **Nota:** Acrescenta o entorno verificável à U57. Afonso Apurinã: imprensa 2012–2013 (MST-RJ 20/11/2012; Agência Pública 2013; El País/Cimi 2015) e relato do autor (Indigenas.md; bem-vindo.md §2). O relato maior do autor (Indigenas.md) diz que a peça de bambu passou de mão em mão pela roda de líderes até o ancião, que a entregou a um professor de línguas e dialetos indígenas, possivelmente da UFRJ, e foi esse professor quem sentenciou o nome. O tipo 'registro_historico' é o único da taxonomia do contrato que cobre a imprensa sobre o prédio.

## 5. O que a classificação revela, e não estava declarado antes

**5.1 — 17 de 58 unidades não sustentam nada.** U08, U09, U10, U12, U13, U14, U18, U19, U21, U31, U32, U33, U34, U35, U40, U41, U50. Elas estão no corpus e não são evidência de coisa alguma; o que fazem é **nomear o que falta**.

**5.2 — 6 unidades não têm comando registrado,** e o critério 5 pede o comando tentado: U10, U12, U14, U18, U19, U21.

Isso é lacuna **do registro, não da busca** — as buscas foram feitas e o comando não foi preservado; e uma delas (`U14`) foi resolvida por leitura integral, onde comando não se aplica. A partir desta rodada o comando passa a ser gravado junto da tentativa; as anteriores ficam como `NAO_REGISTRADO`, que é o estado honesto.

**5.3 — unidade encontrada em 10/12/2026 e registrada em nenhuma das quatro fichas:** `U36`.

É o `Roteiro de Ensaios Validação TTR`, de 20/10/2023, 11.842 caracteres, com autoria declarada no próprio arquivo. Ele **refina a contradição 2 do `00`**: a validação científica declarada em dezembro de 2023 não era só frase de formulário — havia um plano escrito em outubro daquele ano. O que continua ausente é o **resultado**: nenhum laudo, nenhuma medição (`U09`).

**5.4 — 8 unidades são sínteses que já estavam no repositório e entraram neste registro só agora,** porque o critério 6 obrigou a olhar para o que já existia antes de extrair: U36, U37, U38, U39, U40, U41, U42, U43.

Elas não são detalhe de inventário — são o achado mais desconfortável do ciclo. A `U37`, os anais de 2018–2024, já trazia **mais** sobre a cadeia institucional do que a ficha `03` escreveu: o nome completo da professora da UnB, o acordo de financiamento com número de PAJ, o número do processo do PROGRUPOS, e a atribuição da coordenação no IFB a um docente nomeado. A ficha `03` apresentou parte disso como dado novo. O instrumento de reaproveitamento mede esse desencontro item por item.

E há um efeito sobre a auditoria: treze rodadas leram as fichas e não encontraram contradição transversal. Encontraram porque o universo auditado eram as fichas — e a contradição está **entre uma ficha e uma síntese que já estava no repositório**. Auditoria que não inclui o corpus pré-existente não vê esse tipo de conflito.

**5.5 — a unidade mais forte do conjunto é a U02**, a declaração do IFB de maio de 2022: a única peça institucional assinada, com código de autenticação, que nomeia o projeto e atesta coordenação com prestação de contas aprovada. As unidades de maior peso narrativo (U04, o formulário de prêmio; U20, o depoimento) são as de menor força probatória, e é exatamente onde o defeito de atribuição costuma nascer.

## 6. Limites deste instrumento

- Classifica **acesso e estatuto**, não veracidade. Uma unidade `LIDO_INTEGRAL` pode estar lida e o documento pode estar errado — isso é matéria da auditoria, não desta tabela.
- `LIDO_INTEGRAL` refere-se ao **texto**; quando o documento tem imagem, o que está na imagem não foi lido (declarado em U27).
- A classificação das unidades de vídeo (U15–U19) recai sobre **descrições**, não sobre o conteúdo visual dos arquivos.
- Não substitui as fichas 00–05: cada `registrado_em` aponta onde o conteúdo está descrito. Este instrumento é o índice de estatuto, não o texto.
- A taxonomia de tipos é a do contrato da frente. Unidade que não caiba em nenhum dos dez tipos não deve ser forçada — deve virar tipo novo, por emenda ao contrato.

## 7. Estado deste documento

Segunda versão, 10/12/2026: as unidades U37–U42 entraram depois que o critério 6 expôs a ausência delas. **Não auditado.** Gerado por script a partir de `ESTADOS_EPISTEMICOS.json`.

O que este documento **não** faz: não conclui sobre mérito técnico, não resolve contradição, não arbitra datação, não trata unidade não lida como se fosse lida.
