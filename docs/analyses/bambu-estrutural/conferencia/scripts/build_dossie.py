# -*- coding: utf-8 -*-
"""Constrói o JSON da curadoria (dossie.json) para o dossiê HTML do bambu estrutural.

Tudo aqui é medido: contagem de afirmações, fórmulas, tabelas, palavras das fichas e dos PDFs
originais, páginas, hashes. Nada é estimado.
"""
import json, pathlib, re, hashlib, subprocess, sys

REPO = pathlib.Path("/tmp/wtcobre")
DOCS = REPO / "docs/analyses/bambu-estrutural"
SAIDA = pathlib.Path("/tmp/leitura_bambu/saida")
ENTRADAS = pathlib.Path("/tmp/leitura_bambu/entradas")
OUT = pathlib.Path("/tmp/dossie_bambu")
OUT.mkdir(exist_ok=True)

FITZ = """import fitz,sys,json
d=fitz.open(sys.argv[1])
print(json.dumps({'paginas':d.page_count,'chars':sum(len(p.get_text()) for p in d),
 'palavras':sum(len(p.get_text().split()) for p in d),
 'imagens':sum(len(p.get_images(full=True)) for p in d),
 'meta':{k:v for k,v in d.metadata.items() if v}}))
"""


def pdf_stats(p):
    r = subprocess.run(["python3.13", "-c", FITZ, str(p)], capture_output=True, text=True)
    if r.returncode != 0:
        return None
    return json.loads(r.stdout)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def fm(txt):
    """frontmatter YAML simples (sem dependência)."""
    if not txt.startswith("---"):
        return {}
    fim = txt.find("\n---", 3)
    bloco = txt[3:fim]
    d = {}
    chave = None
    for linha in bloco.splitlines():
        if not linha.strip():
            continue
        if linha.startswith("  - "):
            d.setdefault(chave, [])
            if isinstance(d[chave], list):
                d[chave].append(linha[4:].strip().strip('"'))
            continue
        if ":" in linha:
            k, v = linha.split(":", 1)
            k = k.strip(); v = v.strip().strip('"')
            if v == "":
                chave = k; d[k] = []
            else:
                chave = k; d[k] = v
    return d


FONTE_DIRS = {}
for i in json.load(open("/tmp/leitura_bambu/INDICE_ENTRADAS.json")):
    FONTE_DIRS[i["ficha"].split("/")[-1]] = i

