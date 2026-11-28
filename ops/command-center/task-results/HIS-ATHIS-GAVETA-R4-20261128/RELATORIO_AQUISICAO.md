# Gaveta limpa HIS/ATHIS — aquisição e custódia (estágio 3)

**Frente:** `hermes/his-athis-r4-gaveta-20261128` · worktree `his-athis-gaveta-r4`
**Data:** 28/11/2026 · **Release 1:** intocado, histórico até a homologação do Release 2.

## 1. O que esta etapa fez

Baixou o **binário de cada obra alcançável** e conferiu que é PDF de verdade (magic bytes `%PDF-`,
>20 KB, páginas contadas). Nada entrou por resumo: o que não tem binário está em
`LACUNAS_AQUISICAO.md` com o código HTTP medido.

## 2. Medição

| Estado | Obras | Páginas |
|---|---|---|
| **Custodiado** | **50** | **7.533** |
| Sem PDF custodiado | 47 | — |
| Total no inventário | 97 | — |

**Correções da auditoria:** quatro arquivos nasceram como `a-<ano>-…` porque o front matter do acervo trazia `autores: a`; o sobrenome passou a sair do slug catalográfico da pasta de origem (`joyce-santos-2009` → `santos`). O `RENOMEACAO.json` casava por prefixo de título e produziu transições falsas (`scotton-2020 → tavares-2023`); agora casa por chave do inventário, com 7 transições conferidas. Divergência de ano no nome: 0 (as duas que pareciam divergir têm sobrenome composto — `magalhaes-neto-2025`, `suassuna-fernandes-2010`).

**Nomes:** 97 arquivos derivados do front matter (`<sobrenome>-<ano>-<tema>`), **zero** com prefixo de
lote ou `sem-autor`. As trocas de nome estão em `RENOMEACAO.json`.

## 3. Rotas que funcionaram — e por que as outras não

O erro da primeira rodada foi tratar todo repositório como "link direto". Cada host publica o binário
por um caminho próprio:

- **UFSC** — a landing está atrás de WAF (`RedeUFSC`); o **OAI-PMH está aberto** e o formato `ore`
  publica a URL do bitstream. Rota: `oai/request?verb=GetRecord&metadataPrefix=ore&identifier=…`.
- **UFMS** — DSpace 7 responde **multipart**; o PDF é recortado dos bytes originais (não reencodado).
- **UnB / Tainacan** — a página publica `10482/<n>`; o DSpace antigo serve o bitstream desse handle.
- **BDTD** — a página do registro não é a obra: o link do repositório está **dentro** dela.
- **UFRGS / UNICAMP / UFV** — handle aponta para outro domínio (Lume, acervo JS, Locus com Anubis).

## 4. Bloqueios declarados (não são ausência de obra)

`locus.ufv.br` (Anubis), `repositorio.ufsc.br` (WAF, contornado por OAI), `guaiaca.ufpel.edu.br` (403),
`repositorio.cruzeirodosul.edu.br` (403), `tede2.pucsp.br` (468), `rima.ufrrj.br` e `bdtd.uerj.br`
(conexão morta), `hdl.handle.net/20.500.12733` (PDF por JS).

## 5. O que ainda falta para o motor

1. **Extração, crivo e âncoras** das 53 (o piloto já tem o pipeline: `mtcc_piloto_r4.py`).
2. **Análise semântica por parágrafo** — sobre parágrafos reconstruídos, não sobre blocos do PDF:
   no piloto, 1.477 blocos deram 410 parágrafos analisáveis.
3. **Fichas** com claims e página.
4. **Auditoria Teco** da mesclagem antes de qualquer ficha.

## 6. Caminho dos binários

`/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras/custodia/pdf/` — **954 MB**, 53 PDFs.
Não entram no git: o manifesto com sha256, páginas e origem está em `custodia/MANIFESTO_BINARIOS.txt`.
Custódia definitiva no Drive aguarda a reconexão OAuth (`rclone gdrive-pessoal-rw`, `invalid_grant`).

## 7. Auditoria Teco R1 — o que ela derrubou e o que foi corrigido

O Teco reprovou o commit `c9bc571` e a reprovação era justa. Cinco defeitos reais:

1. **6 arquivos `.pdf` eram HTML** de página de erro (bortolotti, godinho, leite, queiroz, santos-2016,
   santos-2019). Estavam contados como custódia. → movidos para `quarentena/`, itens voltaram a lacuna.
2. **Dois PDFs iguais para obras diferentes**: `scotton-2020` e `schallenberger-2023` eram o mesmo
   arquivo, e o arquivo é de **outra obra** (Bruno Alves dos Santos, Belo Monte/RUC São Joaquim).
   → quarentenados; a causa é a rota UFRGS por handle adivinhado (`0001.pdf`).
