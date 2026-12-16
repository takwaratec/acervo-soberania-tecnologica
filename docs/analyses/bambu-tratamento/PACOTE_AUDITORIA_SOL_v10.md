---
schema: ACERVO_PACOTE_AUDITORIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Pacote de auditoria externa — v10: a edição v10 da peça, as quatro obras que entraram na redação e a narrativa da Parte 2"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
auditor_convidado: "Sol (auditoria externa)"
versao_pacote: 10
data: 2026-12-13
---

# Pacote de auditoria externa — v10 → v11

> **Nota de estado, 14/12/2026.** Este arquivo nasceu como pacote da edição v10 e agora descreve a **v11**, que é a v10
> com as correções F01–F08 do seu parecer aplicadas. O nome do arquivo não mudou para não quebrar citação, e a seção 8
> sela o byte atual. O que mudou está na seção 10, um item por achado, com a linha do texto antes e depois.

## 1. O pedido, em uma frase por bloco

Peço parecer sobre a **edição v10** da peça "Tratamento químico do bambu: durabilidade, exposição e custo ambiental" e sobre as quatro obras que entraram nela nesta rodada. Não peço elogio; elogio não será usado como prova de nada. "Aprovado com ressalvas" é resposta aceitável. "Parece bom" não é.

Quatro blocos, e o critério de aceite de cada um vem na seção 4. A pergunta que interessa não é "a citação existe?", é **"o número e a afirmação estão na página citada, com aquele sujeito, naquela condição?"**.

O que mudou desde a v8, em uma página — **esta versão responde ao parecer prévio, e o objeto é a edição que ele produziu**: a peça passou de v9 para **v10**, porque a Parte 2 foi corrigida contra o registro autoral da frente CÚPULAS-GEODÉSICAS. Os quatro ajustes estão na seção 1.1.

O que mudou desde a v7, em uma página:

- **A peça passou de 53 para 57 obras referenciadas** e de 169 para 176 citações. Quatro obras que estavam fichadas e fora da bibliografia entraram na redação, a pedido do autor, com citação, página e fonte. O remanejamento de numeração foi uniforme e conferido: nenhuma citação aponta para entrada inexistente, e a numeração segue a ordem da primeira citação.
- **A numeração mudou em relação à v8 da peça e a todos os pareceres anteriores.** Quem citar esta peça por número de referência tem de usar a v10. O registro dessa inclusão é o arquivo indicado na seção 2.
- **A custódia da frente foi consolidada numa pasta única no Drive, com 53 PDFs e 6 objetos de fonte aberta, hash conferido do byte baixado (52/52 em 12/12; 6/6 nas emendas de 13/12).** Na v7 havia fonte que só existia na máquina do autor; isso acabou. A pasta é privada, e a seção 6 diz por quê.
### 1.1 O que o parecer prévio pediu, e o que foi feito

| Ajuste pedido | Situação | Onde se confere |
|---|---|---|
| Confirmar as condições de redistribuição das fontes e preservar a fronteira entre custódia privada e acesso autorizado | **feito.** Custódia consolidada numa pasta única privada, com 53 PDFs, 6 objetos de fonte aberta e manifesto, sem link público; de 52 obras, uma declara licença no objeto | seção 6 |
| Corrigir a contagem residual de 53 obras no front matter | **feito.** `obras_citadas: 57`, com a divisão refeita por critério declarado: 37 acadêmicas e técnicas, 20 legais, normativas e administrativas | front matter da peça e seção 3 do registro de revisão |
| Manter a homologação como atribuição do autor | **feito.** A frase do instrumento que atribuía a homologação ao auditor foi corrigida | seção 11 |
| Incluir a narrativa autoral da Parte 2 no escopo da auditoria, cruzando com o relato do autor e com a documentação da frente CÚPULAS-GEODÉSICAS, sem reconstruir a história | **feito duas vezes.** A Parte 2 foi reconciliada com o registro (cinco divergências corrigidas e uma omissão preenchida) **e** virou bloco de auditoria com critério de aceite próprio | bloco 5, seção 4 |

A reconciliação da Parte 2 não foi reconstrução independente: a fonte é o que a frente CÚPULAS-GEODÉSICAS já havia fixado a partir do relato do autor e do painel técnico de 2018. O registro diz, frase por frase, o que a v9 dizia, o que o registro diz e o que a v10 passou a dizer: `docs/analyses/bambu-tratamento/REVISAO_v10_PARTE2.md`.

