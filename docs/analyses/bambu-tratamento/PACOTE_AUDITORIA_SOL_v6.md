---
schema: ACERVO_PACOTE_AUDITORIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Pacote de auditoria externa — estado da arte do tratamento químico do bambu, v6"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
versao: 6
data_selagem: 2026-12-10
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
auditor_convocado: "Sol (auditoria externa)"
objeto_documento: "estado-da-arte-tratamento-bambu.md"
---

# Pacote de auditoria externa — v6

## 1. O que se pede

Quatro perguntas, e o parecer não é regra de aceite deste acervo — é insumo de decisão do soberano.

1. **A conta que traduz concentração em consequência está correta?** A seção 7.2 faz seis contas de diluição. Elas foram refeitas seis vezes nesta frente, por revisão adversarial interna, e cada passagem achou algo. Quero uma leitura de fora.
2. **As citações sustentam o que lhes é atribuído?** São 130 chamadas a 43 obras. Seis foram corrigidas por apontarem para obra errada. Quero saber se sobraram outras, conferindo contra os PDFs da custódia — conferência que a revisão interna não pôde fazer sem os originais.
3. **O que a peça afirma não saber está honesto?** A seção 6.2 e a "o que esta gaveta não sabe" do índice listam pendências. A pergunta é se alguma delas foi transformada em conclusão em outro lugar do texto.
4. **O que falta citar e mudaria o argumento?** O tema tem norma brasileira vigente e literatura que a peça pode ter ignorado. Achado aqui vale mais que estilo.

## 2. Objeto auditado

| Item | Caminho | Estado |
|---|---|---|
| Peça principal | `docs/analyses/bambu-tratamento/estado-da-arte-tratamento-bambu.md` | em-revisao-documental, v6 |
| Prévia HTML derivada | `docs/analyses/bambu-tratamento/PREVIA_estado-da-arte-tratamento.html` | gerada por script |
| Gerador e gate | `docs/analyses/bambu-tratamento/gerar_previa_tratamento.py` | 14 checks + auto-teste |
| Verificador de contas | `docs/analyses/bambu-tratamento/conferir_contas_72.py` | verificação parcial |
| Verificador do índice | `docs/analyses/bambu-tratamento/conferir_numeros_readme.py` | mede a árvore |
| Índice da gaveta | `docs/analyses/bambu-tratamento/README.md` | 66 fichas |
| Registro de acatamento da revisão interna | `ACATAMENTO_TECO_R1..R6.md` | 6 documentos (registro do sistema, não material de leitura) |

Contagem medida na data da selagem: **9.817 palavras**, 34 seções, **130 citações**, **43 obras**, 66 fichas na gaveta, 22 objetos em custódia privada.

## 3. Como reproduzir

```bash
git clone --branch <branch-do-pacote> https://github.com/takwaratec/acervo-soberania-tecnologica
cd acervo-soberania-tecnologica

# regenera a prévia e roda os 14 checks
python3 docs/analyses/bambu-tratamento/gerar_previa_tratamento.py
# saída esperada em 2026-12-10: 34 seções | 130 citações | 43 obras | TODOS OS CHECKS VERDES

# prova que os 14 checks não são cegos
python3 docs/analyses/bambu-tratamento/gerar_previa_tratamento.py --self-test
# saída esperada: "base: 0 falha(s)" e dez casos, cada um acusado pelo check declarado

# recalcula as contas da 7.2 lendo as premissas do texto
python3 docs/analyses/bambu-tratamento/conferir_contas_72.py
# saída esperada: CONSISTÊNCIA ARITMÉTICA OK (verificação parcial, não gate de verdade)

# confere as contagens que o índice publica
python3 docs/analyses/bambu-tratamento/conferir_numeros_readme.py

# front matter da gaveta inteira
python3 scripts/validate_frontmatter.py --docs docs/analyses/bambu-tratamento
```

**Se um hash não bater, nomeie a divergência antes de emitir parecer.** Hash diferente significa objeto diferente, e parecer sobre outro objeto não vale para este.

## 4. Mapa do documento

