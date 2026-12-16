---
schema: ACERVO_PACOTE_AUDITORIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Pacote de auditoria externa — BAMBU-TRATAMENTO, estado da arte v5"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
data_selagem: 2026-12-09
auditor: "Sol (auditor externo, opcional)"
---

# Pacote de auditoria externa — BAMBU-TRATAMENTO

## 1. O que se pede ao auditor

Quatro perguntas, e nada além delas. O resto do documento existe para permitir que as quatro sejam respondidas com evidência, e não com impressão.

1. **A peça diz o que a fonte sustenta?** Cada afirmação numérica do corpo tem citação com autor, ano e página. O auditor escolhe amostra e confere contra o PDF custodiado.
2. **O que a peça declara como não sabido realmente não é sabido?** As três pendências nomeadas (PN 151/1997, NBR 16143, percentual do cobre) estão listadas na seção 6. Se alguma delas tem fonte pública que a peça não usou, é falha.
3. **A custódia é reproduzível?** Os 21 objetos têm `sha256` no manifesto da respectiva rodada, e a seção 5 traz os hashes conferidos nesta data.
4. **O gate mede o que promete?** A prévia passa por 14 checks e o gerador tem auto-teste que injeta 10 defeitos. O auditor pode rodar os dois.

O parecer não é regra de aceite. Ele existe para encontrar erro que a produção não encontrou.

## 2. Objeto auditado

| Item | Estado |
|---|---|
| Peça em prosa | `docs/analyses/bambu-tratamento/estado-da-arte-tratamento-bambu.md`, versão 5, 9.084 palavras, 34 seções, 127 citações, 38 obras |
| Prévia HTML | `docs/analyses/bambu-tratamento/PREVIA_estado-da-arte-tratamento.html`, 91.752 bytes, mesma fonte geradora |
| Gerador e gate | `docs/analyses/bambu-tratamento/gerar_previa_tratamento.py` |
| Fichas de obra | 51 fichas em `docs/analyses/bambu-tratamento/ficha-*.md` |
| Fichas de norma | 13 fichas em `docs/analyses/bambu-tratamento/fichas-normas/` |
| Relatórios de rodada | `RODADA_A_NORMAS.md`, `RODADA_B_NORMAS.md`, `RODADA_C_ATOS.md` |
| Custódia privada | `_privado/fontes-documentais/rodada_a_normas/`, `rodada_b_normas/`, `rodada_c_atos/`, `rodada_d_glossario/` |

## 3. Como reproduzir

O auditor precisa de clone do repositório e do diretório `_privado`, que não é versionado. Sem `_privado`, a auditoria de conteúdo funciona e a de custódia não.

```
# 1. regenerar a prévia e rodar os 14 checks
python3 docs/analyses/bambu-tratamento/gerar_previa_tratamento.py

# 2. injetar os 10 defeitos e confirmar que o gate recusa todos
python3 docs/analyses/bambu-tratamento/gerar_previa_tratamento.py --self-test

# 3. conferir o front matter de toda a gaveta
python3 scripts/validate_frontmatter.py --docs docs/analyses/bambu-tratamento

# 4. conferir a custódia contra os manifestos
python3 - <<'PY'
import json, hashlib, pathlib
R = pathlib.Path("_privado/fontes-documentais")
for d in ["rodada_a_normas","rodada_b_normas","rodada_c_atos","rodada_d_glossario"]:
    for it in json.loads((R/d/"MANIFESTO.json").read_text())["itens"]:
        p = pathlib.Path(it.get("destino") or R/d/it["arquivo"])
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        print("OK " if h == it["sha256"] else "DIVERGE", it["arquivo"])
PY
```

Saída esperada em 2026-12-09: 14 checks verdes, 10 defeitos recusados, `Erros 0 | Avisos 0`, e 21 objetos `OK`.

## 4. Mapa da peça

Sete partes, cada uma com pergunta própria.

