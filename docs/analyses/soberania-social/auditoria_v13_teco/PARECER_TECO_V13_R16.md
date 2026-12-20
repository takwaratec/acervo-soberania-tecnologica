---
tipo_documental: instrumento-de-pesquisa
gaveta: soberania-social
frente: SOBERANIA-SOCIAL
estado_documental: em-revisao-documental
titulo: "Parecer Teco — v13 do estado da arte Soberania Social, rodada R16"
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
versao: 1
data_revisao: 2026-12-20
---

VEREDITO: CORRIGIR_ANTES

V1 = OK — A abertura nomeia Almanakê Aquara e a Lei nº 12.484/2011; Darcy é chamado de fundador com atribuição à UnB, e Morin aparece com pensamento complexo, sete saberes e morte em 29/05/2026. Evidências: v13.md, v13.md, v13.md.

V2 = PROBLEMA — As novas alegações factuais têm fontes locais ou estão marcadas como interpretação/leitura autoral, mas a abertura promete uma ficha para cada referência, promessa que as próprias fontes não sustentam. Evidências: v13.md e ficha-morin-unicamp-obito.md, que declara não haver ficha da obra *Os sete saberes necessários à educação do futuro*.

V3 = OK — Reexecutei o gerador com a v13: saída em `/tmp/saida_gerador_v13.html`, SHA-256 `ba1d6c2c1db68388203cee8da4f0b4b0b2c4ccaaee9b08bc72062a2809e13934`, idêntico ao HTML do pacote (`cmp` igual). O gerador valida ausência de recurso externo; o índice lista v13 corrente e v12 anterior em index.md.

V4 = OK — Bibliografias v12 e v13 são idênticas (53 itens); o índice ainda aponta para a v12. A abertura declara a destinação, e a tese e a distinção autoral/corpus permanecem no texto.

V5 = OK — Nos trechos novos não encontrei travessão; há dois-pontos pontuais, sem evidência de excesso. Darcy e Morin aparecem com qualificações, e o texto declara que autor e leitor não são especialistas (v13.md).

## ACHADOS NOVOS

- v13.md: “vai de cada referência à ficha da obra” sugere que toda obra referenciada possui ficha. Isso excede o registro disponível: a ficha local de Morin declara que não há ficha para *Os sete saberes necessários à educação do futuro* (ficha-morin-unicamp-obito.md). A seção posterior restringe corretamente a promessa às fichas de leitura integral disponíveis (v13.md); recomendo alinhar a frase da abertura a essa limitação.

## NAO_CONSEGUI_CONFERIR

- Não conferi custódia no Drive nem HTMLs originais em `_privado/`, conforme o corte do brief. Não há remoto nem histórico Git utilizável nesta cópia, então não verifiquei a relação com `main` ou PR.

## LIMITE_ACEITO_POR_CORTESIA

- Aceito sem confirmação independente as afirmações do brief sobre hashes conferidos das capturas originais, a proveniência externa das páginas e os resultados das rodadas anteriores, usando as fichas e capturas em texto presentes nesta cópia como base local.