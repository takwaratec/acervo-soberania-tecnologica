---
schema: ACERVO_INSTRUMENTO_PESQUISA_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
titulo: "Brief da auditoria Teco R2 (fecho) — o delta, ponto por ponto, com o comando que decide"
data_revisao: 2026-11-30
---

> **Documento de despacho.** Rodada de fecho: audita o delta, achado fechado não volta. Cada ponto
> entregue com o comando que o decide, para o veredito vir como número e não como opinião.

# BRIEF — rodada de FECHO · Teco · gaveta `cupulas-geodesicas` · R2

## Esta rodada audita o DELTA. Não reabra o documento inteiro.

- **REPO:** `https://github.com/takwaratec/acervo-soberania-tecnologica`
- **BRANCH:** `hermes/cupulas-geodesicas-corpus-20261128-r1`
- **HEAD A AUDITAR (sha completo):** `87c7e369c1589dc8e3ebaee0b17b1ab5d5a0ab97`
- **COMMIT DA RODADA ANTERIOR (R1):** `28f739484c3cc39d331d604fc292b5402e73bfcb`
- Devolva `HEAD_AUDITADO=<sha que você leu>`.

**Escrever no repositório é PROIBIDO.** Cópias só em `/tmp`.

O delta é este, e só este:

```
git diff --stat 28f739484c3cc39d331d604fc292b5402e73bfcb...HEAD
 docs/analyses/cupulas-geodesicas/09-retrato-do-corpus.md        | 43 ++++++++---
 docs/analyses/cupulas-geodesicas/homologacao.html               |  2 +-
 docs/analyses/cupulas-geodesicas/recorte-do-eixo.json           | 31 ++++++
 scripts/gerar_html_homologacao_cupulas.py                       |  2 +-
```

**Regra do fecho:** achado **fechado não volta**; achado **aberto fica nomeado como aberto**. O
veredito é `APTO` quando **o delta está correto**, mesmo que restem defeitos fora do escopo desta
rodada. Não invente ponto novo sobre o que não mudou.

## Os três pontos do seu R1, cada um com o comando que o decide

### P1 — HTML citava commit em que não vive

**O que eu fiz:** o commit saiu do HTML. O gerador chamava `git rev-parse --short HEAD` **na
geração**, então a peça sempre nomeava o commit anterior — o defeito se re-fabricava a cada
regeneração. Removi a chamada e o chip passou a dizer «peça derivada — o commit se lê no git, não
aqui».

**Decida com estes comandos:**

```
cd repo
# 1. nenhum sha de commit no HTML publicado
grep -oE '\b[0-9a-f]{7,40}\b' docs/analyses/cupulas-geodesicas/homologacao.html | sort -u
   (esperado: nenhum sha de commit; shas de conteudo — origem_sha256/texto_extraido_sha256 — podem aparecer e NAO sao o defeito)

# 2. o gerador nao consulta mais o HEAD para se descrever
grep -n 'rev-parse' scripts/gerar_html_homologacao_cupulas.py
   (esperado: so '--show-toplevel' para resolver a raiz)

# 3. reprodutibilidade: gerar duas vezes tem de dar byte identico
python3 scripts/gerar_html_homologacao_cupulas.py
cp docs/analyses/cupulas-geodesicas/homologacao.html /tmp/a.html
python3 scripts/gerar_html_homologacao_cupulas.py
cmp /tmp/a.html docs/analyses/cupulas-geodesicas/homologacao.html && echo REPRODUZ

# 4. e o publicado e o gerado? (o teste que voce fez no R1)
cmp /tmp/a.html <(git show HEAD:docs/analyses/cupulas-geodesicas/homologacao.html) && echo BATE
```

**Fechado** se: (a) não há sha de commit no HTML; (b) o gerador não lê o HEAD para se descrever;
(c) duas gerações são idênticas; (d) o publicado é igual ao gerado. Se qualquer um falhar, P1
continua **aberto**.

*(Nota: o `python3` do gerador precisa de `git` no cwd para achar a raiz — rode de dentro do repo.)*

### P2 — cobertura estrutural

**O que eu fiz:** registrei as três fontes que você levantou como **não adquiridas**, com atribuição
a você, em dois lugares: `09-retrato-do-corpus.md` §3.2 (tabela com DOI) e
`recorte-do-eixo.json` → `lacunas_estruturais_identificadas_teco_r1`. A frase «a estrutura está
ausente» passou a «ausente **do corpus** — mas não da literatura».