### 1.2 O que mudou entre o pacote que você leu (v9) e este (v10)

Três coisas, e nenhuma toca o mérito do texto além da seção [12] e [38] da bibliografia:

1. **O commit de conteúdo mudou**, de `98425611` para `9e58aab5`, e com ele o byte da peça (seção 8). A causa são duas linhas de referência, não prosa.
2. **A gaveta de tratamento foi partida em duas** em 12/12, por decisão registrada de 26/11: as quatro fichas de pirolenhoso, vinagre pirolisado e bi-óleo moram hoje em `docs/analyses/bambu-tratamento-sustentavel/`. Quem procurar `ficha-beraldo-2014-pirolenhoso.md` na gaveta antiga não acha.
3. **A custódia deixou de declarar sete objetos** e declara 52, com o valor anterior preservado em `correcoes[]` no registro da frente.

O que **não** mudou: as 57 obras, as 176 citações, as 47 seções, a Parte 2 reconciliada e o escopo dos cinco blocos.

## 2. Onde está o material

Commit de conteúdo desta rodada: **`9e58aab5`**, na `main`. Ele é o commit que o auditor lê: a peça está nele
no byte que a seção 8 sela. O commit que levou a peça à edição v10 foi `7a28e6bb`, e a partir dele a frente mudou
objetos que **não** são a peça — as duas gavetas de tratamento nasceram, e quatro fichas mudaram de endereço. A
instrução é esta: **audite a peça no `9e58aab5` e leia as fichas onde elas estão**, porque duas delas já não moram
na gaveta `bambu-tratamento`.

https://github.com/takwaratec/acervo-soberania-tecnologica

| Artefato | O que prova |
|---|---|
| `docs/analyses/bambu-tratamento/estado-da-arte-tratamento-bambu.md` | a peça, fonte única; o HTML é derivado dela |
| `docs/analyses/bambu-tratamento/PREVIA_estado-da-arte-tratamento.html` | o documento como o leitor o vê; gerado, não editado |
| `docs/analyses/bambu-tratamento/INCLUSAO_QUATRO_FICHAS_v9.md` | o que entrou, em que posição, e o que o remanejamento obrigou a refazer |
| `docs/analyses/bambu-tratamento/REVISAO_v10_PARTE2.md` | o que mudou na Parte 2 nesta edição, frase por frase, com a fonte da correção |
| `docs/analyses/bambu-tratamento/ficha-ufes-tcc-tratamento-bambu.md` | ficha da obra de 2010 (posição **[44]** na v10) |
| `docs/analyses/bambu-tratamento-sustentavel/ficha-beraldo-2014-pirolenhoso.md` | ficha da obra de 2014 (posição **[38]** na v10) — **na gaveta sustentável desde 12/12** |
| `docs/analyses/bambu-tratamento/mwanja-2023-percepcao-artesaos-preservacao-bambu.md` | ficha da obra de 2023 (posição **[23]** na v10) |
| `docs/analyses/bambu-tratamento/ficha-inbar-bamboo-building-material.md` | ficha do manual do INBAR (posição **[26]** na v10) |
| `docs/analyses/bambu-tratamento/REVISAO_R4_QUATRO_FICHAS.md` | a revisão que fechou o corpus da gaveta, com o que foi medido e o que não foi |
| `docs/analyses/bambu-tratamento/gerar_previa_tratamento.py` | o gerador que produz o HTML da peça |
| `docs/analyses/bambu-tratamento/conferir_contas_72.py` | o instrumento das contas da seção 7.2 |

**As posições na v10, para não haver ambiguidade** — a numeração segue a ordem da primeira citação, e não a ordem em que as fichas foram revisadas: **[23] Mwanja et al., 2023; [26] INBAR, 1994; [38] Matsuoka e Beraldo, 2014; [44] Ferreira, 2010**. As posições 1, 3 e 5 são de outras obras (Khatun et al.; Araújo et al.; Lei 12.484/2011). Conferir a posição antes de acusar troca de número.

## 3. O que a peça é, e o que ela não é

Estado da arte com **tese autoral assumida**, dirigida a leitor instruído não especialista. Redação assistida por IA, com revisão de fonte e verificação interna declaradas. Todas as fontes são de acesso público.

