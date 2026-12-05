---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Pedido de auditoria externa: artigo didático de bambu estrutural, versão 9.2"
gaveta: bambu-estrutural
data_redacao: 2026-12-05
responsavel_curadoria: Fabio Takwara
autoridade: "Fabio Takwara, autor deste acervo, que responde por ele. Pediu, em 2026-12-05, a auditoria externa da versão nova."
publico: "auditor externo sem acesso ao disco do autor"
---

# Pedido de auditoria externa — bambu estrutural, versão 9.2

Você é o auditor externo. Este arquivo é a instrução; o manifesto é o pacote.

## 1. O que você recebe

- **Repositório:** `https://github.com/takwaratec/acervo-soberania-tecnologica`
- **Branch:** `hermes/bambu-v91-residuos-acv-20261205`
- **Commit do conteúdo:** `6c0cd5af` — é o último commit que mudou os bytes auditados
- **Entrada do pacote:** `docs/analyses/bambu-estrutural/AUDITORIA_SOL_BAMBU-ESTRUTURAL_MANIFEST_R5_6c0cd5af.json`, ao lado de `..._HASHES_RESPONSE_R5_6c0cd5af.json`
- **Leia o instrumento antes do objeto:** `docs/analyses/bambu-estrutural/INSTRUMENTO_AUDITORIA.md`
- **Os PDFs:** pasta compartilhada em leitura, `TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-estrutural-auditoria-sol-20261205/pdf/` — 37 arquivos, todos com `sha256` no manifesto

Não leia o head da branch como se fosse o objeto: os commits posteriores ao `6c0cd5af` só carregam o próprio selo. O manifesto declara isso no campo `alvo_commit`.

## 2. A pergunta

As afirmações do artigo didático de bambu estrutural são sustentadas pelas fontes custodiadas que ele indica, com a força com que são feitas, e o que não está medido está declarado como tal?

Seis blocos, cada um com veredito próprio. Os critérios de aceite estão no instrumento, seção 4.

## 3. O que mudou desde a rodada anterior

A rodada anterior (R4) descrevia a **versão 5**. Esta descreve a **versão 9.2**, e entre uma e outra o texto passou por quatro rodadas de correção:

- **sete afirmações científicas** ajustadas ao que a fonte mede — calor, Reghin, umidade, amarração, Siqueira, aproveitamento e glossário (defeito E10 do instrumento);
- **bibliografia refeita à mão**, 48 entradas, com o título impresso no lugar do título editorial da ficha (E11);
- **identidade autoral e direção pedagógica** — origem empírica da investigação na abertura, finalidade de alfabetização científica na régua, cinco inserções autorais localizadas (E12, E13);
- **o capítulo dos resíduos** ganhou o número da avaliação de ciclo de vida: 93% de toxicidade carcinogênica, 91% nos resíduos contaminados (E14);
- **custódia do material autoral** no Drive passou a sustentar três afirmações que antes não tinham fonte (E15).

A lista completa, com o que foi corrigido e por quê, está na seção 5 do instrumento.

## 4. O que o autor já sabe que está fraco

Escrito aqui para que você não gaste a rodada descobrindo:

1. **O registro de conferência mede se a página aparece na ficha — não se a fonte sustenta a conclusão.** Essa segunda pergunta é sua, e é o objeto desta auditoria.
2. **45 fichas da gaveta não declaram `hash_sha256` no front matter**, 37 delas por não apontarem fonte em disco. É dívida de forma, e está no manifesto.
3. **As fotografias originais da trajetória não estão no pacote** de custódia autoral: há transcrições e um GIF, não os originais com EXIF.
4. **Os 23 PDFs originais dos Anais** seguem por baixar; o que existe é a transcrição integral.
5. **Cinco entradas da bibliografia não têm ficha científica** — dois textos do próprio autor, uma ficha de fabricante e duas obras lidas em resumo. A seção 7A do instrumento declara o regime de cada uma.
6. **O Plano Diretor da Obra Autoral é citado e não está no acervo**, porque nenhuma frente aberta tem escrita sobre a gaveta de autoria. O texto diz isso onde o cita.

## 5. O que veta, e o que não veta

**Veta a publicação:** afirmação numérica cuja fonte não a contém; atribuição a espécie, ensaio ou condição diferente da que a ficha declara; conclusão mais ampla que o corpus.

**Não veta:** divergência de arredondamento; diferença de régua de contagem (a régua está declarada no instrumento); forma de citação; e limite de material declarado — obra de terceiro fora do repositório, resumo em vez de integral, evidência empírica que não é ensaio. Esses entram como achado de manutenção.

## 6. Como responder

- veredito por bloco, com o bloco nomeado;
- achados numerados, cada um com localização — arquivo e linha, ou citação literal. Achado sem localização não conta;
- **o que você tentou conferir e não conseguiu**, com o motivo. É o item que me diz o que falta no material, e não o que falta em você;
- recomendação condicionada ao que passou.

`aprovado com ressalva` é resposta aceitável. `parece bom` não é. Não se pede elogio, e elogio não será usado como prova.

## 7. Defeitos que o próprio autor já encontrou em si, nesta rodada

Enquanto montava este pacote, quatro defeitos foram encontrados e corrigidos, e ficam registrados porque são do mesmo tipo que você vai procurar:

1. O título do instrumento anunciava a versão 6 em documento que descreve a v9.2 — o rodapé saía do front matter e o título estava escrito à mão.
2. O selo cobria as fichas e não o argumento: cinco entradas da bibliografia não têm ficha, e a seção 7A existia para que isso não fosse lido como omissão.
3. Dois defeitos numerados estavam fora de ordem (E15 antes de E14).
4. Um PDF da custódia faltava no Drive — o de Sasahara, que entrou na rodada de hoje — e foi detectado baixando arquivo por arquivo, não conferindo a lista.

O quarto é o mais instrutivo: a lista do índice dizia 37 e o remote tinha 36. Quem confere por lista acha que está tudo lá.
