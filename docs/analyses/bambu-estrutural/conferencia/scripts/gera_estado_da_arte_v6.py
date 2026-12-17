# -*- coding: utf-8 -*-
"""Gera ESTADO_DA_ARTE_ESTRUTURAL_V6.md: a v5 reescrita com o lote Advances (48 fichas).

Entradas: ESTADO_DA_ARTE_ESTRUTURAL_V5.md (preservada), conferencia/LOTE_BAMBUSCIENCE_20261217.json,
as 48 fichas da coleção (front matter) e os fragmentos de prosa v6_secoes.py, v6_frag2.py, v6_frag3.py.
Saída: ESTADO_DA_ARTE_ESTRUTURAL_V6.md

Uso: python3 conferencia/scripts/gera_estado_da_arte_v6.py
"""
import json, pathlib, re, unicodedata, importlib.util

HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent.parent
V5 = (BASE / "ESTADO_DA_ARTE_ESTRUTURAL_V5.md").read_text(encoding="utf-8")
LOTE = json.loads((BASE / "conferencia/LOTE_BAMBUSCIENCE_20261217.json").read_text(encoding="utf-8"))
SAIDA = BASE / "ESTADO_DA_ARTE_ESTRUTURAL_V6.md"


def _mod(nome):
    spec = importlib.util.spec_from_file_location(nome, HERE / (nome + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


frag = {k: (k + "\n" + v.strip("\n")) for k, v in _mod("v6_secoes").SECOES.items()}


def _ficha(slug):
    t = (BASE / (slug + ".md")).read_text(encoding="utf-8")
    fm = t.split("---\n")[1]
    m = re.search(r"^autores:\n((?:  - .*\n)+)", fm, re.M)
    autos = [x.strip()[2:].strip() for x in m.group(1).splitlines()] if m else []
    ano = re.search(r"^ano:\s*(\d+)", fm, re.M)
    tit = re.search(r'^titulo_original:\s*"(.*)"\s*$', fm, re.M)
    doi = re.search(r"^doi:\s*(\S+)", fm, re.M)
    return {"slug": slug, "autores": autos, "ano": ano.group(1) if ano else "",
            "titulo": tit.group(1) if tit else "", "doi": doi.group(1).strip('"') if doi else ""}


RAW = [_ficha(e["slug"]) for e in LOTE["entradas"]]
FINAL = {e["slug"]: e["auditoria_teco_estado_final"] for e in LOTE["entradas"]}

def troca(t, old, new, n=1):
    assert t.count(old) == n, (old[:60], t.count(old))
    return t.replace(old, new)

# --- 1. front matter
fm_old = V5[:V5.find("\n---\n", 4) + 5]
fm_new = """---
tipo_documental: estado-da-arte
titulo: "Construir com bambu: o que este corpus mede, e o que ainda não mede"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-17
versao: 6
versao_anterior: 5
responsavel_curadoria: Fabio Takwara
escopo: "100 fichas citadas na bibliografia (52 da v5 + 48 da coleção Advances in Bamboo Science) mais 2 obras externas não custodiadas"
fichas_no_eixo: 128
fontes_ancoradas: 100
referencias: 102
fidelidade_fontes: "100 das 100 com marca de conferência (52 da v5: 33 PASS, 17 REVISAO, 2 área vizinha; 48 Advances: 42 FIEL, 6 FIEL_COM_RESSALVA) · 2 externas não custodiadas"
corpus_auditado: "88 fichas (TECO 2026-12-02, R0 e R1) + 48 fichas Advances (Teco 2026-12-17, 4 rodadas: 42 FIEL, 6 FIEL_COM_RESSALVA, 0 DIVERGE); ver conferencia/AUDITORIA_TECO_APLICADA_20261202.md e conferencia/AUDITORIA_TECO_BAMBUSCIENCE_20261217/ADJUDICACAO_E_ESTADO_FINAL.md"
origem_lote: "coleção Advances in Bamboo Science (Elsevier), 254 artigos, 10 volumes; 54 classificados como estrutura; 5 duplicidades (3 na gaveta, 2 em tratamento); 48 fichados em 2026-12-17 (conferencia/LOTE_BAMBUSCIENCE_20261217.json)"
publico: "estudantes de engenharia e arquitetura iniciando em estruturas; leitor técnico não especialista"
estrutura: "Parte I em prosa (sem tabelas) · Parte II glossário técnico · Parte III bibliografia ABNT NBR 6023"
declaracao_ia: "produção assistida por inteligência artificial; cada afirmação foi ancorada em ficha e página, e a âncora foi testada contra o PDF por script"
---
"""
assert V5.startswith(fm_old)
t = fm_new + V5[len(fm_old):]

# --- 2. nota de leitura: contagem e marcas
t = troca(t,
"> não é enfeite: **17 das 52 obras estão em revisão de ficha**, e cada uma traz, na Parte III,\n> o que exatamente está em dúvida.",
"> não é enfeite: **dezessete das 52 obras da v5 estão em revisão de ficha**, e das 48 novas, 42 passaram sem ressalva\n> e 6 com ressalva anotada, com o que exatamente está em dúvida em cada uma.")
t = troca(t,
"> duas versões aparecem lado a lado, porque esconder a divergência seria mentir sobre a qualidade da prova.",
"> duas versões aparecem lado a lado, porque esconder a divergência seria mentir sobre a qualidade da prova.\n>\n> **Esta é a versão 6.** A v5 (2026-12-02, 52 fichas) está preservada no histórico; a v6 soma o lote Advances\n> (48 fichas) e mantém o corpo anterior na íntegra fora das seções que o lote mudou — o que mudou está declarado em\n> cada uma («o lote novo», «o que o lote não fecha»).")

# --- 3. contagem "52 obras" em frases de escopo: mantém 52 onde é do corpo v5, mas "este corpus" agora tem 100.
# Onde a frase diz "este corpus" e dava 52 como total do corpus, atualiza para 100.
t = troca(t,
"**O corpus não mede a degradação alcalina no bambu.** Este é o mecanismo que a literatura nomeia e o corpus não\nmede.",
"**O corpus não mede a degradação alcalina no bambu.** Este é o mecanismo que a literatura nomeia e o corpus não\nmede (nem a v5, nem as 48 obras novas).")
t = troca(t, "E nenhuma das 52 obras deste corpus mede a perda de resistência",
             "E nenhuma das 100 obras deste corpus mede a perda de resistência")
t = troca(t, "É hipótese, não resultado: nenhuma das 52 obras mediu o sistema inteiro",
             "É hipótese, não resultado: nenhuma das 100 obras mediu o sistema inteiro")

# --- 4. inserir seções novas em lugares declarados
# a) logo após a nota de leitura (antes de "# PARTE I"): seção "Como o lote novo foi lido"
marca = "# PARTE I. O que estas obras dizem sobre construir com bambu\n"
assert t.count(marca) == 1
t = t.replace(marca, frag["## Como o lote novo foi lido"] + "\n\n" + marca)

# b) colmo: após seção "O colmo: um tubo que já chega pronto", antes de "## O nó"
marca = "\n## O nó: o anel que decide dois resultados opostos\n"
assert t.count(marca) == 1
t = t.replace(marca, "\n" + frag["## O colmo: geometria, maturidade e fração de fibra"] + "\n\n" + frag["## O que o lote novo acrescenta sobre o colmo como elemento"] + "\n" + marca)

# c) laminado: antes de "## A lâmina decide mais que a espécie"
marca = "\n## A lâmina decide mais que a espécie\n"
assert t.count(marca) == 1
t = t.replace(marca, "\n" + frag["## Laminado, silfato e scrimber: o que o lote novo mede"] + "\n" + marca)




# d) concreto armado e revisões: após "## O que o compósito promete e não entrega", antes de "## A indústria que existe"
marca = "\n## A indústria que existe e a que se anuncia\n"
assert t.count(marca) == 1
t = t.replace(marca, "\n" + frag["## Concreto armado com bambu: o que o lote novo mede"] + "\n\n" +
              frag["## Revisões, revisão de escopo e trabalhos de borda"] + "\n" + marca)

# e) sísmico e dinâmico: após "## O desempenho sísmico: o teste final, ensaiado uma vez", antes de "## O que estas obras juntas revelam"
marca = "\n## O que estas obras juntas revelam\n"
assert t.count(marca) == 1
t = t.replace(marca, "\n" + frag["## Sísmico e dinâmico: o que o lote novo abre"] + "\n" + marca)

# f) indústria/obra/durabilidade + norma: antes de "## O que estas obras juntas revelam" (após sísmico)
marca = "\n## O que estas obras juntas revelam\n"
assert t.count(marca) == 1
t = t.replace(marca, "\n" + frag["## Indústria, processo e obra construída: o que o lote novo mede"] + "\n\n" +
              frag["## A base normativa e o que o lote novo acrescenta"] + "\n" + marca)

# g) "o que o lote novo não fecha": antes de "## O que fazer com isso"
marca = "\n## O que fazer com isso\n"
assert t.count(marca) == 1
t = t.replace(marca, "\n" + frag["## O que o lote novo não fecha"] + "\n" + marca)

# h) aritmética de entrada: no fim da Parte I, antes de "# PARTE II"
marca = "\n# PARTE II. Glossário técnico\n"
assert t.count(marca) == 1
t = t.replace(marca, "\n" + frag["## Aritmética de entrada do lote novo"] + "\n" + marca)

# --- 5. glosário: acrescentar 6 verbetes ao fim (grupo H)
marca = "\n# PARTE III. Bibliografia (ABNT NBR 6023:2018)\n"
assert t.count(marca) == 1
gloss = """
## I. Termos que o lote novo traz

**Scrimber (painel reconstituído).** Painel feito de feixes de fibra de bambu amolecidos e prensados com resina, em
vez de lâminas. Unidade: MPa (resistência), g/cm³ (densidade). Neste corpus: densidade de 0,78 a 1,00 g/cm³ e MOR de
49,19 a 113,15 N/mm² conforme a pressão de prensagem `dhyani-2025-paineis-reconstituidos-scrimbers` (p. 4–5).

**Coluna excêntrica.** Coluna em que a carga não passa pelo centro da seção; o efeito é somado à esbeltez. Neste
corpus: capacidade de 35,04 kN (50 × 50 × 300 mm) a 4,06 kN (25 × 25 × 600 mm)
`manggapis-2026-esbeltez-excentricidade-colunas-lbl` (p. 10).

**Frequência modal.** Frequência natural de vibração da estrutura em cada modo (o primeiro é o fundamental).
Unidade: Hz, ou período em segundos. Neste corpus: o modelo equivalente da norma erra **55,30 %** no primeiro modo
de um cantilever afunilado `fabiani-2026-geometria-afunilada-frequencias-modais` (p. 6).

**Flexão perpendicular à fibra.** Flexão que atravessa as fibras (o que acontece no apoio de uma viga sobre outra),
e não ao longo delas. Neste corpus: o nó é **2,6 vezes** mais resistente que o entrenó nesse modo
`hindman-2024-flexao-perpendicular-fibra-tre-gai` (p. 6).

**Coluna composta scrimber.** Coluna de seção maciça de scrimber, o produto de feixes prensados; a revisão do corpus
mostra que o cisalhamento é o modo de falha dominante e que a resistência cai em corpo maior
`goonewardena-2024-colunas-scrimber-compressao` (p. 3).

**Maturidade anatômica do colmo.** Critério histológico (células dos feixes vasculares completamente preenchidas
por fibras) para saber se o colmo colhido está maduro. Neste corpus: **60 %** das amostras examinadas eram de
colmos imaturos `cerron-oyague-2025-anatomia-colmo-dendrocalamus-madurez` (p. 5).
"""
t = t.replace(marca, gloss + marca)


# --- blocos complementares (frag2) — inseridos nos lugares temáticos
import importlib.util as _iu
_spec = _iu.spec_from_file_location("frag2", str(HERE / "v6_frag2.py"))
_f2 = _iu.module_from_spec(_spec); _spec.loader.exec_module(_f2)

def _ins(anchor, block, before=True):
    global t
    assert t.count(anchor) == 1, (anchor[:50], t.count(anchor))
    t = t.replace(anchor, (block + "\n" + anchor) if before else (anchor + "\n" + block))

_ins("\n## O nó: o anel que decide dois resultados opostos\n", _f2.SECTION_A)
_ins("\n## O gargalo: a conexão\n", _f2.SECTION_B)
_ins("\n## O que o compósito promete e não entrega\n", _f2.SECTION_C)
_ins("\n## O que a obra construída revela que o laboratório não revela\n", _f2.SECTION_D)
_ins("\n## O que o lote novo não fecha\n", _f2.SECTION_E)
_ins("\n## O que o lote novo não fecha\n", _f2.SECTION_F)


import importlib.util as _iu3
_spec3 = _iu3.spec_from_file_location("frag3", str(HERE / "v6_frag3.py"))
_f3 = _iu3.module_from_spec(_spec3); _spec3.loader.exec_module(_f3)
_ins("\n## Concreto armado com bambu: o que o lote novo mede\n", _f3.SECTION_G)


t = troca(t, "é o que nenhuma das 52 obras mediu, e há motivo para desconfiar",
             "é o que nenhuma das 102 obras mediu, e há motivo para desconfiar")
t = troca(t, "e todas foram procuradas nas 52 fichas citadas",
             "e todas foram procuradas nas 102 fichas citadas")
t = troca(t, "e nenhuma das 52 obras deste corpus a realiza.",
             "e nenhuma das 102 obras deste corpus a realiza.")

# --- 6. bibliografia: ampliar
bib_start = t.find("## Referências\n")
bib_end = t.find("## Lacunas de referência declaradas\n")
assert bib_start > 0 and bib_end > bib_start
bib_atual = t[bib_start:bib_end]
blocos = [b for b in re.split(r"\n\s*\n", bib_atual) if b.strip() and not b.startswith("##")]
assert len(blocos) == 54, len(blocos)

# nota de abertura da bibliografia: atualizar contagem
nota_old = "> **Como ler esta lista.** Cinquenta e quatro entradas, em ordem alfabética pelo primeiro elemento (autor pessoal"
assert t.count(nota_old) == 1
t = t.replace(nota_old, "> **Como ler esta lista.** 102 entradas (54 da v5 e 48 novas da coleção Advances), em ordem alfabética pelo primeiro elemento (autor pessoal")
t = t.replace("> `PASS`: a ficha se comprovou no original; `REVISAO`: a fonte confere, mas uma afirmação específica precisa de\n> ajuste; `ÁREA VIZINHA`: a obra é de área próxima e só sustenta o que este texto declara expressamente.",
              "> `PASS`: a ficha se comprovou no original; `REVISAO`: a fonte confere, mas uma afirmação específica precisa de\n> ajuste; `ÁREA VIZINHA`: a obra é de área próxima e só sustenta o que este texto declara expressamente; e, para as\n> 48 entradas novas: `PASS · auditoria Teco r1–r4` (FIEL) ou `PASS · auditoria Teco r1–r4, com ressalva`\n> (FIEL_COM_RESSALVA).")

# entradas novas ABNT
def abnt_nova(r):
    autos = r["autores"]
    nomes = []
    for a in autos[:3]:
        nomes.append(a.upper())
    if len(autos) > 3:
        nomes.append("et al.")
    res = FID.get(r["slug"], "PASS")
    marca = "[PASS · auditoria Teco r1–r4]" if res == "FIEL" else "[PASS · auditoria Teco r1–r4, com ressalva]"
    return f"{'; '.join(nomes)}. **{r['titulo']}**. {r['ano']}. *Advances in Bamboo Science*. DOI {r['doi']}. {marca}"

FID = FINAL
novas_ents = [abnt_nova(r) for r in RAW]
assert len(novas_ents) == 48

# sort: alphabetically by first element, ASCII-normalized
def key(e):
    s = unicodedata.normalize("NFD", e)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.upper()

todas = blocos + novas_ents
assert len(todas) == 102
todas.sort(key=key)

novo_bib = "## Referências\n\n" + "\n\n".join(todas) + "\n\n"
# limpa bloco duplicado/quebrado que o sort residual deixou ("rame Structure...")
novo_bib = re.sub(r"\n\nrame [^\n]*\n", "\n", novo_bib)
assert "rame Structure" in novo_bib or "rame Structure" not in t
t = t[:bib_start] + novo_bib + t[bib_end:]

# --- 7. checagens e gravação
assert len(t.split("## Referências\n")[1].split("## Lacunas de referência")[0].split("\n\n")) > 100
for s in ["## O colmo: geometria, maturidade e fração de fibra", "## O que o lote novo não fecha", "## I. Termos que o lote novo traz"]:
    assert s in t, s

# --- correções de fecho (aplicadas depois da montagem; ver registro da v6)
t = t.replace("são lacunas reais de conferência: ## Referências",
              "são lacunas reais de conferência: o exemplar custodiado não traz, na\n"
              "> primeira página, o dado que falta. Estão listadas ao fim e precisam ser fechadas antes de qualquer publicação\n"
              "> fora do acervo.\n\n## Referências")
t = re.sub(r"\n\ncture\. \*\*Key Engineering Materials\*\*[^\n]*\n", "\n", t)
t = t.replace("nenhuma das 48 obras novas ensaia", "nenhuma das obras novas ensaia")
t = t.replace("**Sobre as lacunas.** Cinco entradas trazem campos incompletos",
              "**Sobre as lacunas.** Há cinco entradas com campos incompletos")
t = t.replace("**Cinco entradas com dado incompleto no exemplar custodiado**",
              "**Há cinco entradas com dado incompleto no exemplar custodiado**")
t = t.replace("Duas entradas,\n> Zhu & Lv (2012)", "Duas delas,\n> Zhu & Lv (2012)")
t = t.replace(
"**O corpus não mede transferência entre espécies.** Quase toda medição mecânica é de uma espécie por estudo, e a obra\n"
"mais citável do corpus ensaia **dois colmos por espécie**, limitação que o próprio autor registra\n"
"`scharfenberg-2024-flexao-tres-especies-brasil` (p. 7), e com dois colmos não se estima variação.",
"**O corpus mede comparações pontuais entre espécies, não transferência entre elas.** Duas obras do lote novo\n"
"comparam espécies (no mesmo sítio, `rivera-segura-2024-dendrocalamus-vs-guadua-costa-rica`; em vigas de lamelas,\n"
"`vasconcelos-2026-vigas-lamelas-bambu`), mas quase toda medição mecânica é de uma espécie por estudo, e a obra mais\n"
"citável do corpus ensaia **dois colmos por espécie**, limitação que o próprio autor registra\n"
"`scharfenberg-2024-flexao-tres-especies-brasil` (p. 7), e com dois colmos não se estima variação. O que não existe é\n"
"a validação de que o valor medido numa espécie ou num sítio transfere para outra: os dois trabalhos medem diferenças,\n"
"não equivalência.")
assert t.count("**O corpus mede comparações pontuais entre espécies") == 1

t = t.replace(
"O que falta\nnão é equipamento: é **modelo de bambu em escala real para pôr em cima dele**.",
"O que falta, **dentro deste corpus**, não é equipamento: é **modelo de bambu em escala real para pôr em cima dele** —\n"
"e, segundo o resumo da busca externa logo abaixo, ao menos um sistema em escala real já foi ensaiado fora do\n"
"corpus (VENGALA; RAO, 2020, pelo resumo), ainda sem leitura integral da fonte.")
assert t.count("**dentro deste corpus**") == 1

t = t.replace("com a marcação de fidelidade de cada obra, e a marcação",
              "com uma marca que diz o que foi conferido em cada obra, e a marca")
assert "com a marcação de fidelidade" not in t
t = t.replace("a **marca de fidelidade**:", "a **marca de conferência**:")
t = t.replace("sem marca de fidelidade.", "sem marca de conferência.")
assert "marca de fidelidade" not in t
assert "## Referências\n\n" in t

SAIDA.write_text(t, encoding="utf-8")
print("OK", SAIDA, len(t), "bytes", len(t.split()), "palavras")
print("entradas bib:", len(todas))