- **Parte 1** — o problema: por que tratamento químico de bambu é decisão de uso, não de produto.
- **Parte 2** — os preservantes, um a um, com o que cada obra mede.
- **Parte 3** — o que a norma brasileira exige e o que ela não exige.
- **Parte 4** — o que os três estudos medem no ambiente, com a declaração de que são madeira, não bambu.
- **Parte 5** — como a durabilidade se mede, e o ensaio de campo que existe.
- **Parte 6** — o que se pode e o que não se pode afirmar, e as sete lacunas nomeadas.
- **Parte 7** — glossário para leitor leigo, com a conta que traduz concentração em consequência.

## 5. Custódia conferida nesta data

22 objetos em `_privado/fontes-documentais/` (rodadas A a E), sha256 recalculado objeto por objeto: **22 conferem, 0 divergem**. O PDF do Sumário Mineral 2026 da ANM entrou nesta rodada, com manifesto próprio.

| objeto | bytes | sha256 | estado |
|---|---|---|---|
| `rodada_a_normas/` BR_CONAMA_357_2005_Qualidade_Aguas.pdf | 205.937 | `7ec713c45154ba60…` | confere |
| `rodada_a_normas/` BR_CONAMA_430_2011_Efluentes.pdf | 158.284 | `cd077d102b9427dc…` | confere |
| `rodada_a_normas/` BR_CONAMA_420_2009_Solo.pdf | 304.085 | `c2ce555df4eafa2e…` | confere |
| `rodada_a_normas/` Lei_10357_2001_fcfrp.pdf | 188.952 | `3e12a434f5c2d7af…` | confere |
| `rodada_a_normas/` Decreto_4262_2002.htm | 13.580 | `be4e6160a0efff40…` | confere |
| `rodada_a_normas/` Ibama_produtos_preservativos.html | 291.146 | `894403fc4d7530af…` | confere |
| `rodada_a_normas/` Ibama_registro_preservativos.html | 304.661 | `d466dde33994f068…` | confere |
| `rodada_a_normas/` govbr_autorizacao_importar.html | 123.731 | `2c914017d3161991…` | confere |
| `rodada_b_normas/` ABNT_NBR_10004_2004_suape.pdf | 435.536 | `3e04ee27fbdfe2bb…` | confere |
| `rodada_b_normas/` ABNT_NBR_10004_2004_ufg.pdf | 495.719 | `d1f897d1fd56e820…` | confere |
| `rodada_b_normas/` buscanormas_NBR16143.html | 159.148 | `7dd219ad47c505c2…` | confere |
| `rodada_b_normas/` twbrazil_categorias.html | 10.439 | `5837e9a14976b619…` | confere |
| `rodada_b_normas/` target_artigo_16143.html | 331.214 | `421bd50ae5c2b712…` | confere |
| `rodada_c_atos/` PI_292_1989_socioambiental.pdf | 104.202 | `86c5c348b65a9404…` | confere |
| `rodada_c_atos/` DOU_1992_p60.pdf | 163.963 | `85e6eb5cd0ffc26b…` | confere |
| `rodada_c_atos/` IN_338_2026_pf.pdf | 124.889 | `2e0d1e16af45ef9d…` | confere |
| `rodada_c_atos/` PF_listas_produtos_quimicos.pdf | 369.177 | `f61054d9474e65d3…` | confere |
| `rodada_d_glossario/` USGS_MCS2026_Boron.pdf | 115.584 | `a7606ad4a3c2b0b2…` | confere |
| `rodada_d_glossario/` MEE_2023_12_01_Qaidam_salares_inspecao.html | 52.396 | `29f9038e2d7f837e…` | confere |
| `rodada_d_glossario/` USGS_MCS2026_Boron.extracao.md | 8.262 | `053b90ce523f3a45…` | confere |
| `rodada_d_glossario/` MEE_2023_12_01_Qaidam_salares_inspecao.txt | 14.320 | `4c4af1b869e12ae3…` | confere |
| `rodada_e_cobre_anm/` ANM_Sumario_Mineral_2026_Cobre.pdf | 13.543.673 | `f3caf5f63134888d…` | confere |

## 6. O que o documento declara não saber

