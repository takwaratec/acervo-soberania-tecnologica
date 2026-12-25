---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Recibo de execução R4 — nanocelulose e embalagens R2"
data_revisao: 2026-12-25
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA; revisão humana pendente"
gaveta: bambu-plastico
frente: BAMBU-PLASTICO
---

# Recibo de execução R4 — nanocelulose e embalagens R2

Este recibo preserva a execução R1 como histórico e registra a correção incremental R2. O índice
antigo da gaveta não entra no denominador novo: a R2 mede somente os trechos novos ou alterados nesta
execução, com uma unidade por item de lista e por linha de tabela.

## Resultado e cobertura

A coorte de primeira rodada foi fixada em dez documentos científicos/técnicos identificados por DOI. A contagem se limita a essa coorte, não a toda a literatura.

| Medida | Numerador/denominador | Resultado |
|---|---:|---:|
| Texto integral custodiado / identificado | 5/10 | 50% |
| Texto integral lido / custodiado | 5/5 | 100% |
| Texto integral lido / identificado | 5/10 | 50% |
| Fichas R4 candidatas / integral lido | 5/5 | 100% |

Integrais custodiados e lidos: Borges et al. (2018), Zhang et al. (2020), Lin et al. (2022), Casalini et al. (2023) e Zhang et al. (2024). Cada ficha permanece em revisão documental e não é homologada automaticamente.

Pendências da mesma coorte: Huang et al. (2024), DOI 10.1016/j.ijbiomac.2024.136249; Cainglet et al. (2025), DOI 10.1016/j.jcis.2024.09.060; Chen et al. (2023), DOI 10.1016/j.indcrop.2023.117539; Chen et al. (2024), DOI 10.1016/j.indcrop.2024.119427; EFSA CEP Panel (2021), DOI 10.2903/j.efsa.2021.6790. Os primeiros quatro não tiveram integral obtido por via autorizada nesta rodada; o PDF oficial EFSA respondeu HTTP 403. Não foram criadas fichas com base em resumo.

## Custódia

Lote: BAMBU-PLASTICO-NANOCELULOSE-R1_20261225  
Destino canônico: gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/BAMBU-PLASTICO-NANOCELULOSE-R1_20261225/  
Conta: Drive pessoal do titular, via remoto gdrive-pessoal-rw.  
Operação: rclone copy --checksum; não foi usado sync.  
Resultado provider: 5 arquivos, SHA-256 do provedor igual ao SHA-256 local nos cinco; rclone check em ambos os sentidos reportou 0 diferenças e 5 arquivos correspondentes por sentido. Leitura de retorno dos cinco arquivos também reproduziu tamanho e SHA-256 de origem. IDs de arquivo, bytes, licença e hashes estão no [manifesto de custódia](manifesto-custodia-nanocelulose-r1.json).

## Extração e conferência

XML JATS de três artigos obtido do Europe PMC e convertido em texto preservando seções, tabelas e legendas; HTML do artigo Frontiers extraído pela árvore DOM; PDF da UFV com camada de texto extraída por pypdf com marcadores de página. Não foi necessário OCR. Para o PDF, os dados foram confrontados com as páginas/tabelas indicadas nas fichas; nos artigos HTML/XML, os localizadores são seções, tabelas e figuras. As extrações extensas e o recibo privado ficam fora da documentação pública, na área privada permitida à gaveta.

A regra da coorte e dos denominadores foi registrada antes de fechar as frações: dez IDs únicos selecionados no intake R1; fonte integral conta como custodiada somente após cópia e verificação de SHA-256; “lida” exige extração integral revisada; ficha candidata conta somente após as oito seções preenchidas e identidade documental conferida. Resumos e buscas por trecho não contam como integral lido.

## Limites e pendências

As cinco fontes integrais não sustentam conclusão de segurança alimentar, custo, escala ou substituição de sacola/filme de supermercado. O artigo de 2023 tem divergência interna de temperatura entre resumo/método (1 °C) e legendas de duas figuras (0,5 °C); a divergência está preservada na ficha e na síntese.

Este recibo registra execução documental, não revisão humana, validação de resultado científico, parecer regulatório ou homologação. O [estado da arte delimitado R1](estado-da-arte-nanocelulose-embalagens-r1.md), o [mapa de evidências](mapa-evidencias-nanocelulose-r1.md) e a [agenda revisada](agenda-pesquisa-nanocelulose-r1.md) mantêm as lacunas abertas.

## Registro de conferência de afirmações

O denominador foi fixado pela regra declarada no [registro de conferência](registro-conferencia-nanocelulose-r1.json): uma unidade por campo do frontmatter (arrays contam como um campo), parágrafo, item de lista e linha de dados de tabela; no índice, somente a seção R1 desta execução. O manifesto conta um objeto de verificação, cada fonte custodiada e cada pendência. Cabeçalhos e separadores de tabela não entram na contagem. A regra foi fixada antes da medição.

| Medida | Resultado |
|---|---:|
| Unidades R1 no histórico | 318 (317 `PASS`, 1 `NAO_MEDIDO`) |
| Unidades novas/alteradas medidas na R2 | 12 |
| `PASS` na R2 | 11 |
| `NAO_MEDIDO` na R2 | 1 |
| `PASS` no denominador R2 | 91,7% |

Cada unidade R2 tem identificador, arquivo, seção, linhas, amostra curta, veredito e base da conferência.
As unidades R1 continuam preservadas no JSON como histórico, mas AF-273 a AF-301 (29 unidades do
índice antigo) foram retiradas do escopo R2. A lista AF-303, antes agrupada, foi desagregada em cinco
itens (`AF-303-1` a `AF-303-5`) no histórico de correção. A unidade `NAO_MEDIDO` é uma pergunta de acesso da agenda,
sem resultado factual a medir; permanece no denominador. O registro não declara homologação científica.

## Correção do denominador e da granularidade

O denominador R2 foi fixado antes da conferência como: 12 unidades dos trechos novos ou alterados,
abrangendo o capítulo de segregação, as alterações R2 do estado da arte e da agenda, o recibo e os
metadados do registro. O índice histórico e os trechos R1 não reescritos ficaram fora dessa medição.
Não há porcentagem de cobertura do corpus científico: `PASS` indica conferência do texto e de seu
localizador documental, não validação científica nem homologação.
