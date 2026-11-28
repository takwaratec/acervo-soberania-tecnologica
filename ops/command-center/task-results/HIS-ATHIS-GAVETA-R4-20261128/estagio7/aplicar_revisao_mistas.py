#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aplica a re-decisão das unidades mistas (percentual excluído + contagem preservada).

Aceita o valor só se ele aparecer literalmente no texto da unidade: contagem inventada não entra.
Grava `valores_excluidos` com o percentual e o motivo, de modo que a exclusão do percentual fique
registrada na própria unidade — não se apaga o número, declara-se por que ele não sustenta afirmação.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
ANOT = BASE / "revisao_mistas" / "ANOT"


def main():
    aplicadas = nao_literal = 0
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
            if str(a.get("decisao", "")).upper() != "ACEITA":
                u["decisao"] = "EXCLUIDA"
                u["motivo_de_exclusao"] = a.get("motivo") or "unidade mista sem contagem que sustente afirmação"
                u["origem_revisao"] = f.name
                aplicadas += 1
                mudou = True
                continue
            valor = str(a.get("valor") or "").strip()
            texto = (u.get("texto_fonte") or "")
            if not valor or re.sub(r"\s+", "", valor) not in re.sub(r"\s+", "", texto):
                nao_literal += 1
                print("VALOR NÃO LITERAL:", slug, a.get("unidade_id"), repr(valor))
                continue
            u["valor_tipado"] = {"tipo": "CONTAGEM", "valor": valor, "variavel": a.get("variavel"),
                                 "unidade_de_medida": a.get("unidade_de_medida"), "denominador": None}
            u["decisao"] = "ACEITA"
            u["valores_excluidos"] = [{"valor": v, "motivo": a.get("motivo") or "percentual sem universo declarado no texto"}
                                      for v in (a.get("valores_excluidos") or [])]
            u.pop("motivo_de_exclusao", None)
            u["origem_revisao"] = f.name
            aplicadas += 1
            mudou = True
        if mudou:
            p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    print("aplicadas:", aplicadas, "| valor não literal recusado:", nao_literal)


if __name__ == "__main__":
    main()
