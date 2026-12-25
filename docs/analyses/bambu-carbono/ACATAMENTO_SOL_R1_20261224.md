---
schema: ACERVO_INDICE_R1
gaveta: bambu-carbono
frente: BAMBU-CARBONO
titulo: "Acatamento do parecer externo (Sol) — pacote de auditoria R1"
tipo_documental: sintese-critica
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 1
data_revisao: 2026-12-24
---

# Acatamento do parecer externo (Sol) — pacote R1 (PR #507)

## 0. O que foi lido e o que o parecer diz

Parecer do auditor externo (Sol) sobre a PR #507 (`hermes/bambu-carbono-mapa-custodia-20261224`, head
`6a99ac0b4976af28c71214241ebbb6b83e7ed5e8`, mergeada em `a9d25f95`). Objeto: o mapa de custódia do pacote de
auditoria externa R1 (o pacote selado é a PR #500, mergeada em `cc43084a`, com alvo `5b9dad40`).

**Veredito: APROVADO COM RESSALVAS.** Integridade documental, disponibilidade da custódia e rastreabilidade
aprovadas; homologação científica **ainda não realizada**. O parecer declara a frente documentalmente apta à
auditoria externa de conteúdo.

Medições do auditor, conferidas e aceitas:

| Dimensão | Medição |
|---|---|
| PDFs localizados | 52/52 |
| Volume documental | 204,1 MB |
| SHA-256 dos PDFs (metadados do Drive) | 52/52 |
| Correspondência tabela × manifesto | 52/52 |
| Correspondência manifesto × resposta | 104/104 |
| Mapa no GitHub × cópia no Drive | idênticos |
| Manifesto no GitHub × cópia no Drive | idênticos |
| MANIFEST_ID | `BAMBU-CARBONO-AUDITORIA-EXTERNA-20261224-R1` |
| COMMIT_ALVO | `5b9dad40bf3c813ec73132689d05bf5974e0ff62` |
| HASHES_CONFEREM | sim |

## 1. Triagem dos achados

| # | Gravidade | Classe | O que estava errado | O que a verificação mostrou | O que mudou |
|---|---|---|---|---|---|
| F01 | BAIXO | acionável (contagem) | O corpo da PR #507 declarava 54 arquivos na pasta | A pasta tem **55** arquivos: 52 PDFs, o manifesto, o `MANIFESTO_SHA256.txt` e o mapa — o mapa entrou na pasta depois do selo, e a contagem do selo (`rclone check`: 54 matching files) ficou velha | Corpo da PR #507 corrigido, com a razão da diferença. Nenhum arquivo selado mudou: manifesto, resposta e mapa estão byte a byte como no selo. O parecer não recomenda PR nova só para a contagem, e não foi aberta |
| F02 | MÉDIO | limite declarado + decisão do soberano | A pasta e a subpasta de PDFs permitem leitura por qualquer pessoa com o link | Procede: é a permissão de qualquer pacote Sol entregue (o link que abre sem sessão é exigência da convenção de entrega). Integridade criptográfica não resolve direito de distribuição de obra de terceiro | O soberano decidiu, em 24/12/2026, **manter o link como está** (opção "a" apresentada com as três opções). O risco autoral fica declarado aqui e não é pendência do pacote |
| F03 | MÉDIO | limite declarado | As duas versões do estado da arte e os dois HTMLs constam do bloco `objeto`, mas não das 104 entradas de hashes | Procede: as 104 entradas são 52 fichas + 52 PDFs. Os quatro arquivos existem no commit-alvo, que é imutável | Nada muda na rodada R1. Se houver rodada R2 (selo novo), os quatro entram no bloco de hashes. O auditor declara, ele mesmo, que isso não exige nova selagem |

Nenhum achado ficou aberto na rodada. Limite declarado não vira ponto aberto.

## 2. Selo e bytes (medidos na `main` depois do parecer)

| Arquivo | sha256 (16 primeiros) | bytes | Commit |
|---|---|---|---|
| `AUDITORIA_SOL_BAMBU-CARBONO_MANIFEST_R1_5b9dad40.json` | `3d5c822979866d08` | 58.520 | `cc43084a` |
| `AUDITORIA_SOL_BAMBU-CARBONO_HASHES_RESPONSE_R1_5b9dad40.json` | `1d303605741c4589` | 24.382 | `cc43084a` |
| `MAPA_CUSTODIA_SOL_R1_5b9dad40.md` | `50a6663e6d2e6849` | 8.263 | `a9d25f95` |

O alvo auditado é `5b9dad40bf3c813ec73132689d05bf5974e0ff62`. O parecer não alterou objeto nenhum.

## 3. O que o parecer não perguntou

- **Se os 48 DOIs das obras científicas aparecem repetidos entre fichas** — conferido na criação do lote: 52
  fichas, sem DOI repetido.
- **Se os 4 arquivos fora dos hashes (F03) são os únicos artefatos derivados** — sim: `gerar_leitura_carbono.py`
  regera os dois HTML a partir dos dois `.md`; os `.md` são a fonte. Rodar o gerador reproduz o HTML (checks
  verdes: 11 partes e 10 seções).
- **Se os 52 PDFs do Drive são os mesmos do manifesto** — sim, por `rclone check --checksum`: 0 differences no
  ato do selo, e 55 arquivos hoje (F01).

## 4. Pendência real: a auditoria de conteúdo

O parecer fecha a integridade documental e abre, nomeada, a etapa seguinte: a **auditoria externa de conteúdo
da PR #500** (perguntas Q1–Q5 do manifesto — citação × página, número × sujeito, ausência, contagens,
atribuição). Essa etapa não foi feita e não é feita por este documento.
