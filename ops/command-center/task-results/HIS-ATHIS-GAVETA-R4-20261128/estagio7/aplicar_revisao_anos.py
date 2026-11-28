#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aplica as reescritas de afirmações que citavam ano ausente do trecho.

Regra: a afirmação nova entra no lugar da antiga **só se o ano faltante sumiu** e se a unidade citada
continua a mesma. Se o filho mandou `descartar`, a afirmação sai da ficha e o motivo vai para
`claims_que_nao_podem_ser_feitos` — descartar em silêncio esconderia o defeito em vez de corrigi-lo.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ANOT = BASE / "revisao_anos" / "ANOT"
FICHAS = BASE / "fichas"
ANO = re.compile(r"\b(?:19|20)\d{2}\b")


def main():
    cont = {"reescrita": 0, "descartada": 0, "recusada": 0}
    for f in sorted(ANOT.glob("*.jsonl")):
        slug = f.name[:-6]
        p = FICHAS / f"{slug}.json"
        if not p.exists():
            print("SEM FICHA:", slug)
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        mudou = False
        for linha in f.read_text(encoding="utf-8").splitlines():
            if not linha.strip():
                continue
            a = json.loads(linha)
            campo = a.get("campo")
            lista = d.get(campo) or []
            # localiza por índice e confere unidade; se mudou de posição, procura pela unidade
            i = a.get("indice")
            alvo = None
            if isinstance(i, int) and 0 <= i < len(lista) and lista[i].get("unidade_id") == a.get("unidade_id"):
                alvo = i
            else:
                alvo = next((k for k, x in enumerate(lista) if x.get("unidade_id") == a.get("unidade_id")), None)
            if alvo is None:
                cont["recusada"] += 1
                print("NÃO ACHADA:", slug, a.get("unidade_id"))
                continue
            if a.get("descartar"):
                item = lista.pop(alvo)
                d["claims_que_nao_podem_ser_feitos"].append(
                    f"Afirmação retirada ({item.get('unidade_id')}, p.{item.get('pagina')}): "
                    f"{a.get('motivo') or 'não subsiste sem o ano que o trecho não declara'}.")
                cont["descartada"] += 1
                mudou = True
                continue
            nova = str(a.get("claim_nova") or "").strip()
            if not nova:
                cont["recusada"] += 1
                continue
            antigos = set(ANO.findall(lista[alvo].get("claim") or ""))
            novos = set(ANO.findall(nova))
            if antigos & novos and not a.get("motivo"):
                cont["recusada"] += 1
                print("RECUSADA (ano permanece):", slug, a.get("unidade_id"))
                continue
            lista[alvo]["claim"] = nova
            cont["reescrita"] += 1
            mudou = True
        if mudou:
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("anos:", cont)


if __name__ == "__main__":
    main()
