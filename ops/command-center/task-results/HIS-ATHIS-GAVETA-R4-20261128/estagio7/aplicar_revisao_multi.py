#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aplica as segundas medidas (`outras_medidas`) ao lote, com a mesma régua do valor principal.

Recusa: valor que não aparece literalmente no texto; percentual sem base literal no trecho; entrada sem
variável ou unidade. O que é recusado fica registrado no terminal e não entra no corpus — é melhor faltar
uma medida do que entrar uma medida sem lastro.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
ANOT = BASE / "revisao_multi" / "ANOT"


def norm(s):
    return re.sub(r"\s+", "", s or "")


def main():
    cont = {"entradas": 0, "recusadas": 0, "unidades": 0}
    for f in sorted(ANOT.glob("*.jsonl")):
        slug = f.name[:-6]
        p = ENQ / f"{slug}.json"
        if not p.exists():
            print("SEM LOTE:", slug)
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        por_id = {u["unidade_id"].split(":", 1)[-1]: u for u in d["unidades"]}
        mudou = False
        for linha in f.read_text(encoding="utf-8").splitlines():
            if not linha.strip():
                continue
            a = json.loads(linha)
            u = por_id.get(str(a.get("unidade_id", "")).split(":", 1)[-1])
            if not u:
                print("AUSENTE:", slug, a.get("unidade_id"))
                continue
            txt = u.get("texto_fonte") or ""
            entradas = []
            for om in a.get("outras_medidas") or []:
                cont["entradas"] += 1
                v = str(om.get("valor") or "").strip()
                if not v or norm(v).replace(",", ".") not in norm(txt).replace(",", "."):
                    cont["recusadas"] += 1
                    print("RECUSADA valor:", slug, a.get("unidade_id"), repr(v))
                    continue
                if not om.get("variavel") or not om.get("unidade_de_medida"):
                    cont["recusadas"] += 1
                    print("RECUSADA tipo:", slug, a.get("unidade_id"), repr(v))
                    continue
                if om.get("tipo") == "PERCENTUAL":
                    lit = str(om.get("denominador_literal") or "")
                    if not om.get("denominador") or not lit or norm(lit) not in norm(txt):
                        cont["recusadas"] += 1
                        print("RECUSADA base:", slug, a.get("unidade_id"), repr(v))
                        continue
                entradas.append(om)
            if entradas:
                u["outras_medidas"] = entradas
                cont["unidades"] += 1
                mudou = True
        if mudou:
            p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    print("segundas medidas:", cont)


if __name__ == "__main__":
    main()
