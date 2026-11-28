#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Separa CONTAGEM (coisa que se conta) de GRANDEZA (coisa que se mede).

Achado da auditoria: "1 milhão de hectares", "R$ 205,85", "134 dias" estavam todos rotulados
`CONTAGEM`. Hectare, real e dia não se contam — medem-se. O rótulo errado não muda o número, mas muda
o que o corpus afirma ser capaz de somar, e é o tipo de imprecisão que a curadoria herdaria.

Regra aplicada aqui, por unidade de medida declarada:
  unidade contável (famílias, unidades, pessoas, domicílios, projetos, títulos...) → CONTAGEM
  qualquer outra (R$, m², km, hectares, anos, dias, %, salários mínimos...)          → GRANDEZA
Percentual continua PERCENTUAL e continua exigindo universo; percentual sem universo fica para a
revisão de base, não é tocado aqui.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"

CONTINUAS = re.compile(
    r"%|r\$|reais|m²|m2|m³|m3|km²|km2|km|hectare|\bha\b|metro|litro|tonelada|\bkg\b|\bgrau|\bdb\b|"
    r"ano|mês|meses|dia|hora|minuto|semana|salário|minimo|mínimo|watt|kwh|kva|milhão|milhões|bilhão|"
    r"mil\b|unidade federativa|\bgb\b|\bmb\b|página|páginas",
    re.I,
)


def main():
    virou = {}
    for f in sorted(ENQ.glob("*.json")):
        if f.name == "INDICE.json":
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        mudou = 0
        for u in d["unidades"]:
            vt = u.get("valor_tipado") or {}
            if vt.get("tipo") != "CONTAGEM":
                continue
            uni = str(vt.get("unidade_de_medida") or "").strip()
            if uni and CONTINUAS.search(uni):
                vt["tipo"] = "GRANDEZA"
                vt["reclassificado_de"] = "CONTAGEM"
                vt["motivo_reclassificacao"] = f"unidade de medida {uni!r} não é contável: é grandeza"
                mudou += 1
        if mudou:
            f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
            virou[f.stem] = mudou
    print("obras alteradas:", len(virou), "| unidades CONTAGEM -> GRANDEZA:", sum(virou.values()))


if __name__ == "__main__":
    main()
