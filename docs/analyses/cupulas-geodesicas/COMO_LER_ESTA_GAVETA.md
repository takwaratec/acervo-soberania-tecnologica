---
tipo_documental: instrumento-de-pesquisa
titulo: "Como ler esta gaveta — guia de acesso para auditoria externa"
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
estado_documental: em-revisao-documental
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sobre leitura direta das fontes listadas
versao: 2
data_revisao: 2026-12-16
---

# Como ler esta gaveta

Este arquivo é o ponto de entrada. Foi escrito para quem chega ao repositório sem histórico de sessão e
sem acesso à máquina do autor. Ele diz **o que abrir, em que ordem, o que cada arquivo prova, o que não
prova, e o que não vai estar disponível aqui.**

Repositório: `takwaratec/acervo-soberania-tecnologica`, branch `main`.
Pasta: `docs/analyses/cupulas-geodesicas/`.

## 1. Ordem de leitura

| # | arquivo | por que ler |
|---|---|---|
| 0 | `17-cupulas-geodesicas-edicao-de-leitura.md` | **comece aqui, se você quer ler, e não auditar.** Edição de leitura em sete movimentos, com a nota metodológica e de autoria ao final |
| 1 | `16-estado-da-arte-em-prosa.md` | **o objeto auditado.** Prosa em três partes: texto corrido, glossário, bibliografia. Preservado como referência histórica da versão 11 |
| 2 | `INSTRUMENTO_DE_AUDITORIA.md` | como o material foi conferido, o que o instrumento mede, e os furos já conhecidos |
| 3 | `TRAJETORIA_AUTORAL_REGISTROS.md` | levantamento dos registros do próprio autor (IFB, CEFET, Nature Awards, painel de 2018), com caminho de cada fonte |
| 4 | `FONTES_ADICIONAIS.md` | as fontes citadas sem ficha selada, em quatro grupos, com regime de cada uma (lista medida em 2026-12-05) |
| 5 | `fichas/` | 20 fichas de fonte — 17 homologadas documentalmente e 3 em revisão —, com página e unidade ancorada |
| 6 | `unidades/` | 167 unidades semânticas em 34 fontes; `_indice.json` traz o placar derivado (162 PASS, 5 REVISAR) |
| 7 | `estado-da-arte.html` | a peça diagramada, gerada do `.md`; o rodapé traz o `sha256` do fonte |
| 7b | `cupulas-edicao-de-leitura.html` | a edição de leitura diagramada, gerada do mesmo molde; rodapé sem a nota de auditoria |
| 8 | `AUDITORIA_SOL_CUPULAS_MANIFEST_R1_bb8c3eca.json` | o selo vigente, sobre a edição de leitura: 29 objetos com bytes e `sha256`. A resposta de hashes é `AUDITORIA_SOL_CUPULAS_HASHES_RESPONSE_R1_bb8c3eca.json`, do mesmo par. Os selos anteriores (`2b53814f` e `f8e6295d`) foram substituídos, cada um com ato de eliminação registrado; dois selos vivos fariam ler a rodada errada. |
| 9 | `citacoes.json` | mapa entre a citação convencional do corpo (AUTOR, ano) e a chave interna da ficha; existe para o leitor não ver chave de sistema e para o gate continuar medindo |
| 10 | `PEDIDO_AUDITORIA_EXTERNA_R2.md` | o pedido ao auditor externo: por onde começar, o que não está aqui e por quê, o que veta o avanço |

## 2. O que conferir, e onde está

Números medidos em 2026-12-16 sobre a `main` deste repositório.

| afirmação do texto | o que a prova | onde |
|---|---|---|
| "são 167 unidades, 162 PASS e 5 REVISAR" | arquivos individuais de unidade | `unidades/*.unidades.json` — o `_indice.json` é **derivado** deles, não digitado |
| "a citação aponta para a página tal" | unidade com `pagina` e `texto_fonte` literal | `check_modalidade_prosa.py` mede: 113 âncoras, 68 na página exata, 45 na fonte, 0 sem unidade |
| "esta obra diz o que o texto afirma" | ficha com citação transcrita | `fichas/<slug>.md` |
| "o material não mudou depois de selado" | `alvo_commit` e hashes | manifesto do selo; `git diff --stat <alvo_commit>..<commit> -- <objeto>` mede |

**A cadeia é:** fonte primária → ficha com citação transcrita → portão de âncora → afirmação no texto.
**A automação para na âncora.** O script conta e localiza; ele **não** decide se a fonte sustenta a
conclusão. Essa pergunta é a sua, e nenhum instrumento desta casa a responde.

## 3. O que o registro mede, e o que ele NÃO mede

**Mede:** existência do arquivo, `sha256` do byte, contagem de unidades por decisão, presença de âncora de
página, fidelidade entre o `.md` e o HTML gerado, e pertencimento dos caminhos ao escopo da frente.

**Não mede:** se a interpretação do dado é correta; se a obra é a melhor disponível para a afirmação; se a
conclusão extrapola o corpus. **Placar de unidades é registro de ancoragem, não prova da prosa.**

