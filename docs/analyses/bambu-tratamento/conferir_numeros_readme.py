#!/usr/bin/env python3
"""Confere os números que o README da gaveta declara contra a árvore real.

Motivo: o README passou a fazer parte da gaveta que ele mede, e cada documento novo
que entra muda a contagem que ele próprio publica. Corrigir o número à mão a cada
commit é consertar a instância; este script conserta a classe — ele mede e compara,
e o README só está correto quando este script sai verde.

Uso:  python3 docs/analyses/bambu-tratamento/conferir_numeros_readme.py
Saída: uma linha por número, OK/FALHA, e código de saída 1 se algo divergir.
"""
import pathlib
import re
import sys
from collections import Counter

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]  # docs/analyses/bambu-tratamento -> raiz do repo
GAVETAS = ["bambu-tratamento", "boro", "cobre"]


def tipo(f):
    m = re.search(r"^tipo_documental:\s*(\S+)", f.read_text(errors="ignore"), re.M)
    return m.group(1) if m else None


def main():
    readme = (AQUI / "README.md").read_text()
    falhas = []

    def chk(nome, medido, declarado, rotulo):
        ok = medido == declarado
        print(f" {nome:<38} {'OK ' if ok else 'FALHA'} medido={medido} declarado={declarado} {rotulo}")
        if not ok:
            falhas.append(nome)

    def num(padrao, onde=readme):
        m = re.search(padrao, onde)
        return int(m.group(1)) if m else None

    # arquivos da gaveta, este script e o README incluídos
    total = sum(1 for x in AQUI.rglob("*") if x.is_file())
    chk("arquivos da gaveta", total, num(r"\*\*(\d+) arquivos\*\* versionados"), "arquivos")

    # fichas por tipo_documental (o critério correto: campo, não nome de arquivo)
    fichas = []
    for f in sorted(AQUI.glob("*.md")) + sorted((AQUI / "fichas-normas").glob("*.md")):
        tp = tipo(f)
        if tp and (tp.startswith("ficha") or tp == "norma-ou-regulamento"):
            fichas.append((tp, f))
    conta = Counter(tp for tp, _ in fichas)
    chk("fichas por tipo_documental", len(fichas), num(r"\*\*(\d+) fichas\*\* contadas"), "fichas")
    chk("  ficha-academica", conta["ficha-academica"], num(r"(\d+) `ficha-academica`"), "")
    chk("  norma-ou-regulamento", conta["norma-ou-regulamento"], num(r"(\d+) `norma-ou-regulamento`"), "")
    chk("  ficha-tecnica-de-produto", conta["ficha-tecnica-de-produto"], num(r"(\d+) `ficha-tecnica-de-produto`"), "")

    # .md das três gavetas
    md3 = sum(len(list((RAIZ / "docs/analyses" / g).rglob("*.md"))) for g in GAVETAS)
    chk(".md nas três gavetas", md3, num(r"\*\*(\d+) arquivos `\.md`\*\*"), "arquivos .md")

    # menções por elemento
    for elem, rotulo in [("cobre", "Cobre"), ("boro", "Boro"), ("cromo", "Cromo"),
                         ("arsênio", "Arsênio"), ("creosoto", "Creosoto")]:
        n = sum(1 for _, f in fichas if elem in f.read_text(errors="ignore").lower())
        chk(f"menções: {elem}", n, num(rf"\*\*{rotulo}\.\*\* (\d+) fichas"), "fichas")

    # links internos
    alvos = re.findall(r"\]\(([^)#]+)\)", readme)
    quebrados = [a for a in alvos if not (AQUI / a).exists()]
    print(f" {'links internos':<38} {'OK ' if not quebrados else 'FALHA'} {len(alvos)} links, quebrados={quebrados}")
    if quebrados:
        falhas.append("links internos")

    print(f"\nRESULTADO: {'TODOS OS NÚMEROS CONFEREM' if not falhas else 'DIVERGE EM ' + ', '.join(falhas)}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
