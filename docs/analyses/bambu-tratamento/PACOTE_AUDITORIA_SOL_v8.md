---
schema: ACERVO_PACOTE_AUDITORIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Pacote de auditoria externa — v8: a edição v9 da peça, as quatro obras que entraram na redação e o acesso às fontes"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
auditor_convidado: "Sol (auditoria externa)"
versao_pacote: 8
data: 2026-12-10
---

# Pacote de auditoria externa — v8

## 1. O pedido, em uma frase por bloco

Peço parecer sobre a **edição v9** da peça "Tratamento químico do bambu: durabilidade, exposição e custo ambiental" e sobre as quatro obras que entraram nela nesta rodada. Não peço elogio; elogio não será usado como prova de nada. "Aprovado com ressalvas" é resposta aceitável. "Parece bom" não é.

Quatro blocos, e o critério de aceite de cada um vem na seção 4. A pergunta que interessa não é "a citação existe?", é **"o número e a afirmação estão na página citada, com aquele sujeito, naquela condição?"**.

O que mudou desde a v7, em uma página:

- **A peça passou de 53 para 57 obras referenciadas** e de 169 para 176 citações. Quatro obras que estavam fichadas e fora da bibliografia entraram na redação, a pedido do autor, com citação, página e fonte. O remanejamento de numeração foi uniforme e conferido: nenhuma citação aponta para entrada inexistente, e a numeração segue a ordem da primeira citação.
- **A numeração mudou em relação à v8 da peça e a todos os pareceres anteriores.** Quem citar esta peça por número de referência tem de usar a v9. O registro dessa inclusão é o arquivo indicado na seção 2.
- **As quatro fontes novas foram consolidadas numa pasta única e pública de leitura no Drive**, com hash conferido do byte baixado. Na v7 havia fonte que só existia na máquina do autor; isso acabou.

## 2. Onde está o material