Não é minuta de decreto, parecer jurídico, revisão sistemática com protocolo, nem pedido de homologação. Não promete vida útil em anos, não promete custo de tratamento de bambu em reais, e não converte classe de ensaio em prazo de serviço — a oitava lacuna da seção 7.3 diz por quê.

Os limites abaixo **não** devem ser lidos como falha: são declarados, e declarar é o critério. Se algum deles deveria ter sido declarado de outro jeito, **isto é achado**, e me interessa.

## 4. O que conferir — quatro blocos, com critério de aceite

### Bloco 1 — citação, contra a página

**Pergunta:** a página citada sustenta a afirmação, com aquele número, aquele sujeito e aquela condição?

**Critério de aceite:** nenhuma citação que afirme número sem página que o sustente. Divergência de arredondamento não é erro; atribuir número a outra espécie, outro ensaio ou outra condição **é erro grave**.

**Onde atacar primeiro:** as seis citações das quatro obras que entraram nesta rodada, porque são as mais novas e foram escritas nesta rodada:

- `[23], pp. 1 e 6` — barreira de custo e acesso declarada pelos 186 artesãos (Parte 4, parágrafo do custo).
- `[23], p. 3` — 30% secam ao ar por três dias, 7,4% curam o touceiro, 63% furam o diafragma (4.4).
- `[38], p. 8` — solo F = 42,54 (p = 0,0000) contra concentração F = 2,05 (p = 0,0894); 10% por 90 min (Parte 6).
- `[26], p. 14` — vasos em 5 a 10% da seção transversal (4.4).
- `[44], p. 1` — objetivo do trabalho (7.3).
- `[44], p. 18` — penetração 2,27 na base e 0,33 a 2,10 m (7.3).

Um aviso de método que me pouparia um parecer errado: **os PDFs têm folio impresso diferente do número da página do arquivo**. No INBAR o deslocamento varia página a página; na UFES é constante de +8 a partir da página 9 do arquivo; no Beraldo é constante de +10. As fichas registram o mapa de cada um. Se a página citada não bater, verifique primeiro se a divergência é de numeração de arquivo — e diga qual das duas leituras está errada.

### Bloco 2 — corpus: as quatro fichas em condição de homologação

**Pergunta:** as quatro fichas permitem que um terceiro refaça a conta?

**Critério de aceite:** um terceiro, só com a ficha e o PDF, reproduz o mesmo número na mesma condição.

**O que o registro de conferência mede, e o que não mede:** ele confirma que a cada afirmação do texto corresponde um trecho localizado no PDF, com página. Ele **não** confirma que a ficha interpreta o trecho corretamente, nem que o instrumento usado para medir a página é o mesmo que o leitor usará. Presença de número na ficha não é fidelidade da afirmação.

### Bloco 3 — finalidade

**Pergunta:** a peça faz o que declara fazer?

**Critério de aceite:** informa sem enganar; declara o que não sabe com a mesma clareza com que afirma o que sabe; é legível para o público que declara.

Aqui o alvo são a conclusão (Parte 7) e a seção 6.4, o quadro legal em três camadas. A tese da v10 é mais fraca e mais difícil de contestar do que a das versões anteriores: **o Brasil tem lei, tem norma e tem registro de preservante, e as fontes consultadas não demonstram articulação entre os três**. Se você conseguir demonstrar o contrário com as fontes citadas, é o achado mais útil que este pacote pode receber.

### Bloco 4 — próximo passo

**Pergunta:** o material aprovado sustenta o passo seguinte?

**Critério de aceite:** sim, não, ou sim com condições listadas. O passo seguinte, se houver, é a leitura editorial final e a publicação da peça; não há depósito em repositório científico nem submissão a periódico nesta rodada.

### Bloco 5 — a narrativa autoral da Parte 2

**Pergunta:** a Parte 2 conta a mesma história que o registro autoral da frente CÚPULAS-GEODÉSICAS, e conta com o mesmo estatuto?

**Critério de aceite:** não há contradição entre duas obras do mesmo autor sobre a mesma experiência construtiva. Onde a peça resume, o resumo não acrescenta, não retira e não troca fato — e onde a peça não sabe, diz que não sabe.

**Como conferir, e como não conferir.** A fonte para esta conferência é dupla e está no repositório: o relato do autor registrado na frente CÚPULAS-GEODÉSICAS (`docs/analyses/cupulas-geodesicas/17-cupulas-geodesicas-edicao-de-leitura.md`) e o painel técnico de 2018 que ele cita. **Não reconstrua a história a partir de fontes de terceiros**: a experiência é do autor, e o que se audita é a coerência entre o que ele registrou e o que ele publica aqui.

