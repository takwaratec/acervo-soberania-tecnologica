---
schema: ACERVO_ACATAMENTO_SOL
tipo_documental: sintese-critica
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Acatamento das ressalvas finais do parecer de homologação Sol (R3) e registro da homologação — estado da arte em prosa v5"
frente: COOPERACAO-BRASIL-CHINA
gaveta: cooperacao-brasil-china
parecer_acatado: "SOL, parecer da PR #512 e parecer de homologação da v4 (alvo 2634840b), 2026-12-24 — PASS_COM_RESSALVA"
ordem_do_soberano: "FABIO_SOBERANO — DM de 2026-12-24: «Acatar e homologar»"
versao: 1
data_revisao: 2026-12-24
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "documento escrito com assistência de IA a partir do parecer e da conferência das ressalvas no `.md` e na cfg"
---

# Acatamento das ressalvas de manutenção (R3) e homologação — v4 → v5

## 1. O que o parecer disse

- **PR #512 (ato de eliminação do par `dbb3bd7f`): APROVADO** — selos eliminados 2/2, vigentes 2/2,
  arquivos modificados na v4 6/6, objetos preservados da v3 30/30, nenhuma fonte excluída, 36/36
  manifesto × resposta; ato em `governanca/ELIMINACOES.json` linhas 145–166.
- **Conteúdo (v4, alvo `2634840b`): PASS_COM_RESSALVA; FAVORÁVEL À HOMOLOGAÇÃO** — R2-F01, R2-F02,
  R2-F03 e a uniformidade do brief conferidos; 14 obras, 36 objetos selados, 106/106 citações.
- **Duas ressalvas de manutenção**, sem nova rodada externa.
- **Recomendação**: encerramento da frente e entrega ao soberano para homologação e integração
  editorial ao Almanakê Takwara.

| # | Grau | Ressalva | Decisão | Onde entra na v5 |
|---|---|---|---|---|
| R3-01 | BAIXO | campo `papel` do manifesto ainda diz «estado da arte em prosa v2» | acatada | `papel` da cfg no objeto auditado (label) no re-selo |
| R3-02 | MÉDIO | fecho (L503–511) com oposição categórica entre resultado tecnológico e protocolo | acatada | fecho reescrito (l. 502–515) e nota de que ausência de avaliação não prova ausência de resultado |

## 2. Ressalva por ressalva

### R3-01 · BAIXO · Rótulo do objeto no manifesto · **acatada**

A cfg (`pacote_cooperacao-brasil-china.json`, entrada do objeto auditado) trazia
`"papel": "OBJETO AUDITADO — estado da arte em prosa v2"`, nunca atualizado nas versões anteriores.
Na v5 o rótulo passa a nomear a versão corrente (`estado da arte em prosa v5`). Como o campo integra
o manifesto, a correção entra no re-selo desta rodada; o texto auditado não muda por causa dele.

### R3-02 · MÉDIO · Fecho excessivamente categórico · **acatada**

**Antes.** «… existe um padrão de desenho que precede o resultado tecnológico e um padrão de
protocolo que não o produz … a diferença entre a cooperação que produz resultado tecnológico e a que
produz protocolo não está documentada na vontade, está documentada no desenho; e o desenho do bambu,
até onde o acervo alcança, é o primeiro, sem a parte que faz o segundo.»

**Depois.** «… existe um padrão de desenho associado ao resultado tecnológico verificado e um padrão
de protocolo em que o resultado não chega a ser medido … a diferença entre a cooperação cujo
resultado está medido e a que ainda não tem resultado medido não está documentada na vontade, está
documentada no desenho; e o desenho do bambu, até onde o acervo alcança, reúne os elementos do
primeiro, sem a parte que faz o resultado aparecer. **Ausência de avaliação não é prova de ausência
de resultado: o corpus não mediu o resultado tecnológico do bambu, e isso não autoriza dizer que ele
não exista.**»

A oposição passa a ser entre resultado **medido** e resultado **não medido** — que é o que o corpus
permite —, e a última frase impede a leitura de que a falta de avaliação demonstra ausência de
resultado tecnológico.

## 3. Homologação

Por ordem do soberano de 2026-12-24 («Acatar e homologar»), o estado do documento passa a
`homologado-documentalmente`, com o campo `autorizacao_homologacao` no front matter registrando a
ordem. A homologação é documental e curatorial: vale para a v5 (`versao: 5`) e para o estado do texto
no commit de conteúdo desta rodada; não é validação experimental nem endosso institucional.

## 4. Medição depois do acatamento

- `conferir_citacoes_prosa.py`: **DENOMINADOR=106 OK=106 PAGINAS_TESTADAS=111 FALTANDO=0** (inalterado:
  o acatamento não acrescentou nem removeu citação).
- `validate_frontmatter.py`: Erros 0 — o estado `homologado-documentalmente` está na taxonomia.
- `estado-da-arte-em-prosa.md`: 7.218 palavras; 12 seções; 14 obras; `versao: 5`;
  sha256 `6224900cfc91f26f…`.
- HTML v5 e leitura no protocolo do Almanakê regerados do `.md` v5.

## 5. O que não foi mudado

- A tese, a estrutura em 12 seções, o corpus (14 obras), a custódia e o instrumento de conferência.
- As passagens atingidas por R2-F01–R2-F03 (v4) e os demais capítulos.