Commit de conteúdo desta rodada: **`81b40aa2`** (squash da PR #256 na `main`). Sobre ele entrou `c9375425` (correção de uma contagem do índice, sem efeito no texto da peça). Os números de linha citados abaixo valem para o `main` no commit `c9375425`.

https://github.com/takwaratec/acervo-soberania-tecnologica

| Artefato | O que prova |
|---|---|
| `docs/analyses/bambu-tratamento/estado-da-arte-tratamento-bambu.md` | a peça, fonte única; o HTML é derivado dela |
| `docs/analyses/bambu-tratamento/PREVIA_estado-da-arte-tratamento.html` | o documento como o leitor o vê; gerado, não editado |
| `docs/analyses/bambu-tratamento/INCLUSAO_QUATRO_FICHAS_v9.md` | o que entrou, em que posição, e o que o remanejamento obrigou a refazer |
| `docs/analyses/bambu-tratamento/ficha-ufes-tcc-tratamento-bambu.md` | ficha da obra de 2010 (posição **[44]** na v9) |
| `docs/analyses/bambu-tratamento/ficha-beraldo-2014-pirolenhoso.md` | ficha da obra de 2014 (posição **[38]** na v9) |
| `docs/analyses/bambu-tratamento/mwanja-2023-percepcao-artesaos-preservacao-bambu.md` | ficha da obra de 2023 (posição **[23]** na v9) |
| `docs/analyses/bambu-tratamento/ficha-inbar-bamboo-building-material.md` | ficha do manual do INBAR (posição **[26]** na v9) |
| `docs/analyses/bambu-tratamento/REVISAO_R4_QUATRO_FICHAS.md` | a revisão que fechou o corpus da gaveta, com o que foi medido e o que não foi |
| `docs/analyses/bambu-tratamento/gerar_previa_tratamento.py` | o gerador que produz o HTML da peça |
| `docs/analyses/bambu-tratamento/conferir_contas_72.py` | o instrumento das contas da seção 7.2 |

**As posições na v9, para não haver ambiguidade** — a numeração segue a ordem da primeira citação, e não a ordem em que as fichas foram revisadas: **[23] Mwanja et al., 2023; [26] INBAR, 1994; [38] Matsuoka e Beraldo, 2014; [44] Ferreira, 2010**. As posições 1, 3 e 5 são de outras obras (Khatun et al.; Araújo et al.; Lei 12.484/2011). Conferir a posição antes de acusar troca de número.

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

Aqui o alvo são a conclusão (Parte 7) e a seção 6.4, o quadro legal em três camadas. A tese da v9 é mais fraca e mais difícil de contestar do que a das versões anteriores: **o Brasil tem lei, tem norma e tem registro de preservante, e as fontes consultadas não demonstram articulação entre os três**. Se você conseguir demonstrar o contrário com as fontes citadas, é o achado mais útil que este pacote pode receber.

### Bloco 4 — próximo passo

**Pergunta:** o material aprovado sustenta o passo seguinte?

**Critério de aceite:** sim, não, ou sim com condições listadas. O passo seguinte, se houver, é a leitura editorial final e a publicação da peça; não há depósito em repositório científico nem submissão a periódico nesta rodada.

## 5. Os defeitos que eu já conheço

Escritos com o mesmo peso das qualidades, porque auditor que descobre sozinho reprova e auditor que recebe o limite julga o que importa.

1. **O manual do INBAR não tem autor nem ano declarados no objeto.** O exemplar custodiado não tem página de rosto. A referência adota 1994 pelo registro da instituição, e a ficha diz que a atribuição a Janssen e Jayanetti é externa ao objeto. **Não corrigido e não corrigível com este exemplar.**
2. **Não houve leitura integral nova das quatro obras nesta rodada.** As páginas citadas foram conferidas contra os PDFs; o resto das obras não foi relido. As fichas declaram isso.
3. **O estudo da UFES não mede retenção.** Mede distribuição e penetração ao longo do colmo. O texto diz "mede penetração, não retenção" de propósito, e a ficha da obra registra que a Tabela 6 do exemplar imprime posições em centímetros onde o valor é em metros — quem ler o impresso ao pé da letra reduz uma peça de 2,20 m a 2 cm.
4. **O ensaio do pirolenhoso tem o solo como efeito dominante, não a concentração do produto.** O texto afirma exatamente isso, com os dois F e os dois p. Se a leitura parecer generosa demais para o produto, é achado.
5. **A peça trata de madeira onde não há dado de bambu, e diz que trata.** O custo em reais vem de uma obra de madeira, e o parágrafo nomeia isso na primeira frase.
6. **A numeração foi remanejada nesta rodada.** Se algum parecer anterior citar "a entrada [38]" ou "a [39]", ele se refere à numeração antiga. Isto não é defeito da peça; é motivo para não cruzar pareceres velhos com a v9.

## 6. Custódia — as fontes desta rodada, no Drive, em leitura

**Pasta única, e ela é a que se abre:**

```
gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-tratamento-sol-r1-20261210/sources
```

E, para quem abre no navegador sem conta configurada, a pasta responde em leitura por este endereço (verificado nesta rodada):

https://drive.google.com/open?id=1YYaVh1ZnHJWIetLxe2pKEMK4L6QYsrsi

Método declarado: cada PDF foi enviado ao Drive, **baixado de volta** e o `sha256` recalculado sobre o byte baixado — 7 de 7 conferem com o valor da tabela. Isso prova que o arquivo que você abre é o que a tabela descreve; **não** prova que ele coincide com o artigo publicado na editora.

| Arquivo | Bytes | SHA-256 (16 primeiros) | Obra (posição na v9) |
|---|---|---|---|
| `01_LIESE_1986_preservation_of_bamboo_in_service_IUFRO_Ljubljana.pdf` | 85.659 | `46bc421878d69ab4` | Liese, 1986 — citada na peça em posição anterior a esta rodada |
| `02_KUMAR_SHUKLA_DEV_DOBRIYAL_1994_INBAR_ICFRE_TR3.pdf` | 801.960 | `f7d073e77a746f19` | Kumar et al., 1994 — custodiada, **sem ficha** |
| `03_BAMBOO_AS_A_BUILDING_MATERIAL_INBAR_sem_pagina_de_rosto.pdf` | 1.872.909 | `86adc39a06516a7e` | INBAR, 1994 — **[26]** |
| `04_LIESE_1994_folia_forestalia_polonica_polymer_impregnation_scan.pdf` | 4.105.971 | `5eda503ce56df93a` | Liese, 1994 — custodiada, **sem ficha** |
| `Perception-of-artisans-towards-bamboo-preservation-for-_2023_Advances-in-Bam.pdf` | 2.965.945 | `067c191047d7a12f` | Mwanja et al., 2023 — **[23]** |
| `matsuoka-beraldo-2014-original.pdf` | 305.177 | `104c80306b380b15` | Matsuoka e Beraldo, 2014 — **[38]** |
| `ufes-tcc-tratamento-bambu.pdf` | 703.401 | `cad731f98300d50a` | Ferreira, 2010 — **[44]** |

Duas das sete **não têm ficha**: são custódia de série de comparação, mantidas porque a peça as cita em posição anterior e porque servem de contraste. Estar custodiada e não ter ficha é limite declarado, não material faltando.

Para conferir sem abrir a tabela:

```bash
rclone lsjson gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-tratamento-sol-r1-20261210/sources
rclone hashsum sha256 gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-tratamento-sol-r1-20261210/sources/ufes-tcc-tratamento-bambu.pdf
```

Saída esperada do segundo comando: `cad731f98300d50a0233da49efb08247f9115e57e6bf31b4400e9903a1c1f292`.

**O que não vai no repositório público, e por que não pode estar lá:** os PDFs são obra de terceiros. O que se publica é a custódia privada com hash, que permite conferir sem redistribuir. Ausência de PDF no repositório é decisão, não falta.

**O que você não vai receber:** o acervo local completo, os lotes cifrados, as obras de editora fora deste pacote. O que não está nesta pasta não é objeto desta rodada.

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
| `estado-da-arte-tratamento-bambu.md` | 126.566 | `2b25f147 f2dab151 9e8448b8 81b57a2e 69ed5eb7 7f5ad462 2c60a141 d71e78da` |
| `PREVIA_estado-da-arte-tratamento.html` | 152.759 | `47db34d6 4652a81b ab2d460f 6d8d21d9 0621f6e1 ffcaa7e3 80ad7a68 0f3e51dc` |

Medições do gate, no commit: **47 seções, 176 citações, 57 obras referenciadas, 15.526 palavras** (critério: tokens alfabéticos de 2+ letras, exclui código e citações curtas).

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

O parecer interno final liberou a rodada **e não homologa o conteúdo**. É você que homologa, se homologar.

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
