---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Parecer Teco — versão 6 do estado da arte estrutural (rodada 3, pós-acatamento, esforço high)"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
auditor: "Teco (codex exec, gpt-6-luna, esforço high)"
data_auditoria: 2026-12-17
responsavel_curadoria: Fabio Takwara
fonte_primaria: "ESTADO_DA_ARTE_ESTRUTURAL_V6.md pós-acatamento da rodada 2; 88 fichas; 72 textos extraídos Advances"
---

# PARECER TECO — v6 do estado da arte (rodada 3, pós-acatamento)
AUDITORIA: ESTADO_DA_ARTE_ESTRUTURAL_V6.md, pós-acatamento da rodada 2  
MODELO: gpt-6-luna (esforço high)  
DATA: 2026-12-17

## Veredito
VEREDITO: REPROVADO

B01 separa corretamente anéis e painéis, mas ainda associa a redução de 78% a um valor de referência que pertence a outro grupo experimental; B04 também deixa um uso de “fidelidade” na prosa.

## Verificação dos reparos (B01–B04 e A01–A06)

| # | Reparo fecha? | Defeito novo? | Observação |
|---|---|---|---|
| A01 | Sim, na aritmética | Não identificado | 54 linhas → 53 obras distintas; 53 − 5 duplicidades = 48. A lista bruta de triagem não está no material para reconstruir as 54 linhas. |
| A02 | Sim | Não | 52 + 48 = 100; os status listados somam essas contagens. As 2 obras externas aparecem separadas. |
| A03 | Sim | Não | “Comparações pontuais entre espécies, não transferência” é coerente com as comparações citadas; não afirma que elas validem transferência de valores. |
| A04 | Sim | Não | “Densidade” acompanha a unidade g/cm³ e evita chamar a grandeza de densidade relativa. |
| A05 | Sim, quanto ao escopo | Não | A lacuna está delimitada ao corpus; o ensaio externo é atribuído ao resumo e a leitura incompleta fica explícita. |
| A06 | Sim, com ressalva | Não | O histórico operacional e os termos apontados foram em geral removidos ou explicados. |
| B01 | Parcialmente | Sim, maior | Anéis e painéis estão separados e os valores de flexão/carga dos painéis fecham. Porém, na seção de indústria, 5,7/76,0 é comparado diretamente a 2,8/29,1 e associado à redução de até 78%. O primeiro par pertence à referência do ensaio em temperatura ambiente; a redução de até 78% compara o grupo de referência da câmara de umidade com o grupo não tratado após 30 dias. |
| B02 | Sim | Não | A divergência aparece como 21,93 MPa nas tabelas e 21,92 MPa no texto, com atribuição à própria fonte. |
| B03 | Sim, como atribuição | Não | A frase agora diz que a alegação vem do resumo e informa que a fonte integral não foi lida. O material não permite verificar o resumo independentemente. |
| B04 | Parcialmente | Não | As três substituições descritas no acatamento foram aplicadas, mas a seção “Aritmética de entrada do lote novo” ainda diz “auditoria de fidelidade”. |

## Achados (novos)

