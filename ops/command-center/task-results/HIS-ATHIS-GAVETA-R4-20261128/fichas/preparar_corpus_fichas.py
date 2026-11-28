#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prepara o corpus por obra para a escrita das fichas (texto integral, com página e id de unidade).

Fonte: `lote_motor_v2/enumeracao/<obra>.json` — que já tem, por unidade, o texto, a página, o id e a
decisão do motor. Aqui só se reescreve em forma legível, sem cortar conteúdo: a ficha tem de poder citar
qualquer parágrafo pelo id, e o validador confere a citação contra o lote.

Arquivos grandes são partidos em blocos de ~120 KB por limite de leitura, e o manifesto diz quantas
partes cada obra tem — a ficha é uma só, escrita depois de ler todas as partes.
"""
from __future__ import annotations
import json
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
OUT = BASE / "fichas" / "corpus"
LIM = 120_000


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    man = []
    for arq in sorted(ENQ.glob("*.json")):
        if arq.name == "INDICE.json":
            continue
        d = json.loads(arq.read_text(encoding="utf-8"))
        slug = arq.stem
        cab = [f"# {slug}", "",
               f"Obra: {d.get('documento')} · locale {d.get('locale')} · {d['total_unidades']} unidades",
               "", "Cada unidade traz o id, a página e a decisão do motor (ACEITA = medida tipada,",
               "EXCLUIDA = número que não mede, REVISAR = prosa com papel não decidido).", ""]
        blocos, atual, tam = [], [], 0
        for u in d["unidades"]:
            vt = u.get("valor_tipado") or {}
            linha = f"## {u['unidade_id']} · p.{u.get('pagina')} · {u.get('decisao')}"
            if vt.get("tipo") == "ACEITA" or vt.get("variavel"):
                linha += f" · {vt.get('tipo')} · {vt.get('variavel')} · {vt.get('unidade_de_medida')}"
            txt = (u.get("texto_fonte") or "").strip()
            pedaco = linha + "\n" + txt + "\n"
            if tam + len(pedaco) > LIM and atual:
                blocos.append(atual)
                atual, tam = [], 0
            atual.append(pedaco)
            tam += len(pedaco)
        if atual:
            blocos.append(atual)
        if len(blocos) == 1:
            p = OUT / f"{slug}.md"
            p.write_text("\n".join(cab) + "\n" + "".join(blocos[0]), encoding="utf-8")
            man.append({"slug": slug, "partes": 1, "arquivo": str(p), "bytes": p.stat().st_size,
                        "unidades": d["total_unidades"]})
        else:
            for i, b in enumerate(blocos, 1):
                p = OUT / f"{slug}.p{i:02d}de{len(blocos):02d}.md"
                p.write_text("\n".join(cab) + f"\nPARTE {i} de {len(blocos)}\n\n" + "".join(b), encoding="utf-8")
                man.append({"slug": slug, "parte": i, "partes": len(blocos), "arquivo": str(p),
                            "bytes": p.stat().st_size, "unidades": len(b)})
    (BASE / "fichas" / "MANIFESTO_CORPUS.json").write_text(json.dumps(man, ensure_ascii=False, indent=1),
                                                           encoding="utf-8")
    print("arquivos:", len(man), "| obras:", len({m['slug'] for m in man}),
          "| bytes:", sum(m["bytes"] for m in man))
    print("maior arquivo:", max(m["bytes"] for m in man))


if __name__ == "__main__":
    main()
