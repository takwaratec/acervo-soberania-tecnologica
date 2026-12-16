---
schema: ACERVO_ACATAMENTO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Acatamento da rodada R14 — Teco sobre 127d95ae: a citação [57] apontava para decreto, não para o relatório de 2010"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
alvo_auditado: "127d95ae7c7ce5f9c3372a86480fcf67263b5c1d"
veredito_do_auditor: REPROVADO
pontos_abertos_declarados: 3
data: 2026-12-16
---

# Acatamento — Teco R14 (leitura pública, seção 1.1)

## O que o parecer disse

Veredito **REPROVADO**. Três dos oito itens abertos, todos pelo mesmo motivo de fundo:

- **A5 (aberto).** O corpo cita `{{[57], p. 13}}` e `{{[57], p. 11}}` para o relatório do prêmio Aga Khan (2010), mas a
  entrada `[57]` da bibliografia é o **Decreto nº 4.262/2002**. A referência nova que a PR #307 anunciava — Shim,
  *2010 On Site Review Report* — **não entrou no arquivo**: o commit trocou só a prosa da 1.1.
- **A3 (aberto).** A credencial de Liese aparecia junto a `{{[4], p. 3}}`, sem que a página 3 a sustente.
- **A8 (aberto).** O leitor não tinha como conferir as páginas citadas: a ficha da Aga Khan não registrava fólio, e
  `[57]` levava ao decreto.
- **A1 (parcial).** `lotes` no Apêndice C, termo que o BRIEF listava como proibido.

**Acatado integralmente.** O defeito é real e é meu: a entrada de referência foi escrita na mensagem do commit e não
no arquivo.

## O que mudou nesta correção

1. **A referência [10] (Shim, 2010) entrou, com localização.** A bibliografia passou a ter 58 entradas, renumeradas
   pela ordem da primeira citação (o que exige a regra que o próprio cabeçalho da lista declara): o antigo `[57]`
   (Decreto 4.262/2002, que não era citado em lugar nenhum) saiu, e as entradas de 10 a 56 subiram para 12 a 58. O
   decreto continua dentro da entrada [56], onde sempre esteve.
2. **A citação de Shim virou conferível:** `fólio 13` (página 14 do PDF) para o banho de borax; `fólio 11` (página
   12 do PDF) para o ciclo de 20 anos. A ficha `aga-khan-2010-green-school-manutencao.md` (gaveta `boro`) recebeu
   os literais transcritos com fólio, e a linha "Páginas" passou a declarar 32 no corpo e 83 no PDF.
3. **A captura do Arc ganhou entrada [11]** (Archello, 2023), com o limite declarado: registro de obra e de
   divulgação, não medição. A prosa dizia "(Archello, 2023)" e a bibliografia não trazia a obra.
4. **A credencial de Liese virou dependente de página que a sustenta:** a ficha de Liese 1986 passou a transcrever
   `"Walter Liese (Chair for Wood Biology, Hamburg University, Germany)"` (PDF p. 1), e a leitura cita `{{[4], p. 1}}`
   para a cátedra, mantendo `{{[4], p. 3}}` para a conferência e a anatomia.
5. **`lote` saiu da edição de leitura** (10 ocorrências, todas como "lote de IPBC" ou "lote brasileiro"), trocado
   por "embalagem", "produto" ou "quem fornece o IPBC"; o arquivo auditado não mudou.

## O que continua aberto, e por quê

- **A8 em parte:** o relatório Aga Khan não acompanha o pacote externo (é PDF de terceiro) e a localização exata da
  ficha no pacote é o fólio; o leitor é remetido à bibliografia, não ao arquivo.
- **A3 em parte:** os fatos biográficos de Liese (a especialidade, a cátedra) agora têm a p. 1 com o literal; a frase
  "a autoridade que estrutura a preservação de bambu como campo de pesquisa" segue como apreciação, sem página.
- **O limite de fechamento:** a leitura continua com `mede_voz` apenas em `pagina_pdf` (número declarado fora de
  nº de página).

## Estado

`em-revisao-documental`, `homologacao_automatica: false`. Não homologa, não autoriza merge.
