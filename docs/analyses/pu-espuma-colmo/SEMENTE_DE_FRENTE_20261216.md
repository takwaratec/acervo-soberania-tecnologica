---
schema: ACERVO_SEMENTE_DE_FRENTE
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Semente de frente — PU-ESPUMA-COLMO: espuma expansiva de PU vegetal dentro do colmo natural de bambu, com ripas ou taliscas ao longo do comprimento"
frente: PU-ESPUMA-COLMO
gaveta: pu-espuma-colmo
responsavel_curadoria: Fabio F. Resck
data: 2026-12-16
assistencia_documental: "agente de IA, sujeito a revisao humana"
---

# Semente de frente — PU-ESPUMA-COLMO

**Estado desta frente:** o pedido do soberano (16/12/2026) é que esta frente **não fique só como semente** — ela
deve **constar do ledger (`r4-claims`) e figurar como frente ABERTA, com material em curadoria pela R4**
(*"essas que precisam estar registradas, não só como semente, elas precisam já constar do Klein e figurar como
frentes abertas com material em curadoria pela R4"*). Este documento é a abertura declarada da frente; o registro
(ledger `r4-claims` + espelho `governanca/frentes/` + `MANIFESTO.json`) entra no mesmo ato que esta PR.

## O pedido do autor (16/12/2026)

- A hipótese de pesquisa é o **preenchimento interno do colmo natural de bambu** com **espuma expansiva de PU
  vegetal** (resina de mamona, linha MAMONEX/IMPERVEG), **incluindo taliscas de bambu ou ripas inteiras ao longo
  do colmo inteiro**, um **feixe de ripas com a espuma**: isso melhora sensivelmente a resistência do colmo.
- **É agenda de pesquisa** — não é um achado, é uma pergunta de engenharia aberta.
- "Temos sim referências, boas referências e estudos já com fichas que precisam ser reprocessadas. Você pode
  procurar que isso existe."

## O que a busca de estado já mostra (não é achado novo; é o que a gaveta existente declara)

- A hipótese corresponde à **lacuna L5 do `mapa-de-lacunas.md` da gaveta `pu-vegetal`**: *"Preenchimento de colmos
  naturais de bambu com espuma vegetal"* — "a hipótese de reforço interno de colmos naturais de bambu com resina
  expansiva vegetal (MAMONEX RD70) carece de validação experimental direta".
- A referência mais próxima é **Wei et al. (2022)** (`wei-et-al-2022-tubos-bambu-espuma-pu.md`), que usou tubos
  compósitos de **lâminas de bambu com epóxi** e **espuma petroquímica** (densidade média 31,5 kg/m³) — **não**
  colmo natural, **não** diafragmas, **não** espuma vegetal. A própria ficha diz que os resultados "não podem ser
  transferidos quantitativamente para colmos naturais ou para o sistema Takwara".
- Outros vizinhos já fichados: `marinho-pu-mamona-bambu-polimeros.md` (partículas de bambu em PU de mamona,
  2013), `barbirato-2022-osb-bambu-pu.md` (OSB de *D. asper* com PU de mamona), `naccache-tratamentos-bambu-concreto.md`,
  `ficha-tecnica-mamonex-rd70.md`, `certificado-ul94-imperveg-2010.md`.
- **Não existe** na main nem no ledger uma frente sobre "espuma expansiva em colmo natural"; esta é a semente.

## O que esta frente NÃO afirma (limites de partida)

- Não é resultado: a eficácia da espuma dentro do colmo natural **não está demonstrada** por nenhuma ficha do
  corpus; é hipótese do autor.
- Não se transfere do estudo de tubos compósitos (Wei 2022) o ganho de carga de pico: lá foi lâmina+epóxi+espuma
  petro, com ruptura frágil em parte das configurações e perda de deformação.
- O colmo natural traz diafragmas (nós), conicidade, variação base–topo e fissuras prévias que o tubo reconstituído
  não reproduz; **isso é parte da pergunta**, não um detalhe.
- Não se afirma "feixe de ripas" como sistema já ensaiado: a busca ainda não localizou estudo com ripas + espuma
  em colmo natural; é pergunta aberta.
- **Nada foi homologado**; nada entra em `docs/analyses/pu-vegetal/` (escopo de outra frente, ver abaixo).

## Escopo de escrita (quando registrado no ledger)

- Gaveta nova: `docs/analyses/pu-espuma-colmo/**` (esta frente nasce com gaveta própria; a gaveta `pu-vegetal`
  **não** é emendada — pertence a `PU-COMP-BIO-R1`, e o gate de escopo acusaria colisão).
- Material em custódia privada: `_privado/governanca-operacional/` com registro; fontes novas ficam em
  `_privado/fontes-academicas/<ano-autor-tema>/` até virar ficha pública.
- Extrações e fichas seguem o protocolo R4: PDF integral custodiado → extração com marcador de página → ficha com
  citação literal e número de página → conferência → rodada Teco (auditoria interna) → PR.

## O que esta frente precisa primeiro (ordem)

1. **Registro no ledger `r4-claims`** (ato do regedor; esta semente nomeia o pedido e o escopo proposto).
2. **Espelho** `governanca/frentes/PU-ESPUMA-COLMO.json` + entrada em `governanca/frentes/MANIFESTO.json`.
3. **Curadoria do material já existente**: reprocessar as fichas vizinhas (`wei-et-al-2022`, `marinho-2013`,
   `barbirato-2022`, `mamonex-rd70`, `naccache`, `certificado-ul94`) para o recorte de "colmo natural preenchido" —
   o que já está lido e o que o recorte da frente ainda precisa medir.
4. **Custódia das fontes novas** que a pesquisa externa encontrar (incluindo referências dos artigos já fichados
   que ainda não estão custodiadas); a custódia não foi feita no Drive — preparar o material de custódia e
   re-extração antes de abrir ficha nova.
5. **Fichamento** das obras localizadas (com página lida, OCR se necessário, tabelas transcritas).
6. **Não apressar**: a frente entra no protocolo R4 como qualquer outra; sem ficha antes da extração custodiada.

## O que o pedido deixa como pendência declarada

- O material de custódia (Drive) não foi preparado; a busca externa ainda não foi rodada nesta frente.
- ~~O registro no ledger depende do ato do regedor (A9.6: só quem rege escreve no `r4-claims`).~~ Registrado em 16/12/2026 (ver acima).


## Registro (mesmo ato, 16/12/2026)

- Ledger `r4-claims`: `frentes_abertas/PU-ESPUMA-COLMO.json` — commit `09771852051e53342e281802dfe1a4aee268138f` (32 → 34 frentes).
- Espelho no acervo: `governanca/frentes/PU-ESPUMA-COLMO.json` e entrada em `governanca/frentes/MANIFESTO.json` (derivação exata; `origem_commit` 09771852).
- Escopo: `docs/analyses/pu-espuma-colmo/**`; `_privado/governanca-operacional/extracoes/pu-espuma-colmo/**`.
- Estado no ledger: `ABERTA`.
