#!/usr/bin/env python3
"""Triagem da gaveta bambu-carbono pela LEITURA DO CORPO do corpus (R4, 24/12/2026).

Refaz a triagem de 20/12/2026 (`triagem_carbono_20261220.py`), que olhava só a
página 1 (título e DOI), para o acervo inteiro de Advances in Bamboo Science
(254 PDFs), contando termos da gaveta no CORPO das extrações EN custodiadas.

Uso:
    python3 triagem_carbono_corpo_20261224.py <raiz_das_extr_abs> <all254_with_doi.json> <saida.json>

Lê os diretórios `ABS-*` do lote de extração, cada um com um
`EXTRACAO_EN_INTEGRAL_*.md` (páginas marcadas `### PDF page N`), corta a
seção de referências e conta as ocorrências dos termos por sublinha.
"""
import json
import os
import re
import sys

KW = {
    "biochar": ["biochar"],
    "carvao": ["charcoal", "carbonization", "carbonisation", "pyrolysis"],
    "ativado": ["activated carbon"],
    "estoque": ["carbon stock", "carbon storage", "carbon sequestration",
                "carbon sequestered", "carbon content", "sequestration",
                "aboveground biomass", "stand biomass", "carbon pool"],
    "alometria": ["allometric", "allometry"],
    "credito": ["carbon credit", "carbon market", "carbon trading",
                "carbon finance", "carbon offset", "redd+", "mrv",
                "verra", "gold standard"],
}


def corta_refs(t):
    m = re.search(r"\n\s*(References|REFERENCES|Reference)\s*\n", t)
    return t[:m.start()] if m else t


def conta(t):
    low = corta_refs(t).lower()
    c = {}
    for k, ws in KW.items():
        n = sum(low.count(w) for w in ws)
        if n:
            c[k] = n
    return c


def classifica(c, ja):
    core = c.get("biochar", 0) + c.get("carvao", 0) + c.get("ativado", 0)
    est = c.get("estoque", 0) + c.get("alometria", 0)
    cr = c.get("credito", 0)
    if core >= 25 or c.get("alometria", 0) >= 10 or (cr >= 10 and est >= 10):
        return "novo-A"
    if core >= 8 or est >= 15 or cr >= 4:
        return "novo-B"
    return "fora"


def main():
    raiz, idx, saida = sys.argv[1], sys.argv[2], sys.argv[3]
    all254 = json.load(open(idx))
    por_dir = {}
    ja = set()
    rec1 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        "RECORTE_BAMBU-CARBONO_R1.json")
    if os.path.exists(rec1):
        ja = {o["doi"] for o in json.load(open(rec1))["obra"]}
    por_doi = {}
    for d in os.listdir(raiz):
        p = os.path.join(raiz, d)
        if not os.path.isdir(p):
            continue
        ex = [f for f in os.listdir(p) if f.startswith("EXTRACAO_EN_INTEGRAL")]
        if not ex:
            continue
        t = open(os.path.join(p, ex[0]), encoding="utf-8").read()
        m = re.search(r"10\.1016/j\.bamboo\.\d+\.\d+", t)
        if m:
            por_doi[m.group(0)] = t
        por_dir[d] = t

    rows = []
    for x in all254:
        t = por_doi.get(x["doi"])
        if t is None and x["doi"] == "10.1016/j":
            # editorial com DOI incompleto na pagina 1: localiza pelo titulo
            for d, tt in por_dir.items():
                if "editorial" in d.lower() and "climate-smart" in d.lower():
                    t = tt
                    break
        estado = "sem-extracao-custodiada" if t is None else None
        c = conta(t) if t else {}
        if estado is None:
            estado = "fichada-25" if x["doi"] in ja else classifica(c, False)
        rows.append({"arquivo": x["rel"], "doi": x["doi"],
                     "titulo": x["title"], "estado": estado, "corpo": c})
    json.dump(rows, open(saida, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    from collections import Counter
    print(Counter(r["estado"] for r in rows))


if __name__ == "__main__":
    main()
