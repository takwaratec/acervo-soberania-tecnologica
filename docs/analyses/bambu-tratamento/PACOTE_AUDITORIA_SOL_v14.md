---
schema: ACERVO_PACOTE_AUDITORIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Pacote de auditoria externa — v14: a edição de leitura do público, seção 1.1 nova e o acatamento das rodadas Teco R14 a R17"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
versao: 14
data_revisao: 2026-12-16
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "instrumento escrito com assistência de IA; hashes medidos por script no mesmo commit dos objetos"
---

# Pacote de auditoria externa — v14 (edição de leitura)

> **O que é este documento.** O v12 (peça v12 e apêndices) foi auditado pelo SOL em 14/12/2026 (PR #299, merge
> `355e0deb`, INTEGRIDADE=PASS 5/5); o v13 re-selou as correções desse parecer. Este v14 muda de **objeto**: o que
> se pede agora é o **artefato do leitor** — o HTML único com a peça e os três apêndices em edição de leitura,
> escrito desde a PR #305 e acrescido, na PR #307, da seção **1.1** e do tratamento de Liese na Parte 1.
> A peça auditada v12 e os apêndices de pesquisa **não mudaram** neste ciclo.

## 1. O objeto, e por que ele é outro

- **Objeto: o HTML de leitura** `LEITURA_tratamento-bambu-peca-e-apendices.html` — um arquivo, offline, sem nota de
  governança, com a peça (`Parte 1` a `Parte 8`) e os três apêndices em linguagem de leitor, mais bibliografia
  numerada. Fonte de texto: os quatro `LEITURA_*.md`; gerador: `gerar_leitura_com_apendices.py` (11 checagens).
- **O leitor não vê o cabeçalho de governança** (estado documental, versão, campos de curadoria): ele fica no
  `.md` original (`estado-da-arte-tratamento-bambu.md`) e nos apêndices auditados, não na leitura. Por isso o
  regime "bastidor" se mede no HTML, e o BRIEF declara que o cabeçalho não é objeto.
