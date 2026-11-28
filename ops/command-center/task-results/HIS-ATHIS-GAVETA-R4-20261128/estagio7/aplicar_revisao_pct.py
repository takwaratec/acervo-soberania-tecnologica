#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aplica as revisões de percentual ao lote do motor.

Regra de composição, declarada:
  ACEITA + PERCENTUAL com denominador literal → `valor_tipado` tipado, decisão ACEITA;
  ACEITA + PERCENTUAL sem denominador        → EXCLUIDA com motivo (percentual sem universo);
  ACEITA + CONTAGEM                          → CONTAGEM aceita (contagem absoluta não precisa de universo);
  EXCLUIDA / UNKNOWN                         → decisão conforme a revisão, com motivo gravado.
Toda unidade revisada registra `origem_revisao` com o JSONL que a produziu.
"""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
ANOT = BASE / "revisao_pct" / "ANOT"
sys.path.insert(0, "/Users/fabiotakwara/Takwara/worktrees/TakwaraTec-Laboratorio-Editorial/his-athis-r4-r1/ops/command-center/metodo")
from motor_r38 import valores_do_texto  # noqa: E402


def main():
    aplicadas = 0
    cont = {"PERCENTUAL": 0, "CONTAGEM": 0, "EXCLUIDA": 0, "UNKNOWN": 0}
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
            uid = str(a.get("unidade_id", ""))
            curto = uid.split(":", 1)[-1]
            u = por_id.get(curto)
            if not u:
                print("UNIDADE AUSENTE:", slug, uid)
                continue
            tipo = str(a.get("tipo") or "").upper()
            dec = str(a.get("decisao") or "UNKNOWN").upper()
            if dec == "ACEITA" and tipo == "PERCENTUAL":
                den = (a.get("denominador") or "").strip()
                if den:
                    u["valor_tipado"] = {"tipo": "PERCENTUAL", "variavel": a.get("variavel"),
                                         "unidade_de_medida": "%", "denominador": den}
                    u["decisao"] = "ACEITA"
                    cont["PERCENTUAL"] += 1
                else:
                    vals, _ = valores_do_texto(u.get("texto_fonte") or "", u.get("locale"))
                    u["valor_tipado"] = {"tipo": "NAO_MEDIDA", "variavel": a.get("variavel"),
                                         "valores_nao_medidos": sorted(v for v in vals if not re.fullmatch(r"(19|20)\d{2}", v)),
                                         "motivo": "percentual sem universo declarado no texto"}
                    u["decisao"] = "EXCLUIDA"
                    u["motivo_de_exclusao"] = "percentual sem universo declarado no texto — não sustenta afirmação proporcional"
                    cont["EXCLUIDA"] += 1
            elif dec == "ACEITA" and tipo == "CONTAGEM":
                u["valor_tipado"] = {"tipo": "CONTAGEM", "variavel": a.get("variavel"),
                                     "unidade_de_medida": a.get("unidade_de_medida"), "denominador": a.get("denominador")}
                u["decisao"] = "ACEITA"
                cont["CONTAGEM"] += 1
            else:
                vals, _ = valores_do_texto(u.get("texto_fonte") or "", u.get("locale"))
                u["valor_tipado"] = {"tipo": "NAO_MEDIDA", "variavel": a.get("variavel"),
                                     "valores_nao_medidos": sorted(v for v in vals if not re.fullmatch(r"(19|20)\d{2}", v)),
                                     "motivo": a.get("motivo") or "revisão de percentual: não é medida"}
                u["decisao"] = "EXCLUIDA" if dec == "EXCLUIDA" else "REVISAR"
                if u["decisao"] == "EXCLUIDA":
                    u["motivo_de_exclusao"] = a.get("motivo") or "revisão de percentual"
                    cont["EXCLUIDA"] += 1
                else:
                    cont["UNKNOWN"] += 1
            u["origem_revisao"] = f.name
            aplicadas += 1
            mudou = True
        if mudou:
            p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    print("unidades revisadas aplicadas:", aplicadas, cont)


if __name__ == "__main__":
    main()
