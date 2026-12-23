---
schema: ACERVO_INSTRUMENTO_AUDITORIA_R1
titulo: "Instrumento de auditoria externa — Bambu: passivo químico e responsabilidade ambiental"
gaveta: bambu-passivo-ambiental
frente: BAMBU-PASSIVO-AMBIENTAL
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
manifest_id: BAMBU-PASSIVO-AMBIENTAL-AUDITORIA-EXTERNA-20261223-R1
auditor_destinatario: Sol (auditor externo)
responsavel: Fabio F. Resck
responsavel_curadoria: Fabio F. Resck
assistencia_documental: agente de IA, sujeito a revisao humana
data_revisao: 2026-12-23
---

# Instrumento de auditoria externa — Bambu: passivo químico

**Para:** auditor externo (Sol), com acesso ao repositório público no GitHub.

O pacote está selado no commit de conteúdo `1acb0ce2`, na branch
`hermes/bambu-passivo-ambiental-lote1-20261223`. O manifesto e a resposta de hashes foram
publicados depois, no commit de empacotamento. Localize o manifesto pelo histórico:

```
git log --all --format=%h -- docs/analyses/bambu-passivo-ambiental/AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_MANIFEST_R1_1acb0ce2.json
```

## 1. O que se pede

Quatro perguntas, e as quatro podem dar negativo.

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
| Estado da arte em prosa | `docs/analyses/bambu-passivo-ambiental/estado-da-arte-passivo-bambu.md` |
| Edição de leitura (prosa) | `docs/analyses/bambu-passivo-ambiental/LEITURA_estado-da-arte-passivo-ambiental.md` |
| Edição de leitura (HTML) | `docs/analyses/bambu-passivo-ambiental/LEITURA_estado-da-arte-passivo-ambiental.html` |
| Gerador da edição de leitura | `docs/analyses/bambu-passivo-ambiental/gerar_leitura_passivo_ambiental.py` |
| As fichas (uma por obra) | `docs/analyses/bambu-passivo-ambiental/ficha-*.md` |
| Matriz de continuidade | `docs/analyses/bambu-passivo-ambiental/MATRIZ_CONTINUIDADE_LOTE0_20261223.csv` |
| Custódia do lote | `docs/analyses/bambu-passivo-ambiental/CUSTODIA_LOTE0_20261223.json` |
| Pendências de aquisição | `docs/analyses/bambu-passivo-ambiental/PENDENCIAS_AQUISICAO_20261223.json` |
| Manifesto | `docs/analyses/bambu-passivo-ambiental/AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_MANIFEST_R1_1acb0ce2.json` |
| Resposta de hashes | `docs/analyses/bambu-passivo-ambiental/AUDITORIA_SOL_BAMBU-PASSIVO-AMBIENTAL_HASHES_RESPONSE_R1_1acb0ce2.json` |
| Índice de selos | `docs/analyses/bambu-passivo-ambiental/SELOS.md` |
| Auditoria interna adversarial | `docs/analyses/bambu-passivo-ambiental/auditoria_interna_teco/` |

O objeto são onze documentos publicados entre 1981 e 2026: um artigo técnico, um manual de
construção, dois documentos de referência em saúde, três guias de campo, um relato de processo
industrial, um currículo nacional e dois documentos de certificação. As fichas são a ponte entre
a obra e a afirmação; a edição de leitura é o texto do leitor.

## 3. O que esta peça é, e o que ela não é

**É** um estado da arte em prosa sobre o que sobra depois do tratamento preservante do bambu,
com uma edição de leitura para leitor não especialista. O público declarado é quem quer saber o
que a literatura mede e o que ela não mede sobre o passivo químico da preservação.

**Não é**, e isto deve ser lido como limite declarado e não como falha:

- **Não é homologação científica por par.** Esse é o objeto desta auditoria.
- **Não é medição de campo.** Nenhum tanque foi amostrado, nenhum solo analisado. Todo número
  vem de página citada.
