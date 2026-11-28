#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Separa as unidades que a revisão de percentual excluiu mas que ainda contêm outros números.

Defeito que isto corrige: a decisão foi tomada no nível da unidade, e uma unidade com
"passou de 40% para 85%, com 165 milhões de pessoas" foi excluída inteira — matando a contagem de
165 milhões, que é medida válida. O percentual não sustenta afirmação proporcional; a contagem
sustenta. Esta separação devolve as unidades mistas para re-decisão, com o texto integral.
"""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
OUT = BASE / "revisao_mistas"
sys.path.insert(0, "/Users/fabiotakwara/Takwara/worktrees/TakwaraTec-Laboratorio-Editorial/his-athis-r4-r1/ops/command-center/metodo")
from motor_r38 import valores_do_texto  # noqa: E402


def main():
    OUT.mkdir(exist_ok=True)
    indice = []
    for f in sorted(ENQ.glob("*.json")):
        if f.name == "INDICE.json":
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        sus = []
        for u in d["unidades"]:
            if not u.get("origem_revisao") or u.get("decisao") != "EXCLUIDA":
                continue
            vals, _ = valores_do_texto(u.get("texto_fonte") or "", u.get("locale"))
            vals = {v for v in vals if not re.fullmatch(r"(19|20)\d{2}", v)}
            if len(vals) >= 2:
                sus.append((u, sorted(vals)))
        if not sus:
            continue
        linhas = [f"# Unidades mistas — {f.stem}", "",
                  f"{len(sus)} unidades que hoje estão EXCLUIDA mas contêm outros números além do percentual.",
                  "Elas podem conter contagem válida que foi excluída junto com o percentual.", "",
                  "Regra: se há contagem real (unidades, pessoas, famílias, títulos, hectares...), a unidade volta",
                  "para ACEITA com tipo CONTAGEM e o valor contado; o percentual entra em `valores_excluidos` com",
                  "o motivo. Se não há contagem real, a unidade fica EXCLUIDA.", ""]
        for u, vals in sus:
            linhas += [f"## {u['unidade_id']} · p.{u.get('pagina')} · números no texto: {', '.join(vals)}",
                       "```", (u.get("texto_fonte") or "").strip(), "```", ""]
        p = OUT / f"{f.stem}.md"
        p.write_text("\n".join(linhas), encoding="utf-8")
        indice.append({"obra": f.stem, "unidades": len(sus), "arquivo": str(p)})
    (OUT / "INDICE_MISTAS.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
    print("obras:", len(indice), "| unidades:", sum(i["unidades"] for i in indice))


if __name__ == "__main__":
    main()
