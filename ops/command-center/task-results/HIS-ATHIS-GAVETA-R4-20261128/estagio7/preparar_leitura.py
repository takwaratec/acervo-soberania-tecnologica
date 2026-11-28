#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prepara a leitura delegada: um arquivo por obra com SÓ as unidades que o motor reprovou.

Por que recortar: de 18.176 unidades, 9.240 têm achado em G3 ou G5. Mandar o lote inteiro para cada
filho gasta contexto com o que já passa. O recorte é feito pelo achado do motor, não por estimativa.

Saída por obra em `leitura/<slug>.md`:
  - cabeçalho com obra, página, total de unidades a anotar
  - uma seção por unidade: id, página, texto literal
E `leitura/INDICE_LEITURA.json` com a contagem por obra, para o gate do pai conferir depois.
"""
from __future__ import annotations
import collections
import json
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor" / "enumeracao"
OUT = BASE / "leitura"


def main():
    gate = json.loads((BASE / "lote_motor" / "GATE.json").read_text(encoding="utf-8"))
    alvo = collections.defaultdict(set)
    tipo_de = collections.defaultdict(set)
    for a in gate["achados"]:
        if a.get("unidade"):
            alvo[a["unidade"].split(":")[0]].add(a["unidade"])
            tipo_de[a["unidade"]].add(a["tipo"])

    OUT.mkdir(exist_ok=True)
    indice = []
    for arq in sorted(ENQ.glob("*.json")):
        if arq.name == "INDICE.json":
            continue
        slug = arq.stem
        d = json.loads(arq.read_text(encoding="utf-8"))
        unidades = [u for u in d["unidades"] if u["unidade_id"] in alvo.get(slug, set())]
        if not unidades:
            continue
        linhas = [f"# Leitura — {slug}", "",
                  f"Obra: {d['documento']} · locale {d.get('locale')} · "
                  f"**{len(unidades)} unidades a anotar** (de {d['total_unidades']})", "",
                  "Cada unidade abaixo foi reprovada pelo motor por valor sem variável, sem unidade,",
                  "sem denominador ou número não declarado. Anote a partir do texto, sem inventar.", ""]
        for u in unidades:
            linhas.append(f"## {u['unidade_id']} · p.{u['pagina']}")
            linhas.append(f"achados: {', '.join(sorted(tipo_de[u['unidade_id']]))}")
            linhas.append("")
            linhas.append("```")
            linhas.append(u["texto_fonte"])
            linhas.append("```")
            linhas.append("")
        (OUT / f"{slug}.md").write_text("\n".join(linhas), encoding="utf-8")
        indice.append({"slug": slug, "documento": d["documento"], "unidades_a_anotar": len(unidades),
                       "unidades_totais": d["total_unidades"], "arquivo": f"{slug}.md"})

    (OUT / "INDICE_LEITURA.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
    print("obras com leitura:", len(indice))
    print("unidades a anotar:", sum(x["unidades_a_anotar"] for x in indice))
    print("maior obra:", max(indice, key=lambda x: x["unidades_a_anotar"])["slug"],
          max(x["unidades_a_anotar"] for x in indice))


if __name__ == "__main__":
    main()
