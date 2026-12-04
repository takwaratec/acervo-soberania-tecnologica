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
    r"\((?:cf\.\s*)?(?:cap\.\s*)?l\.[^)]*\)"   # grupo: (cf. l. A e l. B) · (cf. cap. l. A–B)
    r"|(?:cf\.\s*)?l\.\s?[\d,\s\u2013\u2014-]+")  # solto: cf. l. A
# Milhar é UM token ("1.300.000"), senão "000" vira número solto. "1.800" e "1,8" também não podem
# gerar um "8" avulso: os algarismos têm de começar depois de não-dígito E não-separador.
NUM = re.compile(r"\d{1,3}(?:\.\d{3})+|\d+\s\d+/\d+|\d+,\d+|(?<!\d)\d{2,}(?!\d)")
# Algarismo único também é dado quando vem com unidade ("5%", "3 mil", "2 d."). Antes passava sem
# conferência: brecha apontada na rodada 7.
NUM_UNITARIO = re.compile(
    r"(?<![\d,.])\d(?![\d,.])(?=\s*(?:%|por cento|mil|milh\u00e3o|milh\u00f5es|conto|contos|d\.| libras|d\u00f3lares"
    r"|toneladas|cruzeiros|anos))", re.I)
# Faixa de citação longa demais deixa de ser âncora e passa a ser carimbo: era o caso de l. 6534-7502
# (968 linhas), que "provava" qualquer coisa. Acima disso o script avisa.
FAIXA_MAXIMA = 60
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


def _variantes(v: str) -> list[str]:
    """Formas do MESMO número que a digitalização pode ter produzido.

    O extrato de Furtado escreve decimal com ponto ("12.1 por cento", "13.9 por cento") e às vezes perde
    a vírgula de vez ("453" para 45,3). Só essas duas variantes são aceitas, e a segunda exige [sic] na
    ficha. Nada de comparar sem pontuação em geral: "1,3" casando com "13 mil" é outro número.
    """
    formas = [v]
    if "," in v:
        formas.append(v.replace(",", "."))                      # ponto decimal
    if "." in v and "," not in v:
        formas.append(v.replace(".", ""))                       # 11.200 -> 11200
        formas.append(v.replace(".", ","))                      # 11.200 -> 11,200 (padrão inglês)
    return formas


def _contem(texto: str, v: str) -> bool:
    """Presença do número com limite: 45 não casa dentro de 145, nem 1,3 dentro de 11,33."""
    return re.search(r"(?<!\d)" + re.escape(v) + r"(?!\d)", texto) is not None


def _palavra(texto: str, forma: str) -> bool:
    """Casamento com limite de palavra: 'cem' não casa dentro de 'trezentos e cinquenta'."""
    return re.search(r"(?<![a-z0-9])" + re.escape(_sem_acento(forma)) + r"(?![a-z0-9])",
                     _sem_acento(texto)) is not None


# Número que a PRÓPRIA ficha declara como cálculo seu não é citação do autor: não tem linha onde estar.
# Só o número IMEDIATAMENTE seguido da declaração é dispensado. Olhar 80 caracteres adiante dispensava
# também o 127% que vinha antes na mesma frase (rodada 7).
CALCULO = re.compile(r"^\s*(?:%|por cento)?\s*(?:\u00e9|s\u00e3o|foi|foram)?\s*c[aá]lculo", re.I)


def _calculo(txt: str, m: re.Match) -> bool:
    return CALCULO.search(txt[m.end():m.end() + 40]) is not None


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
        Path.cwd() / "material" / "PUBLICADO_furtado-1959-formacao-economica-do-brasil.md",
        Path.cwd() / "PUBLICADO_furtado-1959-formacao-economica-do-brasil.md",
        Path.cwd() / "furtado-1959-formacao-economica-do-brasil.md",
        AQUI / "furtado-1959-formacao-economica-do-brasil.md",
        AQUI / "material" / "PUBLICADO_furtado-1959-formacao-economica-do-brasil.md",
        AQUI.parent / "soberania-social" / "furtado-1959-formacao-economica-do-brasil.md",
    ):
        if cand.exists():
            return cand
    return None