Os quatro pontos em que a versão anterior divergia, e que a v10 corrigiu — se algum sobreviveu, é achado:

- **cronologia:** componentes confeccionados em 2013, domo montado em **2014** (a versão anterior dizia construído em 2013);
- **configuração da conexão:** cabo de aço semiflexível com o conjunto envolvido em poliuretano expansivo, em molde de embalagem plástica (a v9 dizia alma de bambu e espuma dentro do colmo);
- **inspeção de 2017:** **oito varas rachadas entre 165**, 4,85% (a versão anterior dizia "colmos rachados", sem número);
- **desfecho:** depois do ferrocimento aplicado por terceiro, conexões cederam e a estrutura foi desmontada — relato de evento não presenciado pelo autor (a v9 dizia que a estrutura foi "declarada íntegra").

## 5. Os defeitos que eu já conheço

Escritos com o mesmo peso das qualidades, porque auditor que descobre sozinho reprova e auditor que recebe o limite julga o que importa.

1. **O manual do INBAR não tem autor nem ano declarados no objeto.** O exemplar custodiado não tem página de rosto. A referência adota 1994 pelo registro da instituição, e a ficha diz que a atribuição a Janssen e Jayanetti é externa ao objeto. **Não corrigido e não corrigível com este exemplar.**
2. **Não houve leitura integral nova das quatro obras nesta rodada.** As páginas citadas foram conferidas contra os PDFs; o resto das obras não foi relido. As fichas declaram isso.
3. **O estudo da UFES não mede retenção.** Mede distribuição e penetração ao longo do colmo. O texto diz "mede penetração, não retenção" de propósito, e a ficha da obra registra que a Tabela 6 do exemplar imprime posições em centímetros onde o valor é em metros — quem ler o impresso ao pé da letra reduz uma peça de 2,20 m a 2 cm.
4. **O ensaio do pirolenhoso tem o solo como efeito dominante, não a concentração do produto.** O texto afirma exatamente isso, com os dois F e os dois p. Se a leitura parecer generosa demais para o produto, é achado.
5. **A peça trata de madeira onde não há dado de bambu, e diz que trata.** O custo em reais vem de uma obra de madeira, e o parágrafo nomeia isso na primeira frase.
6. **A numeração foi remanejada nesta rodada.** Se algum parecer anterior citar "a entrada [38]" ou "a [39]", ele se refere à numeração antiga. Isto não é defeito da peça; é motivo para não cruzar pareceres velhos com a v9.

## 6. Custódia — a pasta da frente, com 53 PDFs, 6 objetos de fonte aberta e manifesto

**A custódia da frente é uma pasta só, na conta do autor:**

```
TakwaraTec_Acervo/00_CUSTODIA_R4/tratamentos-bambu
```

Ela tem **53 PDFs** — um por ficha da frente que declara `pacote_fonte_privado`, mais um. Em 12/12 a gaveta de
tratamento foi partida em duas, e **quatro dessas fichas passaram a morar em
`docs/analyses/bambu-tratamento-sustentavel/`** (pirolenhoso, vinagre pirolisado, bi-óleo): os PDFs continuam os
mesmos, na mesma pasta; só o endereço da ficha mudou —, mais `MANIFESTO.json` e `MANIFESTO_SHA256.txt`. Cada PDF é
o arquivo que a ficha aponta, copiado byte a byte e conferido por `sha256` contra o hash declarado na ficha
**antes** de subir; depois de subir, cada um foi baixado de volta e recalculado: **52 de 52 conferem** em 12/12.

**O 53º PDF, declarado e não reconciliado.** Em 13/12, ao medir a pasta para a emenda desta rodada, ela tinha
**53 PDFs** e o registro da frente declarava **52**. A diferença de um objeto **não foi reconciliada** — pode ser
fonte nova que não passou pelo registro, pode ser contagem errada desde antes. Fica escrito como divergência aberta,
e a pasta não foi alterada para caber no número.

