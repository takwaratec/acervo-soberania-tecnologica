#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Separa as afirmações de ficha que citam ano ausente do trecho citado.

Achado da auditoria: a ficha de `bastos-2023` afirmava "em 2021" quando a unidade diz apenas "Na época".
O ano veio da memória do redator, não da fonte. Aqui cada afirmação dessas é isolada com o texto da
unidade, para que o ano saia da frase ou a frase saia da ficha.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
FICHAS = BASE / "fichas"
OUT = BASE / "revisao_anos"
ANO = re.compile(r"\b(?:19|20)\d{2}\b")


def main():
    OUT.mkdir(exist_ok=True)
    itens = []
    for f in sorted(FICHAS.glob("*.json")):
        if f.name.startswith(("CONFERENCIA", "MANIFESTO", "_", "AUTORIA", "REVISAR")):
            continue
        slug = f.stem
        d = json.loads(f.read_text(encoding="utf-8"))
        p = ENQ / f"{slug}.json"
        if not p.exists():
            continue
        E = {u["unidade_id"]: u for u in json.loads(p.read_text(encoding="utf-8"))["unidades"]}
        for campo in ("achados_quantitativos", "achados_qualitativos"):
            for i, a in enumerate(d.get(campo) or []):
                u = E.get(a.get("unidade_id"))
                if not u:
                    continue
                txt = u.get("texto_fonte") or ""
                anos = set(ANO.findall(a.get("claim") or ""))
                falta = sorted(y for y in anos if y not in txt and str(d.get("ano")) != y)
                if falta:
                    itens.append({"obra": slug, "campo": campo, "indice": i, "unidade_id": a.get("unidade_id"),
                                  "pagina": a.get("pagina"), "anos_faltando": falta,
                                  "claim": a.get("claim"), "texto": txt[:1200]})
    por_obra = {}
    for it in itens:
        por_obra.setdefault(it["obra"], []).append(it)
    for slug, lista in por_obra.items():
        linhas = [f"# Anos sem lastro — {slug}", "",
                  f"{len(lista)} afirmações citam ano que o trecho citado não contém.", "",
                  "Para cada: reescreva a frase **sem o ano**, mantendo todo o resto; se a frase não subsiste",
                  "sem o ano, marque `descartar: true`. Nunca troque o ano por outro. Nunca acrescente dado.", ""]
        for it in lista:
            linhas += [f"## {it['unidade_id']} · p.{it['pagina']} · {it['campo']}[{it['indice']}] · anos ausentes: {', '.join(it['anos_faltando'])}",
                       f"afirmação atual: {it['claim']}", "", "texto da unidade:", "```", it["texto"].strip(), "```", ""]
        (OUT / f"{slug}.md").write_text("\n".join(linhas), encoding="utf-8")
    (OUT / "INDICE_ANOS.json").write_text(json.dumps(
        [{"obra": s, "claims": len(v)} for s, v in sorted(por_obra.items(), key=lambda kv: -len(kv[1]))],
        ensure_ascii=False, indent=1), encoding="utf-8")
    print("obras:", len(por_obra), "| claims:", len(itens))


if __name__ == "__main__":
    main()
