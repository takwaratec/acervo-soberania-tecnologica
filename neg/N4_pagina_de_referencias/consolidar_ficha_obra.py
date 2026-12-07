#!/usr/bin/env python3
"""Consolida os blocos de leitura de uma obra numa ficha única, verificando cada âncora.

POR QUE EXISTE
A leitura de uma obra longa é distribuída em subagentes. O relato de um subagente é hipótese, não
prova: dois leitores desta mesma obra devolveram capítulos errados e juraram "zero âncoras
inventadas" — um deles cobriu 9 capítulos e citou a faixa de outro. Este script mede em vez de
confiar:

  1. faixa real de linhas de cada bloco (min/max das âncoras), comparada com a faixa designada;
  2. toda âncora existe no extrato — incluindo os dois extremos de cada faixa `l. N–M`;
  3. âncora órfã (linha em branco no extrato) é remapeada para a linha vizinha e a correção é
     REGISTRADA, nunca silenciosa;
  4. citações entre aspas são localizadas no texto-fonte, descontadas as com omissão declarada (...);
  5. sobreposição entre blocos: duas fichas não podem cobrir a mesma linha, senão há duas verdades.

USO
  python3 consolidar_ficha_obra.py --extrato FURTADO-1959.json \
      --bloco caps-I-IX.md --bloco caps-XIX-XXVIII.md --bloco FICHA_BLOCO_D.md \
      --faixa 483:2641 --faixa 4671:7351 --faixa 7351:10100 \
      --out ficha-completa.md
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-z0-9 ]", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()


def carregar_linhas(extrato: Path) -> tuple[set[int], str]:
    d = json.loads(extrato.read_text(encoding="utf-8"))
    linhas = {b["linha"] for b in d["conteudo"] if b.get("linha")}
    corpus = norm(" ".join(b["texto"] for b in d["conteudo"] if b.get("linha")))
    return linhas, corpus


def vizinho(n: int, validas: set[int], alcance: int = 6) -> int | None:
    for k in range(1, alcance + 1):
        if n - k in validas:
            return n - k
        if n + k in validas:
            return n + k
    return None


def verificar(texto: str, validas: set[int], corpus: str, corrigir: bool) -> dict:
    corrigidas: list[tuple[int, int]] = []

    def fix(m: re.Match) -> str:
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else None
        na, nb = a, b
        if a not in validas:
            v = vizinho(a, validas)
            if v is not None:
                na = v
                corrigidas.append((a, v))
        if b is not None and b not in validas:
            v = vizinho(b, validas)
            if v is not None:
                nb = v
                corrigidas.append((b, v))
        s = m.group(0)
        if b is None:
            return s.replace(str(a), str(na), 1)
        s = s.replace(str(a), str(na), 1)
        i = s.rfind(str(b))
        return s[:i] + str(nb) + s[i + len(str(b)):]

    novo = re.sub(r"l\.\s*(\d{3,5})(?:\s*[–-]\s*(\d{3,5}))?", fix, texto) if corrigir else texto

    refs = []
    invertidas = []
    for m in re.finditer(r"l\.\s*(\d{3,5})(?:\s*[–-]\s*(\d{3,5}))?", novo):
        a = int(m.group(1))
        refs.append(a)
        if m.group(2):
            b = int(m.group(2))
            refs.append(b)
            # faixa que anda para tras e erro de digitacao, nao ancora valida: as duas pontas
            # existem no extrato e passam por qualquer checagem de existencia, mas o intervalo
            # nao significa nada e esconde qual linha foi realmente citada.
            if b < a:
                invertidas.append(m.group(0))
    ausentes = sorted({n for n in refs if n not in validas})

    cits_todas = cits_local = cits_sem_reticencia = cits_ruins = 0
    ruins: list[str] = []
    for m in re.finditer(r'[“"]([^“”"\n]{25,300})[”"]', novo):
        c = m.group(1)
        if "(l." in c or c.strip().startswith((",", ";")):
            continue
        cits_todas += 1
        nc = norm(c)
        if nc and (nc in corpus or nc[:70] in corpus):
            cits_local += 1
            continue
        if "..." in c or "…" in c:
            continue
        cits_sem_reticencia += 1
        cits_ruins += 1
        ruins.append(c[:110])

    return {
        "texto": novo,
        "faixa": (min(refs), max(refs)) if refs else None,
        "refs": len(refs),
        "ausentes": ausentes,
        "invertidas": invertidas,
        "corrigidas": corrigidas,
        "cits": cits_todas,
        "cits_localizadas": cits_local,
        "cits_ruins": cits_ruins,
        "exemplos_ruins": ruins[:6],
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--extrato", required=True)
    ap.add_argument("--bloco", action="append", required=True)
    ap.add_argument("--faixa", action="append", default=[],
                    help="faixa designada por bloco, no formato MIN:MAX, na mesma ordem dos --bloco")
    ap.add_argument("--out", required=True)
    ap.add_argument("--nao-corrigir", action="store_true")
    a = ap.parse_args(argv)

    validas, corpus = carregar_linhas(Path(a.extrato))
    print(f"extrato: {len(validas):,} linhas ancoráveis · {len(corpus):,} chars")

    faixas = []
    for f in a.faixa:
        lo, hi = f.split(":")
        faixas.append((int(lo), int(hi)))

    resultados, problemas = [], []
    for i, path in enumerate(a.bloco):
        p = Path(path)
        if not p.exists():
            problemas.append(f"bloco ausente: {p}")
            continue
        r = verificar(p.read_text(encoding="utf-8"), validas, corpus, not a.nao_corrigir)
        r["arquivo"] = p.name
        r["designada"] = faixas[i] if i < len(faixas) else None
        resultados.append(r)
        marc = ""
        if r["designada"] and r["faixa"]:
            lo, hi = r["designada"]
            fora = r["faixa"][0] < lo - 60 or r["faixa"][1] > hi + 60
            marc = "  ⚠ FORA DA FAIXA DESIGNADA" if fora else "  ok"
            if fora:
                problemas.append(f"{p.name}: faixa real l.{r['faixa'][0]}–{r['faixa'][1]}, "
                                 f"designada l.{lo}–{hi}")
        print(f"  {p.name:<32} l.{r['faixa'][0]:>6}–{r['faixa'][1]:<6} {r['refs']:>5} refs "
              f"| ausentes {len(r['ausentes']):>3} | inv {len(r['invertidas']):>2} | corrigidas {len(r['corrigidas']):>2} | "
              f"citações {r['cits_localizadas']}/{r['cits']}{marc}")

    # sobreposição entre blocos
    for i in range(len(resultados)):
        for j in range(i + 1, len(resultados)):
            fi, fj = resultados[i]["faixa"], resultados[j]["faixa"]
            if fi and fj and not (fi[1] < fj[0] or fj[1] < fi[0]):
                problemas.append(f"SOBREPOSIÇÃO: {resultados[i]['arquivo']} l.{fi[0]}–{fi[1]} × "
                                 f"{resultados[j]['arquivo']} l.{fj[0]}–{fj[1]}")

    total_refs = sum(r["refs"] for r in resultados)
    total_aus = sum(len(r["ausentes"]) for r in resultados)
    for r in resultados:
        for s in r["invertidas"]:
            problemas.append(f"{r['arquivo']}: faixa invertida {s}")
    print(f"\nTOTAL: {total_refs:,} refs · {total_aus} ausentes · "
          f"{sum(len(r['corrigidas']) for r in resultados)} âncoras remapeadas")
    print(f"PROBLEMAS: {len(problemas)}")
    for p in problemas:
        print(f"  − {p}")

    corpo = "\n\n---\n\n".join(r["texto"] for r in resultados)
    Path(a.out).write_text(corpo, encoding="utf-8")
    print(f"\nescrito: {a.out} ({Path(a.out).stat().st_size:,} B, "
          f"{len(corpo.split()):,} palavras)")
    return 1 if (total_aus or problemas) else 0


if __name__ == "__main__":
    raise SystemExit(main())
