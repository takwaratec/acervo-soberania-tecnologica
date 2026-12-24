---
schema: ACERVO_INSTRUMENTO_AUDITORIA_R1
titulo: "Instrumento de auditoria externa (R2) — Bambu: passivo químico e responsabilidade ambiental"
gaveta: bambu-passivo-ambiental
frente: BAMBU-PASSIVO-AMBIENTAL
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
manifest_id: BAMBU-PASSIVO-AMBIENTAL-AUDITORIA-EXTERNA-20261223-R2
auditor_destinatario: Sol (auditor externo)
responsavel: Fabio F. Resck
responsavel_curadoria: Fabio F. Resck
assistencia_documental: agente de IA, sujeito a revisao humana
data_revisao: 2026-12-23
instrumento_anterior: "INSTRUMENTO_DE_AUDITORIA.md (R1, alvo 1acb0ce2; SUPERSEDIDA por este)"
pacote_anterior: "selo R1 sobre 1acb0ce2 (manifesto 6d98977f…); objeto superado por R2/R3/R4"
---

# Instrumento de auditoria externa (R2) — Bambu: passivo químico

**Para:** auditor externo (Sol), com acesso ao repositório público no GitHub.

O pacote está selado no commit de conteúdo `72ab15aa`, na branch
`hermes/bambu-passivo-ambiental-r4-20261223` (PR #475). O manifesto e a resposta de hashes foram
publicados depois, no commit de empacotamento. Localize o manifesto pelo histórico:

```
git log --all --format=%h -- docs/analyses/bambu-passivo-ambiental/AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_MANIFEST_R1_72ab15aa.json
```

## 1. O que se pede

As mesmas quatro perguntas da rodada R1, sobre o objeto atual (o selo R1 sobre `1acb0ce2` foi
superado pelas rodadas R2, R3 e R4 desta frente):

1. **A fonte sustenta a afirmação?** Cada citação literal existe na obra custodiada, e a página
   declarada é a página em que ela aparece.
2. **Cada número diz o que a fonte diz?** O valor e o sujeito do número são os da fonte citada,
   e o que foi derivado pelo texto está declarado como derivado.
3. **As afirmações de ausência param onde a busca para?** Onde a ficha diz que a obra não trata
   de um tema, a ficha restringe a afirmação aos termos efetivamente buscados.
4. **O que não foi medido está declarado?** Lacunas, obras não obtidas e datas atribuídas.

"Aprovado com ressalvas" é resposta aceitável. Elogio não é resposta.

## 2. Onde está o material

| artefato | caminho no repositório |
|---|---|
| Estado da arte em prosa (versão 2) | `docs/analyses/bambu-passivo-ambiental/estado-da-arte-passivo-bambu.md` |
| Edição de leitura (prosa) | `docs/analyses/bambu-passivo-ambiental/LEITURA_estado-da-arte-passivo-ambiental.md` |
| Edição de leitura (HTML) | `docs/analyses/bambu-passivo-ambiental/LEITURA_estado-da-arte-passivo-ambiental.html` |
| Gerador da edição de leitura | `docs/analyses/bambu-passivo-ambiental/gerar_leitura_passivo_ambiental.py` |
| As fichas (uma por obra) | `docs/analyses/bambu-passivo-ambiental/ficha-*.md` |
| Matriz de continuidade | `docs/analyses/bambu-passivo-ambiental/MATRIZ_CONTINUIDADE_LOTE0_20261223.csv` |
| Custódia do lote | `docs/analyses/bambu-passivo-ambiental/CUSTODIA_LOTE0_20261223.json` |
| Custódia da rodada R3 | `docs/analyses/bambu-passivo-ambiental/CUSTODIA_R3_20261223.json` |
| Pendências de aquisição | `docs/analyses/bambu-passivo-ambiental/PENDENCIAS_AQUISICAO_R3_20261223.json` |
| Notas R2, R3, R4 | `NOTA_R2_CONFERENCIA_20261223.md`, `NOTA_R3_FECHAMENTO_20261223.md`, `NOTA_R4_ALINHAMENTO_20261223.md` |
| Manifesto R2 | `docs/analyses/bambu-passivo-ambiental/AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_MANIFEST_R1_72ab15aa.json` |
| Resposta de hashes R2 | `docs/analyses/bambu-passivo-ambiental/AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_HASHES_RESPONSE_R1_72ab15aa.json` |
| Índice de selos | `docs/analyses/bambu-passivo-ambiental/SELOS.md` |
| Auditoria interna adversarial | `docs/analyses/bambu-passivo-ambiental/auditoria_interna_teco/` |

## 3. O que esta peça é, e o que ela não é

**É** um estado da arte em prosa sobre o que sobra depois do tratamento preservante do bambu,
com uma edição de leitura para leitor não especialista. **Não é** homologação científica por par,
medição de campo, auditoria de runtime ou parecer jurídico.

## 4. Blocos de conferência e critério de aceite

- **Bloco A — citação e página.** A página declarada contém a passagem, com aquele sujeito.
  Passagem que não existe, ou página errada, é furo material.
- **Bloco B — número e sujeito.** O valor e o sujeito do número são os da fonte; conta derivada e
  declarada como derivada não é furo.
- **Bloco C — ausência.** Ausência afirmada sem leitura e sem registro de busca é furo material.
- **Bloco D — contagem e coerência.** O manifesto R2 tem 27 fontes: 12 fichas no repositório e 15
  PDFs em custódia privada. A custódia do lote 0 tem 20 registros (14 novos, 6 reaproveitados);
  a rodada R3 acrescenta 5 arquivos novos e 2 reconferidos em `CUSTODIA_R3_20261223.json`.

## 5. Defeitos conhecidos, declarados antes de você procurar

- F1 a F3 (selo R1, corrigidos): ano do currículo indiano (2025), alegação de ausência
  restringida aos termos buscados, item D27 renomeado.
- F4: "norma de engenharia" → manual de orientação para aplicar a ISO 22156:2021 (R4).
- F5: a advertência sanitária e a provisão pública estão em Liese 1980 (p. 172), não nascem em 1981.
- F6: a edição brasileira do manual é de maio de 2004 (Instituto do Bambu, INBAMBU).
- F7: a matriz ficou com 0 bytes no commit `ae9e61c1` e foi restaurada em `72aea3b2` (37 linhas).

## 6. O que você não deve esperar encontrar

Os PDFs primários são de terceiros e não estão no repositório público: estão em custódia privada,
com `sha256` declarado no manifesto. A ausência do PDF no repositório deve ser lida como ausência
de acesso. As aquisições não localizadas estão declaradas em `PENDENCIAS_AQUISICAO_R3_20261223.json`.

## 7. Como reproduzir

```
git clone https://github.com/takwaratec/acervo-soberania-tecnologica
git checkout 72ab15aa
```

1. Leia `docs/analyses/bambu-passivo-ambiental/LEITURA_estado-da-arte-passivo-ambiental.md`.
2. Abra a ficha de cada obra e localize a página.
3. Confira a matriz e a custódia contra as fichas.
4. Regenere a edição de leitura: `python3 docs/analyses/bambu-passivo-ambiental/gerar_leitura_passivo_ambiental.py`.

## 8. O que esta auditoria não homologa

- a correção científica das fichas; a homologação interna, ato do soberano; a instalação ou o
  runtime do sistema R4; o mérito das normas citadas.
