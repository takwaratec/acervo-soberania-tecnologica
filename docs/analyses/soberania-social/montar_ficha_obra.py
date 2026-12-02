#!/usr/bin/env python3
"""Monta a ficha de uma obra a partir do enquadramento, dos blocos e do fecho.

Os blocos são costurados na ordem dada. O título H1 de cada bloco é descartado:
ele existe para o bloco ser lido sozinho, e no meio do documento quebra a hierarquia
e polui o índice do HTML.

Uso:
    python3 montar_ficha_obra.py --enquadramento ABERTURA.md \
        --bloco FICHA-A.md --bloco FICHA-B.md --fecho FECHO.md \
        --titulo-analise "Análise por seção" --out ficha.md
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def sem_frontmatter(t: str) -> tuple[dict[str, str], str]:
    m = re.match(r"\A---\n(.*?)\n---\n", t, re.S)
    if not m:
        return {}, t
    fm = {}
    for linha in m.group(1).split("\n"):
        if ":" in linha and not linha.startswith(" "):
            k, v = linha.split(":", 1)
            fm[k.strip()] = v.strip().strip('"')
    return fm, t[m.end():]


def corpo_de_bloco(t: str) -> str:
    """Descarta o H1 do bloco e o comentário de procedência que o acompanha."""
    linhas = t.split("\n")
    saida, pulou_h1 = [], False
    for l in linhas:
        if not pulou_h1 and re.match(r"^#\s+", l):
            pulou_h1 = True
            continue
        # primeira linha de citação que era a nota do bloco, logo após o H1
        if pulou_h1 and not saida and re.match(r"^>\s*\*?(Bloco|Extraído|Fonte)", l, re.I):
            continue
        saida.append(l)
    return "\n".join(saida).strip("\n")


def yaml_valor(v: str) -> str:
    """YAML: valor com ": " precisa de aspas, ou o arquivo quebra.

    O front matter é reescrito pelo montador; sem isso um campo como
    "edicao_conferida: 1. ed., Brasília: Ipea/FBSP, 2024" produz
    "mapping values are not allowed here" e reprova o gate de CI.
    """
    precisa = (": " in v or v.startswith(("-", "?", ":", "#", "*", "&", "!", "|", ">", "@", "`"))
               or v.lower() in ("true", "false", "null", "~") or v == "")
    if precisa:
        return '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return v


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--enquadramento", required=True)
    ap.add_argument("--bloco", action="append", required=True)
    ap.add_argument("--fecho", required=True)
    ap.add_argument("--titulo-analise", default="Análise")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)

    abertura = Path(a.enquadramento).read_text(encoding="utf-8")
    fm, abertura_corpo = sem_frontmatter(abertura)
    if not fm:
        print(f"ERRO: {a.enquadramento} sem front matter", file=sys.stderr)
        return 2

    partes = [abertura_corpo.strip("\n")]
    for i, b in enumerate(a.bloco, 1):
        p = Path(b)
        if not p.exists():
            print(f"ERRO: bloco ausente: {p}", file=sys.stderr)
            return 2
        partes.append(corpo_de_bloco(p.read_text(encoding="utf-8")))
        if i == 1:
            partes.insert(1, f"\n## {a.titulo_analise}\n")
    partes.append(Path(a.fecho).read_text(encoding="utf-8").strip("\n"))

    doc = "\n\n".join(x for x in partes if x.strip()) + "\n"
    doc = re.sub(r"\n{4,}", "\n\n\n", doc)

    cab = "\n".join(f"{k}: {yaml_valor(v)}" for k, v in fm.items())
    Path(a.out).write_text(f"---\n{cab}\n---\n\n{doc}", encoding="utf-8")

    palavras = len(re.findall(r"\b[\wÀ-ÿ'-]+\b", doc))
    ancoras = set(re.findall(r"\b([pl])\.\s?(\d{2,4})\b", doc))
    print(f"{Path(a.out).name}: {len(a.bloco)} blocos · {palavras:,} palavras · "
          f"{len(ancoras)} âncoras distintas · {len(doc):,} B")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
