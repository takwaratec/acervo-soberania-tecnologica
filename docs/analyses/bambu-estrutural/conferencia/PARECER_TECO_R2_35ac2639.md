---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Parecer Teco R2 — auditoria adversarial com os originais disponíveis"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
alvo_auditado: "35ac2639812250ab2ba8df5548fb004201f33149"
auditor: "Teco (codex exec, gpt-6-luna, esforço high)"
veredito: NAO_APTO
pontos_abertos: 7
data_auditoria: 2026-11-30
responsavel_curadoria: Fabio Takwara
fonte_primaria: "clone limpo do remoto (35ac2639) + espelho de leitura dos 58 originais custodiados (294 MB, hardlink)"
---
# Rodada 2 — auditoria com os originais na mão

- **Alvo:** `35ac2639…` · **Auditor:** Teco, `gpt-6-luna`, esforço **high**
- **Objeto material:** 58 fichas + 58 PDFs originais (espelho por hardlink, fora do clone)
- **Veredito:** `NAO_APTO` · **Pontos abertos:** 7 (Q1 parcialmente, Q2, Q3, Q4, Q5, Q6, Q7)
- **Log:** 325.545 b em `/tmp/teco-bambu-estrutural-r1/LOG_R2.jsonl`

## Parecer (bloco final, transcrito sem edição)

```
HEAD_AUDITADO=35ac2639812250ab2ba8df5548fb004201f33149
ORIGINAIS_CONFERIDOS=58 de 58 com SHA-256 correspondente ao manifesto
VEREDITO=NAO_APTO
PONTOS_ABERTOS=7
Q1: aberto — conferi 16 de 16 achados materiais; 2 citações falham. Na ficha 04, a frase citada não
    aparece no PDF custodiado, que é uma dissertação de 2020, não o artigo de 2024. Na ficha 24,
    "Pixel size is 161 km" não aparece no PDF.
Q2: aberto — a correção das datas na ficha 20 é fiel; porém o registro ainda descreve a ficha como se
    as datas estivessem ausentes e mantém DIVERGE.
Q3: aberto — não concluí a busca em todas as 19 fichas FIEL. Os cinco IDs priorizados não são FIEL.
Q4: aberto — falhas de vínculo ficha-fonte nos IDs 04 e 24; não concluí a busca integral.
Q5: aberto — o gerador reproduziu 1.349 afirmações, 8.228 algarismos, 62 unidades e 58 fichas.
    Contou 4.418 páginas, não as 4.322 publicadas.
Q6: aberto — no ID 24, VALOR não descreve a falha; no ID 04, SUJEITO não registra o vínculo incorreto.
Q7: não medido — os pareceres anteriores não estão neste clone nem ao lado dele.
ACHADOS_NOVOS:
  04 | p. 13 | ficha atribui ao artigo de 2024; o PDF custodiado é a dissertação de 2020 | SUJEITO
  24 | p. 11 | ficha diz que o original imprime "Pixel size is 161 km"; não aparece no PDF | AUSENTE
  20 | L51 | ficha registra as datas; o registro de curadoria ainda diz que estão ausentes | inconsistência
NAO_MEDIDO: auditoria exaustiva das 19 FIEL, de todas as correções e de novos erros no corpus;
  anterioridade no repositório de governança; qualidade científica; renderização; CI.
DEFEITO_DO_PEDIDO: os cinco IDs priorizados não são FIEL nesta versão; o hash confere contra o
  manifesto mas não prova que o PDF seja a obra da ficha; 4.322 não corresponde a 4.418.
```

## Acatamento, ponto por ponto

### Q1/04 — acatado; o defeito é do meu espelho, e é pior do que "arquivo trocado"

O auditor está certo e a causa é minha. A pasta `_privado/fontes-documentais/scharfenberg-2024/` tem **dois
PDFs** — o artigo de 2024 (15 p., `de277d88…`) e a dissertação de 2020 (101 p., `f18d888a…`). O meu gerador
resolvia o original pegando **o primeiro PDF do diretório**. Entreguei a dissertação no lugar do artigo.

E o erro grave não é esse: é que eu **conferi o hash contra o manifesto que eu mesmo gerei**. O arquivo
errado conferiu, porque o manifesto também saiu do arquivo errado. Integridade do arquivo errado é
verificação circular — o mesmo defeito que cobro dos outros, aplicado a mim.

Conserto aplicado no gerador: **o `hash_sha256` declarado no frontmatter da ficha escolhe o arquivo**; o
diretório deixa de ser ambíguo. Resultado: **58/58 resolvem por `hash-declarado`**, nenhum por "primeiro
PDF"; espelho refeito; `04` passa a ser medido no artigo certo (15 p.).

