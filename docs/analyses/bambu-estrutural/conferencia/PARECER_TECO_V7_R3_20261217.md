---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Parecer Teco — versão 7 do estado da arte estrutural (rodada 3, rodada 3, esforço high) — APTO_COM_RESSALVA"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
auditor: "Teco (codex exec, gpt-6-luna, esforço high)"
data_auditoria: 2026-12-17
responsavel_curadoria: Fabio Takwara
fonte_primaria: "ESTADO_DA_ARTE_ESTRUTURAL_V7.md — documento único, 100 fichas custodiadas + 2 externas"
---

# PARECER TECO — v7 do estado do arte (rodada 3)
AUDITORIA: ESTADO_DA_ARTE_ESTRUTURAL_V7.md, pós-acatamento da rodada 2  
MODELO: gpt-6-luna (esforço high)  
DATA: 2026-12-17

## Veredito
VEREDITO: APTO_COM_RESSALVA  
Os reparos fecham, salvo a afirmação “pH acima de 12”, que não está ancorada na passagem citada.

## Verificação dos reparos (F01–F07)

| # | Reparo fecha? | Defeito novo? | Observação |
|---|---|---|---|
| F01 | Sim | Não | A frase e a tabela distinguem as quatro obras fora das 102 entradas da tese de Siqueira, citada acima e incluída na bibliografia. |
| F02 | Sim | Não | As três afirmações negativas delimitam o alcance às 100 obras custodiadas; o front matter distingue essas obras das duas externas. |
| F03 | Sim | Não | O exemplo de Manaus saiu. A faixa de equilíbrio de 12% a 18,5% para cidades colombianas está atribuída à p. 249 (PDF p. 6). |
| F04 | Parcialmente | Não | Foram retiradas as afirmações sobre lignina, hemicelulose e evolução temporal. Porém, a passagem citada não dá o valor “pH acima de 12”; ver G01. |
| F05 | Sim | Não | A definição distingue o limite para bambu ou madeira do limite para concreto armado, atribui-os à norma peruana e cita p. 110 (PDF p. 12). |
| F06 | Sim, com a justificativa informada | Não | A declaração de IA não descreve procedimento interno. Considero justificada a manutenção de `estado_documental` como metadado obrigatório do esquema, embora o campo continue expondo o estado documental. |
| F07 | Sim | Não | Os três verbetes removidos de I permanecem definidos em D/E; não encontrei referência quebrada causada pelo corte. |

## Achados (novos)

### G01 — “pH acima de 12” sem âncora na passagem citada
- Gravidade: menor
- Tipo: PAGINA
- Onde: Parte I, seção “O que estas obras juntas revelam”, linha 319.
- O texto diz: “o meio fica com pH acima de 12” e cita Sasahara (2025, p. 21).
- A ficha diz: Sasahara registra a incompatibilidade do pH do concreto com o bambu e, atribuindo a afirmação a Ferreira (2020), diz que a alcalinidade destrói a camada de fibras de celulose. A passagem transcrita na ficha não informa pH numérico.
- A fonte diz: Na passagem indicada, a alcalinidade é relacionada à destruição da camada de fibras de celulose; não há valor de pH nela.
- Por que é defeito: A citação não fecha o valor numérico, o sujeito e a página conforme a régua desta rodada.
- Correção proposta: Ancorar “pH acima de 12” em fonte e página que informem esse valor ou retirar o número.

## Amostra numérica

| Seção | Conferidas | Fecharam | Não fecharam |
|---|---:|---:|---:|
| Parte I — obras externas e escopo do corpus | 2 | 2 | 0 |
| Parte I — umidade e deriva alcalina | 3 | 2 | 1 |
| Parte I e Parte II — deriva sísmica | 1 | 1 | 0 |
| Parte II — densificação | 1 | 1 | 0 |
| Parte II — capacidade de coluna | 1 | 1 | 0 |
| **Total** | **8** | **7** | **1** |

A amostra cobriu: quatro obras externas e 102 entradas; 100 obras custodiadas e duas externas; 478 corpos de prova e os intervalos e percentuais de umidade; pH acima de 12; deriva de 7,6 por mil e limites de 10 e 7 por mil; MOR de 170 a 312 MPa e quatro ciclos contra um; capacidade de coluna de 35,04 a 4,06 kN. Os grupos numéricos conferidos fecham, exceto o pH acima de 12.

## Contagem por tipo
PAGINA 1

## O_QUE_ESTA_RODADA_NAO_PROVA

- Não reaudita integralmente as 100 fichas custodiadas nem todas as afirmações e citações do documento.
- Não verifica integralmente as obras externas conhecidas apenas por resumo ou reportagem.
- Não atesta segurança de projeto nem substitui ensaio ou conferência normativa independente.

## PAGINAS_LIDAS da peça
31 de 31 seções de segundo nível: Parte I (20 seções); Parte II (glossário A–I, 9 seções); Parte III (“Referências” e “Lacunas de referência declaradas”).