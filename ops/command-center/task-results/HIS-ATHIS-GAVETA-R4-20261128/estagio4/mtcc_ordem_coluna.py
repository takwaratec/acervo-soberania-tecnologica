#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reextrai com ORDEM DE COLUNA as obras em que a extração intercalava colunas.

O problema: em página de duas colunas, `get_text("blocks")` devolve os blocos na ordem interna do PDF,
que frequentemente alterna esquerda/direita. O parágrafo então se monta com o fim de uma coluna e o
começo da outra — o texto existe, mas diz outra coisa.

Correção: detectar a coluna de cada bloco pela bbox e ordenar (coluna, y, x). A detecção é declarada:
só reordena a página que tem dois grupos laterais claros e quase nada cruzando o meio.

Saída: substitui ANCORAS/CRIVO/PARAGRAFOS da obra em `lote_gaveta/<slug>/` e grava
`ORDEM_COLUNA.json` com o antes/depois medido por obra.
"""
from __future__ import annotations
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

import fitz

sys.path.insert(0, str(Path(__file__).parent))
from mtcc_piloto_r4 import classificar  # noqa: E402
from mtcc_extrai_gaveta import paragrafos_de  # noqa: E402


def coluna_de(bbox, centro):
    x0, _, x1, _ = bbox
    if x1 <= centro + 2:
        return 0
    if x0 >= centro - 2:
        return 1
    return 0  # bloco que atravessa o meio (título, tabela) fica na coluna da esquerda, no topo


def blocos_em_ordem_de_coluna(caminho):
    doc = fitz.open(caminho)
    saida, paginas_2col = [], []
    for npag, pag in enumerate(doc, 1):
        blocos = [b for b in pag.get_text("blocks") if b[4].strip()]
        if not blocos:
            continue
        # detecta duas colunas com os blocos de corpo (>=40 chars), como no gate do piloto
        corpo = [b for b in blocos if len(b[4].strip()) >= 40]
        xs = [b[0] for b in corpo] + [b[2] for b in corpo]
        centro = (min(xs) + max(xs)) / 2 if xs else 0
        esq = sum(1 for b in corpo if b[2] <= centro)
        dir_ = sum(1 for b in corpo if b[0] >= centro)
        meio = sum(1 for b in corpo if b[0] < centro < b[2])
        duas = len(corpo) >= 4 and esq >= 0.3 * len(corpo) and dir_ >= 0.3 * len(corpo) and meio <= 0.25 * len(corpo)
        if duas:
            blocos.sort(key=lambda b: (coluna_de(b[:4], centro), round(b[1], 1), round(b[0], 1)))
            paginas_2col.append(npag)
        else:
            blocos.sort(key=lambda b: (round(b[1], 1), round(b[0], 1)))
        for b in blocos:
            saida.append({"pagina": npag, "texto": b[4], "bbox": [round(x, 1) for x in b[:4]],
                          "coluna": coluna_de(b[:4], centro) if duas else None})
    n = doc.page_count
    doc.close()
    return saida, n, paginas_2col


def processar(slug, base: Path, saida: Path):
    pdf = base / "custodia" / "pdf" / (slug + ".pdf")
    blocos, npags, p2col = blocos_em_ordem_de_coluna(pdf)
    norm = collections.Counter(" ".join(b["texto"].split())[:60] for b in blocos)
    repetidos = {k for k, v in norm.items() if v >= max(3, npags * 0.4)}
    ancoras, rotulos = [], []
    for i, b in enumerate(blocos):
        rot, motivo = classificar(b["texto"], " ".join(b["texto"].split())[:60] in repetidos)
        if rot == "corpo":
            ancoras.append({"unidade_id": f"u{len(ancoras):04d}", "documento": pdf.name, "pagina": b["pagina"],
                            "bloco_id": f"b{i:05d}", "trecho_literal": b["texto"].strip(),
                            "bbox": b["bbox"], "coluna": b.get("coluna"), "regiao_pagina": "corpo"})
        rotulos.append({"pagina": b["pagina"], "bloco_id": f"b{i:05d}", "rotulo": rot, "motivo": motivo,
                        "sha_trecho": hashlib.sha256(b["texto"].strip().encode()).hexdigest()[:16]})
    paras = paragrafos_de(ancoras)
    d = saida / slug
    d.mkdir(parents=True, exist_ok=True)
    (d / "ANCORAS.json").write_text(json.dumps({"documento": pdf.name, "regra": "MTCC/ANCORAS/3+ORDEM-COLUNA",
        "paginas": npags, "paginas_duas_colunas": len(p2col), "total_blocos_corpo": len(ancoras),
        "ancoras": ancoras}, ensure_ascii=False), encoding="utf-8")
    (d / "CRIVO.json").write_text(json.dumps({"documento": pdf.name, "total_blocos": len(blocos),
        "corpo": len(ancoras), "crivo_id": "MTCC/CRIVO/R38-GAVETA-v2-ordem-coluna",
        "distribuicao": dict(collections.Counter(r["rotulo"] for r in rotulos)), "rotulos": rotulos},
        ensure_ascii=False), encoding="utf-8")
    (d / "PARAGRAFOS.json").write_text(json.dumps({"documento": pdf.name, "paginas": npags,
        "blocos_corpo": len(ancoras), "paragrafos": len(paras), "ordem": "coluna",
        "sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
        "unidades": [{"unidade_id": f"u{n:04d}", "pagina": p["pagina"], "trecho_literal": p["texto"]}
                     for n, p in enumerate(paras)]}, ensure_ascii=False), encoding="utf-8")
    return {"slug": slug, "paginas": npags, "paginas_2col": len(p2col),
            "blocos_corpo": len(ancoras), "paragrafos": len(paras)}


if __name__ == "__main__":
    base = Path(__file__).parent
    saida = base / "lote_gaveta"
    antes = json.loads((saida / "LOTE_GAVETA.json").read_text(encoding="utf-8"))
    alvos = [d["slug"] for d in antes["documentos"] if d["ordem_ambigua"] > 0]
    print("obras a reextrair:", alvos)
    reg = []
    for s in alvos:
        r = processar(s, base, saida)
        r["ordem_ambigua_antes"] = next(d["ordem_ambigua"] for d in antes["documentos"] if d["slug"] == s)
        r["paragrafos_antes"] = next(d["paragrafos"] for d in antes["documentos"] if d["slug"] == s)
        reg.append(r)
        print(f"{s[:44]:46} 2col={r['paginas_2col']:3d}p corpo {r['blocos_corpo']:5d} "
              f"paragrafos {r['paragrafos_antes']} -> {r['paragrafos']}", flush=True)
    (saida / "ORDEM_COLUNA.json").write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    # atualiza o lote agregado
    por = {d["slug"]: d for d in antes["documentos"]}
    for r in reg:
        por[r["slug"]].update({"paragrafos": r["paragrafos"], "blocos_corpo": r["blocos_corpo"],
                               "ordem_ambigua": 0, "ordem_reordenada": True,
                               "paginas_duas_colunas": r["paginas_2col"]})
    antes["documentos"] = list(por.values())
    antes["totais"] = {k: sum(d[k] for d in antes["documentos"]) for k in
                       ("paginas", "blocos", "blocos_corpo", "paragrafos", "ordem_ambigua")}
    antes["totais"]["documentos"] = len(antes["documentos"])
    (saida / "LOTE_GAVETA.json").write_text(json.dumps(antes, ensure_ascii=False, indent=1), encoding="utf-8")
    print("TOTAIS", antes["totais"])
