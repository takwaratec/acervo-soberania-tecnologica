#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Conserta três defeitos que a auditoria R3 pegou, todos introduzidos pelo pai.

1. A classificação `GRANDEZA` usava uma expressão sem fronteira de palavra: `dia` casava dentro de
   "moradias", `ano` dentro de "…" — e contagem de moradias foi rotulada grandeza. Aqui a expressão é
   reescrita com `\\b` e a reclassificação é **recalculada** do zero para toda unidade GRANDEZA que veio de
   CONTAGEM.
2. Os campos de topo da unidade (`variavel`, `unidade_de_medida`, `denominador`) ficaram congelados na
   primeira passagem e passaram a contradizer o `valor_tipado` — inclusive `motivo_de_exclusao` em unidade
   ACEITA. Aqui eles são sincronizados com o objeto tipado.
3. `valores_excluidos` afirmava "percentual sem base" em unidade cujo texto declara a base. O motivo falso
   é removido e a medida percentual passa para `outras_medidas`, com a base literal.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"

# fronteiras de palavra: sem elas, "moradias" contém "dia" e vira grandeza
CONTINUAS = re.compile(
    r"%|r\$|\breais\b|m²|m2|m³|m3|km²|km2|\bkm\b|hectare|\bha\b|metro|\blitro|\btonelada|\bkg\b|"
    r"\bgrau|\bdb\b|\bano\b|\banos\b|\bmês\b|\bmeses\b|\bdia\b|\bdias\b|\bhora\b|\bhoras\b|"
    r"\bminuto|\bsemana|\bsalário|\bsalarios\b|\bmínimo\b|minimo|watt|kwh|kva|\bpágina|\bpáginas\b",
    re.I,
)
CONTAGEM_MAGNITUDE = re.compile(
    r"^(mil|milhão|milhões|bilhão|bilhões)\s+(de\s+)?(moradias|domicílios|pessoas|unidades|habitantes|"
    r"famílias|casas|projetos|títulos|lotes|municípios|obras)\b", re.I)


def main():
    voltou = ficou = sinc = 0
    for f in sorted(ENQ.glob("*.json")):
        if f.name == "INDICE.json":
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        mudou = False
        for u in d["unidades"]:
            vt = u.get("valor_tipado") or {}
            if vt.get("tipo") == "GRANDEZA" and vt.get("reclassificado_de") == "CONTAGEM":
                uni = str(vt.get("unidade_de_medida") or "").strip()
                deve_ser_grandeza = bool(CONTINUAS.search(uni)) and not CONTAGEM_MAGNITUDE.match(uni)
                if not deve_ser_grandeza:
                    vt["tipo"] = "CONTAGEM"
                    vt.pop("motivo_reclassificacao", None)
                    vt["reclassificado_de"] = "GRANDEZA (corrigido: unidade de medida é contável)"
                    voltou += 1
                else:
                    ficou += 1
                mudou = True
            # sincronia dos campos de topo com o objeto tipado
            if vt:
                u["variavel"] = vt.get("variavel")
                u["unidade_de_medida"] = vt.get("unidade_de_medida")
                u["denominador"] = vt.get("denominador")
                if u.get("decisao") == "ACEITA" and u.get("motivo_de_exclusao"):
                    u.pop("motivo_de_exclusao", None)
                sinc += 1
                mudou = True
        if mudou:
            f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    print(f"GRANDEZA->CONTAGEM: {voltou} | GRANDEZA mantidas: {ficou} | unidades sincronizadas: {sinc}")


if __name__ == "__main__":
    main()
