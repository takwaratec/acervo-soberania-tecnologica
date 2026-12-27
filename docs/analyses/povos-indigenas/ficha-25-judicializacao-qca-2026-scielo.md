---
tipo_documental: ficha-cientifica
estado_documental: em-revisao-documental
titulo: "Decodificando a judicialização das terras indígenas (QCA, 2026)"
data_revisao: 2026-12-27
responsavel_curadoria: Fabio F. Resck
gaveta: povos-indigenas
frente: POVOS-INDIGENAS
publico_alvo: "quem pesquisa demarcação, violência e condições de vida dos povos indígenas no Brasil"
escopo: "artigo de periódico (SciELO) sobre judicialização das terras indígenas"
licenca: "CC BY 4.0"
doi: sem-doi-registrado
fonte_primaria: "Decodificando a judicialização das terras indígenas (QCA, 2026) — 27 p., PDF custodiado no lote LOTE-MTCC-POVOS-INDIGENAS-20261216-R1"
pacote_privado: "mtcc-povos-indigenas-20261216"
motores: "emissor_r38.py + motor_r38.py + selo_r38.py (LOTE-MTCC-POVOS-INDIGENAS-20261216-R1)"
selo_documento: "SELO_25-judicializacao-qca-2026-scielo.pdf.json"
declaracao_ia: "produção assistida por inteligência artificial; conferência na fonte e homologação são humanas"
---

# Decodificando a judicialização das terras indígenas (QCA, 2026)

## O que a fonte é

Documento custodiado no lote `LOTE-MTCC-POVOS-INDIGENAS-20261216-R1` como `25-judicializacao-qca-2026-scielo.pdf`: **27 páginas**, 507643 bytes, sha256 `8655f9c2de2cf12cdfc06f307a7c5d78c563f3d7cede7e472a4f304a6c516534`, sem DOI registrado. É um artigo de periódico (SciELO) sobre judicialização das terras indígenas.

## O que a fonte sustenta

- O medido no lote: **387 blocos** no crivo, **217 âncoras de corpo** (corpo 217, fragmento 130, legenda 8, nao_analisavel 30, numeracao 2).
- As peças de leitura da gaveta citam esta fonte com página e conferem o que o texto afirma (ver `index.md` da gaveta).

## Limites declarados

- A contagem é textual, bloco a bloco; um dado pode tratar do tema sem usar a palavra.
- Contagem de ocorrências não substitui a análise de seção; a peça que cita esta fonte registra o que foi efetivamente lido.
- A página citada nas peças é a página do PDF, não a impressa quando as duas divergirem.

## Registro do motor (MTCC R38)

Lote `LOTE-MTCC-POVOS-INDIGENAS-20261216-R1`, documento `25-judicializacao-qca-2026-scielo.pdf`, 27 páginas, 387 blocos, 217 âncoras de corpo. Unidades: **16 ACEITA**, 133 REVISAR, 68 EXCLUÍDA. O emissor não derivou papel semântico para os blocos de corpo (papel UNKNOWN). Selo: `SELO_25-judicializacao-qca-2026-scielo.pdf.json` (delivery_id `f14ab6ae032dbd240774c5cd60d9da53b5431e3691f62fbd76d41508f4465cfb`).

Fonte do binário: custódia local da frente, `_privado/governanca-operacional/mtcc-povos-indigenas-20261216/fontes/25-judicializacao-qca-2026-scielo/original.pdf`; sha256 do PDF `8655f9c2de2cf12cdfc06f307a7c5d78c563f3d7cede7e472a4f304a6c516534`.
## Apropriação analítica R4

Soares, Costa e Valentim perguntam por que alguns territórios indígenas chegam ao Judiciário. Usam QCA crisp-set em 74 casos — 57 judicializados no Supremo e 17 não judicializados — testando combinações de conflito econômico/fundiário, ineficiência estatal, desenho institucional e marco temporal. O método procura condições necessárias e configurações suficientes, não um efeito médio.

O artigo desloca a explicação de uma causa isolada para combinações: conflito e falha institucional assumem efeitos distintos conforme o desenho de reconhecimento. A explicitação do universo e da codificação torna a comparação auditável e inclui casos que não foram judicializados.

A codificação binária e a seleção dos 74 casos limitam generalização; QCA não prova causalidade histórica para todos os povos. O artigo não aborda Ceilândia, mas qualifica a relação entre demarcação, marco temporal e arena judicial (SOARES; COSTA; VALENTIM, 2026).

O mérito metodológico está em manter também os 17 casos não judicializados como contraste e em testar configurações, em vez de selecionar apenas litígios famosos. Isso permite perguntar por que conflitos semelhantes não produzem sempre a mesma arena institucional. A ficha deve, porém, conferir no artigo a definição de cada condição e o limiar de codificação antes de transpor a fórmula para outro conjunto de terras; a QCA explica o conjunto analisado, não uma lei universal da judicialização.

O artigo informa a procedência do universo: 57 casos judicializados foram selecionados a partir do site do STF e 17 não judicializados vieram de uma base usada em pesquisa anterior; os autores qualificam o conjunto como amostra não representativa (p. 8). As quatro condições são conflito econômico/fundiário (CONF), ineficiência estatal (INEF), desintrusão (DESIN) e aplicação do marco temporal (MTEMP), codificadas como presença/ausência em QCA crisp-set (pp. 9–10). O resultado não é uma correlação bivariada: a minimização booleana trabalha com soluções complexa, parcimoniosa e intermediária, mas a interpretação substantiva é restringida à intermediária, com limiar de consistência 0,75 e processamento no fsQCA 3.1b (p. 14).

Na solução complexa, por exemplo, CONF*~INEF apresenta cobertura bruta 0,362069 e consistência 0,913043; CONF*MTEMP apresenta cobertura 0,310345 e consistência 0,947368; a solução total tem cobertura 0,741379 e consistência 0,895833 (p. 15). Os autores concluem que conflitos econômicos e fundiários estão na raiz da judicialização, inclusive quando a ineficiência estatal não está presente (pp. 16–18). Esses valores descrevem suficiência/configuração no conjunto analisado, não probabilidade de uma terra ser judicializada. A fonte não observa o Distrito Federal ou Ceilândia como caso urbano e não permite transportar a fórmula para essa população.
