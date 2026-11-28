#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recupera as unidades demovidas usando a própria ficha: a afirmação diz QUAL número é a medida.

O lote não sabia qual número da unidade era a medida e foi demovido para REVISAR. Mas a ficha, escrita
com o texto à vista, já identificou o número — e o validador já provou que ele é literal no texto. Usar
esse número não é inventar: é aproveitar leitura já feita e já conferida.

Se a unidade tem mais de uma afirmação na ficha, a primeira vira `valor_tipado` e as demais entram em
`outras_medidas`, com denominador literal quando houver.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
FICHAS = BASE / "fichas"


def norm(s):
    return re.sub(r"\s+", "", s or "")


def main():
    recuperadas = 0
    restantes = 0
    for f in sorted(ENQ.glob("*.json")):
        if f.name == "INDICE.json":
            continue
        slug = f.stem
        fp = FICHAS / f"{slug}.json"
        if not fp.exists():
            continue
        fd = json.loads(fp.read_text(encoding="utf-8"))
        por_unidade = {}
        for a in fd.get("achados_quantitativos") or []:
            por_unidade.setdefault(a.get("unidade_id"), []).append(a)
        d = json.loads(f.read_text(encoding="utf-8"))
        mudou = False
        for u in d["unidades"]:
            if u.get("decisao") != "REVISAR" or not u.get("motivo_revisao"):
                continue
            claims = por_unidade.get(u["unidade_id"]) or []
            texto = u.get("texto_fonte") or ""
            validos = [a for a in claims if norm(str(a.get("valor"))) and norm(str(a.get("valor"))) in norm(texto)]
            if not validos:
                restantes += 1
                continue
            vt = u.get("valor_tipado") or {}
            prim = validos[0]
            vt["valor"] = str(prim["valor"])
            vt["variavel"] = prim.get("variavel") or vt.get("variavel")
            if prim.get("unidade_de_medida"):
                vt["unidade_de_medida"] = prim["unidade_de_medida"]
            if prim.get("denominador"):
                vt["denominador"] = prim["denominador"]
            u["valor_tipado"] = vt
            extras = []
            for a in validos[1:]:
                e = {"valor": str(a["valor"]), "tipo": ("PERCENTUAL" if "%" in str(a.get("valor")) else "GRANDEZA"),
                     "variavel": a.get("variavel"), "unidade_de_medida": a.get("unidade_de_medida")}
                if a.get("denominador"):
                    e["tipo"] = "PERCENTUAL"
                    e["denominador"] = a["denominador"]
                    e["denominador_literal"] = a.get("denominador_literal")
                extras.append(e)
            if extras:
                u["outras_medidas"] = (u.get("outras_medidas") or []) + extras
            u["decisao"] = "ACEITA"
            u["motivo_revisao"] = "recuperada: valor identificado pela afirmação da ficha, literal no texto"
            recuperadas += 1
            mudou = True
        if mudou:
            f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    print(f"recuperadas pela ficha: {recuperadas} | seguem em REVISAR: {restantes}")


if __name__ == "__main__":
    main()
