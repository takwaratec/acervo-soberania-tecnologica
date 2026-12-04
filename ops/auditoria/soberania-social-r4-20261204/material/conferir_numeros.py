"""Confere cada número afirmado pela ficha contra as linhas que ela cita.

Nasceu do achado (B) da rodada 4: o portao confere que a linha existe e que o trecho
literal entre aspas esta nela, mas NAO confere que o NUMERO da afirmacao esta na linha
citada. Quatro numeros passaram por isso (1,6 fora da faixa; 0,5 fora da faixa; 45,3 e
16,3 com a virgula perdida na extracao).

Uso: python3 conferir_numeros.py [ficha.md] [extrato.json]
Sem argumentos, usa o caminho padrao do eixo.

O que ele NAO faz, e por que: numero que aparece em prosa (ano, capitulo, numero de
pagina, "duas vezes") nao tem ancora propria e e descartado pela lista de exclusao; a
ausencia deles nao e falha. O que ele mede e o numero com forma de dado — decimal com
virgula, milhar com ponto, inteiro de 2+ digitos que nao seja ano.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PADRAO_FICHA = Path(__file__).resolve().parent / "furtado-1959-formacao-economica-do-brasil.md"
PADRAO_EXTRATO = Path(
    "/Users/fabiotakwara/Backups/acervo-soberania-tecnologica/trabalho-soberania-social/"
    "extracao/FURTADO-1959.json")

CIT = re.compile(r"\(?(?:cf\.\s*)?l\.\s?([\d,\s\u2013\u2014-]+)\)?")
NUM = re.compile(r"\d+\.\d{3}|\d+,\d+|\b\d{2,}\b")
ANO = re.compile(r"(1[5-9]|20)\d\d")


def expandir(trecho: str) -> list[int]:
    out: list[int] = []
    for tk in re.findall(r"\d+\s*[\u2013\u2014-]\s*\d+|\d+", trecho):
        if re.search(r"[\u2013\u2014-]", tk):
            a, b = re.split(r"\s*[\u2013\u2014-]\s*", tk)
            out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(tk))
    return out


def main() -> int:
    ficha = Path(sys.argv[1]) if len(sys.argv) > 1 else PADRAO_FICHA
    extrato = Path(sys.argv[2]) if len(sys.argv) > 2 else PADRAO_EXTRATO
    blocos = json.load(open(extrato, encoding="utf-8"))["conteudo"]
    por_linha = {b["linha"]: b.get("texto", "") for b in blocos}
    max_linha = max(por_linha)

    corpo = re.sub(r"^---\n.*?\n---\n", "", ficha.read_text(encoding="utf-8"),
                   count=1, flags=re.S)
    flat = lambda s: re.sub(r"[.,]", "", s)

    conferidos = 0
    achados: list[tuple[str, list[int], str]] = []
    for par in [p for p in corpo.split("\n\n") if len(p.strip()) > 80]:
        citacoes = CIT.findall(par)
        if not citacoes:
            continue
        linhas: set[int] = set()
        for c in citacoes:
            linhas |= {l for l in expandir(c) if 1 <= l <= max_linha}
        if not linhas:
            continue
        texto = CIT.sub("", par)
        citado = " ".join(por_linha.get(l, "") for l in sorted(linhas))
        for m in NUM.finditer(texto):
            v = m.group(0)
            if ANO.fullmatch(v):
                continue
            if re.fullmatch(r"\d{1,3}", v) and int(v) in linhas:
                continue
            conferidos += 1
            # variantes de digitalizacao: 45,3 -> 453 ; 10.330.000 -> 10330000
            if v in citado or flat(v) in flat(citado):
                continue
            achados.append((v, sorted(linhas)[:5], re.sub(r"\s+", " ", texto)[:110]))

    print(f"números afirmados conferidos: {conferidos} · "
          f"que não aparecem nas linhas citadas: {len(achados)}")
    for v, ls, ctx in achados:
        print(f"  - {v} (linhas {ls}): {ctx}")
    if achados:
        print("\nFALHA — número afirmado sem lastro na linha citada. Corrigir a citação ou o número.")
        return 1
    print("\nOK — todo número com forma de dado está em alguma linha citada.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
