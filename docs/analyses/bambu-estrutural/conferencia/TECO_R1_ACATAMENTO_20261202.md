---
tipo_documental: instrumento-de-pesquisa
titulo: "Acatamento do parecer TECO R1 — o que era erro meu, o que era defeito do brief, e o que era achado real"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
identificador: "acatamento do parecer TECO/BAMBU-SCIENCE/R1"
declaracao_ia: "cada achado do auditor foi medido no documento antes de acatar; o que não se confirmou está dito"
---

# Acatamento — TECO R1 (esforço `high`, 2026-12-02)

**Veredito do auditor:** `REPROVADO`. **Meu veredito sobre o veredito:** correto em 6 de 7 achados, com um
erro de identificação de branch que era **meu**, no brief.

O parecer nasceu em `/tmp/teco-bambu-science-r1/PARECER.md` (11.971 b). Ele auditou
`refs/pull/171/head` = `95bf52d9`, e não a branch que eu nomeei — porque a branch que eu escrevi no brief não
existe no remoto. Isso é falha minha de despacho, não dele.

## 1. Achados acionáveis e desfecho

| # | Achado | Medição minha | Desfecho |
|---|---|---|---|
| 1 | Seção de amortecimento e glossário afirmam que o corpus não tem ensaio em mesa vibratória, contradizendo a seção sísmica e a ficha PUMA | **Confirmado em 2 lugares** — resíduo da correção anterior, que eu apliquei na seção sísmica e não varri no resto do documento | `corrigido` — os dois passam a dizer "um ensaio em escala 1:20, nenhum em escala real" |
| 2 | Bibliografia atribui a revisão chinesa de conexões a "Revista Brasileira de Bambu" | **Confirmado** — a ficha identifica Hong et al., *Journal of Renewable Materials*, v. 7, n. 8, p. 713-730, DOI 10.32604/jrm.2019.07647 | `corrigido` — entrada refeita com autoria real |
| 3 | Contagem: texto diz 49 entradas, documento tem 50 | **Confirmado** — 48 com marca (29 PASS, 17 REVISAO, 2 ÁREA VIZINHA) + 2 externas = 50 | `corrigido` — "cinquenta entradas", e as 2 externas passam a se declarar `[EXTERNA]` |
| 4 | Texto diz "quatro entradas com campos incompletos" e lista cinco | **Confirmado** | `corrigido` — "cinco" |
| 5 | 1428 N e 693 N citados sem página | **Confirmado** — a ficha declara p. 8 (Tabela 3) e p. 9 (Tabela 4) | `corrigido` |
| 6 | 1,72 MPa da tese de 2025 não aparece no corpo, embora a obra esteja na bibliografia como `PASS` | **Confirmado** — omission minha: citei a passagem da alcalinidade e não o resultado medido | `corrigido` — parágrafo novo na seção de aderência com 1,72 ± 0,35 e 1,83 ± 0,28 MPa |
| 7 | "Cada ausência abaixo é uma obra que ninguém fez" é amplo demais | **Confirmado** — é exatamente o defeito de quantificador que eu já tinha cometido duas vezes nesta frente | `corrigido` — passa a "obra que **este corpus** não contém", com a distinção explícita |

**Achado que eu encontrei ao corrigir a classe (não estava no parecer):** a substituição parcial do número de
obras deixou o documento com **três contagens diferentes** — "vinte e quatro obras" no título da Parte I,
"24 fichas" na seção de lacunas, "38 obras / 18 das 38" na abertura. Nenhuma delas era a real. Corrigi todas para
as 48 fichas citadas e tirei o número do título, onde ele só envelhece.

## 2. O que eu NÃO acatei, e por quê

**2.1 "A correção da mesa vibratória não foi aplicada de forma consistente."** Acatei a inconsistência — mas o
fato é pior do que ele viu: eu tinha aplicado a correção **só na seção sísmica** e deixado as duas outras
menções intactas. O achado dele é o sintoma; a causa é que eu corrigi uma frase em vez de varrer a classe, que é
exatamente o que a disciplina de acatamento exige.