## 4. Defeitos conhecidos, declarados

Esta lista existe porque auditor que descobre sozinho reprova o conjunto. Prefiro que você gaste a rodada
no que importa.

1. **O selo cobre fichas, não todas as obras que o texto cita.** O texto cita 34 obras, cada uma com arquivo
   de unidade; 20 têm ficha em `fichas/` e as demais estão descritas em `FONTES_ADICIONAIS.md`, em quatro
   grupos — ficha em outra gaveta, referência ABNT completa, documento do próprio autor, recuperadas por
   busca. **O selo cobre as fichas, não o argumento.** Se você considerar isso um defeito, considere-o
   declarado e escolha o regime que aplica.
2. **Os PDFs não estão neste repositório.** `*.pdf` é ignorado pelo `.gitignore`. O que se publica é a
   **custódia com `sha256`**, em `PONTEIRO_CUSTODIA_FONTES_20261206.json` (25 objetos; o antigo
   `CUSTODIA_CUPULAS_DRIVE_20261204.json` foi sucedido por ele) — o que permite conferir sem
   redistribuir obra de terceiro.
3. **25 objetos estão custodiados no Drive; os demais binários citados estão apenas em disco local.**
   **Os locais têm `sha256` medido no arquivo de unidade, mas você não alcança o binário.** Isso é limite do
   material, não falha sua — e está escrito para não ser lido como material incompleto.
4. **Um arquivo do acervo MQTF está vazio.** `REVIEW_QUI1385-25 resistência química.md` tem 1.071 bytes e o
   corpo diz "Erro: O servidor permaneceu indisponível após 3 tentativas". Contém nome, carimbo e data, e
   nenhum dado. Quem contar seis resenhas contará cinco conteúdos.
5. **As 5 unidades em `REVISAR` não são defeito de leitura.** Elas existem para **proibir uso indevido** da
   fonte — por exemplo, `IMPERVEG-U10` registra que o painel de 2018 **não foi apresentado** em evento, e
   `MELO-U07` registra que a coleta de resultados do projeto do IFB foi obstruída pela pandemia. Ler o
   placar como "5 erros" é ler ao contrário.

## 5. O que você não deve esperar encontrar, e por que não pode estar aqui

- **PDF de obra de terceiro.** Direito autoral: publica-se custódia e hash, não o arquivo.
- **Cópia da peça técnica de 2018** como documento publicável. Ela foi **confeccionada para o Congresso
  Mundial de Bambu de 2018 e não foi apresentada**; é peça do autor, não comunicação científica, e não tem
  anais.
- **Ensaio de durabilidade do bambu tratado.** Não existe, e o material diz isso em três lugares — no
  parágrafo do IFB, na ficha do painel de 2018 e na trajetória autoral. Se você procurar, não encontrará
  porque não foi feito.

## 6. O que pedir, se não conseguir conferir

Se algo abaixo travar sua conferência, é isso que resolve, e é barato:

| travou em | peça |
|---|---|
| PDF de fonte custodiada no Drive | acesso de leitura à pasta `TakwaraTec_Acervo/00_CUSTODIA_R4/cupulas-geodesicas-fontes-20261206/` |
| PDF das fontes em disco local | exportação da pasta local do autor; os `sha256` estão no índice, então você confere o que receber |
| texto-fonte de uma unidade | o `texto_fonte` está literal no JSON da unidade; se precisar do entorno, peça a extração da página |

## 7. Como reproduzir as medições

```bash
git clone --branch main https://github.com/takwaratec/acervo-soberania-tecnologica.git
cd acervo-soberania-tecnologica

# âncoras: quantas estão na página citada
python3 docs/analyses/cupulas-geodesicas/check_modalidade_prosa.py \
  --prosa docs/analyses/cupulas-geodesicas/17-cupulas-geodesicas-edicao-de-leitura.md \
  --unidades docs/analyses/cupulas-geodesicas/unidades

# placar derivado das unidades (não digitado)
python3 docs/analyses/cupulas-geodesicas/regerar_indice_unidades.py \
  --indice docs/analyses/cupulas-geodesicas/unidades/_indice.json --check

# o objeto selado e o publicado são o mesmo? (bb8c3eca é o alvo do selo vigente)
git diff --stat bb8c3eca..HEAD -- docs/analyses/cupulas-geodesicas/17-cupulas-geodesicas-edicao-de-leitura.md \
  docs/analyses/cupulas-geodesicas/fichas/ docs/analyses/cupulas-geodesicas/unidades/ \
  docs/analyses/cupulas-geodesicas/cupulas-edicao-de-leitura.html
```

## 8. Fronteira

Este material **não homologa nada**. Homologar é decisão humana informada, e é do pesquisador. O que
existe aqui é: fonte custodiada, citação transcrita com página, limite declarado. Se a fonte não sustentar
a conclusão em algum ponto, esse ponto é o que interessa — e ele deve voltar como achado, não como cortesia.