**Além dos PDFs, 6 objetos de fonte aberta entraram em 13/12**, em duas emendas com manifesto próprio e *round-trip*
conferido (`MANIFESTO_EMENDA_20261213.json` e `MANIFESTO_EMENDA_2_20261213.json`): o texto do g1 sobre a autuação de
Tucumã, o material dos 60 anos de El Soldado, o relatório final do CSB (169 páginas), o registro dos trechos que
seguem sendo pista, e as fichas do **NIOSH** (IDLH e limite ocupacional) e do **ATSDR** (limiar de odor). Esses seis
servem ao apêndice de cadeia e risco, não à peça — e estão na mesma pasta porque a custódia da frente é uma só.

**A pasta totaliza 62 objetos** (53 PDFs + 6 de fonte aberta + 3 manifestos) e **162.402.529 bytes**. O registro da
frente declara 55 objetos, que é o número que ele conta (PDFs e fontes abertas, sem os manifestos).

**O que ela não contém, e por quê:** as obras que a peça cita **sem ficha** — normas, leis, resoluções e artigos referenciados por citação — não estão aqui. Custódia é do que foi lido e fichado; o que se cita sem fichar está endereçado pela referência, não pelo arquivo. As versões anteriores deste instrumento declaravam **sete** objetos nesta pasta. Era erro de escopo meu, não uma custódia menor: a frente tem 52 fichas com PDF, e é este o conjunto que a peça lê. Corrigido em 12/12, com o valor anterior preservado no registro da frente. Em 13/12 a contagem mudou de novo — 53 PDFs e 6 objetos de fonte aberta —, pelos motivos acima; esta seção descreve o que existe, e não o que existia.

**Não há link público, e a razão é declarada:** de 52 obras, **uma** declara licença no objeto (CC BY-NC-ND 4.0, no rodapé impresso da p. 1 do artigo de 2023). As demais não trazem termo no exemplar, e acesso gratuito não é autorização de redistribuição. A pasta é privada; o acesso é de quem já tem acesso à conta do acervo.

**Nesta pasta há arquivos cujo nome não diz o que são; por isso a tabela abaixo.**

| No disco | O que é | Ligação |
|---|---|---|
| `01_LIESE_1986_preservation_of_bamboo_in_service_IUFRO_Ljubljana.pdf` | Liese, 1986 | `[4]` |
| `Liese_Preservation_of_Bamboo_in_Service.pdf` | **o mesmo texto de Liese 1986**, segunda cópia, com outro nome | `[4]` |
| `liese-1994-palestra-perkitny-bambu-rattan-impregnacao-polimeros.pdf` | **é a obra `04_LIESE_1994_…scan.pdf`** do lote anterior, agora com nome descritivo; `sha256` idêntico (`5eda503c…`) | sem entrada na peça |
| `ficha-beraldo-2014-pirolenhoso__original.pdf` | **é o `matsuoka-beraldo-2014-original.pdf`**, `sha256` `104c8030…` | `[38]` |
| `ufes-tcc-tratamento-bambu.pdf` | Ferreira, 2010 | `[44]` |
| `Perception-of-artisans-towards-bamboo-preservation-for-_2023_Advances-in-Bam.pdf` | Mwanja et al., 2023 | `[23]` |
| `03_BAMBOO_AS_A_BUILDING_MATERIAL_INBAR_sem_pagina_de_rosto.pdf` | INBAR, 1994 | `[26]` |

Os nomes dos arquivos nesta pasta são os que as fichas e o histórico da frente já usavam: **não foram renomeados**, para que nenhuma ficha passe a apontar para caminho inexistente. O manifesto carrega, por arquivo, o título e o ano da obra e a **posição na bibliografia da v10**, quando há — é por ali que se acha o que cada PDF é.

**Pendências declaradas, sem maquiagem:**

- **duplicata de Liese 1986** (duas cópias do mesmo texto, nomes diferentes), que a deduplicação vai resolver;
- **duas fichas** apontavam para o Drive em vez do disco (`ficha-liese-1986-…` e `ficha-kumar-1994-…`); o PDF entrou aqui pelo nome do lote antigo, e as fichas ainda precisam de caminho local;
- **`ficha-liese-1986-preservation-bamboo-service.md`** aponta para um local que não existe mais no disco (`extracoes/boro/fontes_novas/…`) — o texto foi encontrado com outro nome, e o caminho precisa de correção;
- **`PACOTE_AUDITORIA_SOL_v10.md`** e o `PREVIA_estado-da-arte-tratamento.html` não são fonte: ficam na árvore do repositório, e não nesta pasta.

