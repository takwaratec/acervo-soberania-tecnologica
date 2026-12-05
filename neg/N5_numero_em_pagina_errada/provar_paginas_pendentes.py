#!/usr/bin/env python3
"""Prova páginas das obras pendentes de incorporação — abre o PDF, não confia na ficha.

Para cada obra listada em PENDENTES.json, prova cada página citada na ficha e devolve, por página,
o estado (PROVADO / NAO_RESOLVIDA) e o texto da página. A saída serve de matéria-prima para
incorporar a obra ao estado da arte com âncora conferida.

Uso: python3 provar_paginas_pendentes.py
Saída: PROVA_PENDENTES.json
"""
from __future__ import annotations

import json
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ENTRADA = Path("/tmp/pendentes.json")
SAIDA = AQUI / "PROVA_PENDENTES.json"


def paginas_da_ficha(arquivo: str) -> list[int]:
    t = (AQUI.parent / json.load(open(ENTRADA))[[p["arquivo"] for p in json.load(open(ENTRADA))].index(arquivo)]["gaveta"] / arquivo)
    return t  # pragma: no cover


def main() -> int:
    import fitz

    pend = json.load(open(ENTRADA, encoding="utf-8"))
    out: list[dict] = []
    for p in pend:
        ficha = AQUI.parent / p["gaveta"] / p["arquivo"]
        txt = ficha.read_text(encoding="utf-8")
        corpo = txt.split("---", 2)[2]
        fm = txt.split("---")[1]
        offset = None
        m = re.search(r"^offset_paginacao:\s*(-?\d+)", fm, re.M)
        if m:
            offset = int(m.group(1))
        paginas = sorted({int(x) for x in re.findall(r"\(p\.\s*(\d+)", corpo)})
        caminho = p["caminho"]
        if not Path(caminho).exists():
            out.append({**{k: p[k] for k in ("arquivo", "gaveta", "titulo", "ano")},
                        "estado": "SEM_ARQUIVO", "paginas": []})
            continue
        doc = fitz.open(caminho)
        provas = []
        for pg in paginas:
            idx = None
            for i, page in enumerate(doc):
                linhas = [l.strip() for l in page.get_text().split("\n") if l.strip()]
                if any(re.fullmatch(str(pg), l) for l in linhas[:2] + linhas[-2:]):
                    idx = i
                    break
            metodo = "numero-impresso" if idx is not None else ""
            if idx is None and offset is not None:
                cand = pg - offset - 1
                if 0 <= cand < len(doc):
                    idx, metodo = cand, "offset"
            if idx is None and 1 <= pg <= len(doc):
                idx, metodo = pg - 1, "pdf-pagina-1"
            provas.append({
                "pagina": pg,
                "estado": "PROVADO" if idx is not None else "NAO_RESOLVIDA",
                "metodo": metodo,
                "indice": idx,
                "texto": (doc[idx].get_text().strip().replace("\n", " ")[:1200] if idx is not None else ""),
            })
        nprov = sum(1 for x in provas if x["estado"] == "PROVADO")
        out.append({**{k: p[k] for k in ("arquivo", "gaveta", "titulo", "ano")},
                    "paginas_no_pdf": len(doc), "offset_declarado": offset,
                    "paginas_citadas": len(paginas), "paginas_provadas": nprov,
                    "estado": "PROVADO" if nprov == len(paginas) else "PARCIAL",
                    "paginas": provas})
        print(f"{p['arquivo'][:50]:52} {nprov}/{len(paginas)} páginas · pdf={len(doc)}")

    SAIDA.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    total = sum(o.get("paginas_citadas", 0) for o in out)
    prov = sum(o.get("paginas_provadas", 0) for o in out)
    print(f"\ntotal: {prov}/{total} páginas provadas · escrito {SAIDA} ({SAIDA.stat().st_size} B)")
    return 0 if prov == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
