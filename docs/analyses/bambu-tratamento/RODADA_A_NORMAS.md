---
schema: ACERVO_INSTRUMENTO_R4
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio F. Resck
titulo: "Rodada A — as normas do tratamento: o que foi custodiado, o que foi fichado e o que ficou fora"
data_revisao: 2026-12-09
gaveta: bambu-tratamento
frente: BAMBU-TRATAMENTO
versao: 1
substitui_versao: "não substitui plano de gaveta; é relatório de execução de rodada"
---

# Rodada A — as normas do tratamento

## 1. O que a rodada se propôs

Dar **ficha própria** às normas que o estado da arte do tratamento químico do bambu cita. A regra que motivou a rodada: **fonte custodiada não é fonte citável, e citação de segunda mão não sustenta número de norma**. O texto citava CONAMA 357 e 420, NBR 10004 e 16143, Lei 10.357 e atos do Ibama sem ficha de origem.

## 2. O que foi custodiado

Tudo em `_privado/fontes-documentais/rodada_a_normas/`, com `MANIFESTO.json` contendo sha256, bytes e estado de extração de cada arquivo.

| Arquivo | Origem | Bytes | Extração |
|---|---|---|---|
| BR_CONAMA_357_2005_Qualidade_Aguas.pdf | custódia anterior (`ago_28_Boratos_Cobre`) | 205.937 | texto embutido íntegro |
| BR_CONAMA_430_2011_Efluentes.pdf | custódia anterior (`ago_28_Boratos_Cobre`) | 158.284 | texto embutido íntegro |
| BR_CONAMA_420_2009_Solo.pdf | baixado do Conama/MMA (`arquivo.download&id=601`) | 304.085 | corpo em texto; **Anexo II rasterizado, lido por OCR a 300 dpi** |
| Lei_10357_2001_fcfrp.pdf | reprodução do texto do Planalto (FCFRP/USP) | 188.952 | texto embutido íntegro |
| Decreto_4262_2002.htm | Planalto | 13.580 | html convertido |
| Ibama_registro_preservativos.html | gov.br | 304.661 | html convertido |
| Ibama_produtos_preservativos.html | gov.br | 291.146 | html convertido |
| govbr_autorizacao_importar.html | gov.br | 123.731 | html convertido |

## 3. As fichas escritas

Seis, em `docs/analyses/bambu-tratamento/fichas-normas/`. Cada uma declara **o que a norma mede, quando foi criada, para que serve e o que não resolve.**

1. `ficha-conama-357-2005-classificacao-aguas.md` — classificação de água por classe e padrão de lançamento. Números de boro, cobre, arsênio e cromo em água doce de classe 1 (p. 7) e classe 2 (p. 12), e tabela de lançamento (pp. 13 e 14).
2. `ficha-conama-420-2009-valores-solo.md` — a escada VRQ, prevenção e investigação. Anexo II com arsênio, cobre e cromo por cenário; boro sem valor de solo.
3. `ficha-conama-430-2011-lancamento-efluentes.md` — padrão de lançamento vigente, com a condição escrita de que o valor de boro **não se aplica a água salina**, e a separação cromo hexavalente e trivalente.
4. `ficha-lei-10357-2001-controle-produtos-quimicos.md` — controle de produto químico, competência da PF, e a correção de que esta lei **não é** o regime do preservante.
5. `ficha-decreto-4262-2002-regulamento-produtos-quimicos.md` — quem executa, nove artigos, nenhum número de dose.
6. `ficha-ibama-registro-preservativo-madeira.md` — registro obrigatório, definição de usina, relatório semestral com volume, produto e concentração.

## 4. O que a rodada ACHOU, e que muda o texto

**O texto citava a coluna de lançamento da 357, que está revogada.** A 430/2011 alterou e complementou a 357 e é a norma de descarga vigente. Citar "a CONAMA 357 fixa o limite de lançamento" fica incompleto sem dizer isso. A ficha da 357 registra o ponto e a da 430 corrige.

**O número de boro em água salina não existe.** A 430 dá 5,0 mg/L e escreve a condição: não se aplica a águas salinas (p. 4). Qualquer frase do tipo "o lixiviado de bambu excede o padrão de boro no mar" não tem norma aplicável.

**Boro não tem valor de solo na CONAMA 420.** O Anexo II traz boro apenas como 500 µg/L em água subterrânea. Para discutir solo contaminado por boro, esta norma não dá régua.

**O valor de cromo muda de grandeza entre as duas normas.** A 357 fixa cromo total (0,05 mg/L na classe 1); a 430 separa hexavalente (0,1 mg/L) e trivalente (1,0 mg/L). Comparar cromo total de um estudo com hexavalente da 430 é erro de grandeza.

**A Lei 10.357 não é o regime do preservante.** O preservante de madeira é registrado no Ibama sob a PI 292/1989, IN 5/1992 e PN 151/1997, na base da Lei 6.938/1981. A 10.357 é controle de produto químico precursor de droga, executado pela PF. As duas aparecem no mesmo certificado de registro, e a peça precisa separá-las.

**A definição de usina de preservação é industrial.** A tina de imersão artesanal não é usina pela definição do Ibama, e o relatório semestral não a alcança. É a primeira base documental para a pergunta do artesão sobre obrigação de registro.

## 5. O que a rodada NÃO entregou, nomeado

1. **NBR 10004** (classificação de resíduo sólido) — **RESOLVIDO na rodada B**: exemplar integral localizado em repositório público institucional, custodiado em `rodada_b_normas/` e fichado (`ficha-nbr-10004-2004-classificacao-residuos.md`). A pendência de aquisição está cancelada.
2. **NBR 16143** (preservação de madeiras, sistema de categorias de uso) — **TRATADA na rodada B por resumo público**, com natureza da fonte declarada: `ficha-nbr-16143-2024-categorias-de-uso.md`. A tabela de categorias permanece inacessível sem compra, e a ficha registra o limite.
3. **Portaria Interministerial 292/1989, IN Ibama 5/1992, Portaria Normativa Ibama 151/1997** — o conteúdo foi lido **por intermédio da página oficial do Ibama**, não do texto integral. Fichar o que elas fixam exige rodada própria.
4. **Lista de produtos químicos controlados do Ministério da Justiça** — não localizada nesta rodada.
5. **CONAMA 420, VRQ por estado** — a norma delega ao estado; nenhum VRQ estadual foi custodiado.

## 6. O que esta rodada autoriza a peça a dizer

Que existe norma federal para água e para solo, que as duas foram lidas na íntegra com página, e que **nenhuma delas fixa limite de lixiviado de bambu tratado**. Essa é a frase que a peça passa a poder escrever com lastro, e é a que faltava.
