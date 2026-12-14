---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
responsavel_curadoria: MTCC-MEMORIA-AUTORAL
titulo: Reaproveitamento declarado antes de extração nova — o que já existia no repositório
data: 2026-12-10
frente: MTCC-MEMORIA-AUTORAL
---

# Reaproveitamento declarado antes de extração nova

**Frente:** MTCC-MEMORIA-AUTORAL · **Data:** 10 de dezembro de 2026
**Medido em:** `b14f12a0a28eda96e46afaa1465c210e612174f2`
**Critério da frente que este instrumento atende:** 6 — *cada ficha, transcrição, inventário e matriz pré-existentes aparece citado com caminho, e o que foi reaproveitado sem refazer é distinguido do que foi recuperado agora.*

**Fonte dos dados:** `REAPROVEITAMENTO.json`. As contagens abaixo são geradas dele.

---

## 1. A declaração, e ela é desconfortável

**NENHUM dos 16 artefatos pre-existentes foi consultado antes da extracao das fichas 00-04. A extracao partiu das fontes primarias em disco e do repositorio apenas como destino.**

Isso está escrito assim porque é o que aconteceu. As fichas 00 a 04 foram escritas lendo **fontes primárias em disco** — PDFs, DOCX, vídeos, documentos institucionais — e usando o repositório apenas como destino. Nenhuma das dezesseis sínteses que já estavam versionadas foi consultada antes.

O critério 6 existe justamente para impedir isso, e ele funcionou: ao medir o que já existia, **apareceram quatro achados que treze rodadas de auditoria não viram** — três conflitos e uma redundância medida — porque todas as treze leram as fichas, e não o corpus que já estava no repositório antes delas.

## 2. Os dezesseis artefatos pré-existentes, medidos

| Repositório | Artefato | Bytes | sha256 | Âncoras das fichas já presentes | Veredito |
|---|---|---|---|---|---|
| `acervo` | anais da pesquisa 2018–2024 | 13,987 | `7c953dca0c344a89` | 6/17 | `CONFLITO` |
| `acervo` | índice da pasta visao-do-autor | 4,166 | `c1e994bfd0156a6c` | 0/17 | `SEM_SOBREPOSICAO` |
| `acervo` | caderno 01 — preservação socioecológica | 56,578 | `8e9bc1b88910ad66` | 0/17 | `SEM_SOBREPOSICAO` |
| `acervo` | caderno 02 — colmo condicionado | 26,775 | `70df9833edfb09f9` | 0/17 | `SEM_SOBREPOSICAO` |
| `acervo` | caderno 03 — capacidade produtiva territorial | 46,103 | `9a7ca84df1bc82a4` | 0/17 | `SEM_SOBREPOSICAO` |
| `acervo` | caderno 04 — protótipo, normas e ensaios | 48,108 | `ed4360b0627273e2` | 0/17 | `COMPLEMENTAR_LIDO` |
| `acervo` | caderno 05 — do componente ao habitar | 41,364 | `943b47a169cc9c27` | 1/17 | `SEM_SOBREPOSICAO` |
| `acervo` | caderno 06 — biochar e pirólise | 32,655 | `2d4528b14b6da945` | 0/17 | `SEM_SOBREPOSICAO` |
| `acervo` | caderno 07 — ciclo fechado | 34,718 | `428b5751ba579cb6` | 1/17 | `SEM_SOBREPOSICAO` |
| `acervo` | matriz de rastreabilidade — eixo bambu | 69,156 | `3ac2e5fa66a1f5d3` | 6/17 | `REDUNDANCIA_MEDIDA` |
| `acervo` | matriz por eixo — catálogo BAMBUSC | 6,212 | `3ac8678efb2a0915` | 0/17 | `SEM_SOBREPOSICAO` |
| `acervo` | matriz de entidades e relações | 8,133 | `c4620968ca0d7323` | 0/17 | `SEM_SOBREPOSICAO` |
| `lab` | inventário de custódia BAMBU-SCIENCE | 88,497 | `dec50f80818ea7eb` | 2/17 | `REDUNDANCIA_MEDIDA` |
| `lab` | inventário de corpus MTCC Bamboo R4 | 111,644 | `632c79342ab6d646` | 2/17 | `REDUNDANCIA_MEDIDA` |
| `lab` | inventário de corpus R2 (auditoria local) | 4,789 | `289a268213d3ad50` | 2/17 | `REDUNDANCIA_MEDIDA` |
| `lab` | matriz de proveniência do corpus PU vegetal | 7,105 | `a6a3924a6559aa57` | 1/17 | `SEM_SOBREPOSICAO` |

Resumo: **1 conflito**, **4 redundância medida**, **0 redundância possível** (não verificada por leitura), **10 sem sobreposição** de âncoras.

