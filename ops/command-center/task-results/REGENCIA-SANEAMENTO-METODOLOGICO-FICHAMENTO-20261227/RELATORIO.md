# Saneamento metodológico R4 — fichamento

## Escopo e resultado

Frente: `REGENCIA`
Autoridade: `FABIO_TAKWARA`
Base: `takwaratec/acervo-soberania-tecnologica`, branch de trabalho derivada de `main`
Data: 2026-12-27

O método operacional local foi corrigido para o Método R4 de Fichamento. A correção remove a
obrigatoriedade de método externo, de número fixo de seções e de correlação tecnológica nas fichas.
Não foram alteradas fichas científicas, derivados HTML, documentos homologados ou pesquisas em curso.

## Origem medida da reincidência

A reincidência não vinha de um único gerador: ela estava distribuída em instruções de execução,
critérios documentais e modelos auxiliares que continuavam prescrevendo a estrutura anterior.

Evidências medidas no checkout limpo:

- `AGENTS_LOCAL.md:61` prescrevia as oito seções do método Cavichiolli.
- `docs/metodologia.md` descrevia o fluxo de sete etapas, a estrutura de oito seções e o campo de
  correlação tecnológica como parte do modelo anterior.
- `GOVERNANCA_DOCUMENTAL.md`, `README.md`, `INVENTARIO_ACERVO.md`, planos de auditoria, ADRs e o
  roteiro ativo de nanocelulose repetiam a prescrição ou a usavam como critério de conferência.
- `.github/pull_request_template.md` mantinha a exigência “oito seções do método Cavichiolli”.
- O commit `3a02c693e72580fdbdca7b4bfbdba47a26030193` existe na base e foi criado em 2026-12-02;
  seu diff inclui como arquivo novo `docs/analyses/bambu-estrutural/kravtsova-2011-torcao-flexao-moso.md`,
  confirmando que a instrução antiga ainda alcançava fichas novas. A ocorrência “Conexão TTR” nessa
  ficha é passivo documental e não foi reescrita nesta rodada.

Conclusão: a causa é propagação local de uma instrução obsoleta por múltiplas superfícies, não falha
isolada de um executor.

## Correção propagada

Foram atualizados os documentos operacionais e auxiliares que ainda prescreviam a estrutura antiga:

- `AGENTS_LOCAL.md`
- `docs/metodologia.md`
- `GOVERNANCA_DOCUMENTAL.md`
- `README.md`
- `INVENTARIO_ACERVO.md`
- `docs/index.md`
- `scripts/inventariar_acervo.py`
- `PLANO_EXECUCAO_AUDITORIA_AGROECOLOGIA.md`
- `FLUXO_COMPLEMENTAR_AUDITORIA_AGROECOLOGIA.md`
- `PLANO_DECOUPAGEM_FICHAMENTO_AGROECOLOGIA.md`
- `docs/governanca/adr-internal-stable-id-syntax-r1.md`
- `docs/governanca/plano-transicao-acervo-1-para-2-r1.md`
- `docs/governanca/auditoria-compatibilidade-arquitetura-relacional-r1.md`
- `docs/analyses/bambu-plastico/ROTEIRO_NANOCELULOSE_BAMBU_EMBALAGENS_E_BIOMATERIAIS_R1.md`
- `.github/pull_request_template.md`

O novo método preserva identidade/proveniência, objeto, referencial pertinente, método da fonte,
resultados/evidências, limitações, interpretação curatorial e relações científicas. A cobertura é
adaptável ao objeto e à fonte. Melhorias históricas de Cavichiolli e BardinAI podem ser aproveitadas,
mas nenhum deles é autoridade operacional. “Conexão TTR” e equivalentes não são campos obrigatórios;
correlações autorais pertencem à síntese curatorial, ao estado da arte ou à agenda quando fundamentadas.

## Passivo inventariado

O inventário foi produzido por `scripts/inventariar_ttr.py`, sem substituição global:

- 562 ocorrências em 212 arquivos versionados.
- 174 registros classificados como correlação metodológica legada para triagem.
- 192 ocorrências em derivados HTML.
- 4 ocorrências em instruções metodológicas, incluindo a proibição explícita no novo método (não é
  prescrição ativa; é uma regra de não uso).
- 17 ocorrências em arquivos com estado `homologado-documentalmente` segundo o frontmatter disponível.
- 271 ocorrências sem estado declarado; 229 em `em-revisao-documental`; 29 em `protegido-privado`;
  16 em `publicado-no-zenodo`; 1 em `historico`.

O campo `kinds` do JSON separa, sem inferência destrutiva, correlação legada, derivado HTML, ficha ou
síntese, referência histórica/registro e estado de homologação. “Correlação artificial” não foi afirmada
automaticamente: os 174 casos são candidatos a triagem humana, pois a linha isolada não prova a validade
científica da relação. Registros explicitamente históricos permanecem classificados como históricos.

Arquivos homologados, fichas existentes e HTML derivados foram preservados. A lista completa, com caminho,
linha, estado, classificação e excerto, está em `INVENTARIO_TTR.json` e `INVENTARIO_TTR.md` no mesmo diretório.

## Correspondência com os PRs do Laboratório Editorial

- PR #308: manual de redação R1.1 e instrução de implantação; não era autoridade para o método de fichamento
  do Acervo. A correção aqui não altera os sete Cadernos nem o manual do MTCC.
- PR #310: manual R1.2 para texto informativo/Markdown; não prescrevia a metodologia científica do Acervo.
- PR #311: execução terminal contínua, uma entrega consolidada e auditoria por diferenças. Esta entrega
  segue esse fluxo: uma diferença isolada, inventário derivado, validação e um relatório único; não cria
  gate, protocolo, fila ou instância de aprovação.

## Verificações

- `python3 scripts/inventariar_ttr.py . --json ... --markdown ...` — inventário regenerado.
- `python3 -m py_compile scripts/inventariar_ttr.py scripts/inventariar_acervo.py` — passou.
- `python3 -m unittest tests.test_gate_governanca_unico -q` — 9 testes passaram.
- `git diff --check` — passou.
- `git show --no-patch 3a02c693e72580fdbdca7b4bfbdba47a26030193` — commit resolvido localmente e confirmado.

O passivo deliberado continua visível no inventário. O padrão obsoleto deixou de ser uma instrução ativa
nas superfícies corrigidas; sua presença em fichas/HTML/históricos não foi tratada como autorização para
reescrever material científico ou homologado.
