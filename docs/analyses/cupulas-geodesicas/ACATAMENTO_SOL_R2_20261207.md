---
tipo_documental: sintese-critica
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 1
data_revisao: 2026-12-07
---

# Acatamento da reauditoria externa (Sol), rodada R2

Objeto auditado: `17-cupulas-geodesicas-edicao-de-leitura.md`, head `f0691030`. Veredito recebido:
`CORRIGIR_ANTES`. Todos os achados procedem. Nenhum foi contestado.

## Uma correção estrutural explica a maior parte dos achados

O Sol achou que o `sasahara-2025.pdf` custodiado era, na verdade, **PAHUJA; GHOSH; KUMAR (2025)**. Medido: a página 1
do binário traz *"Vivek Pahuja, Pradeep Kumar Ghosh, Anil Kumar — Experimental investigation of bond behavior between
bamboo and concrete"*. **Procede.** E o erro é meu, de origem: eu baixei o arquivo com o nome de outra obra, custodei
com esse nome, extraí unidades com esse nome, e escrevi o capítulo citando os números dele como se fossem de
Sasahara. O número verdadeiro de Sasahara — **1,72 ± 0,35 MPa, resultado próprio dele** — tinha sido retirado do
texto por uma "correção" minha. Ou seja: troquei dado certo por dado de outra obra.

O que ficou: Sasahara citado pelo dado dele (p. 52), e Pahuja citado pelo artigo dele, com os rótulos certos
(SD = Sikadur-32 LP; DF = Dr. Fixit — são epóxis, e o texto dizia "sulfato de sódio", que era outro erro meu).

## Tabela de acatamento

| achado | o que eu medi | ação |
|---|---|---|
| **A1** — cobertura confirmada, fidelidade à página contradita | a contagem de 132 estava certa como *correspondência*; a falha era de **atribuição** | corrigido pela raiz: unidades novas com o sha256 e o título da 1ª página declarados; nota de cobertura passa a 34 obras / 134 ocorrências |
| **A2 Sasahara** — PDF é de Pahuja | página 1 do binário: Pahuja, Ghosh e Kumar; o TCC de Sasahara é outro arquivo, na custódia da frente de bambu | texto corrigido: Sasahara 1,72 ± 0,35 MPa (p. 52); Pahuja com 0,59 → 2,17 MPa (3,7×) e 2,56 MPa (4,4×), Tabela 4, p. 11 |
| **A2 Harries** — bibliografia confunde artigo e manual | o que o texto descreve é o **manual** IStructE/Arup/INBAR que aplica a ISO 22156:2021, não o artigo | entrada bibliográfica reescrita para nomear o manual; a norma não é citada como se tivesse sido lida |
| **A2 Abanoz** — confirmado | chapa de 1,5 mm na p. 265 | nada a fazer |
| **A2 Lao** — higroscopicidade na p. 2 | medição por número impresso em cada folha: PDF p. 3 = **impressa 2** | texto e unidades corrigidos de p. 1 para p. 2 (duas ocorrências e duas unidades) |
| **A3 Resck** — narrativa não substitui referência | todo resultado instrumental de terceiro já tem autor, ano e página | nota "Sobre a voz" ampliada: declara que a primeira pessoa cobre só o que o autor fez e viu, e que os resultados de terceiro se sustentam sem ela |
| **A4 Meló** — confirmado | vedação de durabilidade mantida | nada a fazer |
| **A5 Rusinque** — conferir as duas colunas | **τmax**: 11 fatias, média **3,69 MPa**; **τpro** (tensão média): 4 valores, média **3,78 MPa** — que é o número impresso como "Media" | ver abaixo: não é divergência da fonte, é leitura de duas colunas |
| **Portaria IAP** — substituir pela regulamentação posterior | **Portaria IAP nº 59, de 15/04/2015**, art. 12, revoga a 125/2009 | capítulo reescrito: instrumento vigente, Anexo 1 com *P. aurea* em Categoria 1 |
| **içamento e flutuação** — hipóteses | o texto afirmava as duas como propriedade | passaram a condicional, com "nenhum dos dois testes foi feito" |
| **data da Rio+20** | Rio+20 foi em **junho** de 2012; o texto dizia julho | corrigido |
| **nome do sítio** | o Sol grafa "Gerânio" e o texto da frente de bambu grafa "Sítio Permacultural Gerânio"; o autor decidiu: o nome é **Geranium** | mantido "Sítio Geranium", que é a grafia do autor; a grafia da outra frente está errada e lhe foi apontada |

