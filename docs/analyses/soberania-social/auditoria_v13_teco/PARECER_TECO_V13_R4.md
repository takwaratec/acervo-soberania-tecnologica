---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Parecer Teco — v13 do estado da arte Soberania Social, rodada R4"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-20
---

VEREDITO: CORRIGIR_ANTES

V1 = PROBLEMA — A abertura declara a destinação ao Almanakê Aquara e à regulamentação da Lei nº 12.484/2011, e identifica Darcy como fundador (v13.md:27, 43, 249). Porém, Morin aparece como “n. 1921”, sem a morte em 29/05/2026 pedida no brief (v13.md:53). A data e a idade foram confirmadas fora da cópia por fontes institucionais [PUCRS](https://portal.pucrs.br/noticias/pesquisa/morre-aos-104-anos-edgar-morin-pensador-da-complexidade-e-doutor-honoris-causa-da-pucrs/) e [Grande Chancellerie de la Légion d’honneur](https://archives.legiondhonneur.fr/decouvrir-apprendre/les-dossiers-de-la-grande-chancellerie/portraits-historiques-de-decores/edgar-morin).

V2 = PROBLEMA — As passagens novas citam o Almanakê como declaração do autor, enumeram os sete saberes e atribuem Morin como inspirador (v13.md:27, 53). Mas a atribuição “pelo presidente Juscelino Kubitschek” (v13.md:43) não está sustentada pela linha da cronologia custodiada, que registra apenas “1959: encarregado de planejar a Universidade de Brasília” e “1961: primeiro reitor” (biografias-dos-autores-fontes.md:28). A bibliografia permanece numerada até 53, sem entrada nova para Morin (v13.md:336–429).

V3 = OK — SHA-256 do Markdown, HTML e ZIP coincide com os valores fornecidos. O gerador produziu em `/tmp/teco-v13-generated.html` um HTML idêntico ao publicado, confirmado por SHA-256 e `cmp`; o HTML contém apenas CSS embutido, sem recursos externos (v13.html:1–2, 232; gerador). O índice aponta v13 como corrente e v12 como anterior (index.md:21–22).

V4 = OK — A comparação v12/v13 mostra que a bibliografia não foi alterada e o arquivo v12 continua presente. A v13 abre com a destinação, e mantém a tese, a definição, a linhagem e a distinção entre corpus e interpretação autoral (v13.md:21, 27, 257–260; diff v12→v13). O ZIP contém o HTML esperado e passou na integridade do arquivo.

V5 = OK — As passagens novas não acrescentam travessão; os dois-pontos aparecem pontualmente nas explicações da abertura e da seção nova (v13.md:27, 29, 249). A abertura qualifica autores por profissão/campo e declara que leitor e autor não são especialistas (v13.md:33, 43, 53).

## ACHADOS NOVOS

- `docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md:43` — “pelo presidente Juscelino Kubitschek” não tem lastro na linha de evidência custodiada citada em `biografias-dos-autores-fontes.md:28`, que só registra o encargo de planejar a UnB em 1959 e o primeiro reitorado em 1961.
- `docs/analyses/soberania-social/ESTADO_DA_ARTE_SOBERANIA_SOCIAL_V13.md:53` — Morin é apresentado como nascido em 1921, mas sem registrar que morreu em 29/05/2026, aos 104 anos, conforme pedido.

## NAO_CONSEGUI_CONFERIR

- Não consegui validar, dentro da cópia, a atribuição da incumbência a Juscelino Kubitschek: a fonte custodiada disponível não nomeia quem a encarregou.
- Não confirmei custódia no Drive nem histórico remoto; a cópia não tem remoto, conforme limite declarado.

## LIMITE_ACEITO_POR_CORTESIA

- **LIMITE_ACEITO_POR_CORTESIA** — Aceitei a cronologia da Fundação Darcy Ribeiro como lastro local para os marcos de 1959 e 1961 e para a menção ao campus com seu nome; não reavaliei custódia externa nem histórico, conforme escopo.
- **LIMITE_ACEITO_POR_CORTESIA** — Aceitei a enumeração dos sete saberes conforme o caderno 07 citado em v13.md:53; não auditei a fonte primária de *Os sete saberes necessários à educação do futuro*.