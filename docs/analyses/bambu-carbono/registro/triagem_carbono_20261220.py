#!/usr/bin/env python3
"""Triagem do corpus candidato da gaveta bambu-carbono (20/12/2026).

Lê a página 1 de cada PDF do acervo Advances in Bamboo Science (254 PDFs,
_collection original), extrai título e DOI impressos e classifica por sublinha
da gaveta: estoque, produto, biochar, cinza, credito.

Uso:
    python3 triagem_carbono_20261220.py <raiz_dos_pdfs> <saida.json>

O JSON de saída é o recorte RECORTE_BAMBU-CARBONO_R1.json; o script fica
versionado ao lado para que a contagem possa ser refeita.
"""
import glob
import json
import os
import re
import sys

KW = {
    "estoque": [
        "carbon stock", "carbon storage", "sequestr", "allometric", "biomass",
        "carbon inventory", "soil organic carbon", "carbon transfer",
        "carbon account", "aboveground biomass", "above-ground biomass",
        "carbon sequestration", "carbon storage",
    ],
    "produto": [
        "biochar", "charcoal", "activated carbon", "carbonized", "carbonization",
        "pyrolysis", "pyrolysi", "hydrothermal", "carbon derived", "biocarbon",
        "carbon-based", "briquette", "densified", "cooking energy",
    ],
    "cinza": ["ash "],
    "credito": ["carbon credit", "credit initiative", "redd", "mrv"],
}


def sublinhas(titulo):
    low = titulo.lower()
    out = []
    for k in ("estoque", "produto", "biochar", "cinza", "credito"):
        if k == "biochar":
            if "biochar" in low:
                out.append(k)
            continue
        if any(kw in low for kw in KW[k]):
            out.append(k)
    return out


def pagina1(pdf):
    import fitz
    d = fitz.open(pdf)
    t = d[0].get_text() or ""
    n = d.page_count
    d.close()
    return t, n


def main():
    raiz, saida = sys.argv[1], sys.argv[2]
    pdfs = sorted(glob.glob(os.path.join(raiz, "**", "*.pdf"), recursive=True))
    linhas = []
    for p in pdfs:
        t, n = pagina1(p)
        doi = re.search(r"10\.\d{4,9}/[^\s]+", t)
        linhas_t = [
            l.strip() for l in t.split("\n")
            if l.strip() and "Advances in Bamboo Science" not in l and "Contents lists" not in l
        ]
        titulo = " ".join(linhas_t[:2])[:200]
        s = sublinhas(titulo)
        if not s:
            continue
        linhas.append({
            "arquivo": os.path.relpath(p, raiz),
            "paginas": n,
            "titulo": titulo,
            "doi": doi.group(0).rstrip(".,") if doi else None,
            "sublinha": s,
        })
    res = {
        "schema": "ACERVO_RECORTE_BAMBU_CARBONO_R1",
        "gaveta": "bambu-carbono",
        "frente": "BAMBU-CARBONO",
        "data": "2026-12-20",
        "fonte": "Advances in Bamboo Science — 254 PDFs (acervo bambu-science)",
        "total_pdfs_medidos": len(pdfs),
        "obras_carbono": len(linhas),
        "obra": linhas,
    }
    with open(saida, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print(f"pdfs={len(pdfs)} obras_carbono={len(linhas)} saida={saida}")


if __name__ == "__main__":
    main()