`SEM_SOBREPOSICAO` não significa que o artefato é inútil — significa que ele não contém nenhuma das dezoito âncoras factuais usadas nas fichas. Um caderno pode tratar do mesmo tema com outras palavras e ainda assim não ser redundante.

## 3. Os quatro achados

### 3.1 O nome da professora, e a ficha que se apresentou como origem

A `U37` — os anais de 2018–2024 — já trazia, antes da ficha `03`:

> "A atuação no *LaPeCFaS (Laboratório de Pesquisas em Construções e Fazeres Sustentáveis)* deu-se sob a coordenação geral da **Profª. Dra. Tânia Cristina da Silva Cruz** (Faculdade UnB Planaltina — FUP)."

A ficha `03` §6 escreveu "Tânia Cristina Cruz" — **sem o "da Silva"** — e apresentou o dado como "achado aqui", declarando que o `02` não o tinha. O `02` de fato não tinha. O repositório tinha, com o nome completo e em posição de coordenação geral.

### 3.2 Quem coordenava o quê — a contradição que nenhuma rodada viu

Os anais atribuem a coordenação/orientação do projeto no IFB a um docente nomeado:

> "A prototipagem e montagem da unidade autotérmica de tratamento por vapor alcalino foram desenvolvidas no **IFB Campus Planaltina** (e não Samambaia), sob a coordenação/orientação do docente **Prof. Dr. Vicente Virgolino de Souza Neto**"

O relatório técnico final de 2021 diz outra coisa:

> "sob a coordenação do Mestre popular Fabio Takwara, pesquisador e desenvolvedor das técnicas e estudos aplicados"

As duas peças estão no repositório e as duas usam a palavra *coordenação*. A ficha `03` citou a segunda e **não registrou a primeira** — contradição de atribuição silenciosa, que é exatamente o defeito que o contrato manda preservar lado a lado. Ela foi resolvida em 10/12/2026 por declaração do autor: são duas coordenações de naturezas distintas — a institucional, perante o IFB, do docente que assinava os relatórios; a de campo e de aplicação do conteúdo, do autor.

### 3.3 O nome do tratamento: vapor alcalino ou vaporização de tanino

Os anais dizem "unidade autotérmica de tratamento por **vapor alcalino**". Os relatórios mensais de 2018 dizem "Sistema Integrado para Tratamento de Bambu por **Vaporização de tanino** e secagem em estufa a lenha". A ficha `03` adotou a segunda formulação e apresentou a primeira como inexistente no corpus.

### 3.4 "Nenhum instrumento localizado" — quando o repositório nomeia o acordo

A ficha `03` §7 declara: *"Contrato ou termo de cooperação UnB × IFB — não localizado"*. Os anais nomeiam financiamento e identificadores:

> "O projeto foi financiado pelo Edital de Extensão Educação, Trabalho e Integração Social (Acordo UnB / Ministério Público do Trabalho — PAJ 000608.2009.10.000/8-01). O vínculo de extensão encerrou-se formalmente em 2022 por determinação da reitoria com a finalização do ciclo do PEAC."

> "**Identificador Documental:** Processo `23098.014691.2018-20`"

Não é o mesmo instrumento (o acordo é UnB × MPT, não UnB × IFB), mas a ficha declarou ausência **sem ter olhado** o documento que nomeia acordo, número de PAJ e número de processo. A ausência continua verdadeira para o instrumento UnB × IFB; o que estava errado era declarar ausência sem ter procurado no próprio repositório.

### 3.5 O caderno 04, lido depois — e não mudou nenhuma conclusão

O `caderno-04-prototipo-conformidade-normas-ensaios.md` estava `NAO_LIDO` quando este instrumento foi escrito pela primeira vez, e era a lacuna mais grave registrada: a ficha `00` afirma que não há laudo, e o caderno da casa trata de ensaios. Foi lido por inteiro em 10/12/2026 — 543 linhas, versão 1.4, publicada no Zenodo com DOI `10.5281/zenodo.21780878`.

**Resultado: não há laudo lá, e o caderno diz isso.** Ele é revisão normativa, não relatório de ensaio. As duas afirmações que importam:

> "Não foi localizada norma única para o colmo natural condicionado, revestido e preenchido na configuração autoral." — §14, Limitações

> "O protótipo demonstra que uma configuração pode ser construída. A conformidade exige demonstrar que uma versão identificada cumpre requisitos definidos, sob processo controlado, para aplicação e exposição delimitadas." — §15, Conclusão

Ou seja: o caderno **não fornece a evidência que falta** e **não contradiz** a ficha — ele descreve o caminho que produziria a evidência. A afirmação de que não há laudo sai reforçada, não abalada, porque a peça mais próxima do assunto na casa declara explicitamente que não localizou enquadramento normativo para a configuração autoral.

**Duas coisas que a leitura acrescentou, e nenhuma é conclusão nova sobre a técnica:**

