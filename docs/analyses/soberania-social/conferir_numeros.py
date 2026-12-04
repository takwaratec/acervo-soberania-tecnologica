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
# Numeros de REFERENCIA nao sao dado afirmado: numero de nota, decada ("anos 40"), pagina ("p. 30"),
# data com hifen ("1829-30", "1842-43") e contagem metaliteraria ("58 ocorrencias no texto").
REF = re.compile(
    r"(?:^|[\s(])(?:nota|notas|p\.|pp\.|vol\.|tomo|cap\.|capitulo)\s*\d+"
    r"|anos?\s*\d+|\d+\s*(?:ocorr[eê]ncias?|vezes)", re.I)


# O texto de Furtado escreve numero por extenso com frequencia ("cinquenta por cento"). Comparar so
# digitos acusa ficha honesta: 50% na ficha, "cinquenta por cento" no original. Este mapa fecha isso.
EXTENSO = {
    1: "um", 2: "dois", 3: "tres", 4: "quatro", 5: "cinco", 6: "seis", 7: "sete", 8: "oito", 9: "nove",
    10: "dez", 11: "onze", 12: "doze", 13: "treze", 14: "quatorze", 15: "quinze", 16: "dezesseis",
    17: "dezessete", 18: "dezoito", 19: "dezenove", 20: "vinte", 30: "trinta", 40: "quarenta",
    50: "cinquenta", 60: "sessenta", 70: "setenta", 80: "oitenta", 90: "noventa", 100: "cem",
}
# Furtado cita fontes em ingles no corpo e nas notas; numero por extenso em ingles tem de contar.
EXTENSO_EN = {
    1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight",
    9: "nine", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen",
    15: "fifteen", 16: "sixteen", 17: "seventeen", 18: "eighteen", 19: "nineteen",
    20: "twenty", 30: "thirty", 40: "forty", 50: "fifty", 60: "sixty", 70: "seventy",
    80: "eighty", 90: "ninety", 100: "hundred",
}


def _sem_acento(s: str) -> str:
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFKD", s.lower())
                   if not unicodedata.combining(c))


def _por_extenso(v: str) -> list[str]:
    """Formas escritas por extenso que o original pode usar para o número da ficha."""
    formas: list[str] = []
    inteiro = v.split(",")[0].replace(".", "")
    if not inteiro.isdigit():
        return formas
    n = int(inteiro)
    if n in EXTENSO:
        formas.append(EXTENSO[n])
    if n == 100:
        formas.append("cento")
    if n in EXTENSO_EN:
        formas.append(EXTENSO_EN[n])
    return formas


def _referencia(txt: str, m: re.Match) -> bool:
    """True quando o numero e referencia bibliografica/metaliteraria, nao dado da obra."""
    antes = txt[max(0, m.start() - 14):m.start()]
    depois = txt[m.end():m.end() + 14]
    if REF.search(antes + m.group(0) + depois):
        return True
    if len(m.group(0)) == 2 and re.match(r"[-\u2013]", depois.lstrip()):  # 1829-30
        return True
    if len(m.group(0)) == 2 and re.search(r"\d{3,4}\s*[-\u2013]$", antes):      # 1804-12
        return True
    if re.match(r"\d", depois):                                          # 1556 dentro de 15566
        return True
    return False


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
            if ANO.fullmatch(v) or _referencia(texto, m):
                continue
            if re.fullmatch(r"\d{1,3}", v) and int(v) in linhas:
                continue
            conferidos += 1
            # variantes de digitalizacao: 45,3 -> 453 ; 10.330.000 -> 10330000
            if v in citado or flat(v) in flat(citado):
                continue
            # aceita o número escrito por extenso no original
            if any(_sem_acento(f) in _sem_acento(citado) for f in _por_extenso(v)):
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