### C01 — Redução de 78% dos anéis usa referência de outro grupo experimental
- Gravidade: maior
- Tipo: VALOR
- Onde: “Indústria, processo e obra construída: o que o lote novo mede”, parágrafo dos painéis-sanduíche.
- O texto diz: “Nos **anéis** sob compressão, a rigidez caiu de 5,7 GPa / 76,0 MPa para **2,8 GPa / 29,1 MPa** em 30 dias — redução de até 78 %”.
- A ficha diz: 5,7 GPa / 76,0 MPa são os valores de referência do bloco “Time factor at R.T.”; 2,8 GPa / 29,1 MPa são os anéis não tratados após 30 dias no bloco “Humidifying chamber (100 % RH)”. Para esse segundo bloco, a referência é 12,6 GPa / 132,7 MPa (Tabela 5, p. 6).
- A fonte diz: A Tabela 5 separa “Time factor at R.T.” de “Humidifying chamber (100 % RH)”. O texto declara reduções de até 78% após 30 dias a 100% RH (p. 4); a Tabela 5 registra 12,6/132,7 na referência da câmara e 2,8/29,1 após 30 dias (p. 6). A mesma tabela registra 5,7/76,0 como referência em temperatura ambiente (p. 6).
- Por que é defeito: A redução de até 78% não decorre da comparação 5,7/76,0 → 2,8/29,1. Essa comparação mistura referências distintas e produz percentuais menores.
- Correção proposta: Para a redução de até 78%, comparar 12,6 GPa / 132,7 MPa com 2,8 GPa / 29,1 MPa, identificando a referência da câmara e os anéis não tratados após 30 dias a 100% RH; manter 5,7/76,0 identificado como referência em temperatura ambiente.

### C02 — “Auditoria de fidelidade” permanece na prosa
- Gravidade: menor
- Tipo: ESTILO
- Onde: “Aritmética de entrada do lote novo”.
- O texto diz: “a marca de conferência das 48 novas vem da auditoria de fidelidade”.
- A ficha diz: N/A — terminologia editorial da peça.
- A fonte diz: N/A.
- Por que é defeito: A expressão mantém o termo editorial que B04 buscava substituir por uma descrição direta do que foi conferido.
- Correção proposta: Trocar por “a conferência entre ficha e fonte das 48 novas” ou formulação equivalente.

## Amostra numérica

| Seção | Conferidas | Fecharam | Não fecharam |
|---|---:|---:|---:|
| Indústria — compressão dos anéis, valores de referência e 30 dias | 1 grupo | 0 | 1 |
| Indústria — carga máxima dos painéis compactos, 8 e 30 dias | 1 grupo | 1 | 0 |
| Indústria — módulo de flexão dos painéis compactos | 1 grupo | 1 | 0 |
| Colmo — σ33 de Manggapis, texto versus tabelas | 1 grupo | 1 | 0 |
| Indústria — MOR de placas de forro, mínimo e máximo | 1 grupo | 1 | 0 |
| Indústria — MOE de placas de forro, mínimo e máximo | 1 grupo | 1 | 0 |
| Indústria — levantamento fotogramétrico: fotos, volume e duração | 1 grupo | 1 | 0 |
| Aritmética de entrada — 53 obras distintas, 5 duplicidades, 48 fichas | 1 grupo | 1 | 0 |

Amostra cruzada com as fichas e os marcadores de página nas fontes: Napolitano, Tabela 5 (p. 6) e Tabela 7 (p. 8); Manggapis (p. 7); Atoyebi (pp. 5–6); Barrile (p. 6). A contagem de 53 − 5 = 48 foi conferida contra a explicação do lote e as contagens declaradas.

## Contagem por tipo

VALOR 1 · ESTILO 1

## O_QUE_ESTA_RODADA_NAO_PROVA

- Não reconstituí as 54 linhas brutas da triagem; a lista não está no material fornecido.
- Não conferi independentemente o resumo externo de Vengala & Rao nem a fonte integral, que não está custodiada.
- A amostra dirigida não é reauditoria linha a linha das 100 obras citadas nem das 88 fichas anteriores.

## PAGINAS_LIDAS da peça

13 de 41 seções de segundo nível: “Como o lote novo foi lido”; “O que o lote novo acrescenta sobre o colmo como elemento”; “O desempenho sísmico: o teste final, ensaiado uma vez”; “Sísmico e dinâmico: o que o lote novo abre”; “Indústria, processo e obra construída: o que o lote novo mede”; “A base normativa e o que o lote novo acrescenta”; “O que estas obras juntas revelam”; “O que o lote novo não fecha”; “O que fazer com isso”; “O que a auditoria externa achou fora do corpus”; “Aritmética de entrada do lote novo”; “Referências”; “Lacunas de referência declaradas”.