1. O caderno já pratica a disciplina do critério 7 — §13.1 lista "afirmações sustentadas" e §13.2 tabela "alegação → evidência → bloqueio enquanto ausente". O `04` desta frente não inventou a régua: ela tem precedente publicado na casa, e o instrumento agora o cita.
2. O front matter do caderno registra uma **decisão de identidade de 01/08/2026** — que o docente do IFB "Vicente Virgolino de Souza Neto" seria a mesma pessoa de "Vicente de Paulo Borges Virgolino da Silva". **O autor revogou essa decisão em 10/12/2026:** "o orientador Vicente Virgolino de Souza Neto não é a mesma pessoa de Vicente Paulo Borges Virgolino da Silva. O Vicente Virgolino da Silva é o coordenador encarregado. Este outro de Souza Neto eu não conheço." São duas pessoas distintas.

**O que isso custa a este instrumento:** a versão anterior deste parágrafo usava a identidade revogada para explicar as duas capas do relatório de 2020/2021. Retirado. Quem assina como orientador na capa PIBITI continua não identificado no corpus, e a ficha `03` §4 registra isso como enigma aberto. Fica também registrado que o `caderno-04` mantém no front matter a decisão revogada — é ato do autor, não deste curador, corrigir.

A consequência do item 2 é direta e está aplicada na ficha `03`: as duas capas do mesmo corpo de texto deixam de ser um enigma de autoria e passam a ser **dois enquadramentos institucionais coerentes** — a capa PIBITI traz o orientador da coordenação institucional do IFB; a capa ANEXO VII do PRO-GRUPOS é a via de extensão, onde a coordenação de campo é a do autor. Continua sem se saber quem redigiu o corpo, e isso segue não decidido.

## 4. O que foi extraído de novo, e se justifica

O que as fichas trazem e as dezesseis sínteses **não** tinham — medido por âncora zero:

- `767` (00 §1 — contagem de arquivos) — ausente em 12 de 16 artefatos pré-existentes
- `162` (00 §2.6 — ensaios destrutivos) — ausente em 13 de 16 artefatos pré-existentes
- `arruela` (02 §4 — proposição não executada) — ausente em 16 de 16 artefatos pré-existentes
- `7UWw7zRl5mw` (02 §2 — vídeo de 2012) — ausente em 16 de 16 artefatos pré-existentes
- `Roteiro de Ensaios` (04 U36 — plano de validação) — ausente em 16 de 16 artefatos pré-existentes
- `patented` (00 §3 / 01 §8 — contradição de PI) — ausente em 16 de 16 artefatos pré-existentes
- `pressurized` (01 §8 — formulação do formulário) — ausente em 16 de 16 artefatos pré-existentes
- `Spinoff` (01 §2 — prêmio) — ausente em 16 de 16 artefatos pré-existentes
- `Nascente` (00 §2.4/§2.5 — incubadora) — ausente em 15 de 16 artefatos pré-existentes
- `SUAP` (00 §2.1 — declaração do IFB) — ausente em 16 de 16 artefatos pré-existentes

Isso sustenta que a extração nova **não foi desnecessária em bloco**: a contagem de 767 arquivos, o documento "162", a proposição das arruelas, o id do vídeo de 2012 e o plano de ensaios de 2023 não estavam em nenhuma síntese anterior. O defeito não é ter extraído — é ter extraído **sem antes declarar o que já havia**, e com isso ter perdido quatro conflitos.

## 5. O que muda daqui para frente

1. Toda ficha nova desta frente abre com uma seção de reaproveitamento: quais artefatos pré-existentes foram lidos, quais foram descartados e por quê.
2. Contradição contra síntese pré-existente é registrada lado a lado, como as demais — e entra na tabela do `00` §3.
3. Antes de declarar `NAO_OBTIDO`, a busca varre o repositório, não só o disco. `NAO_OBTIDO` significa procurado **nos dois lugares**.

## 6. Limites

- A medição foi **por âncora**, não por leitura integral. Artefato `SEM_SOBREPOSICAO` pode conter redundância conceitual que âncora não pega.
- O `caderno 04` estava `NAO_LIDO` na primeira versão deste instrumento e foi lido por inteiro em 10/12/2026 (§3.5); segue `NAO_LIDO` o `caderno 05` não aberto nesta rodada, e os cadernos 01, 02, 03, 06 e 07 foram medidos só por âncora.
- Este instrumento não corrige as fichas 00–04 nesta rodada, exceto a `03`, onde a correção é de fato e não de redação: nome, atribuição de coordenação e declaração de ausência.

## 7. Estado

Primeira versão, 10/12/2026. **Não auditado.** Gerado por script a partir de `REAPROVEITAMENTO.json`; a tabela do §2 e as contagens dos §§2 e 4 são derivadas.
