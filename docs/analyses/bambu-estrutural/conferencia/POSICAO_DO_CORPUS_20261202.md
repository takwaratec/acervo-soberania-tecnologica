---
tipo_documental: instrumento-de-pesquisa
titulo: "Posição do corpus bambu-estrutural: 86 fichas, 25 sinalizadas e 19 já conferidas — a auditoria completa está rodando"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
identificador: "posição do corpus — 2026-12-02"
declaracao_ia: "contagem e sinalização por script sobre o frontmatter; a auditoria de comprovação das 86 está em curso e este documento NÃO a antecipa"
---

# A posição, com os números de hoje

## O corpus tem 86 fichas

```
86 ....... fichas no corpus bambu-estrutural
 62 ....... núcleo anterior (as 23 originais + ampliações de rodadas passadas)
 15 ....... lote 2 (19 PDFs custodiados em 2026-12-01)
  9 ....... obras orientadas por Ghavami (2ª rodada)
```

**Sim, entraram todas:** as 16 do lote 2 estão fichadas (o lote custodiou 19 PDFs; duas eram integrais de ficha
que já existia e uma era memorial autoral — daí 16 fichas para 19 arquivos), e as 9 da rodada de Ghavami
estão fichadas com adendo de cauda. **Total: 86.**

Por tipo documental: 38 fichas acadêmicas, 31 científicas, 5 manuais técnicos, 4 documentos institucionais,
3 patentes, 2 normas, 2 periódicos e 1 material didático.

## O que ainda precisa de revisão — e o que é ruído

**Nenhuma ficha está homologada.** 85 das 86 estão em `em-revisao-documental`; uma está homologada
(ficha-heat-treatment-pdms-bamboo, rodada anterior). Isso não é detalhe de forma: quer dizer que **o corpus
inteiro está aberto**, e que a auditoria vai decidir o que fica.

### Sinalização preliminar de fora-de-tema: 25 fichas

Feita **por título e assunto**, antes da auditoria — portanto é sinalização, não veredito. O tema da gaveta
é bambu estrutural: propriedades mecânicas, vigas, colunas, ligações, painéis, laminados, normas de projeto,
tratamentos que alteram propriedades, durabilidade de material estrutural.

O que aparece fora:

| Classe | Exemplos | Para onde vai |
|---|---|---|
| Fitoremediação e química ambiental | Chen 2015 (cobre), Liu 2015 (chumbo) | bambu-materiais ou fora |
| Ecologia e silvicultura | fenologia, floração por satélite, fitossociologia, minijardim clonal, taboca | ecologia/silvicultura |
| Cadeia produtiva e mercado | Lima 2019, Louredo 2025 | cadeia/mercado |
| Combustão e energia | rocket stove CFD | fora do estrutural |
| Entomo/patologia | coleópteros, coleobrocas, Dinoderus | durabilidade (limite) |
| ACV | Araujo 2025 | ACV |
| Institucional (não é obra) | boletim INBAR, revista RBB, palestra Gauss | não conta como ficha de obra |
| Polpa e celulose | Santos 2023 | bambu-materiais |
| Química aplicada | microrreator Pandoli/Ghavami/Sá | bambu-materiais |
| Espécie errada | Laroque 2022 (pirolenhoso de **pinus**) | preservação (limite) |

**Nada foi eliminado ainda.** A eliminação depende da auditoria: se a fonte comprova a ficha mas o tema não é
estrutural, a ficha **muda de gaveta**; se a ficha não se comprova no original, **sai do corpus e não é
citada**. São decisões diferentes e a auditoria vai separá-las.

## O que já está conferido: 19 fichas

As 16 do lote 2 e as 9 de Ghavami passaram por verificação mecânica de literalidade — **não** por auditoria
independente:

- lote 2: 471 de 485 citações conferem contra a página citada (97,1%), nenhuma inventada;
- Ghavami: 477 de 521 (91,6%), com os resíduos explicados um a um (camada de texto quebrada, página de
  imagem, convenção de fólio) e dois verificados por leitura visual.

As **62 do núcleo anterior** não têm essa conferência. É o maior risco do corpus e é onde a auditoria deve
achar mais.

## A auditoria TECO está rodando

Pedida agora, sobre as 86, com o teste que você definiu:

1. **fonte existe em disco** e **sha256 confere** com o frontmatter;
2. **5 afirmações do §6 testadas contra a página citada** em cada ficha;
3. classificação por ficha: **PASS** · **REVISÃO** (40–80% comprovado) · **FAIL** (<40%, ou hash errado, ou
   fonte ausente) · **SEM-ORIGINAL** (obra não custodiada);
4. **checagem de tema** — o ruído que você apontou da última vez.

**Regra que vale para o resultado:** ficha cuja afirmação não se comprova no original **sai do corpus e não é
citada**. Não se reescreve para salvar.

## O painel

`conferencia/PAINEL_CORPUS.html` — as 86 fichas com slug, título, ano, tipo, origem e situação de auditoria,
filtrável. **Hoje todas aparecem como `sem-auditoria`, e o painel diz isso em destaque**; ele será regerado
com o resultado da TECO, e não afirma conformidade que não houve.
