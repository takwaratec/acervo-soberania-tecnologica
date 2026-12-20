---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Parecer Teco — v13 do estado da arte Soberania Social, rodada R17"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-20
---

VEREDITO: CORRIGIR_ANTES

V1 = OK — A abertura identifica o Almanakê Aquara e a Lei nº 12.484/2011; Darcy e Morin aparecem nas linhas 43 e 53. As fontes custodiadas sustentam os dados citados: [ficha da UnB](docs/analyses/soberania-social/ficha-unb-darcy-ribeiro-noticia.md), [cronologia biográfica](docs/analyses/soberania-social/biografias-dos-autores-fontes.md:28) e [notícia da Unicamp](docs/analyses/soberania-social/ficha-morin-unicamp-obito.md). A seção 9 do caderno 07 enumera os sete saberes como leitura autoral.

V2 = PROBLEMA — A linha 253 termina dizendo que o caminho indicado permite “conferir cada afirmação deste texto”. Isso promete rastreabilidade integral que a própria nota metodológica da linha 321 não estabelece: o corpus não é exaustivo, e as fontes variam. A correção anterior limitou a frase sobre fichas, mas essa garantia final ainda excede o que a lista de fichas prova.

V3 = OK — A regeneração com `gerar_html_estado_da_arte_soberania.py` produziu HTML idêntico (`cmp_exit=0`). O HTML publicado tem SHA-256 `6b495bc754febb2a0bedd8549c95ceee9226a6a8ad23f2674258ed50ce04da2b`; o Markdown tem `b6c71e0e7fd8cdc4560c6ceafa53ff7e89acb030f5c6fabc1011828da2e35e9c`. O índice, linha 21, aponta v13 como corrente e v12 como anterior, e ambas as versões estão presentes. A validação do gerador passou sem detectar recurso externo carregado.

V4 = OK — A bibliografia contém 53 entradas, numeradas até `[53]`; v12 existe. A v13 mantém a tese, a definição e a linhagem autoral e abre com a destinação para o informativo e a regulamentação da Lei do Bambu (linhas 21–29 e 247–253). Sem histórico Git, não consigo afirmar por comparação que nenhum item antigo da bibliografia foi alterado.

V5 = OK — Nas passagens novas examinadas (linhas 27, 29, 43, 53 e 247–253), não encontrei travessão novo. Os dois-pontos aparecem em títulos e na identificação da lei; não encontrei excesso que prejudique a leitura. A abertura explicita a posição do autor e identifica as obras e pessoas introduzidas.

## ACHADOS NOVOS

- **Bloqueia homologação:** [ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md](docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md:253), linha 253: “É o caminho que o leitor tem para conferir cada afirmação deste texto” promete que as pastas e as fichas listadas cobrem todas as afirmações. A linha 321 declara limites de seleção e exaustividade; a lista de fichas não demonstra cobertura integral. Remover a garantia de “cada afirmação” ou restringi-la ao que está documentado em cada ficha.

## NAO_CONSEGUI_CONFERIR

- Não comparei a bibliografia v13 com v12 nem verifiquei ausência de alterações nos 53 itens antigos: a cópia não tem histórico Git, conforme o limite informado.
- Não conferi a custódia externa no Drive nem os HTML originais guardados fora da cópia.

## LIMITE_ACEITO_POR_CORTESIA

- **LIMITE_ACEITO_POR_CORTESIA** — Aceitei a cronologia da Fundação Darcy Ribeiro, as páginas institucionais da UnB e a notícia da Unicamp conforme as fichas e capturas presentes nesta cópia; não reabri as páginas originais externas nem confirmei o Drive.