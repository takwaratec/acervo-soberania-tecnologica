---
tipo_documental: instrumento-de-pesquisa
gaveta: cooperacao-brasil-china
frente: COOPERACAO-BRASIL-CHINA
estado_documental: em-revisao-documental
titulo: "BRIEF — auditoria externa (Sol), rodada R1 — Cooperação Brasil–China: estado da arte em prosa"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 5
data_revisao: 2026-12-24
---

# BRIEF — auditoria externa (Sol), rodada R1 — Cooperação Brasil–China: estado da arte em prosa

Você audita **um documento**: um estado da arte em prosa sobre cooperação científica e tecnológica
Brasil–China, com foco no bambu. O resto do pacote é material de consulta, não objeto.

**Você tem permissão escrita para me contradizer.** Se concluir que estou errado, escreva isso em
maiúsculas antes de qualquer outra coisa. O que se pede é que esteja certo o que se publica, não que
a minha tese passe.

## Objeto

`docs/analyses/cooperacao-brasil-china/estado-da-arte-em-prosa.md` — estado da arte em prosa v5
(homologada-documentalmente, versao 5), 12 seções de argumento, 14 obras citadas; sha256 no manifesto. Só ele é objeto.
Há duas derivadas de leitura do mesmo `.md`, nenhuma delas objeto: `estado-da-arte-em-prosa.html`,
gerada por `scripts/gera_v5_html_standalone.py` (rodar dentro do diretório regera o mesmo HTML e
imprime o sha256 do fonte no rodapé), e a leitura no protocolo do Almanakê (E1–E8)
`estado-da-arte-em-prosa-ALMANAKE.html`, gerada por `gerar_html_almanake.py`, para revisão humana.

## O par vigente (leia este, e só este)

- `AUDITORIA_SOL_COOPERACAO-BRASIL-CHINA_MANIFEST_R1_f0cfed43.json` (alvo `f0cfed43`)
- `AUDITORIA_SOL_COOPERACAO-BRASIL-CHINA_HASHES_RESPONSE_R1_f0cfed43.json`

Par re-selado em 2026-12-24 depois das ressalvas do parecer de homologação (R3; ver
`auditoria_sol_r1/`, `auditoria_sol_r2/` e `auditoria_sol_r3/`) — a v5 acata F01–F09,
R2-F01–R2-F03 e R3-01–R3-02, e é homologada-documentalmente por ordem do soberano; 36 fontes
(14 PDFs custodiados, 14 fichas R4, a prosa v5 e os derivados e instrumentos). Os pares dos alvos
`c002d621`, `958807e9`, `c9277983`, `10419004`, `dbb3bd7f` e `2634840b` foram eliminados em
2026-12-24, com ato registrado em `governanca/ELIMINACOES.json` (sha256 e bytes de cada arquivo
eliminado). Os commits antigos continuam no histórico. Se um desses arquivos aparecer num pacote que
você recebeu, ele veio de cópia antiga.

## A tese em quatro frases (é isto que você testa)

1. Na Embrapa, entre 1992 e 1999, a cooperação com a China ficou na etapa de visitas e missões
   (SRI/Embrapa, 1992; Embrapa, 1999), sem projeto de cooperação; o corpus registra resultado em
   outros arranjos (CBERS, acordo de 1988 e satélite de 1999, INPE, 2021; CBCIN desde 2012).
2. A área do bambu, de 2011 a 2013, produziu desenho institucional: Memorando MCTI–MOST (2011),
   R$ 1 milhão previsto para a Embrapa Acre (PPA, 2013, p. 75) e a Chamada 66/2013, de R$ 6 milhões
   para seis Núcleos Regionais (Chamada, 2013).
3. Nenhum dos documentos do corpus mede implantação dos núcleos, desembolso dos valores previstos,
   relatório de operação do Comitê Gestor nem resultado científico do projeto de bambu — e a
   negativa correta é «ausente deste corpus», não «ausente da literatura». O único produto que o
   projeto declara como seu é a coletânea *Bambus no Brasil* (2017), que diz de si mesma ser «parte
   integrante das atividades previstas no referido Projeto» (Drumond; Wiedman, 2017, p. 7), com
   Embrapa e CAF (Chinese Academy of Forestry) como instituições executoras (p. 4) — produto
   editorial verificável (editora, ISBN, financiamento nomeado, p. 5), sem orçamento, sem
   contrapartida e sem cooperação bilateral em ação.
