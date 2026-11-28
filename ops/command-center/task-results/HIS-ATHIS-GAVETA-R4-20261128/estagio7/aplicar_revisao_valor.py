#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aplica a identificação do número da medida nas 1.313 unidades da fila.

Aceita somente valor literal no texto da unidade; `descartar` mantém a unidade fora do corpus, com motivo.
Este script não "conserta" número: se o filho escolheu um número que não está no texto, a unidade volta a
ficar pendente — e o motivo registra isso.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
ANOTS = [BASE / "revisao_valor" / "ANOT", BASE / "revisao_valor2" / "ANOT"]
NUM = {"1": "um", "2": "dois", "3": "três", "4": "quatro", "5": "cinco", "6": "seis", "7": "sete",
       "8": "oito", "9": "nove", "10": "dez", "11": "onze", "12": "doze", "13": "treze", "14": "quatorze",
       "15": "quinze", "16": "dezesseis", "17": "dezessete", "18": "dezoito", "19": "dezenove", "20": "vinte"}


def normnum(s):
    return re.sub(r"[.,\s]", "", str(s or ""))


def main():
    ok = descartadas = recusadas = 0
    arquivos = sorted({x for d in ANOTS for x in d.glob("*.jsonl")})
    for f in arquivos:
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
            txt = u.get("texto_fonte") or ""
            if a.get("descartar"):
                u["decisao"] = "REVISAR"
                u["motivo_revisao"] = a.get("motivo") or "nenhum número do trecho corresponde à variável declarada"
                descartadas += 1
                mudou = True
                continue
            v = str(a.get("valor") or "").strip()
            # número escrito por extenso: aceita a palavra, que é o que está no texto
            if v in NUM and normnum(v) not in normnum(txt) and NUM[v] in txt.lower():
                v = NUM[v]
            if not v or normnum(v) not in normnum(txt):
                recusadas += 1
                print("RECUSADA (valor não literal):", slug, a.get("unidade_id"), repr(v))
                continue
            vt = u.get("valor_tipado") or {}
            vt["valor"] = v
            if a.get("variavel"):
                vt["variavel"] = a["variavel"]
            u["valor_tipado"] = vt
            u["decisao"] = "ACEITA"
            u["motivo_revisao"] = "valor identificado em leitura dirigida"
            ok += 1
            mudou = True
        if mudou:
            p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    print(f"aceitas: {ok} | descartadas (seguem fora do corpus): {descartadas} | recusadas por valor não literal: {recusadas}")


if __name__ == "__main__":
    main()
