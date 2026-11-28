#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Separa unidades que medem DUAS coisas — a principal já tipada e um percentual que ficou sem registro.

Achado da auditoria R3: a unidade guarda um único `valor_tipado`. Quando o trecho diz "480 mil moradias,
o que corresponde a 31,6% do déficit estadual", o percentual com base declarada não entrava em lugar
nenhum — sumia. Aqui essas segundas medidas vão para `outras_medidas`, com a mesma régua do valor
principal: valor literal, variável, unidade e base literal quando for percentual.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
OUT = BASE / "revisao_multi"
PCT = re.compile(r"\d+\s*%")
BASE_DECLARADA = re.compile(
    r"do total de|da popula[çc][ãa]o|dos domic[íi]lios|do d[ée]ficit|das edifica[çc][õo]es|dos gastos|"
    r"da [áa]rea|das moradias|dos entrevistados|dos respondentes|dos munic[íi]pios|das fam[íi]lias|"
    r"da PEA|das unidades|do estoque|dos casos|dos im[óo]veis", re.I)


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "ANOT").mkdir(exist_ok=True)
    indice = []
    for f in sorted(ENQ.glob("*.json")):
        if f.name == "INDICE.json":
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        sus = []
        for u in d["unidades"]:
            if u.get("decisao") != "ACEITA":
                continue
            vt = u.get("valor_tipado") or {}
            t = u.get("texto_fonte") or ""
            if vt.get("tipo") in ("CONTAGEM", "GRANDEZA") and PCT.search(t) and BASE_DECLARADA.search(t):
                sus.append((u, vt))
        if not sus:
            continue
        linhas = [f"# Segunda medida — {f.stem}", "",
                  f"{len(sus)} unidades medem duas coisas: um número principal (já tipado) e um percentual.", "",
                  "Para cada unidade, extraia **apenas o percentual que tem base escrita no trecho** e devolva em",
                  "`outras_medidas`. Percentual sem base não entra: fica de fora, sem inventar denominador.", ""]
        for u, vt in sus:
            linhas += [f"## {u['unidade_id']} · p.{u.get('pagina')}",
                       f"tipado hoje: {vt.get('tipo')} valor={vt.get('valor')!r} variavel={vt.get('variavel')!r}", "",
                       "```", (u.get("texto_fonte") or "").strip(), "```", ""]
        (OUT / f"{f.stem}.md").write_text("\n".join(linhas), encoding="utf-8")
        indice.append({"obra": f.stem, "unidades": len(sus)})
    (OUT / "INDICE_MULTI.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
    print("obras:", len(indice), "| unidades:", sum(i["unidades"] for i in indice))
    indice.sort(key=lambda x: -x["unidades"])
    for i in indice[:10]:
        print(f"  {i['obra']:50} {i['unidades']:3d}")


if __name__ == "__main__":
    main()
