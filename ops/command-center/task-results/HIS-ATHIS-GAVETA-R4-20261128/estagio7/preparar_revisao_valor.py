#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prepara a fila de leitura do valor: unidades medidas onde o NÚMERO da medida não foi identificado.

O gate novo exige que todo valor tipado traga o número, literal no texto. As 1.333 unidades que ficaram
em REVISAR têm variável e unidade, mas o número ficou em aberto porque a unidade contém vários. Aqui cada
uma vai para leitura com o texto à vista, para que o número seja escolhido — não adivinhado.
"""
from __future__ import annotations
import json
from collections import Counter
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
OUT = BASE / "revisao_valor"


def main():
    fila = json.loads((BASE / "FILA_VALOR.json").read_text(encoding="utf-8"))
    por_obra = {}
    for it in fila:
        por_obra.setdefault(it["obra"], []).append(it)
    OUT.mkdir(exist_ok=True)
    (OUT / "ANOT").mkdir(exist_ok=True)
    indice = []
    for slug, itens in por_obra.items():
        linhas = [f"# Valor da medida — {slug}", "",
                  f"{len(itens)} unidades com variável e unidade declaradas, mas sem o número da medida.", "",
                  "Para cada: escolha **um** número do texto que seja a medida descrita pela variável, copiado",
                  "literalmente. Se nenhum número servir (a variável não corresponde a número algum), marque",
                  "`descartar: true` com motivo. Não invente, não converta unidade, não some.", ""]
        for it in itens:
            linhas += [f"## {it['unidade_id']} · p.{it['pagina']} · hoje {it['tipo']}",
                       f"variável declarada: {it['variavel']!r} · unidade: {it['unidade_de_medida']!r}",
                       f"números no texto: {', '.join(it['numeros'])}", "",
                       "```", (it.get("texto") or "").strip(), "```", ""]
        (OUT / f"{slug}.md").write_text("\n".join(linhas), encoding="utf-8")
        indice.append({"obra": slug, "unidades": len(itens)})
    (OUT / "INDICE_VALOR.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
    indice.sort(key=lambda x: -x["unidades"])
    print("obras:", len(indice), "| unidades:", sum(i["unidades"] for i in indice))
    for i in indice[:12]:
        print(f"  {i['obra']:50} {i['unidades']:4d}")


if __name__ == "__main__":
    main()
