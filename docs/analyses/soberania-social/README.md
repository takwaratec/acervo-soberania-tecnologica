---
schema: ACERVO_README_GAVETA_R1
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
tipo_documental: indice-tematico
aberta_em: 2026-11-26T18:57:55Z
ledger_commit: 0ddb2d4e94614febfed7037ce65d211a1a38177d
titulo: "Soberania Social — desigualdade, território e política pública"
estado_documental: em-revisao-documental
homologacao_automatica: false
versao: 1
data_revisao: 2026-11-28
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
---

## Regime de release e migração (declarado 2026-11-29)

Esta gaveta é o destino do **Release 2** do acervo, e isso muda o que ela contém e quando.

| | |
|---|---|
| Release 1 | gaveta `fundamentos` — os sete mestres, genealogia intelectual do autor |
| Release 2 | esta gaveta absorve os sete mestres **e** o que veio da rodada Graeber & Wengrow |
| `fundamentos` | **deixa de existir** quando a régua da R4 passar — por **migração com recibo**, nunca por exclusão |
| congelamento | **depois** da régua da R4, não antes |

**A ordem não é preferência, é condição.** Congelar antes da régua produz release com selo de conformidade
sobre material não auditado — o mesmo defeito que um espelho derivado carregando conteúdo que a origem não
tem. O recorte de 122 fichas (`RECORTE_EIXO_SOCIAL_R1.json`) é, portanto, **material de Release 2
pré-régua**: mede o que existe hoje, não declara o que foi homologado.

**Migração de `fundamentos`.** As fichas dos sete mestres passam a esta gaveta por cópia verificada
(hash de origem e destino no mesmo ato). A gaveta `fundamentos` é preservada no histórico e marcada no
registro de frentes como origem migrada; nada é apagado do repositório. Ficha técnica de outro eixo
(domos, permacultura, patentes construtivas) permanece onde está: gaveta é endereço de leitura, não posse,
e uma mesma ficha pode ser lida em duas gavetas sem ser duplicada.

**Os sete mestres**, com a classe que cada um tem neste release:

| mestre | obra no acervo | classe |
|---|---|---|
| Montaigne | Ensaios (1580) | inspirador do eixo social |
| Buckminster Fuller | Manual de operação da Nave Espacial Terra (1969) | inspirador do eixo social |
| Florestan Fernandes | A Revolução Burguesa no Brasil (1976) | fonte do eixo |
| Edgar Morin | Ciência com consciência (2005) | inspirador do eixo social |
| Paulo Freire | Manuscritos da Pedagogia do Oprimido (1968) | fonte do eixo |
| Darcy Ribeiro | O povo brasileiro (1995) · Teoria do Brasil (2014) | fonte do eixo |
| Milton Santos | Por uma outra globalização (2001) | fonte do eixo |

Montaigne, Fuller e Morin entram por **decisão do soberano** (2026-11-29): sustentam a pergunta que a
gaveta faz, não o claim que ela afirma. Fernandes, Freire, Ribeiro e Santos são fonte: podem sustentar
afirmação. A distinção é registrada campo a campo no recorte, em `categoria` e `entrada`, para que a
próxima geração não a reconstrua por inferência.

# Soberania Social

Gaveta do eixo social da coleção Soberania Tecnológica. Existe para tratar **desigualdade,
território e política pública** com o mesmo rigor documental que as gavetas técnicas tratam
material e norma.

## O que esta gaveta é

O objeto não é "temas sociais do acervo". É uma pergunta com consequência prática: **por que a
desigualdade brasileira se reproduz apesar de tudo que já se escreveu sobre ela, e o que uma
política pública pode fazer que ainda não foi tentado.**

A obra de Graeber & Wengrow entra como **conteúdo absorvido** — não como frente irmã. A gaveta-mãe
(`projetos/gaveta-graeber-wengrow`) continua existindo como origem histórica, e nada dela é
apagado. O que muda é que a curadoria passa a ser feita aqui, pela régua atual.

## Pilares

Já custodiados, sujeitos a re-curadoria no schema `MTCC/FICHA/2`:

- Darcy Ribeiro — *O povo brasileiro* (1995) e *Teoria do Brasil* (2014)
- Milton Santos — *Por uma outra globalização* (2001)
- Florestan Fernandes — *A revolução burguesa no Brasil* (1976)
- Paulo Freire — *Pedagogia do oprimido*, manuscrito autógrafo de 1968 (CC BY-SA 4.0, Acervo Paulo Freire)
- Maricato (2003, 2011), Rolnik (1999), Bonduki (1999) — homologados documentalmente

Aquisição nova declarada: Bauman, Zuboff, Christophers, Dean, Varoufakis. Contraditório obrigatório:
Scheidel, *The Great Leveler* — sustenta a tese contrária e é citado pela obra central.

## Recorte medido — a lista precede o número

O recorte agora é **lista**, não número: `RECORTE_EIXO_SOCIAL_R1.json`, nesta mesma gaveta.
Cada ficha entra com caminho, `sha256`, gaveta, `tipo_documental` e classe de fonte. O número é
consequência da lista.