## A5 — a leitura reconciliada, e por que ela vale para as duas frentes

A Tabela 2 tem **duas colunas**, e o texto que as define está na p. 51: *"a tensão máxima (τmax) ao corte para cada
fatia … e a tensão media (τpro)"*.

- **τmax** — onze fatias, de 2,27 a 5,29 MPa; média aritmética **3,6891 → 3,69 MPa**.
- **τpro** — quatro valores, um por grupo (A 3,75 · B 3,35 · C 3,23 · D 4,79); média **3,7800 → 3,78 MPa**.

Somando os quatro valores de τpro chega-se exatamente ao 3,78 que a tabela imprime. **Não há contradição na fonte** —
havia leitura de uma coluna só. Documento de uso comum às duas frentes:
`LEITURA_RECONCILIADA_RUSINQUE_20261207.md`.

Um ajuste para a frente de bambu: o texto dela chama a segunda coluna de "limite proporcional". A fonte não usa essa
expressão em nenhum ponto; o nome que ela dá é **tensão média (τpro)**. Com essa troca de rótulo, as duas frentes
leem a mesma tabela do mesmo jeito.

## A descoberta normativa, que é maior que a correção

A Portaria 59/2015 não apenas mantém *Phyllostachys aurea* na Categoria 1 — ela **abre exceção**, no art. 3º,
parágrafo primeiro, ao *"uso ou consumo de produtos e/ou subprodutos resultantes do processo de controle de espécies
exóticas invasoras"*, e ao uso de espécimes mortos como matéria-prima.

Isso muda o argumento do capítulo. O que a norma proíbe é manter a planta viva, propagá-la e comerciá-la. O que ela
excepcionalmente permite é usar o que o controle produziu. A permissão já está escrita; o que falta é a ação de
controle organizada e o rastro do material. O capítulo passa a dizer isso — e passa a ter base normativa para a
proposta de transformar controle ambiental em formação, trabalho e produção territorial.

## Estado depois das correções

```
ANCORAS=113  PAGINA_EXATA=68  POR_FONTE=45  SEM_UNIDADE=0  →  PASS_PARCIAL
índice: 34 fontes · 167 unidades · 162 PASS · 5 REVISAR (vedações declaradas)
cobertura: 34 obras · 134 de 134 ocorrências com arquivo de unidades
custódia: 25 objetos declarados no ponteiro, incluindo os quatro deste acatamento
```

O que continua fora do alcance desta rodada, e está declarado: correspondência de citação **contra o PDF** só é
conferível nas obras cujo binário foi aberto nesta data; integridade do binário no provedor não é provada por hash.


## Acatamento da auditoria interna Teco R4 (15/12/2026)

`VEREDITO: CORRIGIR_ANTES` — um defeito novo, e ele estava em outra seção, não na que eu revisara.

| achado | o que eu medi | ação |
|---|---|---|
| **3,78 MPa ainda atribuído às onze fatias** — a seção de ligações de bambu dizia "cisalhamento interlaminar medido em 3,78 MPa de média … dispersão das onze fatias" | a média das onze é 3,69; 3,78 é a média dos quatro valores de τpro | corrigido: "**3,69 MPa** de média … onze fatias de τmax". O texto agora usa 3,69 no corpo e só nomeia 3,78 como a média de τpro |
| **invenção**: "a autora define τpro como a relação entre a carga máxima e a área" | a fonte (p. 51) associa essa relação a **τmax**, e apenas nomeia τpro como "tensão media" | a definição atribuída foi retirada; "a autora" → **"o autor"** (Camilo Andrés Rusinque Guatibonza) |
| **Sasahara com tratamento preservativo** — o extrato da p. 52 não mostrava | o método está na seção **5.2, p. 40**, Tabela 5, p. 41: banho quente e frio em **bórax e ácido bórico** a 2% | confirmado e citado no texto; unidade nova A27-U04 (p. 40) transcreve o método |

Contagem depois da correção: 34 fontes · **167 unidades** · 162 PASS · 5 REVISAR · cobertura 34 obras / 134 de 134.