## 7. Como reproduzir

```bash
git clone --branch main https://github.com/takwaratec/acervo-soberania-tecnologica
cd acervo-soberania-tecnologica
python3 docs/analyses/bambu-tratamento/gerar_previa_tratamento.py            # 14 verificações
python3 docs/analyses/bambu-tratamento/gerar_previa_tratamento.py --self-test # defeitos injetados
python3 docs/analyses/bambu-tratamento/conferir_contas_72.py                  # contas da seção 7.2
python3 docs/analyses/bambu-tratamento/conferir_numeros_readme.py             # contagens do índice
python3 scripts/validate_frontmatter.py --docs docs/analyses/bambu-tratamento
```

Saída esperada, no commit `c9375425`: `TODOS OS CHECKS VERDES`; `AUTO-TESTE: todo defeito caiu no check que devia acusá-lo`; `CONSISTÊNCIA ARITMÉTICA OK (verificação parcial, não gate de verdade)`; `TODOS OS NÚMEROS CONFEREM`; `Erros: 0 | Avisos: 0`.

O gerador imprime, no rodapé do HTML, o `sha256` do markdown que o produziu — é por aí que se prova que o artefato é derivado e não editado à mão.

## 8. Objeto auditado, com hashes

| Objeto | Bytes | SHA-256 |
|---|---|---|
| `estado-da-arte-tratamento-bambu.md` (**v11**) | 132.812 | `7ce7db9c b9e85425 eaca861a 17387f35 aecbaa4a 5a355873 e374c717 8e48b2fd` |
| `PREVIA_estado-da-arte-tratamento.html` (**v11**) | 159.414 | `250ac61f 7657b830 2399e56d fe7b48db 7ff77d9b 9f0413af 8ec19b5d 3cfc1c1d` |

**Os hashes da v10, que você auditou, e que ficam aqui para conferência do que mudou:** peça `411f9029 7faca89f
5ad95a03 07b1b260 f2805048 31aa654f 974b827d 55da1585` (129.394 B) e prévia `ecce0d6a 894cb545 7dfb1783 58ebcd5b
5db361dd f1a9d27e c5c5e71c f5a4d2b0` (155.632 B). A v11 tem **+3.418 bytes** na peça e **+3.782** na prévia. A prévia foi regerada do markdown no mesmo commit, e a contagem de citações na §8 foi remedida.

**Este é o byte da `main` em `9e58aab5`, não o byte do pacote anterior.** A diferença em relação a `3e64a454…` / `b88432d4…` (129.330 e 155.568 bytes) são **duas linhas de referência** da seção [12] e [38]: as fichas de Silva 2011 e de Beraldo e Matsuoka 2014 mudaram de gaveta em 12/12 e os dois links passaram a apontar para `../bambu-tratamento-sustentavel/`. Medido: fora dessas duas linhas, o diff da peça entre o commit do pacote anterior e a `main` é vazio. Se o seu parecer encontrar qualquer outra diferença, é achado.

Medições do gate na v11: **47 seções, 177 citações, 57 obras referenciadas, 16.180 palavras** (critério: tokens alfabéticos de 2+ letras, exclui código e citações curtas). Na v10 eram 176 citações e 15.882 palavras (a medição de 15.882 é da v10; a v11 com as correções de F09 mede 16.283, e é esse o número do pacote v12); a citação a mais é a página 7 de Matsuoka e Beraldo, que entrou separada da página 8 quando a ANOVA foi desdobrada por propriedade (F02).

**Atenção ao comparar com o parecer prévio:** aqueles hashes (`2b25f147…` e `47db34d6…`) são da **v9**, que existiu por algumas horas e foi substituída. Se o seu parecer citar esses valores, ele leu a edição anterior — e a diferença entre as duas está inteira no registro `REVISAO_v10_PARTE2.md`.

**A prévia é reprodutível:** gerei o HTML a partir do markdown do `main` e o hash saiu byte a byte igual ao da tabela. Verificado nesta rodada, não herdado do parecer anterior.

**Regra do hash divergente:** se o hash de qualquer objeto não bater com esta tabela, **nomeie a divergência antes de emitir parecer**. Parecer sobre outro objeto não vale, e nesta frente isso já aconteceu uma vez.

## 9. O que a peça declara não saber