**Fonte de verdade da medição** — `takwaratec/acervo-soberania-tecnologica`, ref `main`,
commit `bed5ec31308cfb816d9fefb348595bda7112d703` (2026-11-29T10:29:41-03:00), caminho
`docs/analyses`: 543 arquivos, 456 `.md`. Série medida de `.md`: 338 (20/11) · 368 (24/11) ·
441 (25–27/11) · 456 (28–29/11).

| classe | número anterior | **medido em R1** | delta |
|---|---|---|---|
| com PDF custodiado | 96 | **67** | −29 |
| sem PDF localizado | 82 | **41** | −41 |
| artefato interno (não é fonte externa) | 14 | **16** | +2 |
| **total** | **192** | **124** | **−68** |

Quatro dessas 124 não são fonte e não contam como prova: **Montaigne** (*Ensaios*, 1580),
**Morin** (*Ciência com consciência*, 2005), **Fuller** (*Building Construction*, 1954) e
**Fuller** (*Manual de Operação da Nave Espacial Terra*, 1969). Entram por decisão do soberano
na categoria `inspirador_do_eixo_social` — sustentam a pergunta, não o claim. Ficam separados no
JSON (`categorias` e `totais.por_categoria`) para que nenhuma contagem os confunda com evidência.

Fuller **não sai** da gaveta das cúpulas geodésicas: gaveta é endereço de leitura, não posse. As
fichas continuam onde estão; o que muda é que passam a constar também neste recorte, com
`entrada=decisao_do_soberano`.

**Regra de artefato interno, escrita para não parecer arbítrio:** gaveta classificada **social**
entra inteira, artefatos inclusive — o eixo social é o objeto dela, logo o estado da arte dela é
estado da arte do eixo. Gaveta de **outro eixo** (mista) entra só por ficha nomeada de conteúdo
social, e nunca pelos artefatos dela: estado da arte, mapa de evidência e índice de outro eixo não
são fonte do eixo social. Por isso `habitacao-social` entra com as 7 (todas artefato) e
`bioeconomia-amazonica` não entra com as 7 artefato dela.

O **192 permanece visível como número anterior**, não como meta. Ele não é reproduzível: deriva do
"422 da coleção", e 422 não corresponde a nenhum estado medido do acervo — entra na reconciliação
como **origem não localizada**. Se a medição tivesse dado 187 ou 205, o correto seria o medido.

O que a diferença de 72 diz, em uma frase: o número antigo foi calculado sobre um universo maior e
contou como "com PDF custodiado" fichas que **não declaram** leitura integral de fonte. As duas
coisas estão nomeadas no campo `reconciliacao` do JSON.

**Limite declarado:** `com_pdf_custodiado` significa que a ficha declara leitura integral conferida.
Não significa binário custodiado com hash verificado — o recorte mediu a coleção versionada, não o
pacote privado. Sem PDF localizado é sem PDF localizado.

As fichas que hoje vivem em outras gavetas entram aqui **depois** de reprocessadas pelo
`MTCC/FICHA/2` — com `claims` tipados e `cobertura_materiais` calculada. Ficha sem claims reprova
por cobertura, não por opinião de revisor.

## O que esta gaveta NÃO é

Declarado com nome, porque foi exatamente a proximidade que produziu o defeito de escopo corrigido
em 2026-11-28:

- **não é** `docs/analyses` — a coleção é catálogo, não gaveta
- **não é** `cobre` — sulfato de cobre, CCA/CCB e exposição ocupacional são de outra frente
- **não é** `bambu-estrutural`, `bambu-tratamento`, `bambu-fitossanitario` nem `bambu-carbono`
- **não é** `pu-vegetal`
- **não é** `boro` — e nada do boro pode ser transportado para cá

A frente declara escopo em `docs/analyses/soberania-social` e
`_privado/governanca-operacional/extracoes/soberania-social`. Nada além disso.

## Estado

`SEM_FICHAS_MEDIDAS` — esta gaveta nasce com este README e nenhuma ficha medida. Declarar o
contrário seria inventar cobertura. A primeira leva de fichas entra quando passar pelo motor no
protocolo atual, com vínculo ficha→arquivo provado por `sha256`.

## Entregáveis previstos

Três, com a mesma base factual e réguas opostas:

1. artigo científico denso — prova, controvérsia, limite
2. artigo de blog — sucinto, enfático, pragmático
3. peça para o legislativo — frentes parlamentares de direitos humanos, igualdade e gênero

## Registro

- frente aberta: `refs/heads/r4-claims` → `frentes_abertas/SOBERANIA-SOCIAL.json`
- escopo corrigido em 2026-11-28: commit `0ddb2d4e` (os valores anteriores ficam em `correcoes[]`,
  nada é apagado)
- gaveta declarada no catálogo: `ops/command-center/transicao-r4/GAVETAS_R4.json`
