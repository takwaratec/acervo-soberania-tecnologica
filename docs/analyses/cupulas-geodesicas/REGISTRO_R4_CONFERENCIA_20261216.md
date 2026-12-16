---
tipo_documental: sintese-critica
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 1
data_revisao: 2026-12-16
---

# Conferência do registro da frente nos protocolos da R4 — 16/12/2026

Objeto: os artefatos de registro da frente CUPULAS-GEODESICAS lidos na `main`
(`3103fcef`), um a um: índice de unidades, mapa de cobertura, fichas, ponteiros de custódia,
recorte, `citacoes.json`, e o espelho `governanca/frentes/CUPULAS-GEODESICAS.json`.

## O que confere (medido, não afirmado)

| artefato | medida | resultado |
|---|---|---|
| `unidades/_indice.json` | 34 fontes, 167 unidades, 162 PASS / 5 REVISAR / 0 FAIL | confere: soma dos arquivos = total declarado, e o `sha256` declarado de cada fonte = o arquivo |
| `unidades/COBERTURA_CITACOES.json` | 34 obras, 134 ocorrências, 134 com arquivo de unidades, 0 sem | confere; o `objeto_sha256` é o do texto em `main` (`2eb2602ce1916b81…`) |
| `fichas/` | 20 fichas — 17 `homologado-documentalmente`, 3 `em-revisao-documental` (Melo, Minke, painel 2018) | confere com o diretório |
| `PONTEIRO_CUSTODIA_FONTES_20261206.json` | 25 arquivos distintos em 4 lotes (5 + 10 + 6 + 4), zero repetido fora dos 3 objetos da raiz que o lote 4 reconfere | confere |
| espelho `governanca/frentes/CUPULAS-GEODESICAS.json` | `sha256` do arquivo = o do `governanca/frentes/MANIFESTO.json` | confere (o espelho é íntegro ao manifesto) |

## O que estava errado, e o que foi feito

1. **`citacoes.json` com rótulo órfão.** `"RESCK, 2025": "boas-vindas-takwara-tech-2025"` apontava para
   um slug que não existe mais no índice (a entrada foi retirada do texto por decisão do autor em 07/12/2026).
   O texto não cita `RESCK, 2025`. **Removido** — o mapa passa de 38 para 37 rótulos.
2. **`COMO_LER_ESTA_GAVETA.md` e `README.md` com números velhos.** Diziam 15/12 fichas, 104 ou 71 unidades,
   97 PASS e 7 REVISAR, 123 âncoras (52/44/27), custódia em `CUSTODIA_CUPULAS_DRIVE_20261204.json`, pasta antiga
   do Drive, e que "o contrato da frente não existe (EM_SEMENTE)". O contrato foi admitido em 06/12/2026
   (`CUPULAS-GEODESICAS-AUDITORIA-20261205-R1`) e a frente está `ABERTA`. **Corrigidos** para os números medidos
   acima; o guia foi para a versão 2.
3. **Ponteiro de custódia antigo sem marca de sucessão.** `CUSTODIA_CUPULAS_DRIVE_20261204.json` (21 objetos,
   outra pasta) continuava como se vigente. Ganhou o campo `SUCEDIDO_POR`, apontando o ponteiro novo.
4. **`recorte-do-eixo.json` parado em 05/12** (13 fichas, 71 unidades, 11 fontes). Ganhou o bloco
   `atualizacao_20261216` com a medição de hoje; os contadores antigos ficam, com a nota de data.

5. **`resumo` interno de 21 arquivos de unidade divergente** — `regerar_indice_unidades.py --check` dava
   `VEREDITO=FAIL` (`RESUMO_INTERNO_DIVERGENTE` em A09…A27, IMPERVEG, MELO) embora o agregado estivesse
   certo (167 = 162 PASS + 5 REVISAR). O `--regerar-resumos` recalculou o `resumo` de cada arquivo a partir
   das próprias unidades e o índice foi regerado com os `sha256` novos; `--check` agora dá
   `VEREDITO=PASS` (34 fontes, 167 unidades, 162 PASS, 5 REVISAR). O placar não mudou: o que estava errado
   era a cópia interna do número, não a contagem.

## O que NÃO confere, e está fora do escopo de escrita desta frente

O espelho **`governanca/frentes/CUPULAS-GEODESICAS.json`** está defasado e é campo de outra frente
(REGENCIA; fora do `write_scope` de CUPULAS-GEODESICAS, e o `sha256` dele tem de bater com o
`governanca/frentes/MANIFESTO.json`, que é cópia derivada de `r4-claims`):

- `medicao_20261202`: `fichas: 13` (hoje 20), `unidades_semanticas: 71` (hoje 167), `unidades_pass: 71`
  (hoje 162 PASS + 5 REVISAR), `homologadas_documentalmente: 12` (hoje 17);
- `nota`: "a custódia de binários da R4 ainda não foi feita" — hoje há 25 objetos no ponteiro;
- `atualizacao_registros[0].o_que_NAO_muda`: "estado segue EM_SEMENTE" — o campo `estado` já diz `ABERTA`
  (promovida em 06/12/2026), então as duas afirmações do mesmo arquivo se contradizem;
- `contrato.o_que_falta`: ainda fala de claim CAS; o contrato já foi admitido e a frente promovida.

**Isso não é corrigido aqui**: é escrito pelo dono do espelho. Fica registrado para a REGENCIA.

**Resolvido no mesmo dia:** a REGENCIA sincronizou o espelho com `r4-claims@067802127` (acervo#337, merge
em 16/12/2026) e criou o bloco `medicao_20261216` no registro vivo — 20 fichas (17 homologadas,
3 em revisão), 167 unidades (162 PASS, 5 REVISAR), 25 objetos de custódia. As frases de 02/12 e 06/12
ficaram no arquivo, datadas, como registro do que era então.

## Firmes, e verificados à parte

- **O nome é Geranium.** Texto (`17-…edicao-de-leitura.md`) tem duas ocorrências "Sítio Geranium"; o HTML
  gerado tem três. Não há "Gerânio" fora de registros históricos de auditoria que citam a grafia errada
  — e fora do texto da frente BAMBU-ESTRUTURAL (`artigo-didatico-bambu-estrutural.md` e o LEITURA HTML),
  que é de outra frente e ainda grafa "Sítio Permacultural Gerânio". Comentário na PR 220 pediu a correção.