fichas = []
for j in sorted(SAIDA.glob("bambu-estrutural-*.json")):
    conf = json.load(open(j))
    nome = conf.get("ficha", "")
    caminho = DOCS / nome
    if not caminho.exists():
        stem = nome[:-3]
        cand = [q for q in DOCS.glob("*.md") if q.stem.startswith(stem) or stem.startswith(q.stem)]
        if not cand:  # fallback: primeiras palavras em comum
            cand = sorted(DOCS.glob("*.md"), key=lambda q: -len(set(q.stem.split("-")) & set(stem.split("-"))))[:1]
        if cand:
            caminho = cand[0]
            nome = caminho.name
    txt = caminho.read_text(encoding="utf-8") if caminho.exists() else ""
    meta = fm(txt)
    corpo = txt[txt.find("\n---", 3) + 4:] if txt.startswith("---") else txt

    # métricas da ficha
    palavras = len(corpo.split())
    formulas_latex = len(re.findall(r"\$\$.+?\$\$|\$[^$\n]{2,80}\$", corpo, re.S))
    formulas_unidade = len(re.findall(r"(?<![\u00C0-\u017F\w])[A-Za-zµ][A-Za-zµ]{0,4}(?:\s?·\s?[A-Za-zµ][A-Za-zµ]{0,4})?\s?/\s?(?:mm²|mm2|m²|m2|cm²|cm3|cm³|m³)", corpo))
    linhas_tab = len([l for l in corpo.splitlines() if l.strip().startswith("|") and "---" not in l])
    negritos = len(re.findall(r"\*\*[^*]+\*\*", corpo))
    secoes = len(re.findall(r"^## ", corpo, re.M))
    citacoes = len(re.findall(r"\(p\. ?\d|PDF p\. ?\d|p\.\d|p\. \d", corpo))
    especie = sorted(set(re.findall(r"\*([A-Z][a-z]+ [a-z]{3,})\*", corpo)))

    # métricas da fonte
    idx = FONTE_DIRS.get(nome)
    fstat = None
    fp = None
    resolucao = None
    hdecl = (meta.get("hash_sha256") or "").strip().strip('"')

    # candidatos: o caminho declarado no frontmatter e/ou os PDFs do diretório do índice
    cands = []
    if meta.get("fonte_lida"):
        alvo = str(meta["fonte_lida"]).split(" (")[0].strip().strip('"')
        for raiz in (REPO, pathlib.Path("/Users/fabiotakwara/Documents/GitHub/acervo-soberania-tecnologica")):
            cands += [c for c in raiz.glob("**/" + alvo) if c.suffix.lower() == ".pdf"]
    if idx:
        d = pathlib.Path(idx["dir"])
        if d.is_dir():
            cands += [x for x in d.iterdir() if x.suffix.lower() == ".pdf"]
    vistos, uniq = set(), []
    for c in cands:
        r = str(c.resolve())
        if r not in vistos:
            vistos.add(r); uniq.append(c)
    cands = uniq

    # regra de resolução: o hash declarado manda. Um diretório com dois PDFs não é ambíguo
    # quando a ficha diz qual é o seu.
    if hdecl:
        for c in cands:
            if sha(c) == hdecl:
                fp, resolucao = c, "hash-declarado"
                break
    if fp is None and meta.get("fonte_lida"):
        alvo = str(meta["fonte_lida"]).split(" (")[0].strip().strip('"')
        for c in cands:
            if c.name == pathlib.Path(alvo).name:
                fp, resolucao = c, "fonte_lida (hash NÃO confere)"
                break
    if fp is None and cands:
        fp, resolucao = cands[0], "primeiro-pdf (AMBÍGUO — ficha não declara hash utilizável)"
    if fp is not None:
        fstat = pdf_stats(fp)
        fstat["bytes"] = fp.stat().st_size
        fstat["arquivo"] = fp.name
        fstat["sha256"] = sha(fp)
        fstat["caminho"] = str(fp)
        fstat["resolucao"] = resolucao
        fstat["hash_declarado_confere"] = (sha(fp) == hdecl) if hdecl else None

    fichas.append({
        "id": j.stem.replace("bambu-estrutural-", ""),
        "ficha": nome,
        "arquivo": str(caminho),
        "veredito": conf.get("veredito", ""),
        "cobertura": conf.get("cobertura", ""),
        "achados": conf.get("achados", []),
        "materiais": [a for a in conf.get("achados", []) if a.get("gravidade") == "material"],
        "meta": {k: meta.get(k) for k in
                 ("titulo", "ano", "autores", "veiculo", "tipo_documental", "estado_documental",
                  "identificador", "fonte_primaria", "doi") if meta.get(k)},
        "texto_html": None,
        "metricas_ficha": {"palavras": palavras, "formulas": formulas_unidade + formulas_latex,
                           "formulas_detalhe": {"unidade_composta": formulas_unidade, "latex": formulas_latex},
                           "algarismos": len(re.findall(r"\d+(?:[.,]\d+)?", corpo)),
                           "afirmacoes": sum(len([s for s in re.split(r"(?<=[.!?])\s+", b.strip()) if len(s.split()) > 3])
                                             for b in re.split(r"\n\s*\n", corpo)
                                             if b.strip() and not b.strip()[0] in "|*#-"), "linhas_tabela": linhas_tab,
                           "negritos": negritos, "secoes": secoes, "citacoes_de_pagina": citacoes,
                           "bytes": len(txt), "especies": especie},
        "metricas_fonte": fstat,
        "sha256_ficha": sha(caminho) if caminho.exists() else None,
        "corpo_md": corpo,
    })

# critério de inclusão do corpus, derivado do zero (não do registro)
elegiveis = sorted(q.name for q in DOCS.glob("*.md"))
registradas = sorted(f["ficha"] for f in fichas)
json.dump({"fichas": fichas,
           "criterio_de_inclusao": {
               "regra": "todo .md da raiz de docs/analyses/bambu-estrutural/ e ficha do corpus; "
                        "subdiretorios (conferencia/) e os documentos de governanca da gaveta ficam de fora",
               "md_na_raiz": len(elegiveis),
               "registradas": len(registradas),
               "registradas_sem_arquivo": [n for n in registradas if not (DOCS / n).exists()],
               "arquivo_sem_registro": [n for n in elegiveis if n not in registradas],
               "lista_registradas": registradas,
           }}, open(OUT / "dossie_bruto.json", "w"), ensure_ascii=False, indent=1)
print("fichas:", len(fichas))
print("com fonte medida:", sum(1 for f in fichas if f["metricas_fonte"]))
print("com ficha lida:", sum(1 for f in fichas if f["sha256_ficha"]))
falta = [f["id"] + " " + f["ficha"] for f in fichas if not f["sha256_ficha"]]
print("sem arquivo:", falta[:10])
