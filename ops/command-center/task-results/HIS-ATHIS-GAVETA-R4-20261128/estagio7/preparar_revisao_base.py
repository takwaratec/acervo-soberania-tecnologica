#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prepara a rodada de fechamento do percentual: 146 unidades EXCLUIDA que ainda contêm `%`.

Cada uma vai para um arquivo por obra, com o texto integral e a decisão atual, para que a re-decisão
aconteça com o texto à vista — não com a memória de rodada anterior.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
OUT = BASE / "revisao_base"
PCT = re.compile(r"\d+\s*%")


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "ANOT").mkdir(exist_ok=True)
    indice = []
    for f in sorted(ENQ.glob("*.json")):
        if f.name == "INDICE.json":
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        sus = [u for u in d["unidades"]
               if u.get("decisao") == "EXCLUIDA" and PCT.search(u.get("texto_fonte") or "")]
        if not sus:
            continue
        linhas = [f"# Fechamento de percentual — {f.stem}", "",
                  f"{len(sus)} unidades hoje EXCLUIDA que contêm `%`. Decida cada uma pelos três desfechos do",
                  "brief: PERCENTUAL com base escrita, GRANDEZA (medida física), ou EXCLUIDA.", ""]
        for u in sus:
            vt = u.get("valor_tipado") or {}
            linhas += [f"## {u['unidade_id']} · p.{u.get('pagina')} · hoje EXCLUIDA",
                       f"motivo atual: {u.get('motivo_de_exclusao') or vt.get('motivo') or '—'}", "",
                       "```", (u.get("texto_fonte") or "").strip(), "```", ""]
        p = OUT / f"{f.stem}.md"
        p.write_text("\n".join(linhas), encoding="utf-8")
        indice.append({"obra": f.stem, "unidades": len(sus), "arquivo": str(p)})
    (OUT / "INDICE_BASE.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
    print("obras:", len(indice), "| unidades:", sum(i["unidades"] for i in indice))
    indice.sort(key=lambda x: -x["unidades"])
    for i in indice: print(f"  {i['obra']:50} {i['unidades']:3d}")


if __name__ == "__main__":
    main()
