---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-17
---

# BRIEF — auditoria externa (Sol), rodada R1 — Estado da arte "Soberania Social" (v12)

Você audita **um documento**: um estado da arte em prosa sobre desigualdade, território e política
pública no Brasil. O resto do pacote é material de consulta, não objeto.

**Você tem permissão escrita para me contradizer.** Se concluir que estou errado, escreva isso em
maiúsculas antes de qualquer outra coisa. O que se pede é que esteja certo o que se publica, não
que a minha tese passe.

## Objeto

`material/PUBLICADO_prosa.md` — **72.085 bytes**, sha256 `97eb4c0450502a52…`. Só ele é objeto.
A versão de leitura é derivada: `material/PUBLICADO_leitura.html`, sha256 `6ad3d70a5d9207c0…`,
gerada de `material/gerar_html_estado_da_arte.py` (rodar dentro do diretório: regera o mesmo html e
confere o sha do fonte).

| arquivo | o que é |
|---|---|
| `material/PUBLICADO_prosa.md` | o objeto |
| `material/PUBLICADO_leitura.html` | a mesma peça em HTML para leitura |
| `material/gerar_html_estado_da_arte.py` | gerador determinístico (md → html) |
| `material/fichas/*.md` | as 41 fichas dos arquivos citados no texto (uma por obra/documento) |
| `MANIFESTO_FONTES_SOL.json` | 46 PDFs em custódia privada: obra, arquivo, bytes, sha256, gaveta, ficha |
| `MANIFESTO_AUDITORIA_SOL_R1.json` | selo do pacote: objeto, derivado e material de consulta, com sha256 |
| `MANIFESTO_SHA256.txt` | hash por arquivo do material de consulta |

## A tese em seis frases (é isto que você testa)

1. A desigualdade brasileira não é um problema sem política, mas um problema com muitas políticas
   predominantemente setoriais, operando sobre uma formação que nenhuma delas foi desenhada para
   enfrentar.
2. O argumento atravessa seis movimentos: Montaigne e o espanto diante do outro; Rousseau e o
   problema da legitimidade; Furtado e Marini, o excedente que não se generaliza e a forma como é
   arrancado; Darcy Ribeiro, Florestan Fernandes e Milton Santos, a história, a política e a
   geografia da desigualdade; Paulo Freire e a escola; e o presente medido (habitação, saneamento,
   avaliação pós-ocupação, grandes obras, reforma agrária, bioeconomia e a matéria).
3. O corpus que sustenta a síntese é de obras, não de inventário de programas: a peça é síntese
   interpretativa restrita ao corpus custodiado, não revisão sistemática nem busca em base de dados.
4. Sob o título "O que é soberania social", o texto enuncia uma definição própria e encerra com a
   visão do autor, declaradamente separada do consenso do corpus.
5. As notas de identificação dos autores trazem cargos e anos, com verbetes biográficos oficiais
   nomeados, que não entram na bibliografia numerada.
6. A peça encerra com a seção "O que este corpus não autoriza afirmar", explicitando os limites.

## O que conferir, e onde está

| Afirmação a conferir | Onde está |
|---|---|
| autores, obras e cargos datados | `PUBLICADO_prosa.md`, seção "Quem são os autores deste texto"; ficha `biografias-dos-autores-fontes.md` e verbetes biográficos listados |
| números e citações de cada parágrafo | `PUBLICADO_prosa.md`; `material/fichas/<obra>.md` (âncora de página/linha, trecho, ofício) |
| bibliografia (53 entradas) | `PUBLICADO_prosa.md`, seção "Bibliografia"; `fichas/` |
| definição de soberania social | `PUBLICADO_prosa.md`, seção "O que é soberania social" (formula; mostra o que não afirma) |
| limites e o que o texto não afirma | `PUBLICADO_prosa.md`, seção "O que este corpus não autoriza afirmar" |
| registro da auditoria interna Teco | `registros/auditoria_teco/` (fora do objeto; pode ser consultado) |

## O que este pacote é e o que não é (limites que NÃO devem ser lidos como falha)

- **Redação assistida por inteligência artificial**: o front matter declara
  `declaracao_ia`; conferência na fonte e homologação são humanas.
- **Autor sem credencial acadêmica**: o texto declara que o autor e o leitor não são especialistas
  em ciências sociais e o diz por escrito.
- **Síntese interpretativa, não revisão sistemática**: não houve busca em base de dados.
- **Os limites declarados**: a recusa de afirmar o que o corpus não mede é desenho, não omissão.
- **A seção final "O que este corpus não autoriza afirmar"** diz o que não se sustenta.
- Se o limite deveria ter sido declarado de outro jeito, isso é achado.

## O que pedimos que você NÃO faça

- Não julgue estilo nem formatação.
- Não reescreva o texto por mim: aponte e diga a linha.
- Não trate este material como publicado em nome de vocês. Você é auditor, não coautor.

## Formato do parecer

- `VEREDITO: OK | CORRIGIR_ANTES`, na primeira linha.
- Para cada uma das seis frases da tese: `CONFIRMADO | CONTRADITO | INCONCLUSIVO — motivo` com a linha.
- `FONTES:` quais das 46 fontes custodiadas você conseguiu abrir pelo manifesto e quais não.
- `INVENCAO:` onde o texto diz o que a fonte não diz.
- `NAO_CONSEGUI_CONFERIR:` o que você tentou e não achou, com o motivo.

## Defeitos conhecidos, escritos aqui para que você não os descubra sozinho

1. **Nenhuma das 53 entradas da bibliografia redistribui PDF de terceiros.** Os binários estão em
   custódia privada, referenciados por sha256 no `MANIFESTO_FONTES_SOL.json` (46 PDFs no Drive) e nas
   fichas. O auditor não recebe os PDFs pelo repositório público.
2. **As fichas do eixo têm âncora, trecho e página, não o PDF integral.** A conferência literal
   contra o PDF só é possível na custódia.
3. **Cinco dos 46 PDFs do Drive não estão no índice de 41 obras** (Arinos 1937, Oswald 1928,
   Lahontan 1704, Dela Bandera 2025 e a EC 127/2022): estão listados com sha256, sem ficha própria
   no índice.
4. **O número de entradas da bibliografia é 53**, não 55; duas entradas foram removidas na
   conferência bidirecional da auditoria interna (registro em `registros/auditoria_teco/`).
5. **A auditoria Teco interna fechou `APTO_PARA_LEITURA`** na R4; a auditoria externa é esta.
6. **Alguns números do texto não têm página no corpus** (anos, contagens derivadas): o texto
   declara o que não mede em "O que este corpus não autoriza afirmar".

Uma lista de defeito conhecido vazia seria sinal de que ninguém procurou. Esta tem seis itens
porque procuramos, e você deve encontrar outros.

## O que não deve estar aqui, e por que não pode

- **Não há PDFs de terceiros no pacote.** Eles vivem em custódia privada com sha256; o manifesto
  diz a chave no Drive e o hash.
- **Não há inventário de programas públicos.** A seção final declara que o corpus é de obras.
- Se você procurar e não achar, isso é o achado do texto, não falha de entrega.
