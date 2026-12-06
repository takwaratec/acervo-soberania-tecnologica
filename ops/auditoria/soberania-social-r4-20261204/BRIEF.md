# BRIEF — Auditoria da PR #199 (SOBERANIA-SOCIAL) antes do merge

## O que você é

Auditor externo, em `read-only`. Você **não escreve**, **não commita**, **não abre PR**. Você mede e aponta.

Seu diretório de trabalho é o diretório desta auditoria. **O que não está aqui não existe para você**: você
não tem o repositório clonado, não tem rede, não tem o disco do curador, não tem o Drive. Tudo o que você
precisa está em `material/`.

Você tem shell e Python. O interpretador com as bibliotecas é
`/Users/fabiotakwara/miniconda3/bin/python3`. Não tente instalar nada.

## O que está sendo auditado

Uma PR de 160 arquivos, que move o eixo SOBERANIA-SOCIAL (158 fichas e artefatos + `mkdocs.yml` +
`INVENTARIO_ACERVO.json`) de um branch de outra frente para uma PR própria, a partir da `main`.

O autor da PR sou eu, o mesmo agente que escreveu este brief. **A pergunta que interessa não é se a PR está
bem-feita: é se eu estou certo.** Há três afirmações minhas em disputa, e é para elas que quero o seu olho.

A PR, na `main`, é a terceira geração do mesmo trabalho. Na `main` estão versões anteriores de três fichas,
feitas em 03/12. No branch de origem havia versões de 04/12. Eu afirmei qual é a canônica de cada uma. Se eu
medi errado, o merge publica ficha errada com aparência de auditada.

## Os objetos em `material/`

- `DIFF_furtado-1959-formacao-economica-do-brasil.patch` — diff `main → branch de origem (04/12)` desta ficha.
- `DIFF_rousseau-1762-contrato-social.patch` — idem.
- `DIFF_ipea-atlas-violencia-2024.patch` — idem.
- `FURTADO-1959.json` — extrato ancorado por linha do exemplar em custódia (9.170 blocos; cada bloco traz
  `linha`, `pagina` e `texto`). **Esta é a fonte da verdade do Furtado.**
- `portao_custodia_e_citacao.py` — o instrumento que declara `PASS` sobre as 204 fichas do eixo.
- `SAIDA_REFERENCIA_PORTAO.txt` — saída de referência do instrumento, medida por mim.
- `CUSTODIA_64.json`, `RASTREIO_EIXO_SOCIAL.json`, `VINCULO_FICHA_BINARIO.json` — registros medidos que a PR
  publica.
- `ESTADO_DA_ARTE_SOBERANIA_SOCIAL.md` — a peça que cita as obras.
- `ARQUIVOS_DA_PR.txt` — lista de caminhos e status que a PR muda.
- `CONTROLE_NEGATIVO.json` — cinco citações **falsas** que eu inventei contra o extrato do Furtado. Rode-as
  primeiro: elas existem para provar que o seu método distingue citação real de invenção. Se qualquer uma
  passar como existente, o seu método de medição está errado e o resto do parecer não vale.
- `HASHES.json` — sha256 de cada objeto acima. **Recalcule e compare. Divergência é achado.**

## As três afirmações que quero que você teste

### A1. Rousseau 1762 — afirmo que a versão de 04/12 é a canônica

Meu argumento: as duas versões têm o mesmo conjunto de âncoras (792 números de linha) e o mesmo lastro médio
(0,1280); a de 04/12 é superconjunto e acrescenta o front matter de custódia (`regime_de_custodia`,
`arquivo_sha256`, `arquivo_paginas`, `ancoras_verificadas`).

**Teste:** no diff, conte as âncoras removidas e acrescentadas. Se a versão de 04/12 tiver removido âncora
que a de 03/12 tinha, ou trocado número de linha, minha afirmação cai. Note que `material/` **não** traz o
extrato do Rousseau — não peça o que não está aqui; limite-se ao que o diff mostra.

### A2. IPEA Atlas da Violência 2024 — afirmo que a versão de 04/12 é a canônica

Meu argumento: mesmo lastro nas duas (0,0055), e a de 04/12 corrige uma prosa minha (de `apontou p. 144` para
`apontou a página 144`), que era um falso positivo que eu mesmo introduzi.

**Teste:** confira no diff se essa é de fato a diferença substantiva, e se a versão de 04/12 não removeu
nenhuma citação de página que a de 03/12 tinha. Sem o extrato do Atlas em mãos, atenha-se ao que o diff
permite afirmar — e **diga explicitamente o que o diff não permite concluir**.

### A3. Furtado 1959 — afirmo que NENHUMA das duas serve, e que o corpo correto é o da `main`

