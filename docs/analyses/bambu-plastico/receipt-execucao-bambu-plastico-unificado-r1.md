---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Receipt — estado da arte unificado de bambu, plástico e biomateriais R3"
data_revisao: 2026-12-26
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA; revisão humana e auditoria independente incremental pendentes"
gaveta: bambu-plastico
frente: BAMBU-PLASTICO
---

# Receipt de execução R3

## Reconciliação

Base remota atualizada: `origin/main = a376722`. PR #493 permanece aberto e foi tratado como linha de conteúdo candidata; PR #539 permanece aberto e seu commit `57daf7b` foi reaplicado em branch isolada. Nenhum PR foi mesclado automaticamente.

## Entregáveis

- estado da arte unificado em prosa;
- peça HTML correspondente;
- índice consolidado;
- mapa integrado de evidências;
- quadro comparativo ampliado;
- agenda única de pesquisa;
- registro incremental de conferência R4;
- recibo desta execução.

## Inventário preservado

Foram preservados os 15 documentos do eixo Bamboo Ware/regulação, as cinco fichas R4 de biomateriais, os manifestos P2 e nanocelulose, o adendo EFSA/UE, os pareceres e selos existentes e o pacote de auditoria Sol R3 do PR #493. Todas as fichas continuam em `em-revisao-documental`; nenhuma aprovação foi promovida.

## Melhorias incorporadas nesta revisão terminal

A síntese agora explicita no Markdown os resultados do BfR, LGL Bayern e Liu com condições, unidades, denominadores e localizadores: cerca de um terço contra 15% no BfR e formaldeído até 60 vezes o limite; 3/20 no LGL, com 333/266/191 mg/kg contra 15 mg/kg; e, em Liu, 24 tigelas e 22 copos de 11 marcas, 35,90%/2,33%/0,00% acima de 0,2 mg/dm², com médias de 0,17/0,07/<0,01 mg/dm². O HTML foi harmonizado com a mesma densidade.

A prosa foi reescrita para conduzir o leitor da exploração comercial da imagem ambiental do bambu às possibilidades dos biomateriais celulósicos, à valorização de resíduos limpos, à responsabilidade sobre resíduos contaminados e à hipótese restrita de PU vegetal. Foram removidas da narrativa científica as referências operacionais a PRs, branches e procedimentos internos. A distinção entre evidência, interpretação e hipótese foi mantida sem repetir fórmulas em cada parágrafo.

O HTML foi regenerado no molde científico canônico R4, com abas acessíveis, navegação móvel rolável, impressão integral e tabela com `data-l` em todas as células. A custódia permanece reutilizada: abertura P2 17 arquivos/13 fontes; pacote privado 26 capturas; adendo +3, total histórico 29 capturas/18 fontes P2. Esses denominadores não foram confundidos com as 20 fichas.

## Limites

Não houve novo download, extração, custódia ou auditoria de fonte válida. Huang et al. (2024) e as demais fontes pendentes continuam candidatas. A auditoria independente deve cobrir somente os arquivos novos e os trechos alterados, verificando fidelidade e suficiência separadamente.

## Verificações desta rodada

- `python3 /private/tmp/validar_molde.py ...LEITURA_estado-da-arte-bambu-plastico-unificado-r1.html`: **PASS, 8/8**.
- Conferência pontual dos trechos alterados: Markdown/HTML, números BfR/LGL/Liu, links locais e `git diff --check`.
- Registro R4, 20 fichas, custódia, pareceres, referências, ressalvas e agenda foram preservados.
- A ressalva instrumental dos PRs #534 e #535 permanece nos instrumentos: registro não substitui auditoria independente, revisão humana ou homologação.

**STOP antes do merge, homologação e publicação final.**
