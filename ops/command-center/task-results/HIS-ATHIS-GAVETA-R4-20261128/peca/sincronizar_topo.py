#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sincroniza os campos de topo de cada unidade com a tipagem interna, e devolve medidas secundárias.

Motivo medido: quando uma unidade é retipada (ex.: CONTAGEM → PERCENTUAL), o objeto `valor_tipado` muda e os
campos de topo (`variavel`, `unidade_de_medida`, `denominador`, `valor`) ficam parados na tipagem anterior.
O resultado é uma unidade que diz uma coisa no topo e outra dentro — e a auditoria pega, com razão.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"

MAPA = {"valor": "valor", "variavel": "variavel", "unidade_de_medida": "unidade_de_medida",
        "denominador": "denominador"}


def medir():
    """Modo conferência: quantas unidades têm topo diferente da tipagem interna. Zero é afirmação reprodutível."""
    divergentes = 0
    total = 0
    detalhe = []
    for f in sorted(ENQ.glob("*.json")):
        if f.name == "INDICE.json":
            continue
        for u in json.loads(f.read_text(encoding="utf-8"))["unidades"]:
            total += 1
            vt = u.get("valor_tipado") or {}
            campos = [c for c, o in MAPA.items() if u.get(c) != vt.get(o)]
            if campos:
                divergentes += 1
                detalhe.append({"unidade_id": u["unidade_id"], "campos": campos})
    saida = {"unidades": total, "divergentes": divergentes,
             "criterio": "campos de topo (valor, variavel, unidade_de_medida, denominador) iguais ao valor_tipado",
             "script": "sincronizar_topo.py --check", "amostra": detalhe[:10]}
    (BASE / "SINCRONIA_TOPO.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"unidades: {total} | divergentes: {divergentes}")
    return 0 if divergentes == 0 else 1


def main():
    if "--check" in sys.argv:
        return medir()
    corrigidas = 0
    for f in sorted(ENQ.glob("*.json")):
        if f.name == "INDICE.json":
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        mudou = False
        for u in d["unidades"]:
            vt = u.get("valor_tipado") or {}
            for campo, origem in MAPA.items():
                alvo = vt.get(origem)
                if u.get(campo) != alvo:
                    if u.get(campo) is not None or alvo is not None:
                        print(f"  {u['unidade_id']}: {campo} {u.get(campo)!r} -> {alvo!r}")
                        u[campo] = alvo
                        corrigidas += 1
                        mudou = True
        if mudou:
            f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    print(f"campos sincronizados: {corrigidas}")


if __name__ == "__main__":
    sys.exit(main())
