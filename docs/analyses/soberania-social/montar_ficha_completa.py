#!/usr/bin/env python3
"""Monta a ficha completa de uma obra: enquadramento + análise capítulo por capítulo + nota de régua.

Por que é um programa e não colagem à mão: a ficha tem 36 seções de análise e 2.500 âncoras. Montada
à mão, a próxima correção de um capítulo exigiria refazer tudo; aqui basta reconsolidar os blocos e
rodar de novo. O gerador conta os capítulos, exige a sequência I..XXXVI sem buraco nem repetição, e
aborta se faltar um — porque capítulo faltando numa ficha que se diz integral é mentira silenciosa.

O texto de enquadramento (seções de abertura e fecho) fica em arquivo separado, para ser reescrito
sem tocar na análise.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROMANOS = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def de_romano(s: str) -> int:
    total, prev = 0, 0
    for ch in reversed(s):
        v = ROMANOS.get(ch, 0)
        total += v if v >= prev else -v
        prev = max(prev, v)
    return total


def fatiar(consolidado: str) -> dict[int, str]:
    """Devolve {número do capítulo: markdown da seção}, exigindo sequência sem buraco nem repetição."""
    t = re.sub(r"^#+\s+(Cap[íi]tulo\s+[IVXLCDM]+)", r"## \1", consolidado, flags=re.M)
    partes = re.split(r"^##\s+", t, flags=re.M)
    secoes: dict[int, str] = {}
    for p in partes[1:]:
        m = re.match(r"Cap[íi]tulo\s+([IVXLCDM]+)\s*[—–-]\s*(.+)", p.splitlines()[0])
        if not m:
            continue
        n = de_romano(m.group(1))
        corpo = "\n".join(p.splitlines()[1:]).strip()
        if not corpo:
            raise SystemExit(f"ERRO: capítulo {m.group(1)} veio sem corpo")
        if n in secoes:
            raise SystemExit(f"ERRO: capítulo {m.group(1)} aparece duas vezes")
        secoes[n] = f"## Capítulo {m.group(1)} — {m.group(2).strip()}\n\n{corpo}"
    return secoes


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--consolidado", required=True)
    ap.add_argument("--enquadramento", required=True, help="md com as seções de abertura, antes da análise")
    ap.add_argument("--fecho", required=True, help="md com as seções depois da análise")
    ap.add_argument("--capitulos-esperados", type=int, required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)

    secoes = fatiar(Path(a.consolidado).read_text(encoding="utf-8"))
    esperados = set(range(1, a.capitulos_esperados + 1))
    faltando = sorted(esperados - set(secoes))
    sobrando = sorted(set(secoes) - esperados)
    if faltando:
        print(f"ERRO: capítulos faltando: {faltando}", file=sys.stderr)
        return 2
    if sobrando:
        print(f"ERRO: capítulos fora da obra: {sobrando}", file=sys.stderr)
        return 2

    corpo_caps = []
    for n in range(1, a.capitulos_esperados + 1):
        corpo_caps.append(secoes[n])

    abertura = Path(a.enquadramento).read_text(encoding="utf-8").strip()
    fecho = Path(a.fecho).read_text(encoding="utf-8").strip()
    final = f"{abertura}\n\n---\n\n# Análise capítulo por capítulo\n\n" + \
            "\n\n".join(corpo_caps) + f"\n\n---\n\n{fecho}\n"
    Path(a.out).write_text(final, encoding="utf-8")

    palavras = len(final.split())
    ancoras = len(set(re.findall(r"l\.\s*(\d{3,5})", final)))
    print(f"capítulos: {len(corpo_caps)}/{a.capitulos_esperados} · "
          f"palavras: {palavras:,} · âncoras distintas: {ancoras:,} · "
          f"bytes: {Path(a.out).stat().st_size:,}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