**2.2 "15 MPa vs 5 MPa" e "2,5 vs 1,5".** Ele mesmo descarta como contradição, e está certo: são tensões
admissíveis de norma contra valor experimental, e limite normativo contra recomendação prática.

**2.3 Sobre a branch.** Erro meu no brief: escrevi `docs/analyses/bambu-estrutural`, que é um **caminho**, não o
nome da branch — a branch é `hermes/bambu-leitura-integral-r1`. Ele resolveu pelo `refs/pull/171/head` e
declarou o descompasso da `main`. Gerador de brief passa a puxar o nome da branch de `git rev-parse
--abbrev-ref HEAD`, nunca de memória.

## 3. O que ele achou que eu não tinha: cobertura

Achado de maior valor da rodada, e todos verificados por mim antes de citar:

1. **SIQUEIRA, Thaís Pinto Lôbo (2025), COPPE/UFRJ, 236 p.** — vigas compósitas BLC + bioconcreto de bambu, com
   **ensaio de push-out** comparando conexão parafusada e entalhe + parafuso, e flexão a quatro pontos. **Custodiada**
   em `_privado/fontes-academicas/2025-siqueira-vigas-blc-bioconcreto/` (10.161.461 b, sha256 `ee91fb1e…`).
   Ela ataca, de uma vez, as duas lacunas mais caras do corpus: conexão e valor de compósito.
2. **ISO 7567:2024** — norma de produto para bambu laminado colado. Confirmada no catálogo da ISO. O texto discute
   a norma de projeto e não a de produto.
3. **ABNT NBR 17043:2023** — varas de bambu para uso estrutural (colheita, tratamento, classificação).
4. **TERAI (2024)** e **LI; SINGH; ZHOU (2024)** — aderência e vigas I com conectores; não lidos por mim, citados
   como pista.

**Nenhuma entrou na Parte III.** Entrar na bibliografia sem leitura integral seria o mesmo defeito que a auditoria
acabou de cobrar. Elas ficam numa seção declarada — "o que a auditoria achou fora do corpus, e que ainda não
entrou" — com o motivo explícito.

**Sobre o achado de alcalinidade (Ndububa e Otronyi, 2024):** o auditor indica que existe ensaio de concreto
armado com bambu sob solução alcalina com queda de resistência à flexão. **Não confirmei o DOI nem li o
trabalho**, e por isso ele não é citado no texto: entra apenas como pista na seção de lacunas, sem referência
bibliográfica.

## 4. O que o parecer NÃO pôde medir, e por que isso importa

Ele declara `NAO_CONFERIVEL — fonte fora do clone` para **todas** as 25 páginas amostradas: os PDFs estão em
`_privado/` e o CI proíbe PDF rastreado. A amostra de 25/25 mede **v5 → ficha**; a fidelidade **ficha → PDF**
continua dependendo da conferência que já foi feita à mão nas 9 fichas de Ghavami (442/462 literais).

Isso é uma limitação estrutural do arranjo, não do auditor. A forma de fechá-la é custódia de PDF acompanhada de
manifesto com sha256 por página — trabalho de outra rodada.

## 5. Estado depois do acatamento

```
v5 ............... 10.628 palavras · 50 entradas (48 marcadas + 2 externas) · 5 lacunas de referência declaradas
contagens ........ uma só, derivada da bibliografia: 48 fichas citadas, 29 PASS · 17 REVISAO · 2 ÁREA VIZINHA
correções ........ 7 acatadas + 1 de classe que eu achei corrigindo + 1 falha de brief
custódia nova .... Siqueira 2025 (236 p) — triagem, leitura integral pendente
gerador .......... DESATIVADO como fonte: os insumos em /tmp/insumos_v5 ficaram defasados em relação ao
                   documento. O v5 passa a ser editado diretamente, e regenerá-lo a partir dos insumos
                   reintroduziria os defeitos corrigidos aqui.
```

**O que este acatamento não faz:** não homologa o texto, não autoriza merge, e não fecha a fidelidade ficha → PDF.
