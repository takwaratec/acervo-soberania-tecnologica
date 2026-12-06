---
tipo_documental: instrumento-de-pesquisa
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 1
data_revisao: 2026-12-04
---

# BRIEF — auditoria interna das CÚPULAS GEODÉSICAS, v9

Você audita a versão 9 do estado da arte sobre cúpulas geodésicas de bambu, corrigida após um parecer externo que reprovou a v8, e o pacote de custódia que a acompanha. **Se você concluir que eu estou errado, escreva isso em maiúsculas antes de qualquer outra coisa.** Não quero concordância; quero que o que eu publique esteja certo.

Não escreva no diretório. Você está em leitura.

## Por que esta rodada existe

O auditor externo reprovou a v8 com seis achados novos e uma crítica de conduta que aceitei: *"investiu-se na construção de novos instrumentos de controle enquanto permanecem erros científicos cuja correção exige apenas revisão direta da prosa."*

Depois disso eu corrigi 17 furos de redação. **Eu sou quem corrigiu, e é isso que me desqualifica para dizer que está certo.** Sua tarefa é medir se as correções são reais ou cosméticas, e o que a auditoria externa não vai ver.

## O que está no diretório

- `PUBLICADO_prosa.md` — o texto publicado (v9). **Este é o objeto.** Não há diff aqui: o arquivo é a entrega.
- `unidades/` — 14 arquivos `*.unidades.json`: cada afirmação numérica de cada ficha, tipada por modalidade (`RESULTADO_DO_MODELO`, `ENSAIO`, `DESCRICAO_CONSTRUTIVA`, `METODO_DE_ANALISE`, etc.), com página.
- `fichas/` — as 13 fichas de custódia.
- `material/check_modalidade_prosa.py` — o gate que compara o **verbo** da prosa com a **modalidade** da unidade.
- `material/regerar_indice_unidades.py` — deriva o índice das unidades; `--check` reprova divergência.
- `material/AUDITORIA_SOL_CUPULAS_*_R1_5dc95bbc.json` — o par de selo: manifesto (26 fontes) e resposta (hash por objeto).
- `material/gerar.py` — o gerador do selo, corrigido hoje na `main` (commit `db0b5876`).
- `material/HASHES.json` — sha256 de todos os arquivos entregues.
- `SAIDA_REFERENCIA_gate_modalidade.txt` — saída de referência do gate em dois casos.
- `SAIDA_REFERENCIA_selo.txt` — saída de referência da leitura do selo.
- `LIMITE_DO_INSTRUMENTO.md` — o limite que eu mesmo medi, e que você deve tentar furar.

## As três afirmações que você deve testar

Escolhi pela consequência: se eu estiver errado em qualquer uma delas, publico coisa errada com aparência de auditada.

### A1 — "a cobertura declarada no texto corresponde à cobertura real do gate"

O texto declara, na seção de corpus: **52 âncoras casam com unidade na página citada, 46 casam só com a fonte em outra página, 26 não têm unidade** — de 124 âncoras.

Rode `material/check_modalidade_prosa.py --prosa PUBLICADO_prosa.md --unidades unidades` e compare com a saída de referência. Depois **leia a prosa** e verifique se ela declara exatamente esses três números, e não uma versão mais lisonjeira.

Se a prosa disser "98 conferidas" ou "todas conferidas" em algum lugar, isso é contradição e é achado grave.

### A2 — "o selo agora cobre as 26 fontes, e as duas entradas da mesma obra não se sobrescrevem"

Leia `material/AUDITORIA_SOL_CUPULAS_HASHES_RESPONSE_R1_5dc95bbc.json`. Ele deve ter **26 chaves** para `total_fontes: 26`.

O defeito anterior: as 13 fichas e os 13 PDFs compartilham o mesmo `path`, e a chave era só o `path` — então 26 objetos colapsavam em 13 chaves, e a sobrevivente guardava o hash do PDF custodiado sob um caminho do **repositório**. Hoje a chave é `metodo:path`.

Confira: para a obra `fema-2021`, existem duas chaves distintas, com hashes distintos — `git_show_no_commit` → `3f8ca950…` e `registro_custodia_privada` → `4768892c…`. Se houver só uma, o defeito não foi corrigido. Se as duas tiverem o **mesmo** hash, desconfie: significaria que o gerador está calculando o mesmo objeto duas vezes.

### A3 — "cada furo de redação que eu declarei corrigido está de fato corrigido contra a unidade"

Esta é a mais importante, e a que só você pode fazer.

O `INSTRUMENTO_DE_AUDITORIA.md` traz uma tabela dos 17 furos, cada um com "o que era" e "a correção". Pegue **os de maior consequência** e meça contra a unidade:

