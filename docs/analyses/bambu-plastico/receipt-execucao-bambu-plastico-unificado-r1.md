---
tipo_documental: instrumento-de-pesquisa
estado_documental: homologado-documentalmente
titulo: "Receipt — homologação integral preparada da gaveta bambu, plástico e biomateriais R4"
data_revisao: 2026-12-26
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA; homologação soberana registrada no merge dc193f8330f3c741ec6e29ccab1427fa84af8c30; conferência independente incremental parcial"
gaveta: bambu-plastico
frente: BAMBU-PLASTICO
---

# Receipt terminal de preparação para homologação integral R4

## Reconciliação

O estado da arte R3 foi homologado por decisão soberana e incorporado à `main` pelo PR #540. O HEAD avaliado foi `0608782d96421a5d6059fd923676b6fa19a977b7`; o commit de merge remoto é `dc193f8330f3c741ec6e29ccab1427fa84af8c30`.

## Entregáveis

- estado da arte unificado em prosa;
- peça HTML correspondente;
- índice consolidado;
- mapa integrado de evidências;
- quadro comparativo ampliado;
- agenda única de pesquisa;
- registro incremental de conferência R4;
- recibo desta execução.

## Inventário preservado e decisão das fichas

Foram preservados os 15 documentos do eixo Bamboo Ware/regulação, as cinco fichas R4 de biomateriais, os manifestos e o adendo EFSA/UE, os pareceres e selos existentes e o pacote de auditoria Sol R3. As 20 fichas foram enumeradas no registro incremental, cada uma como `apta_a_decisao_soberana_com_ressalva`; seus estados individuais continuam `em-revisao-documental`. Nenhuma ficha foi homologada automaticamente por extensão da síntese.

A lista individual contém BfR, Comissão Europeia, grupo FCM, Liu, ANVISA (três documentos), GB 18580, LGL Bayern, Comex Stat, AESAN, FSA, EFSA, dois regulamentos da União Europeia, Borges, Zhang (2020), Lin, Casalini e Zhang (2024). As cinco referências correlatas permanecem apenas como leitura cruzada.

## Melhorias incorporadas nesta revisão terminal

A síntese agora explicita no Markdown os resultados do BfR, LGL Bayern e Liu com condições, unidades, denominadores e localizadores: cerca de um terço contra 15% no BfR e formaldeído até 60 vezes o limite; 3/20 no LGL, com 333/266/191 mg/kg contra 15 mg/kg; e, em Liu, 24 tigelas e 22 copos de 11 marcas, 35,90%/2,33%/0,00% acima de 0,2 mg/dm², com médias de 0,17/0,07/<0,01 mg/dm². O HTML foi harmonizado com a mesma densidade.

A prosa foi reescrita para conduzir o leitor da exploração comercial da imagem ambiental do bambu às possibilidades dos biomateriais celulósicos, à valorização de resíduos limpos, à responsabilidade sobre resíduos contaminados e à hipótese restrita de PU vegetal. Foram removidas da narrativa científica as referências operacionais a PRs, branches e procedimentos internos. A distinção entre evidência, interpretação e hipótese foi mantida sem repetir fórmulas em cada parágrafo.

O HTML foi regenerado no molde científico canônico R4, com abas acessíveis, navegação móvel rolável, impressão integral e tabela com `data-l` em todas as células. A custódia permanece reutilizada: abertura P2 17 arquivos/13 fontes; pacote privado 26 capturas; adendo +3, total histórico 29 capturas/18 fontes P2. Esses denominadores não foram confundidos com as 20 fichas.

## Conferência independente incremental localizada

O resultado efetivo é **PARTIAL**. O parecer Teco R1 localizado registra aprovação com ressalvas da camada anterior e declara que não cobre as três fichas novas, a correlação nem o texto final. O pacote Sol R3 localizado contém instrumento, manifesto e resposta de hashes, mas não foi localizado um parecer independente incremental específico para os arquivos novos e os trechos terminais da síntese R3. Essa pendência é registrada sem repetir auditorias ou converter a ausência em PASS.

Não houve novo download, extração, custódia ou auditoria de fonte válida. Huang et al. (2024) e as demais fontes pendentes continuam candidatas.

## Verificações desta rodada

- `python3 /private/tmp/validar_molde.py ...LEITURA_estado-da-arte-bambu-plastico-unificado-r1.html`: **PASS, 8/8**.
- Conferência pontual dos trechos alterados: Markdown/HTML, números BfR/LGL/Liu, links locais e `git diff --check`.
- Registro R4, 20 fichas, custódia, pareceres, referências, ressalvas e agenda foram preservados.
- A ressalva instrumental dos PRs #534 e #535 permanece nos instrumentos: registro não substitui auditoria independente, revisão humana ou homologação.
- Decisão soberana e commit de merge reconciliados no registro R4: `dc193f8330f3c741ec6e29ccab1427fa84af8c30`.

## Pendências reais

- Não foi localizado parecer independente incremental específico para as três fichas novas, a correlação e os trechos editoriais terminais; o registro permanece `PARTIAL`.
- A decisão soberana individual das 20 fichas ainda é necessária. Este PR prepara a decisão e não a substitui.
- Huang et al. (2024) e demais fontes candidatas continuam pendentes, sem promoção por resumo.

## Encerramento

**FRENTE:** BAMBU-PLASTICO
**RESULT:** corpus editorialmente reconciliado e 20 fichas preparadas para homologação soberana individual
**FICHAS_HOMOLOGÁVEIS:** 20, com ressalvas documentais preservadas; nenhuma homologação automática
**PENDÊNCIAS_REAIS:** parecer independente incremental específico e decisão soberana individual
**CONFERÊNCIA_INCREMENTAL:** PARTIAL, evidência anterior reutilizada sem repetição
**PR:** terminal desta execução
**COMMIT:** `dc193f8330f3c741ec6e29ccab1427fa84af8c30`
**HOMOLOGAÇÃO:** síntese R3 preservada como homologada; fichas individuais aguardam decisão soberana própria
**NEXT:** AGENDA-PROPOSITIVA-BAMBU-PLASTICO