- **Parte 1, resumo executivo.** A tese e o que a peça decide.
- **Parte 2, o que o tratamento mede.** O que cada ensaio mede e o que ele deixa de fora, com a avaliação de ciclo de vida do Acre e a advertência de Liese.
- **Parte 3, exposição, método e uso.** Onde a peça e o produto se encontram, e por que a mesma retenção não significa o mesmo desempenho.
- **Parte 4, riscos e limites de aplicação.** Creosoto, arsênio, cromo, resíduo. Alerta, não agenda de investigação.
- **Parte 5, alternativas e o que os ensaios medem.** Tratamento natural, térmico e as saídas que não passam por sal metálico.
- **Parte 6, o que o conjunto permite concluir.** O fechamento da tese e o que fica em aberto.
- **Parte 7, glossário.** Elementos e produtos, a conta da piscina, as onze normas, as siglas e o que ficou fora por falta de fonte.

## 5. Custódia conferida nesta data

21 objetos, `sha256` recalculado do disco e comparado ao manifesto. Divergências: **zero**.

| Objeto | Bytes | sha256 (16 primeiros) | Estado |
|---|---|---|---|
| `rodada_a_normas/BR_CONAMA_357_2005_Qualidade_Aguas.pdf` | 205937 | `7ec713c45154ba60` | confere |
| `rodada_a_normas/BR_CONAMA_430_2011_Efluentes.pdf` | 158284 | `cd077d102b9427dc` | confere |
| `rodada_a_normas/BR_CONAMA_420_2009_Solo.pdf` | 304085 | `c2ce555df4eafa2e` | confere |
| `rodada_a_normas/Lei_10357_2001_fcfrp.pdf` | 188952 | `3e12a434f5c2d7af` | confere |
| `rodada_a_normas/Decreto_4262_2002.htm` | 13580 | `be4e6160a0efff40` | confere |
| `rodada_a_normas/Ibama_produtos_preservativos.html` | 291146 | `894403fc4d7530af` | confere |
| `rodada_a_normas/Ibama_registro_preservativos.html` | 304661 | `d466dde33994f068` | confere |
| `rodada_a_normas/govbr_autorizacao_importar.html` | 123731 | `2c914017d3161991` | confere |
| `rodada_b_normas/ABNT_NBR_10004_2004_suape.pdf` | 435536 | `3e04ee27fbdfe2bb` | confere |
| `rodada_b_normas/ABNT_NBR_10004_2004_ufg.pdf` | 495719 | `d1f897d1fd56e820` | confere |
| `rodada_b_normas/buscanormas_NBR16143.html` | 159148 | `7dd219ad47c505c2` | confere |
| `rodada_b_normas/twbrazil_categorias.html` | 10439 | `5837e9a14976b619` | confere |
| `rodada_b_normas/target_artigo_16143.html` | 331214 | `421bd50ae5c2b712` | confere |
| `rodada_c_atos/PI_292_1989_socioambiental.pdf` | 104202 | `86c5c348b65a9404` | confere |
| `rodada_c_atos/DOU_1992_p60.pdf` | 163963 | `85e6eb5cd0ffc26b` | confere |
| `rodada_c_atos/IN_338_2026_pf.pdf` | 124889 | `2e0d1e16af45ef9d` | confere |
| `rodada_c_atos/PF_listas_produtos_quimicos.pdf` | 369177 | `f61054d9474e65d3` | confere |
| `rodada_d_glossario/USGS_MCS2026_Boron.pdf` | 115584 | `a7606ad4a3c2b0b2` | confere |
| `rodada_d_glossario/MEE_2023_12_01_Qaidam_salares_inspecao.html` | 52396 | `29f9038e2d7f837e` | confere |
| `rodada_d_glossario/USGS_MCS2026_Boron.extracao.md` | 8262 | `053b90ce523f3a45` | confere |
| `rodada_d_glossario/MEE_2023_12_01_Qaidam_salares_inspecao.txt` | 14320 | `4c4af1b869e12ae3` | confere |