**Decida com estes comandos:**

```
cd repo
python3 -c "
import json
r=json.load(open('docs/analyses/cupulas-geodesicas/recorte-do-eixo.json'))
d=r['lacunas_estruturais_identificadas_teco_r1']
print('origem:', d['origem']); print('situacao:', d['situacao'])
for f in d['fontes']: print(' -', f['autores'], '|', f['ano'], '|', f['doi'])
"
   (esperado: 3 fontes, com atribuicao ao auditor)

grep -n 'Guan\|Pilarska\|Skeji' docs/analyses/cupulas-geodesicas/09-retrato-do-corpus.md
   (esperado: as tres, com DOI, na secao 3.2)
```

**A pergunta que importa:** a atribuição está honesta — eu não apresento como descoberta minha o que
foi seu achado? E a formulação nova («lacuna de aquisição, não de inexistência») é o que a evidência
sustenta, ou eu **subdeclarei** para proteger a conclusão anterior?

**Fechado** se as três fontes estão registradas com atribuição e a formulação é compatível com a
evidência. Ponto novo sobre cobertura além destas três: **não abra** — é outra rodada.

### P3 — negativa de escala real contradita pelo próprio corpus

**O que eu fiz:** a negativa caiu para a forma estreita que sobrevive. O texto anterior ficou citado
na própria correção, com o motivo (Minke entrou depois que o retrato foi escrito). A tabela §3.1
ganhou o Minke e uma quinta pergunta (estrutural).

**Decida com estes comandos:**

```
cd repo
sed -n '/### 3.2/,/### 3.3/p' docs/analyses/cupulas-geodesicas/09-retrato-do-corpus.md
   (esperado: a negativa ESTREITA - "ensaio estrutural com protocolo e curva carga-deslocamento" -
    + o bloco de correcao citando a redacao anterior + a tabela das tres fontes estruturais)

sed -n '/### 3.1/,/### 3.2/p' docs/analyses/cupulas-geodesicas/09-retrato-do-corpus.md
   (esperado: 5 perguntas, Minke presente em forma/origem, pergunta estrutural com veredito "nao cobre")

# a classe: alguma OUTRA negativa abrangente ficou stale depois da entrada de Minke?
grep -niE 'nenhuma fonte|nenhum estudo|nao ha fonte|zero medicao|nenhuma das' docs/analyses/cupulas-geodesicas/*.md
   (avalie cada uma: se alguma for refutada pelo proprio corpus, e achado NOVO e P3 reabre)
```

**Fechado** se: (a) a negativa agora é a estreita e é verdadeira; (b) a correção cita o texto
anterior; (c) a varredura da classe não deixa nenhuma outra negativa abrangente de pé.

## O que NÃO fazer

- Não re-medir A1 (literal JSON→HTML), A2 (conversão do md), A3 (dependências) nem A4 (contagens):
  você mediu no R1 e nada disso mudou. O diff mostra 2 linhas no HTML e 2 no gerador — o resto do
  documento é o mesmo.
- Não auditar mérito científico das fontes primárias.
- Não exigir que a peça homologe: ela declara que não homologa.
- Não escrever no repositório.

## Formato da resposta

```
HEAD_AUDITADO=<sha>
VEREDITO=APTO | APTO_COM_RESSALVA | NAO_APTO
PONTOS_ABERTOS=<n>
POR_PONTO:
  P1: fechado|aberto — <o que mediu para decidir>
  P2: fechado|aberto — <o que mediu>
  P3: fechado|aberto — <o que mediu>
CONFERI_POR_CONTA:
  <comando> -> <numero>
NAO_CONFERIVEL:
  <o que nao pode verificar e por que>
DEFEITO_DO_PEDIDO:
  <inclusive contra mim — se eu descrevi o objeto errado, ou pedi medicao impossivel, escreva>
```

`APTO_COM_RESSALVA` **com** ponto acionável é reprovação com etiqueta educada — o que vale é
`PONTOS_ABERTOS` e o `POR_PONTO`. Se um dos três continuar aberto, diga **qual comando** mostra
isso, para eu corrigir sem adivinhar.
