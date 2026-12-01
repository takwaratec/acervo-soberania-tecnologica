---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Reconciliação de auditoria — o que cada parecer auditou, e o que mudou até o HEAD mesclado"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-01
alvo_auditado: "17da2116953748e189fc9b98ed724b3ea6457e2b (merge PR #169; árvore = 676decbd)"
auditor: "reconciliação produzida pelo executor da frente — NÃO é parecer independente"
veredito: "sem veredito de homologação — ver seção 5"
responsavel_curadoria: Fabio Takwara
declaracao_ia: "produção assistida por inteligência artificial; esta reconciliação não certifica nada"
---

# Reconciliação — antes de qualquer homologação do HEAD mesclado

Esta peça existe porque o parecer de curadoria apontou três defeitos de coerência no pacote e um defeito de
rastreabilidade na auditoria. **Nenhum dos quatro foi contestado: os quatro foram confirmados por medição.**

## 1. O que cada parecer auditou — e o que ele não viu

Os pareceres publicados não apontavam o HEAD final, e a leitura corrida dava a impressão de que a auditoria
cobria a versão mesclada. Não cobria:

```
R1  alvo = 995b20fd · NAO_APTO · 4 pontos · sem espelho de originais
R2  alvo = 35ac2639 · NAO_APTO · 7 pontos · com 58 PDFs custodiados
R3  alvo = bd280178 · NAO_APTO · leitura integral das 19 FIEL, 15 derrubadas
HEAD mesclado = 17da2116 (árvore 676decbd) — posterior a todos os três, sem parecer próprio
```

Ou seja: **o que foi mesclado nunca foi auditado como tal.** A auditoria auditou três estados anteriores, e o
pacote mudou depois do último — escopo cortado duas vezes e estado da arte reescrito três vezes.

## 2. O que mudou entre o último alvo auditado (bd280178) e o HEAD mesclado

```
escopo .......................... 58 fichas → 42 → 24 → 23
estado da arte ................... v1 (42 fichas, 183 âncoras) → retirada → v2 (24) → v3 (23, 119 âncoras)
ficha 51 (microrreator) .......... saiu do núcleo: a própria peça a chamava de "não estrutural"
fichas 18, 24 e 30 ............... ganharam seção "Localização por página", conferida no PDF
registro de curadoria ............ passou a carregar desfecho por achado, e estado por ficha
duas páginas da revisão chinesa .. corrigidas (717→719 e 727→714) contra o PDF
```

## 3. Os três defeitos apontados — confirmados e corrigidos

### 3.1 Microrreator no núcleo, descrito como não estrutural

**Confirmado.** A ficha 51 é a patente BR 102019003286-3 B1, que usa os canais vasculares do colmo como
**microrreator catalítico** — engenharia de reação. O texto do estado da arte dizia, com todas as letras,
"não estrutural", e ao mesmo tempo a contava entre as 24 do núcleo. Contradição interna, não erro de terceiro.

**Corrigido:** saiu do núcleo. Núcleo passa a **23 fichas**; a sentença que a citava foi removida; a ficha
aparece na lista de fora do escopo, com o motivo.

### 3.2 Metadados diziam 24 fontes, seções somavam 12 + 11

**Confirmado.** O frontmatter declarava `fontes_ancoradas: 24` enquanto os dois eixos citavam 12 e 11.

**Corrigido de outro modo, e o modo importa:** a ficha 36 (Cordero 1990, casa de painéis bambu-argamassa)
estava no núcleo e **não era citada em lugar nenhum** — o número 24 vinha de contar ficha que o texto não usa.
Em vez de baixar o número para 23 e deixar a ficha 36 como letra morta, ela entrou no eixo de sistemas com
três âncoras conferidas (p. 70, p. 51, p. 112). Resultado: **23 fichas no núcleo, 23 citadas, 12 + 11 = 23**,
e o frontmatter agora declara os dois eixos separadamente:

```
fontes_ancoradas: 23 · fontes_no_eixo_material: 12 · fontes_no_eixo_sistemas: 11
afirmacoes_ancoradas: 119 · eixo_material: 60 · eixo_sistemas: 59
```

### 3.3 Registro de curadoria marcava como aberto o que o arquivo de desfechos dava por corrigido

**Confirmado, e era o pior dos três.** O registro JSON deixava `acao: null` em **45 achados** que o sidecar
`DESFECHOS.json` marcava como corrigidos. Dois estados para o mesmo objeto, e o leitor escolhia o que lhe
conviesse — exatamente o defeito que esta frente já tinha registrado noutra rodada.

**Corrigido:** o desfecho passou a morar **no próprio registro**, por achado, e o gerador da peça lê de lá.
Estado medido no núcleo:

```
42 achados · 17 corrigidos no texto · 22 ressalvas registradas (não corrigidas, com motivo) · 3 falsos positivos
0 pendentes · 0 sem desfecho declarado
```

**Ressalva não é pendência**, e a distinção está escrita na peça: ressalva é achado conhecido com decisão de
não corrigir; pendência é defeito apontado e sem decisão. No núcleo, hoje, há 22 ressalvas e nenhuma pendência.

## 4. O que continua aberto — e não é pouco

- **O HEAD mesclado não tem parecer.** Os três pareceres são de estados anteriores; a versão que está na main
  nasceu depois do último.
- **As 15 fichas derrubadas na R3 seguem valendo como achado.** Delas, 11 saíram do núcleo por escopo (42, 49,
  55, 19, 27, 35, 31, 33, 48, 52, 15). As 4 que ficaram — **07, 34, 39, 43** — foram reescritas a partir do
  original e estão marcadas como corrigidas no registro, mas **a correção não foi reauditada**.
- **22 ressalvas no núcleo** são decisões declaradas, não correções. Quem homologar está aceitando as 22.
- **O estado da arte v3 é texto novo**, escrito e conferido por script (119 âncoras, 0 fora do núcleo, 0 página
  inexistente), mas não passou por leitura adversarial independente.
- **A checagem das 119 âncoras prova localização e escopo** — que o trecho existe na página declarada e que a
  ficha é do núcleo. **Não prova fidelidade de interpretação**: se o texto usa o número certo para concluir a
  coisa errada, a checagem não pega.

## 5. Por que esta peça não emite veredito

Quem escreveu as emendas é quem estaria certificando as emendas. A Constituição R4 (arts. 5.1, 5.3 e 7.4)
separa auditoria de produção, e hash e merge não são homologação — o merge do PR #169 é **registro de
custódia**, não aceite. Esta reconciliação declara o estado e nomeia o que falta; o veredito sobre o HEAD
`17da2116` cabe a auditoria independente e, no fim, ao soberano.

**Estado declarado, para quem for auditar:** 23 fichas · 2.497 páginas de original · 42 achados (17 corrigidos,
22 ressalvas, 3 falsos positivos) · estado da arte v3 com 119 âncoras · todos os documentos em
`em-revisao-documental`.