- **O que é novo desde a última leitura auditada** (PR #305, merge `01f62249`):
  1. **Parte 1, "Por que o tema importa":** Walter Liese é apresentado no primeiro uso e falado pelo que a fonte
     traz — cátedra de Biologia da Madeira, Universidade de Hamburgo (p. 1 da conferência de 1986).
  2. **Seção 1.1, "A técnica que chegou do estrangeiro sem a advertência que vinha junto":** a Green School (Bali)
     como vitrine; o relatório de avaliação do prêmio Aga Khan (2010) descrevendo o tratamento (submersão em banho
     de borax por 4 a 6 semanas, fólio 13); o registro do Arc (Archello, 2023: borax e ácido bórico, imersão de
     duas semanas ou fervura em câmara de 24 h, colmos perfurados de ponta a ponta); os três nomes (Garland,
     Liese, Stamm) com a ressalva de que o vínculo direto Garland–Liese é atribuição da escola/imprensa, não
     documento primário; a advertência de 1986 anterior à avaliação; a ACV do Acre (2025: 93% e 91%); o que isso
     autoriza e o que não autoriza; e a leitura social declarada como tese do autor (complexo de vira-lata).
  3. **Referência [10] = Shim (2010)** com localização (fólio 13 = p. 14 do PDF; fólio 11 = p. 12 do PDF) e
     **referência [11] = Archello (2023)**; a bibliografia foi renumerada pela ordem da primeira citação e tem
     **58 entradas**.
  4. **Nota de autoria** ajustada: o autor responde pelo texto; a leitura das obras e a conferência de números e
     páginas foram feitas com auxílio de agente de IA.

## 2. Onde está o material (na gaveta `docs/analyses/bambu-tratamento/`)

| Objeto | Caminho |
|---|---|
| Objeto auditado (HTML) | `LEITURA_tratamento-bambu-peca-e-apendices.html` |
| Fonte de texto (peça) | `LEITURA_estado-da-arte-tratamento-bambu.md` |
| Fonte de texto (3 apêndices) | `LEITURA_apendice-cadeia-e-risco.md`, `LEITURA_apendice-acabamentos.md`, `LEITURA_apendice-camada3-camada4-ipbc.md` |
| Gerador | `gerar_leitura_com_apendices.py` (mais `gerar_previa_tratamento.py`) |
| Ficha da Aga Khan | `../boro/fichas/aga-khan-2010-green-school-manutencao.md` |
| Ficha de Liese 1986 | `ficha-liese-1986-preservation-bamboo-service.md` |
| Acatamentos do ciclo | `ACATAMENTO_TECO_R14.md`, `ACATAMENTO_TECO_R15.md`, `ACATAMENTO_TECO_R16.md` |
| Registro auditado (fora do escopo) | `estado-da-arte-tratamento-bambu.md` (v12), `APENDICE_*.md`, `CAMADA3_CAMADA4_IPBC_20261214.md` |

## 3. O que conferir — cinco perguntas

1. **Bastidor zero.** O HTML não traz estado documental, contagem de seções/versões, nome de `.md`, hash, caminho
   local, "gaveta", "acervo", "frente", "custódia", "parecer", "auditoria". Índice (`<nav>`), "Parte N",
   "Apêndice X" e bibliografia numerada são conteúdo.
2. **A regra do soberano.** O artefato é destinado a público leigo; notas de governança, backstage de produção e
   declarações de auditoria são inadmissíveis. (A nota de autoria declara quem responde e com o que foi
   conferido; não relata o fazer.)
3. **Fidelidade da 1.1 e de Liese.** Cada afirmação é sustentada pela fonte citada, e a página citada contém o
   trecho. As duas fichas que ancoram o trecho viajam no pacote.
4. **O que o texto não pode dizer.** Que a Green School originou ou padronizou o método; que há exclusividade de
   fornecedor provada; que a ACV é medição de contaminação; que a distância entre a velocidade da técnica e a da
   advertência é causalidade provada — é tese do autor, dita.
5. **Referências nas duas direções.** Cada `[N]` citado tem entrada; cada entrada é citada; numeração pela ordem
   da primeira citação; ano/autor/página coerentes com o corpo.

## 4. Os defeitos que eu já conheço

1. **`pagina_pdf`** no medidor de voz (`mede_voz_da_peca.py`): 153 — é número de página declarado fora do padrão
   do medidor; não é número inventado.
2. **O relatório Aga Khan não viaja** (PDF de terceiro, 9,1 MB): viaja a ficha com os literais e os fólios; a
   conferência de página é pela ficha.
3. **A apreciação "é a obra mais citada deste conjunto"** é do autor: nenhuma citação externa a agrega.
4. **A página 1 da conferência de Liese** traz "Chair for Wood Biology, Hamburg University, Germany"; não traz o
   ofício ("engenheiro florestal") — por isso o texto diz "identificado na própria obra como titular da cátedra".
5. **Tabelas longas** no HTML podem estourar largura em telas pequenas; o gerador embrulha tabelas em
   `overflow-x:auto`.
6. **A seção 1.1 tem uma passagem de natureza estatística** (93%/91%) que vem de ACV por modelo, e o texto diz
   isso na própria frase.

## 5. Objeto auditado, com hashes (medidos no commit)

| Objeto | Bytes | SHA-256 (16 primeiros) |
|---|---|---|
| `LEITURA_tratamento-bambu-peca-e-apendices.html` | 230.321 | `ef5f9f2fea957aaf` |
| `LEITURA_estado-da-arte-tratamento-bambu.md` | 132.591 | `b96b79f2cc8f6eb9` |
| `LEITURA_apendice-cadeia-e-risco.md` | 21.448 | `9ff7e2eb68516c8e` |
| `LEITURA_apendice-acabamentos.md` | 21.616 | `9b3d1e7108bda753` |
| `LEITURA_apendice-camada3-camada4-ipbc.md` | 12.402 | `daa5648078f2d89c` |
| `ficha-liese-1986-preservation-bamboo-service.md` | 8.704 | `ab009c8d995ce7c8` |
| `aga-khan-2010-green-school-manutencao.md` | 7.141 | `62f79877026e3493` |

**Medições:** HTML com **82 seções** (peça 48), 82 âncoras de índice, **58 entradas** de bibliografia, **188
citações** no `.md` da peça, 21.974 palavras na peça de texto.

## 6. Custódia, e o que não viaja

- A custódia da frente no Drive (77 objetos, 61 PDFs, 16 outros, 165.385.478 bytes) foi medida pelo auditor na
  rodada de 14/12 e não mudou neste ciclo. **A credencial do Drive segue expirada (`invalid_grant`)**; nenhum
  objeto novo foi enviado.
- **Esta rodada não criou objeto de custódia novo:** as fontes citadas (Liese 1986; Aga Khan 2010) já estavam
  custodiadas com sha256 nas rodadas anteriores.
- **Não viajam:** os PDFs de terceiros (Liese 1986 e Aga Khan 2010) e as transcrições integrais deles; viajam a
  ficha de cada um com os literais e os fólios.

## 7. Como reproduzir

```bash
git clone --branch leitura-teco-sol-20261216 https://github.com/takwaratec/acervo-soberania-tecnologica.git
cd acervo-soberania-tecnologica
python3 docs/analyses/bambu-tratamento/gerar_leitura_com_apendices.py   # 11 checks, TODOS VERDES
shasum -a 256 docs/analyses/bambu-tratamento/LEITURA_tratamento-bambu-peca-e-apendices.html
# esperado: ef5f9f2fea957aaf...
python3 /Users/fabiotakwara/.hermes/skills/devops/publicacao-de-documento-auditado/scripts/mede_voz_da_peca.py \
  docs/analyses/bambu-tratamento/LEITURA_estado-da-arte-tratamento-bambu.md
```

## 8. Ciclo interno Teco deste ciclo (4 rodadas, todas sobre o mesmo objeto)

| Rodada | Alvo | Veredito | Achado principal |
|---|---|---|---|
| R14 | `127d95ae` | REPROVADO | `[57]` apontava para o Decreto 4.262/2002 e não para Shim 2010; "lotes" no Apêndice C |
| R15 | `8d7e0d75` | REPROVADO | A3 e A4 parciais ("registrou primeiro", "a autoridade que estrutura", difusão "de lá"); A2 por critério do BRIEF |
| R16 | `314eca11` | REPROVADO | A3 ("engenheiro florestal" fora da página) e A2 (nota de autoria: "composição", "versão publicada") |
| R17 | `064e998a` | **APROVADO** | A2 e A3 fechados; `FECHO: restam_ressalvas_de_limite` |

**O que o parecer final deixa como limite declarado:** o relatório Aga Khan não viaja com o texto; a apreciação
sobre a importância da obra é do autor.

## 9. Estado

`em-revisao-documental`, `homologacao_automatica: false`. Nenhuma ficha homologada. Hash não é homologação,
parecer não é homologação. A homologação é ato do autor.
