"""Confere cada número afirmado pela ficha contra a linha que a ficha cita PARA AQUELA cláusula.

Histórico das correções, porque o instrumento errou três vezes antes de servir:

1. Primeira versão (04/12) só procurou dígitos: 60 candidatos, dos quais ~35 eram número escrito por
   extenso no original ("cinquenta por cento", "nineteen"). Falso positivo em massa.
2. Segunda versão aceitou numeral por extenso por SUBSTRING: "cento" casava dentro de "por cento", e
   qualquer porcentagem satisfazia a busca. Falso ACEITE — pior que falso positivo, porque esconde
   defeito. Auditor externo pegou.
3. Esta versão: numeral por extenso com limite de palavra, decimal exige o decimal (nada de casar só a
   parte inteira), e o número tem de estar nas linhas da citação QUE FECHA A SUA PRÓPRIA FRASE — não
   em qualquer citação do parágrafo.

O que ele ainda NÃO faz, e o cabeçalho diz: não prova que a afirmação interpretativa é sustentada pelo
trecho, só que o número está na linha citada para aquela cláusula. Parágrafo com uma citação única para
várias cláusulas é medido contra essa citação — e é onde o veredito é mais fraco.

Uso: python3 conferir_numeros.py [ficha.md] [extrato.json]
Sem argumentos, procura a ficha e o extrato ao lado do script e em material/.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
# Um parêntese pode listar VÁRIOS intervalos ("cf. l. 5623–5624 e l. 5720–5723"). Tratar cada um como
# citação separada fazia a cláusula ser medida só contra o primeiro — falso vermelho.
CIT = re.compile(
    r"\((?:cf\.\s*)?l\.[^)]*\)"          # grupo: (cf. l. A e l. B)
    r"|(?:cf\.\s*)?l\.\s?[\d,\s\u2013\u2014-]+")  # solto: cf. l. A
NUM = re.compile(r"\d+\.\d{3}|\d+,\d+|\b\d{2,}\b")
ANO = re.compile(r"(1[5-9]|20)\d\d")
# Referência bibliográfica/metaliterária não é dado afirmado.
REF = re.compile(
    r"(?:^|[\s(])(?:nota|notas|p\.|pp\.|vol\.|tomo|cap\.|capitulo)\s*\d+"
    r"|anos?\s*\d+|\d+\s*(?:ocorr[eê]ncias?|vezes)", re.I)

EXTENSO = {
    1: "um", 2: "dois", 3: "tres", 4: "quatro", 5: "cinco", 6: "seis", 7: "sete", 8: "oito",
    9: "nove", 10: "dez", 11: "onze", 12: "doze", 13: "treze", 14: "quatorze", 15: "quinze",
    16: "dezesseis", 17: "dezessete", 18: "dezoito", 19: "dezenove", 20: "vinte", 30: "trinta",
    40: "quarenta", 50: "cinquenta", 60: "sessenta", 70: "setenta", 80: "oitenta",
    90: "noventa", 100: "cem",
}
EXTENSO_EN = {
    10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen",
    16: "sixteen", 17: "seventeen", 18: "eighteen", 19: "nineteen", 20: "twenty",
    30: "thirty", 40: "forty", 50: "fifty", 60: "sixty", 70: "seventy", 80: "eighty",
    90: "ninety", 100: "hundred",
}


def _sem_acento(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(c))


def _por_extenso(v: str) -> list[str]:
    """Formas escritas por extenso aceitas para o número da ficha.

    Decimal NÃO tem forma por extenso aceita: exigir o decimal em dígito é mais honesto do que aceitar
    a parte inteira ("1,6" casando com "um"). "cento" ficou fora de propósito — casava com "por cento".
    """
    if "," in v:
        return []
    inteiro = v.replace(".", "")
    if not inteiro.isdigit():
        return []
    n = int(inteiro)
    return [f for f in (EXTENSO.get(n), EXTENSO_EN.get(n)) if f]


def _palavra(texto: str, forma: str) -> bool:
    """Casamento com limite de palavra: 'cem' não casa dentro de 'trezentos e cinquenta'."""
    return re.search(r"(?<![a-z0-9])" + re.escape(_sem_acento(forma)) + r"(?![a-z0-9])",
                     _sem_acento(texto)) is not None


# Número que a PRÓPRIA ficha declara como cálculo seu não é citação do autor: não tem linha onde estar.
CALCULO = re.compile(r"c[aá]lculo\s+(?:nosso|desta ficha|do eixo)|derivad[oa] de|calculad[oa] a partir", re.I)


def _calculo(txt: str, m: re.Match) -> bool:
    return CALCULO.search(txt[m.start():m.end() + 80]) is not None


def _referencia(txt: str, m: re.Match) -> bool:
    """True quando o número é referência bibliográfica/metaliterária, não dado da obra."""
    antes = txt[max(0, m.start() - 14):m.start()]
    depois = txt[m.end():m.end() + 14]
    if REF.search(antes + m.group(0) + depois):
        return True
    if len(m.group(0)) == 2 and re.match(r"[-\u2013]", depois.lstrip()):     # 1829-30
        return True
    if len(m.group(0)) == 2 and re.search(r"\d{3,4}\s*[-\u2013]$", antes):    # 1804-12
        return True
    if re.match(r"\d", depois):                                             # 1556 dentro de 15566
        return True
    if re.match(r"/\s*\d", depois) or re.search(r"\d\s*/$", antes):          # fração: 13 13/16
        return True
    return False


def expandir(trecho: str) -> list[int]:
    out: list[int] = []
    # só os números que vêm depois de um "l." — senão o "(cf." e o "e" viram lixo
    trechos = re.findall(r"l\.\s?([\d,\s\u2013\u2014-]+?)(?=\s*(?:e\s+l\.|\)|$))", trecho) or [trecho]
    for chunk in trechos:
        for tk in re.findall(r"\d+\s*[\u2013\u2014-]\s*\d+|\d+", chunk):
            if re.search(r"[\u2013\u2014-]", tk):
                a, b = re.split(r"\s*[\u2013\u2014-]\s*", tk)
                out += list(range(int(a), int(b) + 1))
            else:
                out.append(int(tk))
    return out


def achar_ficha() -> Path | None:
    for cand in (
        AQUI / "furtado-1959-formacao-economica-do-brasil.md",
        AQUI / "material" / "PUBLICADO_furtado-1959-formacao-economica-do-brasil.md",
        AQUI.parent / "soberania-social" / "furtado-1959-formacao-economica-do-brasil.md",
    ):
        if cand.exists():
            return cand
    return None


def achar_extrato() -> Path | None:
    for cand in (
        AQUI / "FURTADO-1959.json",
        AQUI / "material" / "FURTADO-1959.json",
        Path.home() / "Backups/acervo-soberania-tecnologica/trabalho-soberania-social/extracao/FURTADO-1959.json",
    ):
        if cand.exists():
            return cand
    return None


def main() -> int:
    ficha = Path(sys.argv[1]) if len(sys.argv) > 1 else achar_ficha()
    extrato = Path(sys.argv[2]) if len(sys.argv) > 2 else achar_extrato()
    if not ficha or not ficha.exists():
        print("FALHA — ficha não encontrada; passe o caminho como primeiro argumento.")
        return 1
    if not extrato or not extrato.exists():
        print("FALHA — extrato não encontrado; passe o caminho como segundo argumento.")
        return 1

    blocos = json.load(open(extrato, encoding="utf-8"))["conteudo"]
    por_linha = {b["linha"]: b.get("texto", "") for b in blocos}
    max_linha = max(por_linha)

    corpo = re.sub(r"^---\n.*?\n---\n", "", ficha.read_text(encoding="utf-8"),
                   count=1, flags=re.S)
    flat = lambda s: re.sub(r"[.,]", "", s)

    conferidos = 0
    achados: list[tuple[str, list[int], str]] = []

    for par in [p for p in corpo.split("\n\n") if len(p.strip()) > 80]:
        # Segmenta pelas citações: cada trecho de texto é medido contra a citação que o FECHA.
        # Procurar o número em qualquer citação do parágrafo esconderia troca de âncora.
        pedacos: list[tuple[str, str]] = []
        pos = 0
        for m in CIT.finditer(par):
            pedacos.append((par[pos:m.start()], m.group(0)))
            pos = m.end()
        if not any(c for _, c in pedacos):
            continue
        pedacos.append((par[pos:], [c for _, c in pedacos][-1]))   # cauda usa a última citação

        for texto, citacao in pedacos:
            linhas = {l for l in expandir(citacao) if 1 <= l <= max_linha}
            if not linhas:
                continue
            citado = " ".join(por_linha.get(l, "") for l in sorted(linhas))
            for m in NUM.finditer(texto):
                v = m.group(0)
                if ANO.fullmatch(v) or _referencia(texto, m) or _calculo(texto, m):
                    continue
                if re.fullmatch(r"\d{1,3}", v) and int(v) in linhas:
                    continue
                conferidos += 1
                if v in citado or flat(v) in flat(citado):     # variantes: 45,3 -> 453
                    continue
                if any(_palavra(citado, f) for f in _por_extenso(v)):
                    continue
                achados.append((v, sorted(linhas)[:5], re.sub(r"\s+", " ", texto)[:110]))

    print(f"números afirmados conferidos: {conferidos} · "
          f"que não aparecem nas linhas da SUA citação: {len(achados)}")
    for v, ls, ctx in achados:
        print(f"  - {v} (linhas {ls}): {ctx}")
    if achados:
        print("\nFALHA — número afirmado sem lastro na linha citada para aquela cláusula.")
        return 1
    print("\nOK — todo número com forma de dado está na linha citada da sua própria cláusula.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
