#!/usr/bin/env python3
"""Guarda de contagem do estado da arte em prosa.

Motivo: o documento já nasceu com três contagens divergentes (frontmatter, cabeçalho da
bibliografia e corpo). Corrigir à mão não impede a quarta. Este script deriva o número
real da bibliografia e falha quando o texto declara outro.

Uso: python3 guarda_contagem_v5.py docs/analyses/bambu-estrutural/ESTADO_DA_ARTE_ESTRUTURAL_V5.md
"""
import re, sys, pathlib

EXT = ["PASS", "REVISAO", "ÁREA VIZINHA", "EXTERNA"]
NUM = {"vinte": 20, "trinta": 30, "quarenta": 40, "cinquenta": 50, "sessenta": 60,
       "um": 1, "dois": 2, "três": 3, "quatro": 4, "cinco": 5, "seis": 6, "sete": 7, "oito": 8, "nove": 9,
       "dez": 10, "onze": 11, "doze": 12, "treze": 13, "quatorze": 14, "quinze": 15, "dezesseis": 16,
       "dezessete": 17, "dezoito": 18, "dezenove": 19}


def contar(texto):
    i = texto.find("## Referências")
    j = texto.find("## Lacunas de referência")
    if i < 0 or j < 0:
        raise SystemExit("ERRO: seções de referência não localizadas")
    ref = texto[i:j]
    blocos = [b for b in re.split(r"\n\s*\n", ref) if b.strip() and not b.startswith(("##", "---"))]
    marcas = re.findall(r"\[(%s)[^\]]*\]" % "|".join(EXT), ref)
    fora = [b[:60] for b in blocos if not re.search(r"\[(%s)" % "|".join(EXT), b)]
    return len(blocos), marcas, fora


def extenso(n):
    """Numeral escrito por extenso, para os casos em que o texto usa palavra."""
    unidades = {0: "", 1: "um", 2: "dois", 3: "três", 4: "quatro", 5: "cinco", 6: "seis", 7: "sete",
                8: "oito", 9: "nove", 10: "dez", 11: "onze", 12: "doze", 13: "treze", 14: "quatorze",
                15: "quinze", 16: "dezesseis", 17: "dezessete", 18: "dezoito", 19: "dezenove"}
    if n < 20:
        return unidades[n]
    if n < 100:
        d, r = divmod(n, 10)
        base = {2: "vinte", 3: "trinta", 4: "quarenta", 5: "cinquenta", 6: "sessenta", 7: "setenta",
                8: "oitenta", 9: "noventa"}[d]
        return base + (" e " + unidades[r] if r else "")
    return None


def main(caminho):
    texto = pathlib.Path(caminho).read_text()
    total, marcas, fora = contar(texto)
    from collections import Counter
    c = Counter(marcas)
    erros = []
    if fora:
        erros.append("entradas sem marca de fidelidade: %s" % fora)
    declarado = None
    m = re.search(r"([A-ZÀ-Ú][a-zà-ú]+(?: e [a-zà-ú]+)?) entradas", texto)
    if m:
        palavras = m.group(1).lower()
        partes = palavras.replace(" e ", " ").split()
        desconhecidas = [x for x in partes if x not in NUM]
        soma = sum(NUM.get(x, 0) for x in partes)
        if desconhecidas:
            erros.append("numeral não reconhecido no cabeçalho: %s" % desconhecidas)
        elif soma:
            declarado = soma
    if declarado is not None and declarado != total:
        erros.append("cabeçalho declara %d entradas; a bibliografia tem %d" % (declarado, total))
    fm = re.search(r"escopo: \"(\d+) fichas citadas", texto)
    if fm:
        marcadas = len(marcas) - c.get("EXTERNA", 0)
        if int(fm.group(1)) != marcadas:
            erros.append("frontmatter declara %s fichas citadas; há %d marcadas" % (fm.group(1), marcadas))
    validos = (total, total - c.get("EXTERNA", 0))
    for mm in re.finditer(r"nenhuma das (\d+) (?:obras|fichas)", texto):
        if int(mm.group(1)) not in validos:
            erros.append("corpo cita %s obras; realidade %d" % (mm.group(1), total))
    for mm in re.finditer(r"\d+ das (\d+) (?:obras|fichas)", texto):
        if int(mm.group(1)) not in validos:
            erros.append("corpo cita universo de %s obras; realidade %d" % (mm.group(1), total))
    print("entradas.......... %d" % total)
    print("marcas............ %s" % dict(c))
    if erros:
        for e in erros:
            print("ERRO:", e)
        return 1
    print("contagens consistentes")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else
                  "docs/analyses/bambu-estrutural/ESTADO_DA_ARTE_ESTRUTURAL_V5.md"))