- **Retenção, prazo, método ou requisito exigido pela NBR 17043, pela NBR 16828-1/-2 e pela NBR 10004-1/-2:** texto integral não lido. Existe alguma passagem que atribua a essas normas requisito, prazo, retenção ou método que o catálogo não demonstra? A auditoria interna achou uma ("a norma pressupõe preservante registrado") e ela foi retirada; vale procurar outra.
- **Transição da CETESB:** a decisão de diretoria correspondente não está custodiada; existência e efeito vêm de fonte secundária, e isso está escrito no texto e na ficha.
- **CONAMA 237:** não custodiada. A transcrição da audiência grafa uma data e a resolução é de outra; o texto corrige a data e **não atribui ao ato nenhum conteúdo além do que a fala lhe atribui**.
- **Aplicação de preservante registrado para madeira em bambu:** não verificada; é a lacuna 4 da seção 7.3.
- **Formulação de tanino da lista do Ibama × formulação medida na tese de Gauss:** não conferidas.
- **Vida útil por situação de uso:** nenhuma obra converte classe de ensaio em anos.

## 10. O que o gate não mede

Quinze pontos, e os principais: não mede se o número citado no corpo é o número da ficha; não mede aritmética fora da seção 7.2; não distingue afirmação sobre o corpus de afirmação sobre o mundo; não mede coerência entre resumo, conclusão e agenda — foi ali que os defeitos mais persistentes do ciclo se esconderam. O instrumento de contas declara o próprio limite no cabeçalho: lê premissas do texto, não audita a fonte, e cobre só a 7.2.

## 11. O ciclo interno, declarado

Doze rodadas de revisão adversarial interna sobre esta frente. **Nenhuma encontrou erro de conteúdo novo depois da R7; todas encontraram a correção anterior incompleta.** O defeito real do ciclo foi propagação, e as três formas ficaram nomeadas: sobrevivente literal, sobrevivente por herança (a conclusão herda a premissa já limitada) e sobrevivente por critério (o número fecha por construção).

Nesta rodada houve quatro reprovações seguidas sobre o texto das quatro fichas, e **nenhuma sobre número de fonte**: todas sobre prosa minha — uma correção de página que eu havia feito errado, uma tabela de deslocamento com números trocados, uma data futura e um achado falso que eu afirmei sem ter procurado no arquivo. O achado falso está registrado na ficha onde foi cometido, com nome, porque achado que não cita a linha onde está não é achado.

O parecer interno final liberou a rodada **e não homologa o conteúdo**. **A homologação é do autor**, e não do parecer externo: o que se pede aqui é parecer, e parecer não homologa — recomenda, condiciona ou reprova.

## 12. Onde o parecer anterior errou — e o que fazer se você discordar de mim

O parecer externo anterior classificou todos os achados como `FAIL`, com o mesmo peso para uma divergência de índice e para uma afirmação científica contrariada pela fonte. Isso é excesso de classificação e é do parecer, não do material. Aqui me interessa a **classificação pelo efeito**:

- **bloqueia a publicação** — a fonte não sustenta a afirmação, ou a conclusão é mais ampla que o corpus;
- **saneamento** — obra de terceiro exposta além da fronteira; corrige e declara, não é rodada de conteúdo;
- **manutenção** — contagem, identificador, índice, caminho, forma: corrige sem consumir nova rodada.

E se você discordar de um número meu, **reconte a partir das linhas, não do rodapé**. Nesta frente uma média impressa pertencia a outra coluna da mesma tabela, e o texto citava a impressa como se fosse da coluna certa. Se o número não bater, diga qual coluna você contou e quantas linhas tem — contestação com número próprio é a única que sobrevive à rodada seguinte.

## 13. Fronteira do que você recebe

**Não é auditoria cega.** Este instrumento declara os defeitos que conheço, porque o pedido é "isto se sustenta e está declarado?", e não "encontre o que escondi". Se você preferir trabalhar sem esta seção 5, diga: a amostra e o critério passam a ser seus, e eu recebo o parecer sem discutir a escolha.

O que **não** está no objeto desta rodada: as 53 obras anteriores a esta rodada (a não ser que uma citação delas caia num trecho que você examinar de passagem), a análise normativa aprofundada, a voz autoral do ensaio, e qualquer material de terceiro fora da pasta de custódia.

## Formato do retorno