def achar_extrato() -> Path | None:
    for cand in (
        Path.cwd() / "material" / "FURTADO-1959.json",
        Path.cwd() / "FURTADO-1959.json",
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
    avisos: list[str] = []
    sem_ancora: list[tuple[str, int]] = []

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
            capitulo = "cap." in citacao
            if len(linhas) > FAIXA_MAXIMA and not capitulo:
                avisos.append(f"faixa larga em \"{citacao.strip()}\": {len(linhas)} linhas "
                              f"(acima de {FAIXA_MAXIMA} a citação deixa de ser âncora)")
            citado = " ".join(por_linha.get(l, "") for l in sorted(linhas))
            for m in list(NUM.finditer(texto)) + list(NUM_UNITARIO.finditer(texto)):
                # Citação de capítulo NÃO prova nada: achar o número em 1.000 linhas é coincidência
                # garantida. Todo número sob ela vai para a classe "sem âncora", mesmo quando "achado".
                if capitulo:
                    v0 = m.group(0)
                    if not (ANO.fullmatch(v0) or _referencia(texto, m) or _calculo(texto, m)):
                        sem_ancora.append((v0, len(linhas)))
                    continue
                v = m.group(0)
                if ANO.fullmatch(v) or _referencia(texto, m) or _calculo(texto, m):
                    continue
                if re.fullmatch(r"\d{1,3}", v) and int(v) in linhas:
                    continue
                conferidos += 1
                if _contem(citado, v):
                    continue
                # Separador decimal trocado (ponto por vírgula) é tipografia da extração: aceito, mas
                # REGISTRADO. A ficha não pode dizer que "todas as divergências têm [sic]" se estas
                # passam em silêncio — foi o achado da rodada 10.
                if "," in v and _contem(citado, v.replace(",", ".")):
                    avisos.append(f"{v} (linhas {sorted(linhas)[:3]}): o extrato traz ponto decimal "
                                  f"({v.replace(',', '.')}) por vírgula — variante tipográfica, sem [sic]")
                    continue
                if "." in v and "," not in v and _contem(citado, v.replace(".", "")):
                    avisos.append(f"{v} (linhas {sorted(linhas)[:3]}): o extrato traz sem o separador "
                                  f"de milhar — variante tipográfica, sem [sic]")
                    continue
                if "." in v and _contem(citado, v.replace(".", ",")):
                    avisos.append(f"{v} (linhas {sorted(linhas)[:3]}): o extrato traz milhar no padrão "
                                  f"inglês — variante tipográfica, sem [sic]")
                    continue
                # fração partida pela extração: "13 15/16" aparece como "1315/l6". Aceita só com [sic].
                mf = re.fullmatch(r"(\d+)\s+(\d+)/(\d+)", v)
                if mf and _contem(citado, mf.group(1) + mf.group(2)) and re.search(
                        r"\[sic", texto[m.end():m.end() + 60], re.I):
                    avisos.append(f"{v} (linhas {sorted(linhas)[:3]}): fração partida no extrato, "
                                  f"com [sic] declarado")
                    continue
                # vírgula perdida na extração: aceita só com [sic] declarado no ponto
                if "," in v and _contem(citado, v.replace(",", "")) and re.search(
                        r"\[sic", texto[m.end():m.end() + 40], re.I):
                    avisos.append(f"{v} (linhas {sorted(linhas)[:3]}): vírgula perdida no extrato, "
                                  f"com [sic] declarado")
                    continue
                # Formato de milhar (11.200 -> 11200) é tipografia, não conteúdo: só isso é aceito
                # sem pontuação. Vírgula decimal NÃO: "1,3" casando com "13 mil" é coincidência, não
                # prova — e era por aí que o instrumento aprovava o que não devia.

                if any(_palavra(citado, f) for f in _por_extenso(v)):
                    continue
                if capitulo:
                    # sem âncora de linha: o número pode estar em qualquer ponto do capítulo. Não é
                    # prova e não é falha — é uma classe que a ficha tem de declarar.
                    sem_ancora.append((v, len(linhas)))
                    continue
                achados.append((v, sorted(linhas)[:5], re.sub(r"\s+", " ", texto)[:110]))

    print(f"números afirmados conferidos: {conferidos} · "
          f"que não aparecem nas linhas da SUA citação: {len(achados)}")
    for v, ls, ctx in achados:
        print(f"  - {v} (linhas {ls}): {ctx}")
    print(f"números sob citação de CAPÍTULO (sem âncora de linha): {len(sem_ancora)}"
          + (f" — {sorted({v for v, _ in sem_ancora})}" if sem_ancora else ""))
    for a in avisos:
        print(f"  AVISO: {a}")
    if achados:
        print("\nFALHA — número afirmado sem lastro na linha citada para aquela cláusula.")
        return 1
    print("\nOK — todo número com forma de dado está na linha citada da sua própria cláusula.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
