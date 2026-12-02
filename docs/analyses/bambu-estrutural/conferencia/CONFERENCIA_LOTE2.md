---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Conferência do lote 2: 16 fichas, 281 achados ancorados e o que a verificação mecânica achou e não achou"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
lote: "bambu-estrutural-lote2-20261201"
fichas: 16
achados: 281
declaracao_ia: "fichas escritas por agentes de IA sob template; conferência de literalidade e de custódia por script; nenhuma ficha foi certificada por auditor independente"
---

# O que foi entregue, e o que foi medido nele

## Volumes

```
16 fichas novas ......................... 19 PDFs custodiados
281 achados no §6 ...................... cada um com página
1.148 páginas de original .............. lidas integralmente
502+ citações de página ................ conferidas por script
núcleo potencial ....................... 23 + 16 = 39
```

Por ficha: 8 (Longuinho) a 28 (Moreira/UFMG). Média, 17,6 achados por obra.

## A conferência mecânica, e o que ela vale

| O que foi testado | Como | Resultado |
|---|---|---|
| Frontmatter | `validate_frontmatter.py` do repositório | **16/16 válidos, 0 erros** |
| Custódia | sha256 do frontmatter contra o manifesto do lote | **18/18 batem** (16 novas + as 2 integrais) |
| Estrutura | 10 seções do template presentes | **16/16** |
| Literalidade | cada citação entre aspas contra o texto da página citada (faixas incluídas) | **471 conferem de 485 = 97,1%** |

As 14 que não fecharam automaticamente foram examinadas uma a uma, e nenhuma é citação inventada:

- **histerese do OCR** (Hidalgo 1981, 2 casos) — a citação preserva a hifenização do scan (`ma-yores`,
  `efecti-vO`), como a ficha declara que faria;
- **páginas só de imagem** (Botero, 2 casos) — o Anexo 2 é catálogo fotográfico sem texto extraível; a ficha
  declara "conferidos visualmente" e eu **conferi de fato**, renderizando as páginas 34 e 45;
- **elipse marcada** (Kaminski, Braskem, 3 casos) — a citação usa `…` para omitir trecho entre páginas;
- **citação de outra obra** (Lao, 1 caso) — a frase é de Hong et al. 2019, ficha 30, e a ficha diz isso;
- **nomes de referência bibliográfica** (Kaminski, TOTEM, 3 casos) — não são afirmações da fonte;
- **ano confundido com página** (Lao, 2 casos) — `(2017)` e `(2015)` na lista de referências.

## O que a conferência corrigiu

1. **Botero, p. 45** — a ficha transcrevia "1HP + 1/2HP"; a página traz **"1HP + 1/2HP x2"**. Corrigido, com
   conferência visual da página.
2. **Seis slugs não casavam com o ano do front matter** — renomeados com mapa e sha antes/depois em
   `RENOMEACAO_LOTE2.json`: Botero 2004→**2006**, INBAR 2021→**2025**, NEC 2017→**2016**, Sánchez
   Vivas→**2019**, Longuinho→**2006**, TOTEM→**2001**.
3. **Contagem errada que eu publiquei** — o documento de destino dizia 15 fichas novas e somava quatro
   itens fora da conta. O certo é **16 novas para 19 PDFs** (2 integrais + 1 memorial autoral = 3 fora).
   Corrigido no documento, com nota declarando a correção.

## Os anos que o nome do arquivo não sabia

Quatro dos anos do nome do arquivo estavam errados, e cada um foi decidido pelo documento:

- **Botero**: o "2004" do arquivo é código de projeto (ALA/2004/16705); o contrato é de novembro de 2005 e
  as capacitações de dezembro/2005 e março/2006 (p. 10) → **2006**.
- **NEC-SE-GUADÚA**: Acuerdo Ministerial 033-16, de 26 de agosto (p. 7) → **2016**.
- **Manual INBAR/ISTRUCTE**: "First published (version 1.0) November 2025" → **2025**, embora implemente a
  ISO 22156:**2021**.
- **Longuinho**: o arquivo diz 2020; o documento é de setembro de **2006** — e é byte-idêntico ao relatório
  PIBIC/2006 da PUC-Rio (mesmo sha256).

## O que esta conferência NÃO prova

- **Não é auditoria independente.** Quem escreveu as fichas foi um agente; quem conferiu a literalidade fui
  eu, por script. A regra do acervo continua valendo: quem produziu não certifica.
- **Literalidade não é interpretação.** Provei que a frase citada existe na página citada. Não provei que a
  leitura que a ficha faz dela é a melhor leitura — isso exige auditor que leia a obra.
- **281 achados não são 281 dados novos.** Há sobreposição temática entre obras (conexões aparecem em cinco
  fichas; densidade em quase todas) e há achados que são ausência ("não informa umidade"), não número.
- **Quatro das 16 não medem**: Hidalgo 1981, Botero 2006, manual INBAR 2025 e Bambus 2002 prescrevem;
  NEC-2016 é norma; TOTEM é difusão; a patente descreve sem validar. Elas sustentam regra, não resistência.

## Próximo passo, e ele não é opcional

O estado da arte continua escrito sobre **23** obras. Com **39**, os pesos mudam: as seções de lacuna podem
deixar de valer, a frase mais forte (5 × 15 MPa) ganha uma terceira norma para comparar, e a Colômbia deixa
de ser uma obra e passa a cinco. Reescrever antes de a auditoria independente passar pelas 16 seria
reescrever duas vezes.