3. **`magalhaes-neto-2025` danificado** (0 páginas) → quarentenado, lacuna declarada.
4. **Manifesto não era conferível**: dois hashes não batiam porque o arquivo foi substituído depois do
   manifesto. → manifesto agora é recalculado **do disco**, e cada sha256 é lido do binário.
5. **Quatro nomes `a-<ano>-…`**: o front matter do acervo trazia `autores: a`; o sobrenome passou a sair
   do slug catalográfico (`joyce-santos-2009` → `santos`). **Zero** `sem-autor` e zero prefixo de lote.

Também: o mapa de renomeação casava por prefixo de título e produziu transições falsas
(`scotton-2020 → tavares-2023`); agora casa por **chave** do inventário — 7 transições conferidas.

Consequência na contagem: **50 custodiados (7.533 páginas)**, não 53. Os três a menos são os que a
auditoria provou não serem custódia.

## 8. Ano na folha de rosto — 8 correções

Comparado o ano do registro com o ano impresso nas três primeiras páginas de cada PDF, **8 obras** tinham
ano diferente. Adotei o da folha de rosto, que é o que o autor assinou, e guardei o ano do registro em
`ano_bdtd` para rastreabilidade:

`neres 2026→2025` · `santos 2016→2014` · `rocha 2023→2022` · `campos 2022→2023` · `moura 2022→2023` ·
`paim 2020→2019` · `sousa 2024→2023` · `monteiro 2022→2018`

`monteiro` era o caso mais grave: o PDF é artigo de periódico de **jan./mar. 2018** (Ambiente Construído,
v. 18, n. 1, p. 153-171) e estava datado 2022. `campos` também mudou de tema no nome: é **ATER — extensão
rural e segurança alimentar**, não ATHIS, e a pertinência dela fica declarada para a curadoria decidir.

O mapa de renomeação passou a resolver **cadeias** (um nome pode ter sido trocado duas vezes): 15
transições, nenhuma quebrada, cada uma com sha256.

## 9. Correções da auditoria Teco R2

1. **Sete obras custodiadas com `paginas` vazio** (as adotadas do acervo privado): a soma dava 7.392 e o
   real é **7.533** — faltavam 141 páginas de 7 obras. Página passou a ser contada de cada PDF.
2. **`CUSTODIA_CONSOLIDADA.json` contradizia o inventário**: marcava como `CUSTODIADO` os três binários
   que a auditoria mandou quarentenar (2 de outra obra, 1 danificado). Agora esse arquivo é **derivado do
   inventário**, que é a fonte única — os dois não podem mais divergir.

## 10. Quarentena — caminho único e manifesto (achado da auditoria R4)

A R4 conferiu o essencial e passou em tudo: **50 de 50 hashes**, **50 páginas somando 7.533**, paridade
manifesto↔disco sem diferença, conjuntos `CUSTODIADO` idênticos nos dois JSON. O único achado foi de
documentação: eu indiquei `quarentena/` para os 6 HTML, que estavam em `nao_pdf_quarentena/`.

Corrigido: **uma só pasta `custodia/quarentena/`**, com os 9 arquivos recusados — 6 HTML de página de
erro e 3 PDFs (2 de outra obra, 1 danificado) — e `MANIFESTO_QUARENTENA.txt` com sha256, bytes e motivo
por arquivo. Nenhum deles conta como custódia, e todos seguem listados como lacuna.

## 11. Auditoria encerrada — PASS

`VEREDITO: PASS · NOVOS: 0` na R5 (commit `6a7affc`), com 9/9 hashes da quarentena conferidos,
50/50 hashes dos binários, 7.533 páginas medidas e nenhum dos 9 recusados de volta ao inventário.
Histórico completo das cinco rodadas em `auditoria/TECO_CUSTODIA_HIS_ATHIS.md`.

## 12. Custódia definitiva no Drive — feita e conferida

Drive pessoal reautenticado pelo titular. Os binários foram para o remoto de custódia, na estrutura dos
lotes anteriores (`CustodiaAcervo/<lote>/pdf/`):

```
gdrive-custodia:CustodiaAcervo/his-athis-gaveta-r4-20261128/
├── pdf/                      50 arquivos · 931,4 MiB
├── quarentena/               9 recusados + manifesto
├── MANIFESTO_BINARIOS.txt    sha256, páginas
└── MANIFESTO_QUARENTENA.txt  sha256, bytes, motivo
```

Verificação por `rclone check --one-way`: **50 de 50 arquivos casando, 0 diferenças**; quarentena
**10 de 10, 0 diferenças**. Registro por obra em `custodia/CUSTODIA_DRIVE.json`, com sha256, bytes,
páginas e o caminho exato no Drive — o git versiona o registro, não o binário.

O scratch local (`.../obras/custodia/pdf/`) continua como cópia de trabalho; o Drive é a custódia.
