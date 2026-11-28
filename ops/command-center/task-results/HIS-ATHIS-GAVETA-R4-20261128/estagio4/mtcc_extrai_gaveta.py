#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MTCC/R4 — estágio 4 e 4b para a gaveta inteira: extração, crivo, âncoras e parágrafos.

Entrada: os PDFs custodiados (nome do protocolo) em `custodia/pdf/`.
Saída por obra em `lote/<slug>/`: CUSTODIA.json, ANCORAS.json (bloco), CRIVO.json, PARAGRAFOS.json.

Regra que o piloto provou e aqui vira padrão: **bloco do PDF não é parágrafo**. Um parágrafo de
revista sai em 5 a 9 blocos; emitir sobre blocos infla as unidades em ~3,6×. Então:
  bloco → crivo → junção de continuação (mesma página, sem pontuação final) → parágrafo →
  parágrafo analisável (≥15 palavras, não título, não afiliação).

Saída agregada: `LOTE_GAVETA.json` com os totais medidos.
"""
from __future__ import annotations
import collections
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

import fitz

sys.path.insert(0, str(Path(__file__).parent))
from mtcc_piloto_r4 import classificar, ordem_ambigua, blocos_do_pdf  # noqa: E402

CABECALHO = re.compile(r"^(?:\d{1,3}\s*:?\s*)?[A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9][A-ZÁÉÍÓÚÂÊÔÃÕÇ\s,\.\-–—:]{14,}$")


def junta(t: str) -> str:
    t = re.sub(r"-\s*\n\s*", "", t)
    return re.sub(r"\s+", " ", t).strip()


def fim_de_frase(t: str) -> bool:
    return bool(re.search(r"[.!?:;\"”\)\]]$", t.rstrip()))


def paragrafos_de(ancoras):
    grupos, atual = [], None
    for a in ancoras:
        t = a["trecho_literal"]
        if atual is None or fim_de_frase(atual["texto"]) or a["pagina"] != atual["pagina"]:
            if atual:
                grupos.append(atual)
            atual = {"pagina": a["pagina"], "bloco_id": a["bloco_id"], "texto": t}
        else:
            atual["texto"] += " " + t
    if atual:
        grupos.append(atual)

    paras = []
    for g in grupos:
        t = junta(g["texto"]).strip(" :")
        if len(re.findall(r"[A-Za-zÀ-ÿ]{2,}", t)) < 15:
            continue
        if t.isupper() or CABECALHO.match(t):
            continue
        if re.match(r"^(\d+\s*)?(Mestre|Doutor|Professor|Universidade|Escola|Programa de|Faculdade)", t, re.I):
            continue
        paras.append({"pagina": g["pagina"], "bloco_id": g["bloco_id"], "texto": t})
    return paras


def processar(pdf: Path, saida: Path, slug: str):
    blocos, npags = blocos_do_pdf(pdf)
    norm = collections.Counter(" ".join(b["texto"].split())[:60] for b in blocos)
    repetidos = {k for k, v in norm.items() if v >= max(3, npags * 0.4)}

    ancoras, rotulos = [], []
    for i, b in enumerate(blocos):
        rot, motivo = classificar(b["texto"], " ".join(b["texto"].split())[:60] in repetidos)
        if rot == "corpo":
            ancoras.append({"unidade_id": f"u{len(ancoras):04d}", "documento": pdf.name, "pagina": b["pagina"],
                            "bloco_id": f"b{i:05d}", "trecho_literal": b["texto"].strip(),
                            "bbox": b["bbox"], "regiao_pagina": "corpo"})
        rotulos.append({"pagina": b["pagina"], "bloco_id": f"b{i:05d}", "rotulo": rot, "motivo": motivo,
                        "sha_trecho": hashlib.sha256(b["texto"].strip().encode()).hexdigest()[:16],
                        "recuperacao": {"estado": "NAO_NECESSARIA", "executada": False}})

    paras = paragrafos_de(ancoras)
    amb, p2col, _ = ordem_ambigua(blocos)
    d = saida / slug
    d.mkdir(parents=True, exist_ok=True)
    (d / "ANCORAS.json").write_text(json.dumps({"documento": pdf.name, "regra": "MTCC/ANCORAS/3",
        "paginas": npags, "ordem_ambigua": amb, "total_blocos_corpo": len(ancoras), "ancoras": ancoras},
        ensure_ascii=False), encoding="utf-8")
    (d / "CRIVO.json").write_text(json.dumps({"documento": pdf.name, "total_blocos": len(blocos),
        "corpo": len(ancoras), "nao_analisavel_por_rotulo": len(blocos) - len(ancoras),
        "crivo_id": "MTCC/CRIVO/R38-GAVETA-v1",
        "distribuicao": dict(collections.Counter(r["rotulo"] for r in rotulos)), "rotulos": rotulos},
        ensure_ascii=False), encoding="utf-8")
    (d / "PARAGRAFOS.json").write_text(json.dumps({"documento": pdf.name, "paginas": npags,
        "blocos_corpo": len(ancoras), "paragrafos": len(paras), "sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
        "unidades": [{"unidade_id": f"u{n:04d}", "pagina": p["pagina"], "trecho_literal": p["texto"]}
                     for n, p in enumerate(paras)]}, ensure_ascii=False), encoding="utf-8")
    return {"slug": slug, "documento": pdf.name, "paginas": npags, "blocos": len(blocos),
            "blocos_corpo": len(ancoras), "paragrafos": len(paras), "ordem_ambigua": amb,
            "sha256": hashlib.sha256(pdf.read_bytes()).hexdigest()}


if __name__ == "__main__":
    base = Path(__file__).parent
    pdf_dir = base / "custodia" / "pdf"
    saida = base / "lote_gaveta"
    saida.mkdir(exist_ok=True)
    inv = json.loads((base / "INVENTARIO_GAVETA_V2.json").read_text(encoding="utf-8"))
    feitos = []
    for it in inv:
        if it["custodia"]["estado"] != "CUSTODIADO":
            continue
        slug = it["arquivo_alvo"].replace(".md", "")
        pdf = pdf_dir / (slug + ".pdf")
        if not pdf.exists():
            print("FALTA", slug, flush=True)
            continue
        try:
            r = processar(pdf, saida, slug)
        except Exception as e:
            print(f"ERRO {slug}: {e}", flush=True)
            continue
        feitos.append(r)
        print(f"{slug[:44]:46} {r['paginas']:4d}p blocos {r['blocos']:5d} corpo {r['blocos_corpo']:5d} "
              f"paragrafos {r['paragrafos']:4d}", flush=True)
    lote = {"lote_id": "LOTE-GAVETA-HIS-ATHIS-R4-20261128", "documentos": feitos,
            "totais": {k: sum(d[k] for d in feitos) for k in ("paginas", "blocos", "blocos_corpo", "paragrafos")}}
    lote["totais"]["documentos"] = len(feitos)
    lote["totais"]["ordem_ambigua"] = sum(d["ordem_ambigua"] for d in feitos)
    (saida / "LOTE_GAVETA.json").write_text(json.dumps(lote, ensure_ascii=False, indent=1), encoding="utf-8")
    print("TOTAIS", lote["totais"])