E o achado que estava **pendente de verdade** na ficha 04 foi corrigido agora: a fonte **diverge de si
mesma** no impacto — a Tabela 5 (p. 10) traz *D. asper* com o maior valor (0,150 J/mm²) e o texto a chama
de a mais alta, enquanto a conclusão (p. 13) e o resumo (p. 1) dizem que *P. aurea* sem nó e superfície
externa foi a melhor das doze condições. A ficha registra as duas versões e não harmoniza.

### Q1/24 — refutado, com prova

A frase **existe no original custodiado**, literal, na **página 11 do PDF**:

> "Pixel size is 161 km. Areas deforested as of 2001 were masked in the final map."

O arquivo que li é `7ecbd734…`, exatamente o `hash_sha256` declarado na ficha; 13 páginas; 5.055.304 b.
O "161,500 km²" que o auditor encontrou é **outro dado** — a área de floresta dominada por bambu — e não
substitui a frase sobre o pixel. O PDF correto **foi** entregue a ele no espelho, com o hash certo; o erro
dele é de busca, não de arquivo. Não acato.

Isto reclassifica o achado da ficha 24, e a classificação melhora: o defeito **é da fonte** (o mapa é de 1
km e o texto imprime 161 km), não da ficha. `VALOR` fica, com desfecho "confirmado na fonte".

### Q2 — acatado, e era defeito real do artefato

O registro de curadoria mantinha `DIVERGE` e `acao: null` para um item que a ficha **já tinha corrigido**.
O JSON da conferência estava contando como aberto o que estava fechado — pior que não registrar, porque
`DIVERGE` sem desfecho é dívida que ninguém vê.

Corrigido: **todo achado carrega `desfecho`**, derivado de tabela declarada (commit da correção, falso
positivo do instrumento, ou confirmado na fonte), e o dossiê passou a imprimir o desfecho em cada cartão.
Estado dos 16 materiais:

```
corrigido ......................... 13  (04, 12, 13, 20, 32, 47×3, 50, 51, 53×2, 54)
falso-positivo do instrumento ..... 2  (26 marcal-2018, fólio ≠ página do PDF)
confirmado na fonte ............... 1  (24 carvalho-2013, erro impresso da fonte)
pendente .......................... 0
```

### Q5 — acatado em parte, e a parte que sobra é minha

O gerador reproduziu 1.349 afirmações, 8.228 algarismos, 62 unidades e 58 fichas — **P2 fecha**: os números
publicados são reprodutíveis com a régua publicada.

Nas páginas ele contou **4.418**, e o dossiê publicava **4.418**. As **4.322** que ele diz "publicadas"
saíram de **duas frases minhas** — na resposta ao soberano e na mensagem de commit —, nunca do artefato.
Ou seja: **errei na prosa e acertei no arquivo**, e o pior é que repeti o número duas vezes sem recalculá-lo.

Agora o total é **4.332**, e a diferença tem causa nomeada: o `04` era medido na dissertação (101 p.) e
passou a ser medido no artigo (15 p.) — 4.418 − 86 = 4.332. Todo número desta casa vem de script; este veio
da minha boca.

### Q3 — não acatado como fechado: continua aberto, e é o que mais importa

Ele **não** encontrou falso `FIEL`, mas também **não terminou** — e declara isso. O ponto mais caro do corpus
segue sem medição: as 19 fichas que prometem ausência de defeito.

Defeito do meu pedido, reconhecido: mandei priorizar cinco IDs dizendo que eram `FIEL`. São
`FIEL_COM_RESSALVA` (01, 02, 03, 05) e `DIVERGE` (04). A instrução saiu de memória, não do JSON.

### Q6 — parcialmente acatado

`SUJEITO` no 04: acatado, e agora o achado correto está registrado (divergência interna da fonte), com a
ficha corrigida. `VALOR` no 24: **não acatado** — a citação existe e o erro é da fonte; `VALOR` descreve
exatamente "número certo, fonte errada".

### Q7 — não medido, e assim fica

A anterioridade vive no repositório de governança, que não está no objeto. Pendência nomeada, não silenciada.

## Defeito do pedido, contra mim

1. Prioridade de Q3 tirada de memória, não do JSON.
2. **Verificação circular de hash**: mandei conferir o PDF contra o manifesto que eu gerei, em vez de contra
   o hash que a ficha declara. Foi isso que deixou passar o arquivo trocado do `04`.
3. Mandar "os originais" sem dizer que a pasta de uma ficha pode ter mais de um PDF.

## Regra que sai desta rodada

**O hash que manda é o que a ficha declara** — não o que o auditor calcula do arquivo que recebeu. Espelho
sem essa âncora transforma erro de montagem em erro de conteúdo, e o auditor não tem como distinguir.

## Pendências

1. Rodada 3 focada em Q3: as 19 `FIEL`, com o espelho corrigido e o hash da ficha como âncora.
2. Q4 (erros não registrados) só foi amostrado — segue aberto.
3. Q7: varredura de anterioridade no repositório de governança.
