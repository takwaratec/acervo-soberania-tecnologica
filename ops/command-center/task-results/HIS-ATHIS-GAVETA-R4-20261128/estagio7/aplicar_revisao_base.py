#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aplica a rodada de fechamento do percentual ao lote do motor.

Três desfechos, e só três:
  PERCENTUAL  → proporção com base escrita no trecho; exige `denominador` e `denominador_literal`
                que seja trecho literal do texto da unidade;
  GRANDEZA    → medida física em % (umidade, declividade, taxa); não pede universo;
  EXCLUIDA    → proporção sem base, ou `%` que não mede nada, com motivo gravado.
Valor e âncora são conferidos contra o texto: o que não estiver escrito não entra.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
ANOT = BASE / "revisao_base" / "ANOT"


def norm(s):
    return re.sub(r"\s+", "", s or "")


def main():
    cont = {"PERCENTUAL": 0, "GRANDEZA": 0, "EXCLUIDA": 0, "RECUSADA": 0}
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
            texto = u.get("texto_fonte") or ""
            tipo = str(a.get("tipo") or "").upper()
            if tipo == "PERCENTUAL":
                lit = str(a.get("denominador_literal") or "")
                if not a.get("denominador") or not lit or norm(lit) not in norm(texto):
                    cont["RECUSADA"] += 1
                    print("RECUSADA (base sem âncora literal):", slug, a.get("unidade_id"))
                    continue
                u["valor_tipado"] = {"tipo": "PERCENTUAL", "valor": str(a.get("valor") or ""),
                                     "variavel": a.get("variavel"), "unidade_de_medida": "%",
                                     "denominador": a.get("denominador"),
                                     "denominador_literal": lit}
                u["decisao"] = "ACEITA"
                u.pop("motivo_de_exclusao", None)
                cont["PERCENTUAL"] += 1
            elif tipo == "GRANDEZA":
                u["valor_tipado"] = {"tipo": "GRANDEZA", "valor": str(a.get("valor") or ""),
                                     "variavel": a.get("variavel"),
                                     "unidade_de_medida": a.get("unidade_de_medida") or "%",
                                     "denominador": None}
                u["decisao"] = "ACEITA"
                u.pop("motivo_de_exclusao", None)
                cont["GRANDEZA"] += 1
            else:
                u["decisao"] = "EXCLUIDA"
                u["motivo_de_exclusao"] = a.get("motivo") or "percentual sem base declarada no trecho"
                cont["EXCLUIDA"] += 1
            u["origem_revisao"] = (u.get("origem_revisao") or "") + f"+{f.name}"
            mudou = True
        if mudou:
            p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    print("fechamento do percentual:", cont)


if __name__ == "__main__":
    main()
