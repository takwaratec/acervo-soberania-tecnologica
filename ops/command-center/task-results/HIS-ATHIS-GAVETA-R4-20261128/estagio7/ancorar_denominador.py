#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ancora o denominador de cada achado numa frase literal do texto.

O que o validador não consegue fazer é julgar se a base existe no texto — isso exige leitura (a auditoria
pegou um caso: base "acesso ao crédito rural antes do programa" que o trecho não declarava). O que ele
**pode** exigir é que todo denominador venha acompanhado de `denominador_literal`: a frase exata, copiada
do texto da unidade, que contém o valor. Aí a conferência deixa de ser opinião: ou a frase existe no texto,
ou o denominador não está ancorado.

Este script preenche `denominador_literal` com a frase do texto que contém o valor e, quando nenhuma frase
contém o valor, rebaixa o achado: `denominador` vira null e o achado entra em `revisar_denominador`.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
FICHAS = BASE / "fichas"


def frases(t: str):
    partes = re.split(r"(?<=[.!?;])\s+|\n+", t)
    return [p.strip() for p in partes if p.strip()]


def main():
    cache = {}
    revisar = []
    total = sem_frase = 0
    for f in sorted(FICHAS.glob("*.json")):
        if f.name.startswith(("CONFERENCIA", "MANIFESTO", "_", "AUTORIA")):
            continue
        slug = f.stem
        if slug not in cache:
            d = json.loads((ENQ / f"{slug}.json").read_text(encoding="utf-8"))
            cache[slug] = {u["unidade_id"]: u for u in d["unidades"]}
        unis = cache[slug]
        d = json.loads(f.read_text(encoding="utf-8"))
        mudou = False
        for a in d.get("achados_quantitativos") or []:
            total += 1
            val = str(a.get("valor") or "").strip()
            u = unis.get(a.get("unidade_id"))
            if not u or not val:
                continue
            txt = u.get("texto_fonte") or ""
            alvo = re.sub(r"\s+", "", val)
            achada = None
            for fr in frases(txt):
                if re.sub(r"\s+", "", fr).find(alvo) >= 0:
                    achada = fr
                    break
            if achada:
                a["denominador_literal"] = achada[:300]
                mudou = True
            elif a.get("denominador"):
                sem_frase += 1
                revisar.append({"obra": slug, "unidade_id": a.get("unidade_id"), "valor": val,
                                "denominador": a.get("denominador"), "claim": a.get("claim")})
                a["denominador"] = None
                a.pop("denominador_literal", None)
                mudou = True
        if mudou:
            f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    (FICHAS / "REVISAR_DENOMINADOR.json").write_text(json.dumps(revisar, ensure_ascii=False, indent=1),
                                                     encoding="utf-8")
    print(f"achados quantitativos: {total} | com frase de valor ancorada: {total - sem_frase} | "
          f"rebaixados por falta de frase: {sem_frase}")


if __name__ == "__main__":
    main()
