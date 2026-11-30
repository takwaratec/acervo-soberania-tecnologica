#!/usr/bin/env python3
"""Monta a ficha final de uma obra: enquadramento + análise por bloco + fecho.

POR QUE UM MONTADOR GENÉRICO
O montador da ficha de Furtado exigia sequência de capítulos I..XXXVI e abortava se faltasse um. Isso
está certo para aquela obra, mas as outras cinco têm formas diferentes: o Contrato Social tem livros e
capítulos (I–IV), o Discurso tem duas partes e notas, Marini tem seções numeradas, os Atlas têm 12
seções, o guia do Ipea tem 10 capítulos. Um montador que só entende uma forma obriga a ficha a mentir
sobre a sua própria estrutura.

Este montador recebe a lista de blocos na ordem de leitura e verifica o que é verificável sem conhecer
a obra:

  1. nenhuma seção pode sair vazia;
  2. a faixa declarada por cada bloco (última linha `FAIXA=`) não pode se sobrepor à do anterior —
     dois blocos cobrindo a mesma página significa duas versões do mesmo trecho;
  3. a faixa tem de ser contígua ou avançar; buraco entre blocos é declarado, não escondido;
  4. o total de palavras é medido, não estimado;
  5. a nota de régua é obrigatória: ficha sem declaração de limite não é ficha, é propaganda.

O QUE ELE NÃO FAZ
Não escreve o enquadramento nem o fecho: isso é julgamento da curadoria e vem em arquivos próprios,
para poder ser reescrito sem tocar na análise — e para que a análise não seja reescrita para caber no
enquadramento.

USO
  python3 montar_ficha_obra.py --enquadramento abertura.md --bloco f1.md --bloco f2.md \
      --fecho fecho.md --out ficha.md
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def ler_faixa(texto: str) -> tuple[int, int] | None:
    m = re.search(r"FAIXA=\s*([lp])\.\s*(\d+)\s*a\s*[lp]?\.?\s*(\d+)", texto)
    return (int(m.group(2)), int(m.group(3))) if m else None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--enquadramento", required=True)
    ap.add_argument("--bloco", action="append", required=True)
    ap.add_argument("--fecho", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--titulo-analise", default="Análise por seção da obra")
    a = ap.parse_args(argv)

    erros, avisos = [], []
    pecas: list[str] = []

    enq = Path(a.enquadramento).read_text(encoding="utf-8").strip()
    if not enq:
        erros.append("enquadramento vazio")
    pecas.append(enq)

    analise: list[str] = []
    anterior: tuple[int, int] | None = None
    for i, path in enumerate(a.bloco):
        p = Path(path)
        if not p.exists():
            erros.append(f"bloco ausente: {p.name}")
            continue
        t = p.read_text(encoding="utf-8").strip()
        if not t:
            erros.append(f"bloco vazio: {p.name}")
            continue
        # remove a linha de metadado da ficha final: ela é controle, não conteúdo
        corpo = re.sub(r"^FAIXA=.*$", "", t, flags=re.M).rstrip()
        # blocos do leitor costumam abrir com "# FICHA — OBRA, bloco X". Esse título é do bloco,
        # não da ficha: deixá-lo publica um H1 no meio do documento e o leitor perde a hierarquia.
        corpo = re.sub(r"\A\s*#\s+[^\n]*\n+", "", corpo)
        corpo = re.sub(r"\A\s*#\s+[^\n]*\n+", "", corpo)
        if len(corpo) < 400:
            erros.append(f"bloco {p.name} com {len(corpo)} chars — curto demais para ser análise")
        faixa = ler_faixa(t)
        if faixa is None:
            avisos.append(f"{p.name}: não declara FAIXA= — sobreposição não verificável")
        else:
            if anterior and faixa[0] <= anterior[1] - 1:
                avisos.append(f"{p.name}: faixa {faixa[0]}–{faixa[1]} invade a anterior "
                              f"{anterior[0]}–{anterior[1]}")
            elif anterior and faixa[0] > anterior[1] + 1:
                avisos.append(f"{p.name}: BURACO entre {anterior[1]} e {faixa[0]}")
            anterior = faixa
        analise.append(corpo)

    if not analise:
        erros.append("nenhum bloco utilizável — a ficha sairia sem análise")

    fecho = Path(a.fecho).read_text(encoding="utf-8").strip()
    if not fecho:
        erros.append("fecho vazio")
    if "régua" not in fecho.lower() and "regua" not in fecho.lower():
        erros.append("fecho sem nota de régua — ficha sem declaração de limite não é ficha")

    if erros:
        print("ERROS — ficha NÃO montada:", file=sys.stderr)
        for e in erros:
            print(f"  × {e}", file=sys.stderr)
        return 2

    corpo = "\n\n".join(pecas[:1] + [f"## {a.titulo_analise}"] + analise + [fecho])
    out = Path(a.out)
    out.write_text(corpo, encoding="utf-8")

    ancs = set(re.findall(r"[lp]\.\s?\d{2,5}", corpo))
    print(f"blocos: {len(analise)} · palavras: {len(corpo.split()):,} · "
          f"âncoras distintas: {len(ancs):,} · bytes: {out.stat().st_size:,}")
    if avisos:
        print(f"AVISOS ({len(avisos)}):")
        for w in avisos:
            print(f"  ! {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
