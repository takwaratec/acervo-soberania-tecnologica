#!/usr/bin/env python3
"""Localiza em qual página do PDF está cada número afirmado — para corrigir a âncora, não o número.

Uso: python3 localizar_numero.py <arquivo-da-ficha> <numero> [<numero> ...]

Imprime cada página que contém o número, com o número impresso lido da própria página. Serve para
trocar a página citada pela página certa quando a prova acusa `PAGINA_NUMERO_NAO_ACHADO`.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
REG = json.load(open(AQUI / "REGISTRO_DE_COBERTURA_DO_EIXO.json", encoding="utf-8"))


def main() -> int:
    import fitz

    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    arq, alvos = sys.argv[1], sys.argv[2:]
    ficha = next((f for f in REG["fichas"] if f["arquivo"] == arq), None)
    if not ficha or not ficha["caminho"] or not Path(ficha["caminho"]).exists():
        print(f"sem binário localizável para {arq}")
        return 1

    doc = fitz.open(ficha["caminho"])
    for alvo in alvos:
        print(f"\n=== {alvo}")
        variantes = {alvo, alvo.replace(".", ","), alvo.replace(",", "."), alvo.replace(".", " ")}
        achou = False
        for i, pg in enumerate(doc):
            t = pg.get_text()
            if any(v in t for v in variantes):
                linhas = [l.strip() for l in t.split("\n") if l.strip()]
                impressa = next((l for l in linhas[:2] if re.fullmatch(r"\d{1,4}", l)), "?")
                ctx = t.replace("\n", " ")
                pos = next((ctx.find(v) for v in variantes if v in ctx), 0)
                print(f"  p. {impressa:>4} (idx {i:>4}): …{ctx[max(0, pos - 110):pos + 130]}…")
                achou = True
        if not achou:
            print("  NÃO ENCONTRADO em nenhuma página deste PDF")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
