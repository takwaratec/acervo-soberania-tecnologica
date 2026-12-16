---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Soberania Social — brief da rodada Sol R2 (revisão do objeto corrigido)"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-16
---

FRENTE=SOBERANIA-SOCIAL

# Soberania Social — entrada da R2 do Sol

A R1 (PR #348, objeto 72.085 B, `97eb4c04…`) deu `CORRIGIR_ANTES`. A correção entrou
na PR #355 (merge `1ba0ebd5`): objeto novo 76.050 B, sha256 `59610a72…`; HTML
85.504 B, `a8dfcaa2…`; zip 31.962 B, `402eb0f6…`. O estado congelado da R1 segue em
`auditoria_sol_r1/material/`.

## Pedido desta rodada

1. Rever, no objeto novo (76.050 B), cada achado da R1 e dizer se foi fechado:
   F01–F10, as cinco referências bibliográficas ([1] Abreu, [16] Garrefa, [32] Pereira,
   [40] Rodrigues, [50] Silva) e a contradição metodológica.
2. Provocar regressão: a soma das correções não pode ter aberto afirmação nova sem
   lastro nem removido uma ressalva que a R1 reconheceu como correta.
3. Conferir a definição de soberania social, que o despacho da R1 mandou preservar.
4. Dizer se o texto está apto a seguir ao autor (homologação permanece reservada a Fabio).

## O que mudou desde a R1

- `auditoria_sol_r1/RESPOSTA_SOL_R1.md` registra achado por achado o que foi consertado
  e onde; `MANIFESTO_AUDITORIA_SOL_R1.json` traz `objeto_corrigido` e `derivado_corrigido`.
- `MANIFESTO_FONTES_SOL.json` e o `INDICE_CUSTODIA.json` do Drive receberam o primeiro
  autor real dos quatro arquivos (`rodrigues-2026.pdf` = Freitas et al. 2026,
  `nascimento-2025.pdf` = Silva et al. 2025, `silva-2024.pdf` = Rodrigues et al. 2024,
  `souza-2014.pdf` = Schäfer e Gomide 2014), com `rotulo_anterior`; hashes e
  identificadores preservados.
- A ficha de Liese de `bambu-tratamento` continua com 1986 e é de outra frente (BAMBU-TRATAMENTO);
  a de `boro` já está sem ano. Na v12 a referência [21] Liese está sem data e o corpo
  distingue a conferência de 1986 da ocasião do texto.

## Objeto a ler

`docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V12.md` — 76.050 B,
sha256 `59610a72d52e4ca994633340b74fa242a30d38568921446aeb1b925866b425f9`.
HTML: `docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V12.html` — 85.504 B,
sha256 `a8dfcaa21c8a164efc475b147d6f4a8a66fbfa015799cd40a81edfe0efbd7c20`.

## O que conferi aqui

- `validate_frontmatter.py --docs docs/analyses/soberania-social` → `Erros: 0`;
- `mkdocs build --strict` → concluído;
- `check_escopo_do_diff.py --frente SOBERANIA-SOCIAL` → `7 DENTRO, FORA=0, PASS`;
- `check_destino_de_custodia.py` → `FORA=0, PASS`;
- bibliografia 53 entradas; 13 seções `##`; HTML regenerado pelo gerador versionado;
  sha do HTML dentro do zip confere (`a8dfcaa2…`);
- `INDICE_CUSTODIA.json` do Drive: sha antigo `971f775a77afebac`, novo `f3bda77d778121ed`.
