---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Adendo de custódia (24/12/2026) — parecer EFSA 2019 (FCM 96) e atualização regulatória UE (2023/1442 e 2025/2240)"
responsavel_curadoria: Fabio Takwara
data_revisao: 2026-12-24
gaveta: bambu-plastico
frente: BAMBU-PLASTICO
versao: 1
assistencia_documental: "agente de IA, sujeito a revisao humana"
---

# Adendo de custódia — EFSA 2019 e atualização regulatória europeia

**Totais após o adendo (24/12/2026): 29 capturas (22 arquivos de 18 fontes P2 + 7 capturas de
aprofundamento) e 30 linhas no `MANIFESTO_SHA256.txt` do diretório de custódia privada (29 capturas + o
registro).** Composição: 12 PDFs, 13 HTML, 3 JSON, 1 XML. Registro:
`REGISTRO_CUSTODIA_P2_20261223.json` (sha256 `f025cdb04da33692…`); manifesto privado sha256 `4b8d46c3a0de42be…`.

## O que entrou

| id | fonte | arquivo | sha256 |
|---|---|---|---|
| P2-16 | EFSA (CEP), EFSA Journal 2019;17(11):5902 — parecer sobre FCM 96 e critérios para materiais vegetais | `21_efsa_2019_fcm96_5902.xml` (texto integral, Europe PMC PMC7008924) | `6e5d20524946e4ecd3e7824e93b6940d899cca34918070ec634d89843a06a699` |
| P2-17 | Regulamento (UE) 2023/1442 — revoga FCM 96 (madeira não tratada) e FCM 121 (ácido salicílico) | `26b_boe_2023_1442.html` (BOE, espanhol) | `88f87963e15f6b076588b3cb7ded076fdb7d71a851330773614f7f91a26b0f05` |
| P2-18 | Regulamento (UE) 2025/2240 — medidas transitórias do Reg. 2023/1442 | `27c_boe_2025_2240.pdf` (BOE, espanhol, 3 p.) | `a4d5832677c1a6c4c78e52a47318b291a3b4c86bd7ea97f4a90b5cd364f3007a` |

Extrações em `_texto/`: `21_efsa_2019_fcm96_5902.txt`, `26b_boe_2023_1442.txt`, `27c_boe_2025_2240.txt`.

## O que mudou na lacuna declarada

- O **parecer EFSA 2019** era lacuna em `CUSTODIA_P2_20261223.md` («tentado em 23/12/2026, devolveu 403»).
  Agora está custodiado como **texto integral XML** (licença CC BY-ND, Europe PMC); **o PDF paginado
  continua indisponível** (Wiley/EFSA 403). Citações conferem; localizador é por seção, não por página.
- A **atualização regulatória identificada** é a revogação de FCM 96 pelo Reg. (UE) 2023/1442 (desde
  1/08/2023) e a transição do Reg. (UE) 2025/2240 (primeira comercialização entre 1/02/2025 e
  31/01/2026; após, até decisão do pedido).
- A **nota do grupo FCM 2020 (P2-05)** permanece válida quanto ao bambu (não autorizado) e à madeira
  (existia autorização em 2020); a leitura atualizada é: em 2023 a autorização de madeira foi revogada.

## Verificações

- 29 capturas: sha256/bytes conferidos contra o `MANIFESTO_SHA256.txt` privado (29/29 + registro).
- Duplicatas de captura com defeito (HTML devolvido no lugar de PDF, ou vazio) foram removidas e não
  entraram no manifesto.
