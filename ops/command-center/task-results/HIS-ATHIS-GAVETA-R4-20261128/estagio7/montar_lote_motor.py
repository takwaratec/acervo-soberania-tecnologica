#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Monta o lote no formato do motor R38 a partir dos parágrafos extraídos.

O motor exige `enumeracao/INDICE.json` + um arquivo por documento com `unidades` no modelo de
evidência, mais `ANCORAS.json` e `CRIVO.json` na raiz do lote. Este script produz isso para as 50
obras, usando o **emissor oficial** (`emissor_r38.emitir`), que preenche só o que a estrutura
permite e marca REVISAR/UNKNOWN no que exige leitura.

Duas decisões declaradas:
  - `unidade_id` é prefixado com o slug da obra (senão dois documentos colidem no mesmo id);
  - `locale` é inferido por marcadores lexicais e **declarado** no índice — PT ou EN, nunca adivinhado
    por documento individual sem registro.
"""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

W = Path("/Users/fabiotakwara/Takwara/worktrees/TakwaraTec-Laboratorio-Editorial/his-athis-r4-r1")
sys.path.insert(0, str(W / "ops/command-center/metodo"))
from emissor_r38 import emitir  # noqa: E402

PT = re.compile(r"\b(não|com|para|habitação|assistência|técnica|moradia|urbana|pesquisa|"
                r"entrevista|família|obra|projeto|município|política|dados)\b", re.I)
EN = re.compile(r"\b(the|and|with|housing|research|study|which|between|however|results)\b", re.I)


RUNS = re.compile(r"[_.\-–—]{4,}")


def sanear(t: str):
    """Colapsa sequências de pontuação longa (linhas de assinatura, pontilhado de sumário).

    Sem isso, o emissor entra em backtracking catastrófico: medido, um parágrafo de folha de
    aprovação com quatro sequências de 47 underscores travou por mais de 4 s sem terminar; com a
    sequência colapsada, o mesmo texto sai em 0,00 s. A transformação é declarada em cada unidade.
    """
    novo = re.sub(r"\s+", " ", RUNS.sub(" ", t)).strip()
    return novo, novo != t


def locale_do_texto(textos):
    t = " ".join(textos[:400])
    pt, en = len(PT.findall(t)), len(EN.findall(t))
    return "PT" if pt >= en else "EN"


def main():
    base = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
    lote = base / "lote_gaveta"
    dst = base / "lote_motor"
    (dst / "enumeracao").mkdir(parents=True, exist_ok=True)

    ancoras_todas, rotulos_todos, docs, total = [], [], [], 0
    for f in sorted(lote.glob("*/PARAGRAFOS.json")):
        slug = f.parent.name
        d = json.loads(f.read_text(encoding="utf-8"))
        unidades_par = d["unidades"]
        ancoras = [{"unidade_id": f"{slug}:{u['unidade_id']}", "documento": d["documento"],
                    "pagina": u["pagina"], "trecho_literal": u["trecho_literal"],
                    "bloco_id": u["unidade_id"], "regiao_pagina": "corpo"} for u in unidades_par]
        loc = locale_do_texto([a["trecho_literal"] for a in ancoras])
        saneadas = 0
        for a in ancoras:
            novo, mudou = sanear(a["trecho_literal"])
            a["trecho_literal"] = novo
            saneadas += int(mudou)
        rotulos = {a["unidade_id"]: "corpo" for a in ancoras}
        emitido = emitir(ancoras, rotulos, slug)
        # locale declarado (o emissor usa tabela fixa; aqui a declaração é por documento)
        for u in emitido["unidades"]:
            u["locale"] = loc
            u["saneamento"] = "runs de pontuação colapsados" if saneadas else "nenhum"
        arq = f"{slug}.json"
        (dst / "enumeracao" / arq).write_text(json.dumps(
            {"documento": d["documento"], "locale": loc, "total_unidades": len(emitido["unidades"]),
             "unidades": emitido["unidades"]}, ensure_ascii=False), encoding="utf-8")
        docs.append({"arquivo": arq, "documento": d["documento"], "locale": loc, "unidades_saneadas": saneadas,
                     "total_unidades": len(emitido["unidades"]), "paginas": d["paginas"]})
        ancoras_todas.extend(ancoras)
        rotulos_todos.extend({"ancora_id": a["unidade_id"], "bloco_id": a["bloco_id"],
                              "pagina": a["pagina"], "rotulo": "corpo"} for a in ancoras)
        total += len(emitido["unidades"])

    (dst / "ANCORAS.json").write_text(json.dumps({"ancoras": ancoras_todas}, ensure_ascii=False), encoding="utf-8")
    (dst / "CRIVO.json").write_text(json.dumps({"rotulos": rotulos_todos}, ensure_ascii=False), encoding="utf-8")
    (dst / "enumeracao" / "INDICE.json").write_text(json.dumps(
        {"lote_id": "LOTE-GAVETA-HIS-ATHIS-R4-20261128", "documentos": docs,
         "total_unidades": total, "regra": "unidade_id prefixado pelo slug; locale declarado por documento"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"documentos={len(docs)} unidades={total}")
    print("locales:", {d["locale"] for d in docs})


if __name__ == "__main__":
    main()
