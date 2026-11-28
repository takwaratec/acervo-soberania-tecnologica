#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Revisão dirigida: unidades em que o tipo declarado briga com o sinal de porcentagem.

Achado da auditoria: umidade de 43% e 64% foi declarada `NAO_MEDIDA`, e um aumento de 40% foi tipado
como `CONTAGEM`. Os dois erros têm a mesma raiz — o sinal `%` no texto não foi levado em conta na
hora de decidir o tipo.

Este script separa, por obra, as unidades suspeitas em dois grupos:
  A) `NAO_MEDIDA` cujo texto tem `%` — pode ser medida excluída por engano;
  B) `ACEITA`/`CONTAGEM` cujo texto tem `%` — pode ser percentual tipado como contagem.
Saída legível por obra em `revisao_pct/<obra>.md`, com o texto integral para re-decisão.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
OUT = BASE / "revisao_pct"
PCT = re.compile(r"\d+\s*%")


def main():
    OUT.mkdir(exist_ok=True)
    por_obra = {}
    for f in sorted(ENQ.glob("*.json")):
        if f.name == "INDICE.json":
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        sus = []
        for u in d["unidades"]:
            t = u.get("texto_fonte") or ""
            if not PCT.search(t):
                continue
            vt = u.get("valor_tipado") or {}
            tipo = vt.get("tipo")
            if tipo == "NAO_MEDIDA" or (u.get("decisao") == "ACEITA" and tipo == "CONTAGEM"):
                sus.append((u, tipo, u.get("decisao")))
        if sus:
            por_obra[f.stem] = sus

    indice = []
    for slug, sus in por_obra.items():
        linhas = [f"# Revisão de percentual — {slug}", "",
                  f"{len(sus)} unidades com sinal de porcentagem no texto cujo tipo declarado não é PERCENTUAL.", "",
                  "Regra: todo `x%` é percentual. Percentual sem universo declarado no próprio trecho vai para",
                  "EXCLUIDA com motivo. Se o texto declara o universo, vira ACEITA/PERCENTUAL com denominador",
                  "literal. Contagem só quando o número principal **não** é a porcentagem.", ""]
        for u, tipo, dec in sus:
            vt = u.get("valor_tipado") or {}
            linhas += [f"## {u['unidade_id']} · p.{u.get('pagina')} · hoje: {dec}/{tipo}",
                       f"variavel hoje: {vt.get('variavel')!r} · unidade: {vt.get('unidade_de_medida')!r} · "
                       f"denominador: {vt.get('denominador')!r}", "", "```", (u.get("texto_fonte") or "").strip(), "```", ""]
        p = OUT / f"{slug}.md"
        p.write_text("\n".join(linhas), encoding="utf-8")
        indice.append({"obra": slug, "suspeitas": len(sus), "arquivo": str(p), "bytes": p.stat().st_size})

    (OUT / "INDICE_REVISAO.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
    print("obras com suspeita:", len(indice), "| unidades:", sum(i["suspeitas"] for i in indice))
    for i in sorted(indice, key=lambda x: -x["suspeitas"])[:8]:
        print(f"  {i['obra'][:44]:46} {i['suspeitas']:4d}")


if __name__ == "__main__":
    main()
