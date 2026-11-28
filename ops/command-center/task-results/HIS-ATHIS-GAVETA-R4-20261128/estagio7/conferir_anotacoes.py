#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Conferência das anotações delegadas — o pai mede, não confia no relato do filho.

Para cada obra: unidades exigidas (achado G3/G5 do motor) × unidades realmente presentes nos JSONL,
com três medidas: linhas gravadas, ids únicos válidos, ids faltantes. Também acusa linha inválida,
campo obrigatório ausente e id que não pertence à obra (sinal de leitura do arquivo errado).
"""
from __future__ import annotations
import collections
import json
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
OBRIG = ["unidade_id", "pagina", "eh_medida", "variavel", "unidade_de_medida", "denominador",
         "papel_semantico", "decisao"]
PAPEIS = {"RESULTADO_OBSERVADO", "HIPOTESE", "EXPECTATIVA", "CITACAO_DE_TERCEIRO",
          "INFERENCIA_DOS_AUTORES", "LIMITE", "CONTEXTO", "UNKNOWN"}
DECISOES = {"ACEITA", "EXCLUIDA", "UNKNOWN"}


def main():
    gate = json.loads((BASE / "lote_motor" / "GATE.json").read_text(encoding="utf-8"))
    exig = collections.defaultdict(set)
    for a in gate["achados"]:
        if a.get("unidade"):
            exig[a["unidade"].split(":")[0]].add(a["unidade"])

    vistos = collections.defaultdict(set)
    rel = []
    problemas = []
    for f in sorted((BASE / "leitura" / "ANOT").glob("*.jsonl")):
        slug_arq = f.name.split(".p")[0]
        linhas = invalidas = 0
        for n, linha in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if not linha.strip():
                continue
            linhas += 1
            try:
                d = json.loads(linha)
            except Exception:
                invalidas += 1
                problemas.append(f"{f.name}:{n} JSON inválido")
                continue
            faltando = [c for c in OBRIG if c not in d]
            if faltando:
                problemas.append(f"{f.name}:{n} campos ausentes {faltando}")
            if d.get("papel_semantico") not in PAPEIS:
                problemas.append(f"{f.name}:{n} papel inválido {d.get('papel_semantico')!r}")
            if d.get("decisao") not in DECISOES:
                problemas.append(f"{f.name}:{n} decisão inválida {d.get('decisao')!r}")
            uid = str(d.get("unidade_id", ""))
            # o emissor reemite id curto (u0123); a chave do lote é <slug>:u0123
            if uid and not uid.startswith(slug_arq + ":"):
                if uid.startswith("u") and uid[1:].isdigit():
                    uid = f"{slug_arq}:{uid}"
                else:
                    problemas.append(f"{f.name}:{n} id de outra obra {uid}")
                    continue
            vistos[slug_arq].add(uid)
        rel.append({"arquivo": f.name, "obra": slug_arq, "linhas": linhas, "invalidas": invalidas,
                    "bytes": f.stat().st_size})

    total_exig = sum(len(v) for v in exig.values())
    total_visto = sum(len(v) for v in vistos.values())
    print(f"obras exigidas={len(exig)} | unidades exigidas={total_exig}")
    print(f"obras anotadas={len(vistos)} | unidades únicas válidas={total_visto}")
    print(f"problemas de formato: {len(problemas)}")
    for p in problemas[:12]:
        print("  !", p)

    print("\ncobertura por obra (só as com pendência):")
    pend = []
    for slug in sorted(exig):
        falta = len(exig[slug] - vistos.get(slug, set()))
        extra = len(vistos.get(slug, set()) - exig[slug])
        if falta or extra:
            pend.append((slug, len(exig[slug]), len(vistos.get(slug, set())), falta, extra))
    for slug, e, v, falta, extra in pend:
        print(f"  {slug[:46]:48} exigidas {e:4d} anotadas {v:4d} faltam {falta:4d} fora {extra:3d}")
    print(f"\nobras 100% cobertas: {len(exig)-len([p for p in pend if p[3]>0])} de {len(exig)}")
    (BASE / "leitura" / "CONFERENCIA.json").write_text(json.dumps(
        {"arquivos": rel, "unidades_exigidas": total_exig, "unidades_anotadas": total_visto,
         "problemas": problemas, "pendentes": [{"obra": s, "exigidas": e, "anotadas": v,
                                                "faltam": f, "fora": x} for s, e, v, f, x in pend]},
        ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
