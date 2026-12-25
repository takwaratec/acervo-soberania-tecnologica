---
schema: ACERVO_INSTRUMENTO_DE_AUDITORIA_R1
tipo_documental: instrumento-de-pesquisa
titulo: "Instrumento da auditoria externa R1 — BAMBU-TRATAMENTO: registro da assunção e custódia"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
ano: 2026
data_revisao: 2026-12-24
estado_documental: em-revisao-documental
responsavel_curadoria: Fabio F. Resck
declaracao_ia: "instrumento escrito com assistencia de IA; nao julga ciencia das fichas"
---

# Instrumento — auditoria externa R1 da frente BAMBU-TRATAMENTO

**O que se audita.** O registro da assunção pelo novo executor e a conferência de
custódia da frente (24/12/2026), conforme
`NOTA_REGISTRO_R4_E_CUSTODIA_20261224.md` e `MEDICAO_CUSTODIA_20261224.json`.
**O que não se audita.** A ciência das fichas: nenhuma ficha desta gaveta foi lida
nesta rodada, e nenhuma passa a homologada por causa dela.

## Peças no pacote

- `AUDITORIA_SOL_BAMBU-TRATAMENTO_MANIFEST_R1.json` — o manifesto, com `alvo_commit`,
  os objetos, os hashes e os caminhos de custódia;
- `NOTA_REGISTRO_R4_E_CUSTODIA_20261224.md`;
- `MEDICAO_CUSTODIA_20261224.json`;
- `README.md`, `estado-da-arte-tratamento-bambu.md`,
  `LEITURA_estado-da-arte-tratamento-bambu.md`,
  `LEITURA_tratamento-bambu-peca-e-apendices.html`,
  `LEITURA_apendice-cadeia-e-risco.md`,
  `LEITURA_apendice-acabamentos.md`,
  `LEITURA_apendice-camada3-camada4-ipbc.md`,
  `CONFERENCIA_CUSTODIA_FRENTES_20261218.md`,
  `PACOTE_AUDITORIA_SOL_v14.md`, `HANDOFF_EXECUTOR_20261223.md`;
- `auditoria_interna_teco/BRIEF_R1_20261224.md` (brief) e o parecer quando retornar.

## Perguntas

1. **Cadeia.** O `sha256` de cada objeto no manifesto confere com o blob do commit
   `alvo_commit`? O manifesto está no commit seguinte e o ponteiro da frente fixa o
   `sha256_do_manifesto`?
2. **Custódia declarada.** Os caminhos de custódia da nota (Drive e privado local)
   são os que o manifesto e o recibo do lote descrevem? Onde o manifesto aponta
   custódia, o objeto tem hash de provedor registrado?
3. **Contagens.** As contagens e a lista de "fora das duas pastas" em
   `MEDICAO_CUSTODIA_20261224.json` são reproduzíveis a partir do commit pelo método
   declarado no próprio JSON?
4. **Sobrevenda de afirmação.** Alguma frase da nota afirma mais do que o JSON mede
   (homologação, fechamento, ausência de lacuna, "tudo custodiado")?
5. **Partição.** A nota escreve apenas nos caminhos do `write_scope` desta frente?

## Defeitos que a frente já conhece

- **Documentos com `hash_sha256` fora das duas pastas principais**: declarados como
  pendência (lista nominal no JSON); a frente não verificou em qual pasta do Drive
  cada um está.
- **Normas sem texto integral custodiado** (ex.: NBR 16143 pelo resumo público):
  estado documental antigo, não mudou nesta rodada.
- **Espelho do ledger** em `governanca/frentes/`: mantido pela REGENCIA; esta frente
  registra no ledger e declara a sincronização como pendência de terceiro.
- **Credencial do Drive**: a medição de hoje foi feita com credencial ativa; a
  reconexão anterior (`invalid_grant`) está registrada nos lotes de 14–18/12.
