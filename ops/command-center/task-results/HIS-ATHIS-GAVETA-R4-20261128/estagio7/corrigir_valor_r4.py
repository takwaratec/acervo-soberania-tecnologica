#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Quarto achado da auditoria: unidade ACEITA sem `valor` no `valor_tipado`.

O `valor_tipado` dizia a variável e a unidade, mas não dizia **qual número** é a medida. Isso não é
tipagem: é rótulo. Duas correções, na ordem da honestidade:

1. **Um único número no texto** → preenche `valor` com ele. Não há escolha a fazer, logo não há invenção.
2. **Dois ou mais números** → a unidade **não é admitida**: volta para `REVISAR`, com motivo, e entra na
   fila de leitura `FILA_VALOR.json`. O corpus perde tamanho agora e não ganha número inventado.
"""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
sys.path.insert(0, "/Users/fabiotakwara/Takwara/worktrees/TakwaraTec-Laboratorio-Editorial/his-athis-r4-r1/ops/command-center/metodo")
from motor_r38 import valores_do_texto  # noqa: E402


def main():
    preenchidas = demovidas = 0
    fila = []
    for f in sorted(ENQ.glob("*.json")):
        if f.name == "INDICE.json":
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        mudou = False
        for u in d["unidades"]:
            vt = u.get("valor_tipado") or {}
            if vt.get("tipo") not in ("CONTAGEM", "GRANDEZA", "PERCENTUAL"):
                continue
            if str(vt.get("valor") or "").strip():
                continue
            texto = u.get("texto_fonte") or ""
            vals, _ = valores_do_texto(texto, u.get("locale"))
            vals = {v for v in vals if not re.fullmatch(r"(19|20)\d{2}", v)}
            if len(vals) == 1:
                vt["valor"] = next(iter(vals))
                preenchidas += 1
            else:
                u["decisao"] = "REVISAR"
                u["motivo_revisao"] = ("valor não extraído: a unidade tem vários números e o número da medida "
                                       "não foi identificado")
                fila.append({"obra": f.stem, "unidade_id": u["unidade_id"], "pagina": u.get("pagina"),
                             "tipo": vt.get("tipo"), "variavel": vt.get("variavel"),
                             "unidade_de_medida": vt.get("unidade_de_medida"),
                             "numeros": sorted(vals), "texto": texto[:1500]})
                demovidas += 1
            mudou = True
        if mudou:
            f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    (BASE / "FILA_VALOR.json").write_text(json.dumps(fila, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"valor preenchido (número único): {preenchidas} | demovidas para REVISAR: {demovidas}")


if __name__ == "__main__":
    main()
