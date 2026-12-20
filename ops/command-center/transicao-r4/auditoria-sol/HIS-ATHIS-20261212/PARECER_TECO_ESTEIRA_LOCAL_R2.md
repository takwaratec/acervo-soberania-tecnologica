RESSALVA

T1 = OK — 23 títulos `##` no MD e 23 seções `class="level1"` no HTML, na mesma ordem. As frases-chave comparadas coincidem; não encontrei divergência material.

T2 = OK — as fontes confirmam 27 referências distintas (26 obras + Lei 11.888/2008), 150 grupos, 151 ocorrências autor-ano, 116 objetos, 116 nomes e 23 seções.

T3 = PROBLEMA — `docs/analyses/athis/CONFERENCIA_PAGINAS.json:10-15, 79-85`; os totais declaram 3 chamadas por artigo de lei, mas os itens não têm campo `artigo_lei`: 147 têm `pagina_pdf` e 3 ficam sem página, sem identificação verificável do artigo. Os demais totais fecham; soma dos métodos = 150.

T4 = OK — 116 objetos têm `sha256`, `bytes` e `drive_id`; somam 1.513.864.907 bytes. `peca.markdown` confere com 76.821 bytes e o SHA informado.

T5 = PROBLEMA — `GATE_VALOR_POR_PAGINA.json:2-5`; o gate referencia outro manuscrito e SHA (`3e3c57…`) e registra 21 obras. Diverge da peça auditada, que tem SHA `f7f408…` e 26 obras. Artefato requer atualização ou identificação explícita como histórico.

T6 = PROBLEMA — `docs/analyses/athis/estado-da-arte.md:223`; afirma que ATHIS é “a política habitacional mais barata do país por família atendida”, sem chamada de fonte ou medição comparativa identificável. Também há afirmações categóricas sobre a LDB e inexistência de cátedra/disciplina no país (`:239`) e sobre regulamentação e especificação brasileira do bambu (`:237`), apoiadas em fontes fora do pacote; não pude verificar essas fontes nesta cópia. A nota diz que a leitura integral das 116 obras não foi feita.

T7 = PROBLEMA — `docs/analyses/athis/estado-da-arte.md:336`; a peça pública inclui `sha256`, manifesto de custódia, endereços e instruções de conferência. HTML acompanha o MD, mas reproduz esse bastidor.

ACHADOS

- `docs/analyses/athis/CONFERENCIA_PAGINAS.json:10-15, 79-85` — três chamadas constam como “por_artigo_de_lei”, mas não há `artigo_lei` nos itens. Conserto: registrar os artigos correspondentes ou corrigir a classificação.
- `GATE_VALOR_POR_PAGINA.json:2-5` — gate ancora manuscrito/hash e contagem de obras anteriores. Conserto: atualizar para a peça auditada ou marcar o gate como histórico.
- `docs/analyses/athis/estado-da-arte.md:223` — alegação de menor custo nacional por família atendida sem fonte/medida comparativa no texto. Conserto do artefato: adicionar referência e critério comparativo verificáveis, ou retirar a alegação do material público.
- `docs/analyses/athis/estado-da-arte.md:237, 239` — afirmações abrangentes sobre regulamentação, especificação e formação do bambu dependem de fontes externas à cópia. Conserto do pacote: incluir os registros de suporte correspondentes ou qualificá-las como não verificadas nesta auditoria.
- `docs/analyses/athis/estado-da-arte.md:336` — texto público expõe identificadores e instruções de custódia. Conserto do artefato: remover essa nota da peça pública; regenerar o HTML derivado.

CONFIRMADOS

- Os cinco hashes e bytes dos objetos principais conferem com `_MANIFESTO_FONTE.json`.
- MD e HTML têm 23 seções e títulos na mesma sequência; não detectei seção exclusiva do HTML.
- Contagens de citação, objetos, nomes e tamanho total do manifesto conferem.
- `MANIFESTO_CUSTODIA.json` aponta o MD atual, com tamanho e SHA corretos.
- Os 147 registros com página PDF e os 3 registros sem página somam 150 chamadas; a soma dos métodos também é 150.

NAO_VERIFIQUEI

- Não tive acesso aos PDFs no Drive nem às fontes das gavetas externas de materiais e política do bambu; portanto não verifiquei o conteúdo dessas fontes nem a correção semântica das citações.
- Não fiz leitura integral das 116 obras. A conferência de páginas é chamada por chamada, conforme o escopo declarado, e não prova por si só que cada interpretação esteja correta.