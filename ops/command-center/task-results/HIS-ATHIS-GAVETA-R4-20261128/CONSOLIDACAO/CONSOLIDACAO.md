# Consolidação do corpus HIS/ATHIS — 50 obras, 18176 unidades

Medição, não homologação. Todos os números saem de arquivo indicado; o que não tem registro aparece como tal.

## Corpus

- obras com enumeração: **50** · páginas: **7533** · unidades: **18176**
- decisões: **4222 ACEITA** · **6353 EXCLUIDA** · **7601 REVISAR**
- medidas: **4523** (4222 principais + 301 adicionais)
- fichas: **50** · 1497 quantitativos · 1037 qualitativos · 2534 citações · **0 problemas** · 104 riscos declarados
- auditorias externas: **8 rodadas, 8 com falha**
- sincronia de topo: **0 divergentes em 18176 unidades**

## REVISAR por tipo (o que resta no corpus)

O grosso é prosa sem número: **7365** unidades. As com tipo numérico somam **236** — é onde pode haver medida não recolhida:

- SEM_NUMERO: 7365
- CONTAGEM: 61
- DATA: 56
- PERCENTUAL: 43
- GRANDEZA: 31
- DECIMAL: 25
- INTEIRO: 15
- NAO_MEDIDA: 5

## Conflitos entre artefatos

- nenhum: GATE, lote, enumerações e fichas concordam em unidade de contagem

## Exigências para o merge

- **ATENDE** — Toda ficha tem PDF custodiado  
  custodia/INVENTARIO_GAVETA.json — 50 custodiados de 97; 47 lacunas com motivo em custodia/LACUNAS_AQUISICAO.md
- **ATENDE** — Todos os PDFs das fontes obtidas foram processados  
  estagio4/LOTE_GAVETA.json — 50 documentos, 7533 páginas, 50 obras com enumeração
- **ATENDE** — Nenhuma ficha nasceu de resumo  
  fichas/BRIEF_FICHA.md + validar_fichas.py — cada achado preso a unidade e página, valor literal conferido
- **ATENDE** — Gates G1–G9 do motor em zero  
  estagio7/lote_motor_v2/GATE.json — {'G1': 0, 'G2': 0, 'G3': 0, 'G4': 0, 'G5': 0, 'G6': 0, 'G7': 0, 'G8': 0, 'G9': 0}
- **NÃO ATENDE** — Gate com estado de homologação  
  GATE.json diz estado=REVISAR readiness=NAO_READY — decidido por regra do motor, não por revisão pendente
- **NÃO ATENDE** — Nenhuma unidade REVISAR com tipo numérico pendente  
  236 unidades REVISAR com tipo numérico — dívida acima do limiar de 20
- **NÃO ATENDE** — Percentual sem registro  
  585 unidades aceitas com percentual não registrado como medida
- **NÃO ATENDE** — Âncora de denominador verificada por máquina  
  104 âncoras fracas — o gate mede âncora textual, não vínculo semântico
- **NÃO ATENDE** — Auditoria externa sem falha aberta  
  8 rodadas, 8 com falha — última rodada é a PECA_R5, sem parecer lido
- **NÃO ATENDE** — Release 2 montado e homologado  
  Release 1 segue intocado; não existe pacote de Release 2 nem registro de homologação

**Resultado: NÃO PRONTO para merge** — 6 exigências não atendidas.