- **NBR 16143:2024** — lida pelo resumo público. Aquisição do texto integral suspensa por decisão do autor, não por indisponibilidade.
- **Portaria Normativa Ibama 151/1997** — o endereço oficial responde 403 a acesso automatizado e a cópia do SNIF responde 503. **Bloqueio no caminho, não indisponibilidade do ato**, e o texto diz exatamente isso.
- **Varredura integral dos 92 objetos do lote do Drive** — não feita.
- **Ensaio de creosoto em bambu** — não existe no corpus, e a peça diz que contar a palavra "creosoto" sem ler a frase transformaria quatro obras de pirólise em quatro fontes de preservante.
- **Vida útil por situação de uso** — nenhuma obra converte classe de ensaio em anos.

## 7. O que o gate NÃO mede

Escrito sem enfeite, porque é a primeira coisa que um auditor adversarial abre:

- **Não mede verdade da afirmação.** Um número inventado passa pelos 14 checks.
- **Não mede fidelidade da citação ao texto da obra.** Confere forma (`autor, ano, localização`), não conteúdo; a conferência contra PDF depende da custódia.
- **Não mede vigência da norma.** Uma resolução revogada passa igual.
- **Não mede adequação da analogia** madeira → bambu, que é declarada no texto e não verificada por gate.
- **O verificador de contas é parcial e diz isso no próprio cabeçalho:** não audita fonte, e o vocabulário numérico não distingue um número inventado de outro legítimo com o mesmo valor.

## 8. Onde atacar primeiro

Por ordem de fragilidade, escolhida por quem produziu:

1. **A seção 7.2.** Seis contas, e três erros de unidade encontrados na revisão interna. É o lugar mais provável de ainda haver defeito.
2. **A analogia madeira → bambu** na Parte 4. O texto declara a transposição, mas o argumento depende dela mais do que a declaração admite.
3. **O ensaio de Rusch.** É a única medição de campo do corpus, e a peça agora a usa para sustentar que o benefício está medido em um caso. Se a leitura da ficha estiver errada, o argumento cai com ela.
4. **O gate flexibilizado.** O check 3 aceita localização por página, artigo ou anexo. Essa flexibilização foi feita nesta frente para acomodar fonte legal — e gate flexibilizado é candidato a vácuo. O auto-teste cobre o caso "sem localização", mas quem lê deve conferir por si.
5. **A pendência da PN 151/1997.** A redação distingue bloqueio de indisponibilidade, e essa distinção é uma afirmação sobre o mundo, não sobre o repositório.

## 9. Estado documental

`em-revisao-documental`, `homologacao_automatica: false`. **Nenhuma ficha foi homologada.** Hash não é homologação. Parecer de auditor interno não é homologação. Parecer externo também não é: é insumo.

## 10. Selo do objeto

- Documento: `estado-da-arte-tratamento-bambu.md`, **79.799 bytes**, sha256 `dfd5f1290d4d9e61779cf214611559f4086a8a261efa385ba0d6f22f4eb43c7a`
- Prévia: `PREVIA_estado-da-arte-tratamento.html`, **98.049 bytes**, sha256 `e4652b20ed69c6a0fd690f1362fd1345fe06000d4d841e7e6f8dfbcfde5d7be5`
- Commit do conteúdo: `92d2f87dbc0eb589a2ea6dded3e96882f10a3f7c`
- **Main na data da selagem:** `8903a2848c62976535d953ba210dd38dbe3b3bfc` — merge commit do PR #251, verificado com `git merge-base --is-ancestor 8903a284 origin/main`. O commit deste selo é o filho dele, e é a árvore a clonar.
- **O que fazer se o hash não bater:** nomeie a divergência antes de emitir parecer. Hash diferente significa objeto diferente, e parecer sobre outro objeto não vale para este.

## 11. Fronteira

Esta frente entrega a gaveta `bambu-tratamento`: peça, prévia, fichas, custódia, índice e o registro de acatamento da revisão interna. **Não** entrega: homologação, decisão sobre qual tratamento usar, nem conclusão sobre as gavetas vizinhas BORO e COBRE, que foram herdadas e têm registro próprio.
