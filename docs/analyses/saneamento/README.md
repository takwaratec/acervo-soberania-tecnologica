---
schema: ACERVO_README_GAVETA_R1
gaveta: saneamento
frente: SANEAMENTO
tipo_documental: indice-tematico
aberta_em: 2026-12-02T00:00:00Z
ledger_commit: PENDENTE_ADMISSAO_R4
titulo: "Saneamento — esgoto, água e resíduos sob pressão turística municipal"
estado_documental: em-revisao-documental
homologacao_automatica: false
versao: 1
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
---

# Saneamento

Gaveta do eixo de **saneamento sob pressão turística municipal**. Existe para tratar esgoto, água,
resíduos e drenagem de município brasileiro que recebe população flutuante — e não "temas ambientais
do acervo". O recorte é o do saneamento como infraestrutura de território que triplica de população em
temporada, com o raio-X nacional ao lado para dar escala e as alternativas descentralizadas como saída
técnica possível.

## O que esta gaveta trata

- **saneamento municipal em destino turístico** — esgotamento sanitário, abastecimento, resíduos,
  drenagem, e o que acontece com eles quando a população multiplica;
- **capacidade de suporte e sazonalidade** — métodos de capacidade de carga, população flutuante,
  razão leitos/habitante, o custo de infraestrutura dimensionada para o pico;
- **alternativas técnicas descentralizadas** — banheiro seco, fossa biodigestora, tanque séptico,
  wetland construído, filtro e biocarvão, com os números medidos de cada uma;
- **raio-X nacional** — déficit, cobertura, fossa rudimentar, internação por doença de veiculação
  hídrica, o que o SNIS e o Censo medem e o que eles não medem;
- **contaminação quando o rio enche** — o que a chuva faz com fossa e com balneabilidade, e o que a
  literatura mede disso.

## O que esta gaveta NÃO é

Nomear o que fica fora é o que impede a repetição do defeito de escopo:

- **não é saneamento rural genérico** — o recorte é o município sob pressão turística, não a política
  nacional de saneamento rural como fim;
- **não é bambu, cobre, boro nem PU vegetal** — mesmo quando a obra cita bambu em banheiro ecológico,
  ela entra aqui pelo saneamento; a química e a estrutura dos materiais ficam em `bambu-*`, `cobre`,
  `boro` e `pu-vegetal`;
- **não é soberania social** — desigualdade e política pública ficam em `soberania-social`; aqui o
  objeto é infraestrutura e território;
- **não é avaliação pós-ocupação** — comportamento de usuário em habitação fica em
  `avaliacao-pos-ocupacao`;
- **não é a coletânea de turismo em unidade de conservação** — UC aparece como território de caso,
  não como eixo próprio.

## Estado honesto

`SEM_FICHAS_MEDIDAS`. A gaveta nasce com este README e nenhuma ficha. Declarar cobertura que não
existe seria inventar medição.

O que existe hoje é **corpus medido, não ficha**: 95 obras distintas identificadas na varredura de
2026-12-02, 39 com binário custodiado no Drive e 56 fora. A etapa vigente da frente é **custódia antes
da produção de fichas** — nenhuma ficha nasce antes de o binário estar custodiado com hash conferido.

**Limite declarado:** 42 das 95 obras não têm PDF no disco nem no Drive. Enquanto isso durar, o corpus
não pode ser citado como "conferido na fonte" — apenas como "texto extraído, documento não custodiado".

## Como entra material aqui

1. o binário é custodiado primeiro (Drive, com `sha256` conferido contra o índice);
2. a ficha nasce depois, com `(documento, página)` em cada afirmação material;
3. o que não foi medido sai como `NAO_VERIFICADO` ou `NAO_ENCONTRADO`, nunca como número plausível;
4. a ficha entra por pull request; homologação é ato do soberano, não do agente.

## Proveniência da abertura

Frente `SANEAMENTO`, aberta por ordem do soberano em 2026-12-02. A base da abertura é a varredura
`MTCC-SANEAMENTO-VARREDURA-20261202-R1`, commit `e2a89b41`, que passou por auditoria interna
adversarial em três rodadas (Teco/Codex-Luna) com nove achados acatados e dois recusados com medição.