Duas fontes não estão aqui porque a custódia é anterior e vive em outra gaveta: as diretrizes da OMS sobre boro e cobre, em `_privado/fontes-documentais/boro_r1/` e `ago_28_Boratos_Cobre/`, com manifesto próprio.

## 6. O que a peça declara não saber

Três pendências, e a peça não as esconde.

1. **Portaria Normativa Ibama 151/1997 em texto integral.** O domínio do Ibama responde **403** a acesso automatizado. Não é paywall, é bloqueio técnico. A ficha do registro de preservativo declara isso, e a distinção está escrita em `RODADA_C_ATOS.md`.
2. **NBR 16143:2024 em texto integral.** A norma é paga e a aquisição por via monetária está suspensa nesta pesquisa, por decisão do autor. A peça cita pelo resumo público do catálogo, e diz que a tabela de categorias de uso é inacessível sem compra.
3. **Percentual brasileiro na produção mundial de cobre.** A fonte consultada é consolidado de comércio, não a publicação original do serviço geológico. A peça declara o número como não confirmado, e não o usa como se fosse medido.

## 7. O que o gate NÃO mede

Declarado aqui para que ninguém confunda gate verde com tese correta.

- **Não mede verdade.** O gate mede forma, presença de citação, página e ausência de andaime. Uma afirmação errada com citação de página errada pode passar se a página existir.
- **Não mede fidelidade da citação ao texto da fonte.** Isso é leitura humana ou auditoria como esta.
- **Não mede se a norma citada segue vigente.** A vigência foi checada nas fichas, uma a uma, e não pelo gate.
- **Não mede se a cópia pública reproduz a norma.** As duas cópias da NBR 10004 vêm de repositórios institucionais, não da ABNT, e a ficha diz isso.
- **Não mede adequação da analogia.** Os estudos de resíduo medem madeira, não bambu, e a peça declara a transposição como analogia.

## 8. Onde o auditor deve atacar primeiro

Quatro pontos que eu considero os mais frágeis, declarados de propósito.

- **A conta da piscina.** Foi refeita em máquina e as duas leituras foram conferidas, mas o auditor deve recalcular. Um erro de ordem de grandeza aqui destrói a parte 7.
- **O enquadramento do boro.** A peça sustenta que a produção dominante é mineral, contra a intuição de que boro é subproduto do lítio. A fonte é o resumo anual do USGS, que **não calcula total mundial**, e a peça usa exatamente isso.
- **A leitura do artigo 4 da PI 292/1989.** A dispensa de registro para uso domissanitário é a explicação documentada da informalidade. O auditor deve ler o dispositivo no original custodiado e dizer se a peça o estende além do texto.
- **O gate de citação.** O regex de citação foi alterado durante a produção para aceitar "Anexo II" e "Lista I" sem número de página. O auditor deve verificar se essa flexibilização deixou passar citação sem página onde página existe.

## 9. Estado documental

Tudo em `em-revisao-documental`, `homologacao_automatica: false`. **Nenhuma ficha e nenhuma peça deste conjunto está homologada.** Hash não é homologação, e parecer não é homologação.

## 10. Selo do objeto

| Referência | Valor |
|---|---|
| Commit que selou este pacote | `74aa7466` (PR #245) |
| Main na data da selagem | `52696b3b` (merge da PR #245) |
| sha256 da peça v5, primeiros 16 | `22aadf0c7a6ec4d0` |
| sha256 da prévia, primeiros 16 | `615eda0b303d4910` |

O auditor que receber o objeto com outro hash está lendo outra coisa, e deve dizer isso antes de parecer.

## 11. Fronteira

Esta frente não cruza para a gaveta estrutural, para a regulamentação da Lei do Bambu, nem para as gavetas de boro e cobre. Quando a peça menciona cadeia mineral, é para explicar de onde vem o elemento, e a ficha da origem está declarada como fonte de contexto fora do corpus auditado.

O que a frente entrega é isto: a tese sobre tratamento químico do bambu, o corpo normativo fichado, e a conta que traduz concentração em consequência. O resto é da próxima rodada.