1. **Furo 09** — a prosa deve dizer que 1,74659 MPa é **tensão de ruptura em flexão**, e **não** que o material suporta 17,5 kg por centímetro quadrado. Confira contra `unidades/A07.unidades.json` (`mncwango-allopi-2019`) e contra a ficha.
2. **Furo 06** — a abertura de 50% do Park deve ser declarada como **razão entre diâmetros (0,20 m / 0,40 m)**, com a área removida em **25%**, e não "metade do telhado". Confira contra `unidades/A03-S1.unidades.json` (`park-et-al-2022`).
3. **Furo 10** — a FEMA deve dizer **dois períodos distintos**: 2 h para tornado, 24 h para furacão. Confira contra `unidades/A08.unidades.json` (`fema-2021`).
4. **Furo 07** — a prosa deve dizer que Ostapiv 2018 levou a **38× o peso próprio sem ruptura**, e que 2020 rompeu barra **e** conexão. E deve reconhecer as **tiras de borracha de câmara de pneu** do 2018 como anterioridade conceitual. Confira contra `unidades/A04-S1.unidades.json`.
5. **Furo 28** — a seção de agenda deve declarar as **três camadas** (evidência de terceiros / hipótese autoral / programa) e tratar a convergência entre equipes como **princípio, não eficácia**.

Se algum desses números não estiver na unidade correspondente, eu inventei — e isso é o achado mais grave possível nesta rodada.

## O que eu NÃO quero que você aceite de mim

- **`PASS_PARCIAL` não é aprovação.** O gate devolve exit 4 dizendo "isto NÃO é aprovação do texto inteiro". Se a prosa em algum lugar lê esse veredito como se fosse aprovação, é achado.
- **O gate mede modalidade, não semântica.** Eu tentei um controle negativo trocando a frase de flexão por uma errada da mesma modalidade e o gate **não pegou**. Está em `LIMITE_DO_INSTRUMENTO.md`. Tente furar esse limite de outra forma e me diga se consegue — se conseguir, o gate é mais fraco do que eu declaro.
- **13 fichas e 13 arquivos de unidades, com elo declarado.** O elo ficha↔slug está no `unidades/_indice.json`, campo `slug` por arquivo — não se deduz por semelhança de texto, e eu já errei nisso uma vez (Fuller 1969 tinha selo e nunca teve arquivo de unidades). Conferi: nenhuma ficha sem unidade, nenhuma unidade sem ficha. **Confira você também**, pelo índice e não pelos nomes de arquivo.

> Atenção: os nomes de arquivo não se parecem (`A01` é `fuller-1954`, `A04-S1` é `faghih-bahadori-2011`). Isso é normal e o índice é a verdade. Se você concluir "13 fichas sem unidades" olhando só os nomes, você leu o artefato errado.

## Ângulos que eu não pedi

Olhe por conta própria, e me traga o que eu não perguntei:

- número na prosa que não existe em nenhuma unidade;
- unidade que declara página impressa e prosa que cita página do PDF (ou o inverso) — deslocamento de sistema de numeração;
- afirmação no glossário ou na conclusão que contradiz o corpo (foi exatamente o defeito da v8: corrigi o corpo e deixei o glossário vivo);
- campo de metadado — versão, data, contagem de âncoras — que não bate com o conteúdo;
- `ELIMINACOES.json` da gaveta: ele registra quatro selos eliminados. Confira se o sha256 registrado corresponde ao conteúdo que existia — não dá para recalcular (o arquivo foi removido), mas dá para dizer se o registro é internamente coerente e se declara autorização.

## Formato da resposta

Abra com a permissão de me contradizer: se eu estiver errado em A1, A2 ou A3, escreva `ESTOU ERRADO` em maiúsculas na primeira linha, com qual.

Depois:

```
A1 = CONFIRMADO | CONTRADITO | NAO_VERIFICAVEL
   motivo: <o que você mediu, com o número>
A2 = ...
A3 = ...
   furo 09: CONFIRMADO | CONTRADITO | NAO_VERIFICAVEL
   furo 06: ...
   furo 10: ...
   furo 07: ...
   furo 28: ...

ACHADOS_NAO_PEDIDOS: <lista, ou "nenhum">
LIMITE_DO_INSTRUMENTO: <se você furou, como>
VEREDITO = APTO_PARA_AUDITORIA_EXTERNA | CORRIGIR_ANTES | NAO_APTO
```

`VEREDITO = APTO_PARA_AUDITORIA_EXTERNA` significa: este texto pode ir ao auditor externo sem que ele encontre erro de prosa que eu já sabia ou podia saber. Não significa que o texto está cientificamente homologado — ele não está, e o furo 26 (perímetro bibliográfico: 30 identificadores no corpo, 13 cobertos por ficha) segue aberto e declarado.

Não use mais de 400 palavras fora dos blocos.
