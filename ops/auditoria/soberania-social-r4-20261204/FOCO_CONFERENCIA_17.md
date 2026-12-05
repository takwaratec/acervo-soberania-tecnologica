# CONFERÊNCIA 17 — a extração agora cobre as três lacunas que você apontou

Rodada 16 deu **PARTIAL**, com `(B)` e `(C)` em `SIM` e `(A)` em `NAO`. A ressalva era a extração. Antes:
`python3 conferir_pacote.py` (esperado `rc=0`).

## Os três números que escapavam

Você apontou **20,2% e 31,7%** (Maia p. 593), **8 e 32 Mg/ha** (Maia p. 596) e **53** (Maricato p. 161). As
causas eram três, todas minhas:

**(1) A cláusula era «a frase inteira» por heurística.** Quebrava em «E. alba» — abreviação de gênero lida como
fim de frase — e em «Em 2022», palavra de duas letras. Ora amputava a frase (perdia 20,2 e 31,7), ora vazava
número da obra anterior para a página errada. Trocado por segmentação **determinística**: a cláusula é o trecho
**entre a citação anterior e esta**. Sem heurística, sem adivinhação.

**(2) Inteiro com unidade não era forte.** «8 Mg/ha» e «53 delas» ficavam fora. Agora **todos** os números
entram no registro; só os **fortes** derrubam a prova. Forte = `%`, «por cento», decimal, milhar ou unidade
(`Mg/ha`, `kg`, `ha`, `m²`, `R$`, `mil`…). O registro mostra o 53 conferido; o ano de 2003, não.

**(3) Cláusulas da mesma página eram fundidas perdendo números.** Agora todas entram.

## Medido

**76 pares obra/página · 139 números extraídos · 118 achados na própria página · 21 avisos** — e os 21 são
anos, números de capítulo e faixas de página, nenhum é afirmação de resultado.

Conferindo os seus três casos, um por um:
- Maia p. 593: `20,2` e `31,7` — **2 de 2**
- Maia p. 596: `8` e `32` — **2 de 2**
- Maricato p. 161: `60, 75, 1.303, 53` — **4 de 4**

## Mais 1 âncora errada que a extração ampliada achou

O método da Rolnik (1997-1998, FAPESP, 20 mil habitantes) está na **p. 101**, não na p. 100. É a 12ª.

## O que eu peço

```
(A) A_EXTRACAO_COBRE_TODAS_AS_ALEGACOES = SIM | NAO (qual escapa)
(B) OS_12_DEFEITOS_CORRIGIDOS_BATEM = SIM | NAO (qual não bate)
(C) O_TEXTO_DECLARA_SO_O_QUE_O_REGISTRO_MEDE = SIM | NAO (onde excede)
(D) VEREDITO_CONFERENCIA_17 = PASS | PARTIAL | FAIL
```

## Estado medido

116 fichas · 41 citáveis · 41 citadas · **113 âncoras** (100 de página, **76 pares provados com número
conferido na página**; 13 de linha) · 47 sem custódia declarada · 27 custodiadas sem âncora · 1 resenha.

Gates: portão `rc=0` · `conferir_numeros` `rc=0` · prova 76/76 · frontmatter 633 `.md`, Erros 0 · `mkdocs
--strict` `rc=0` · pacote `rc=0` · N4 `rc=1` · N5 `rc=1`.
