---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Receipt — estado da arte unificado de bambu, plástico e biomateriais R2"
data_revisao: 2026-12-26
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA; revisão humana e auditoria independente incremental pendentes"
gaveta: bambu-plastico
frente: BAMBU-PLASTICO
---

# Receipt de execução R2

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

## Melhorias incorporadas

A síntese corrige a semântica de Bamboozling: 748 casos = 644 no mercado + 104 rejeitados na fronteira; 580 é subconjunto online dos 644. Recupera BfR, LGL, Liu e Comex, além de Bertolini, Zaia, Lopes e Napolitano com os localizadores das fichas. O quadro agora explicita migração/liberação, toxicidade, envelhecimento, regulação e fim de vida e separa CCB, CCA, bambu sem preservante declarado e a hipótese bambu preservado + PU vegetal. A RDC 56 fica reconciliada com a nota Teco em p. 13/p. 18. O índice traz links diretos para 15 fichas do eixo Bamboo Ware/regulação e cinco de biomateriais.

O HTML foi regenerado no molde científico canônico R4, com abas acessíveis, navegação móvel rolável, impressão integral e tabela com `data-l` em todas as células. A custódia permanece reutilizada: abertura P2 17 arquivos/13 fontes; pacote privado 26 capturas; adendo +3, total histórico 29 capturas/18 fontes P2. Esses denominadores não foram confundidos com as 20 fichas.

## Limites

Não houve novo download, extração, custódia ou auditoria de fonte válida. Huang et al. (2024) e as demais fontes pendentes continuam candidatas. A auditoria independente deve cobrir somente os arquivos novos e os trechos alterados, verificando fidelidade e suficiência separadamente.

## Verificações desta rodada

- `python3 /private/tmp/validar_molde.py ...LEITURA_estado-da-arte-bambu-plastico-unificado-r1.html`: **PASS, 8/8**.
- Registro R4 ampliado com 14 unidades incrementais, localizadores e veredictos documentais ou limitados.
- A ressalva instrumental dos PRs #534 e #535 foi preservada: registro não substitui auditoria independente, revisão humana ou homologação.

**STOP antes do merge, homologação e publicação final.**