Meu argumento, medido: alinhei os parágrafos das duas versões e testei se o trecho citado existe na linha
apontada do extrato. Resultado que obtive: **main 0,109 · versão de 04/12 0,000**; em 225 parágrafos a `main`
ancora melhor, em nenhum a de 04/12 ancora melhor, 116 empatam. Caso que usei como exemplo: a frase «episódio
da expansão comercial da Europa» está em l.377–378 (é literalmente o que a `main` cita), enquanto a versão de
04/12 aponta l.490–491, que trata de outra coisa.

**Isto é o centro da auditoria. Refazer a medição, do zero, com o seu próprio método.**

- Use `material/FURTADO-1959.json` como fonte. Não confie no meu número: refaça.
- Amostre por **exposição**, não por sorteio: dupla numeração, âncora que atravessa quebra de página, citação
  composta de várias linhas, e parágrafos em que as duas versões divergem muito.
- Verifique pelo menos 15 citações de cada lado, lendo o texto do bloco apontado, e **transcreva o trecho**
  que encontrou. Veredito sem transcrição é opinião.
- Se o seu número discordar do meu, o achado é que o meu número é o errado — e isso vale mais que um `PASS`.

Depois disso, a pergunta derivada: **a versão que a PR publica** (corpo da `main` + front matter de custódia,
com `regime_de_custodia: linha-de-extrato`) resolve o problema, ou apenas troca de defeito? Confira no diff se
o corpo publicado é mesmo o da `main`, linha por linha.

## Ângulos que eu não pedi, e que você deve olhar por conta própria

Não responda só ao que perguntei. Estes são os lugares onde eu acho que posso estar errado:

1. **`regime_de_custodia` declarado × ancoragem real.** A ficha do Furtado declara `linha-de-extrato`, mas o
   front matter dela também traz `ancoragem: texto_plano` e o corpo cita `(cf. l. NNN)`. O regime novo é
   coerente ou conflita com o campo antigo? Um campo que contradiz o outro é defeito de registro.
2. **`ancoras_verificadas: 10` numa ficha com 1.286 citações de linha.** Eu declarei que as dez são amostra.
   Isso é honesto ou é número que se lê como cobertura total? O front matter permite ao leitor saber que 1.276
   citações não foram conferidas?
3. **O `SHA256` de 16 caracteres.** Os campos `arquivo_sha256` das fichas trazem 16 hex, não 64. Isso é
   truncamento declarado ou hash que não se pode verificar?
4. **O instrumento declara `PASS` — e o que ele de fato mede?** `portao_custodia_e_citacao.py` está em
   `material/`. Leia-o e diga o que ele prova e o que ele **não** prova. Meu medo: ele verifica presença de
   campo, não correspondência de citação, e o `PASS` está sendo lido como mais do que ele mede. Rode-o e compare
   com `SAIDA_REFERENCIA_PORTAO.txt`.
5. **Renomear slug.** A PR renomeia `siliprandi-2011-...` para `siliprandi-2009-...` (o ano estava errado no
   próprio nome do arquivo e contaminava índice, nav e registros). Um rename que deixa referência apontando para
   o slug antigo é defeito grave. Procure no diff de `mkdocs.yml` e de `INVENTARIO_ACERVO.json` se sobrou
   referência velha.
6. **Escopo.** A PR move 158 arquivos que estavam pendurados na PR de outra frente. A pergunta de escopo: esse
   é o recorte certo, ou entrou coisa que não é do eixo? Em `ARQUIVOS_DA_PR.txt` os caminhos trazem a gaveta.

## Formato da resposta

Um bloco por achado, nada de prosa corrida antes:

```
ACHADO <n>
OBJETO   = <arquivo do material ou caminho da PR>
TRECHO   = <transcrição literal do que você leu>
MEDICAO  = <o que você contou/mediu, com o método em uma linha>
CENARIO  = <passo a passo de como isso produz erro publicado>
GRAVIDADE= BLOQUEIA | CORRIGIR | NOTA
```

No fim, o veredito sobre as três afirmações, sem rodeio:

```
A1_ROUSSEAU = CONFIRMADO | CONTRADITO | NAO_VERIFICAVEL (<motivo>)
A2_IPEA     = CONFIRMADO | CONTRADITO | NAO_VERIFICAVEL (<motivo>)
A3_FURTADO  = CONFIRMADO | CONTRADITO | NAO_VERIFICAVEL (<motivo>)
SOBERANIA_COVERAGE = <n> citações conferidas de <N> possíveis em cada versão
VEREDITO    = PASS | PARTIAL | FAIL
NAO_PUDE_VER= <o que ficou fora e por quê>
```

Teto de 12 achados. Achado sem objeto, trecho e medição não entra — e uma lista longa de coisas vagas me faz
perder os três achados que importam.

## Permissão explícita

Se você concluir que **eu estou errado nas três**, escreva isso na primeira linha do parecer, em maiúsculas.
Se concluir que o método que usei para comparar as versões não mede o que eu digo que mede, isso é o achado
mais importante do parecer, não uma ressalva. Não elogie, não resuma a PR, não reescreva a ficha.