- **Não é auditoria de runtime ou de governança.** Não há ledger, claim ou código em execução.
- **Não é parecer jurídico** sobre norma ambiental de nenhum país.

## 4. Blocos de conferência e critério de aceite

### Bloco A — Citação e página

Pergunta: a página declarada contém a passagem, com aquele sujeito? Para Liese (1981) e Jayanetti
e Follett (1998), a ficha declara também a página do PDF, porque a compilação tem fólio próprio.

Critério: passagem que não existe, ou página errada, é furo material. Diferença de normalização
de OCR (hífen de fim de linha, aspas) não é erro.

### Bloco B — Número e sujeito

Pergunta: 2,4 mg/L e 0,17 mg/kg/dia (OMS, 2009, p. 1); 3,0, 2,0 e 5 mg/L (EPA, 2008, p. 2);
300 a 500 g de sal por colmo de seis metros (Stamm e Vahanvati, 2018, p. 9); 1,5 kg de cada sal em
30 litros (Mankou, 2019, p. 15). A conta de 100 g/L e a comparação de cerca de 6 mil vezes o valor
de diretriz são derivadas no texto, sobre a massa dos sais (17,5% e 11,3% de boro).

Critério: número ou condição atribuída à obra errada é furo material. Conta derivada e declarada
como derivada não é furo.

### Bloco C — Ausência

Pergunta: onde a ficha diz que a obra não traz destino de solução ou toxicidade, isso se sustenta
por leitura? Onde a afirmação foi restringida aos termos buscados, a restrição está escrita?

Critério: ausência afirmada sem leitura e sem registro de busca é furo material.

### Bloco D — Contagem e coerência

Pergunta: as legendas da matriz (T, P, O, A, E) fecham com as linhas; a custódia fecha com o
manifesto (23 fontes: 11 fichas no repositório e 12 PDFs em custódia privada; 20 registros de
custódia, 14 novos e 6 reaproveitados); o texto não afirma contagem que a matriz desminta.

Critério: contagem que não fecha é furo material.

## 5. Defeitos conhecidos, declarados antes de você procurar

- **Ano do currículo indiano (Bharat Skills).** A ficha dizia 2019; a página 1 do próprio
  documento imprime "Revised in August 2025" e "Version: 3.0". Corrigido para 2025, com nota.
- **Alegação de ausência ampla no mesmo currículo.** Foi restringida aos termos buscados, e a
  busca está registrada.
- **Item D27 do lote 0.** Estava descrito como resenha do compêndio de bambu; é a resenha da FAO
  de outro livro. Arquivo renomeado e pendência corrigida.
- **Datas atribuídas.** O relato filipino (2022) e o currículo indiano (2025) têm data por
  metadado ou por revisão impressa, não por página de rosto.

## 6. O que você não deve esperar encontrar

Os PDFs primários são de terceiros e não estão no repositório público. O que se publica é a
custódia privada, com `sha256` declarado no manifesto: é o que permite conferir sem redistribuir.
A ausência do PDF no repositório deve ser lida como ausência de acesso.

Onze itens de aquisição falharam por via pública e estão declarados em
`docs/analyses/bambu-passivo-ambiental/PENDENCIAS_AQUISICAO_20261223.json`. A tese pode mudar
quando eles entrarem.

## 7. Como reproduzir

```
git clone https://github.com/takwaratec/acervo-soberania-tecnologica
git checkout 1acb0ce2
```

1. Leia `docs/analyses/bambu-passivo-ambiental/LEITURA_estado-da-arte-passivo-ambiental.md`.
2. Abra a ficha de cada obra em `docs/analyses/bambu-passivo-ambiental/` e localize a página.
3. Confira a matriz e a custódia contra as fichas.
4. Regenere a edição de leitura: `python3 docs/analyses/bambu-passivo-ambiental/gerar_leitura_passivo_ambiental.py`.

## 8. O que esta auditoria não homologa

- a correção científica das fichas;
- a homologação interna, que é ato do soberano;
- a instalação ou o runtime do sistema R4;
- o mérito das normas citadas (EPA, OMS, WBO).
