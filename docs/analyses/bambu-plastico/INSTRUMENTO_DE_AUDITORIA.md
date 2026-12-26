---
schema: ACERVO_INSTRUMENTO_AUDITORIA_R1
titulo: "Instrumento de auditoria externa — pacote de homologação R3 — plástico de bambu (BAMBU-PLASTICO)"
gaveta: bambu-plastico
frente: BAMBU-PLASTICO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
manifest_id: BAMBU-PLASTICO-AUDITORIA-SOL-20261224-R3
auditor_destinatario: Sol (auditor externo)
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
data_revisao: 2026-12-24
---

# Instrumento de auditoria externa — pacote de homologação R3

**Para:** auditor externo (Sol), com acesso ao repositório público no GitHub.

O pacote R3 está selado sobre o commit de conteúdo **`0bd8b7a776b99e3b23ae4603fa360d9b4a32af81`**
(branch `hermes/bambu-plastico-correlacao-20261224`, PR #493 em draft). O manifesto
`AUDITORIA_SOL_BAMBU-PLASTICO_MANIFEST_R3_0bd8b7a7.json` e a resposta de hashes R3 foram publicados no
commit de empacotamento, depois do alvo. Ele traz `caminho_privado`, `sha256` e `bytes` de 34 fontes
(29 capturas próprias + 5 fontes primárias das gavetas irmãs) e de 28 extrações de texto (24 próprias +
4 da gaveta `bambu-passivo-ambiental`), além de 39 objetos do repositório.

## O que se pede

1. **Fidelidade à fonte das 15 fichas.** Cada citação literal entre aspas existe na fonte custodiada e na
   página declarada? (HTML: página INCONCLUSIVO; EFSA 2019 em XML: passagem localizada, sem paginação
   impressa.)
2. **Números e sujeitos.** 15 e 2,5 mg/kg; 748/644/104/580/21; um terço vs 15% e 60×; 3/20 e
   333/266/191 mg/kg; 35,90% vs 2,33% vs 0,00%; 0,2 mg/dm²; revogação de FCM 96 em 1/08/2023 e transição
   1/02/2025–31/01/2026; US$ 18.243.698 / 156.833 / 317.752 e ~5,3×; CCB 7,5 kg/m³, CCA 6,5 kg/m³,
   ligação interna 2,21/2,25/3,01 MPa, PU de mamona 20–40% vol., PU +261%/+373% e anéis −78%.
3. **Ausências e não medido.** «0 ocorrências de bambu» nas normas; «nenhuma fonte nomeia sacola»;
   «norma brasileira não nomeia carga vegetal»; lixiviação, envelhecimento e fim de vida do painel não
   medidos. Ausência de termo não é proibição expressa.
4. **Correlação e hipótese.** A seção de correlação e o trecho inserido no texto final citam as fichas
   canônicas (Bertolini 2011/2014, Zaia 2015, Lopes 2021; Napolitano 2024; lacuna L1) sem duplicar ficha,
   e **não** apresentam o encapsulamento em PU vegetal como neutralização química demonstrada.
5. **Atualização regulatória.** EFSA 2019 (FCM 96: madeira não tratada), Reg. (UE) 2023/1442 (revoga
   FCM 96 e FCM 121) e Reg. (UE) 2025/2240 (transição). O que a EFSA decidiu vale para madeira não
   tratada e cita bambu; a passagem ao bambu preservado é analogia de método.
6. **Texto final para leitor leigo.** `LEITURA_almanake_artigo_20261224.html` reproduz o dossiê sem
   afirmar além das fichas e sem dados de editoria interna.
7. **Custódia.** 29 capturas próprias (12 PDF, 13 HTML, 3 JSON, 1 XML), 24 extrações próprias; o
   `MANIFESTO_SHA256.txt` privado tem 30 linhas (29 capturas + registro); 5 fontes primárias das gavetas
   irmãs. Hashes conferidos em disco na geração.

## Onde está o material

| artefato | caminho no repositório |
|---|---|
| Índice da gaveta | `docs/analyses/bambu-plastico/index.md` |
| Texto final para leitor leigo | `docs/analyses/bambu-plastico/LEITURA_almanake_artigo_20261224.html` |
| Correlação candidata + quadro comparativo | `docs/analyses/bambu-plastico/CORRELACAO_CIENTIFICA_PASSIVO_PU_20261224.md` e `QUADRO_COMPARATIVO_PLASTICO_BAMBU_PASSIVO_PU_20261224.csv` |
| Custódia do tópico e adendo EFSA/UE | `CUSTODIA_P2_20261223.md`, `CUSTODIA_ADENDO_EFSA_UE_20261224.md` |
| As 15 fichas | `ficha-*.md` |
| Fichas canônicas cruzadas | `docs/analyses/bambu-passivo-ambiental/ficha-*.md`, `docs/analyses/pu-vegetal/` |
| Manifesto R3 (corrente) | `AUDITORIA_SOL_BAMBU-PLASTICO_MANIFEST_R3_0bd8b7a7.json` |
| Resposta de hashes R3 | `AUDITORIA_SOL_BAMBU-PLASTICO_HASHES_RESPONSE_R3_0bd8b7a7.json` |
| Índice de selos | `SELOS.md` |

As fontes primárias (12 PDF, 13 HTML, 3 JSON e 1 XML próprios, mais 5 PDFs das gavetas irmãs) e as
extrações são de terceiros e ficam em custódia privada, cada uma com `caminho_privado`, `sha256` e
`bytes`. O auditor que só lê o GitHub confere os hashes declarados e as citações na extração; para abrir
o binário, pede o diretório privado a Fabio.

## O que esta auditoria não é

Não é aprovação de merge, não homologa (homologação é ato do soberano), não pede minuta normativa nem
parecer jurídico e não audita runtime, código ou governança. «Aprovado com ressalvas» é resposta
aceitável; elogio não é resposta.

## Limites e defeitos conhecidos declarados

- O corpo pago da GB 18580-2025 não foi adquirido.
- O PDF paginado da EFSA 2019 não foi acessado (403); a leitura usa o XML integral aberto.
- Normas ABNT pagas (NBR 16828-1, NBR 17043, NBR 10004-1 e -2) não foram adquiridas.
- A auditoria interna Teco R1 cobre as 12 fichas anteriores; não cobre as 3 fichas novas, a correlação
  nem o texto final.
- «Ausência de norma brasileira que nomeie carga vegetal» é conclusão de busca aberta, não resultado
  jurídico.
- As 15 fichas seguem em `em-revisao-documental`; nada homologado.