4. Onde a cooperação produziu resultado tecnológico ou científico verificável — satélites (CBERS),
   artigos de nanotecnologia e capacidade experimental (CBCIN) —, o corpus o registra; no bambu, o
   resultado documentado é um produto editorial e científico verificável (Drumond; Wiedman, 2017),
   não resultado tecnológico nem impacto avaliado. O acordo de 1982 na saúde (Sá, 2016, p. 5)
   documenta a não concretização de artigos internacionais e de novos medicamentos naquele arranjo.

## O que conferir, e onde está

| Afirmação a conferir | Onde está |
|---|---|
| visitas e missões (1992, 1999) | `ficha-sri-embrapa-1992.md`; `ficha-embrapa-relatorio-1999.md` |
| Memorando 2011, R$ 1 milhão previsto, Chamada 66/2013 | `ficha-ppa-2013.md`; `ficha-chamada-cnpq-66-2013.md` |
| valores, prazos e linhas temáticas da Chamada | `ficha-chamada-cnpq-66-2013.md`; PDF custodiado `chamada-cnpq-66-2013` |
| a coletânea *Bambus no Brasil* (2017) e o vínculo com o Projeto 04.15.00.008 | `ficha-bambus-no-brasil-2017.md`; PDF custodiado `bambus-no-brasil-2017` |
| casos de resultado (CBERS, CBCIN) e o caso sem resultado científico (Sá) | `ficha-cbcin-2020.md`; `ficha-inpe-historia.md`; `ficha-sa-2016.md` |
| orçamento do CBERS e divisão de trabalho; capacidade experimental do CBCIN; resultado da Chamada | `ficha-becard-2008.md`; `ficha-cbcin-2020.md`; `ficha-resultado-chamada-66-2013.md` |
| o que o texto diz que não sabe | seções «A medição que falta tem nome» e «O que o corpus autoriza afirmar» |
| conferência de página das citações | `REGISTRO_CONFERENCIA_ESTADO_DA_ARTE_EM_PROSA.json` + `conferir_citacoes_prosa.py` |

## Defeitos conhecidos, escritos aqui para que você não os descubra sozinho

1. As fichas R4 transcrevem passagem com página, mas não são o PDF; o PDF custodiado está em
   custódia privada (caminho_privado no manifesto, com sha256) e não viaja no repositório.
2. O registro de conferência mede se a página nomeada na citação existe na ficha R4 — não mede se
   a fonte sustenta a afirmação; isso é o que se pede da auditoria.
3. O texto é de leitura e argumento: não é norma, não é avaliação de impacto e não homologa nada.
4. O campo `afirmacoes_ancoradas` do front matter é declaração do autor sobre o próprio texto.
5. Rodada após os pareceres externos R1 (FAIL por consistência das conclusões), R2 (resíduos de
   acatamento) e R3 (homologação com duas ressalvas de manutenção): F01–F09 foram acatados na v3,
   R2-F01–R2-F03 na v4 e R3-01–R3-02 na v5, homologada por ordem do soberano. O que mudou está em
   `auditoria_sol_r1/ACATAMENTO_SOL_R1.md`, `auditoria_sol_r2/ACATAMENTO_SOL_R2.md` e
   `auditoria_sol_r3/ACATAMENTO_SOL_R3.md`; os defeitos que permanecem são os desta lista.

## Perguntas fechadas

**Q1.** Cada obra da bibliografia existe, é identificável pelo que o texto declara e está no pacote?
**Q2.** Cada marca (Autor, ano, p. N) aponta para a obra certa — a afirmação citada está de fato
naquela página?
**Q3.** Cada número do texto confere com o documento que o texto lhe atribui — e o sujeito do número
é o sujeito da fonte?
**Q4.** O texto declara NÃO MEDIDO o que de fato não está no corpus, e mantém a distinção entre
«ausente deste corpus» e «ausente da literatura»?
**Q5.** O .md e o .html dizem a mesma coisa?
**Q6.** O registro de conferência mede o que promete, e o placar é reproduzível pelo script?
**Q7.** As instruções de leitura do manifesto são executáveis — todo caminho que elas nomeiam existe
no commit alvo?

## Formato da resposta

Primeira linha: `VEREDITO: PASS | PASS_COM_RESSALVA | FAIL`; depois `MANIFEST_ID`, `COMMIT_CONFERIDO`,
`HASHES_CONFEREM`, `FUROS` (lista aberta — um item por achado, com arquivo, trecho e gravidade) e
`O_QUE_ESTA_CORRETO`. Não há teto de furos.