1. **Veredito por bloco** (1 a 4), com o critério de aceite citado.
2. **Achados numerados**, cada um com localização — arquivo e linha, ou citação literal com página —, o que a fonte diz e o que a peça diz. **Achado sem localização não conta.**
3. **O que você tentou conferir e não conseguiu, com o motivo.** Este item mede o limite do material e não a sua diligência. Se a pasta do Drive não abriu, ou se um PDF não tinha a página citada, diga: isso vira a próxima ação concreta de minha parte.
4. **Classificação por efeito** de cada achado, na régua da seção 12.
5. **"Não encontrei defeito neste bloco" é resposta válida**, desde que diga o que examinou e como escolheu.

## 10. O que mudou entre a v10 que você auditou e esta v11

Oito dos nove achados foram acatados e aplicados no byte. O nono depende de confirmação do autor, e não foi
reescrito por conta própria.

| Achado | O que estava | O que ficou |
|---|---|---|
| **F01** espécie | "taliscas de *Bambusa vulgaris*" | "taliscas de **bambu-gigante**, designação comercial, sem identificação taxonômica declarada pelos autores" |
| **F02** ANOVA | "separaram-se pelo solo e não pela concentração" | desdobrado por propriedade: solo separa o **MOR** (F = 42,54; p = 0,0000) e não o **Em0** (p = 0,6540); concentração separa o **Em0** (p = 0,0004) e não o **MOR** (p = 0,0894); tempo influencia as duas. Citação corrigida para **p. 7** |
| **F03** economia | "a opção economicamente viável" | "sugestão dos autores para otimização do processo, condicionada a uma análise econômica que eles declaram necessária e não realizaram" |
| **F04** Ferreira | "2,27 na base e 0,33 a 2,10 m", com página 18 | **notas de padrão visual** (escala 0–4), cinco posições a partir de **10 cm** da base, **30 peças de 2,20 m de oito hastes**, citação corrigida para **p. 25, fólio 17** |
| **F05** Mwanja | "63% furam o diafragma"; "custo e acesso, e não a falta de informação" | denominador preservado: 30% e 7,4% **dos 186**; 63% **dos que preservam** (67,4%). Barreiras: custo e acesso **documentados, sem excluir outras** |
| **F06** referências | [23] iniciais e título divergentes; [26] "Bamboo as a building material, 1994"; [38] "J. V." e título divergente; [44] "R. de S." e título divergente | [23] **C. K.** e "…in Uganda"; [26] **Jayanetti e Follett, *Bamboo in construction: an introduction*, TRADA/INBAR/DFID, 1998, ISBN 1-900510-03-0**, com a identificação declarada **externa ao objeto** e a razão de a edição de 1994 não se sustentar; [38] **J. H.** e o título do artigo; [44] **L. G. R.** e *Qualidade do tratamento preservativo de bambu (Bambusa vulgaris Schrad.)* |
| **F07** vigência | "seguem vigentes na data"; decreto sem corte temporal | "validade até 2029 **na lista de agosto de 2024**", com a frase de que validade futura em lista histórica não comprova registro ativo; decreto delimitado a **dezembro de 2025** |
| **F08** fluoreto | "classifica como não inerte, não como perigoso" junto da ressalva do arsênio | separado: **o resultado de fluoreto, isoladamente, não estabelece periculosidade** (solubilização, NBR 10006); a classificação **global** decorre do **arsênio**; o fluoreto no ensaio de lixiviação ficou abaixo de 150 mg/L |
| **F09** resíduos autorais | três formulações da Parte 2 | **os três, confirmados pelo autor em 14/12**: duração total × intervalo até a inspeção (aos três anos); resina do reparo = **PU expansivo MAMONEX® RD70**, com a mesma resina na fixação e no reparo (Painel Imperveg §3.2 e §4); e a falha de 2012 = **rachadura das pontas por esforço de conexão, sem colapso** — a conexão não falhou, transferiu esforço |

**O que não foi feito, e por quê:** não reabri o levantamento fotográfico, não refiz a tabela do Ibama, não ampliei o
corpus, não criei gate novo e não toquei nas 53 referências anteriores além dos quatro itens que o parecer nomeou.

**E uma correção que o parecer não pediu, mas que o próprio parecer tornou necessária:** a ficha do INBAR declara a
identidade como pendente desde a redação. O que mudou não é o objeto — é o registro: agora a peça diz **qual** é a
obra provável, com a fonte externa nomeada, e diz que a folha de rosto continua ausente. Pendência declarada deixou
de ser omissão.
