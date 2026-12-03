#!/usr/bin/env python3
"""Gera a peça de homologação do eixo SOBERANIA-SOCIAL — um HTML único, offline.

REGRA CENTRAL
-------------
PASS significa UMA coisa: o texto da citação é literalmente o texto da fonte na âncora
declarada — contíguo, sem elipse, sem diferença de dígito, sem corte de borda. Não significa
que a ficha esteja correta nem que a fonte sustente a conclusão. São duas camadas distintas,
e esta peça mede só a primeira.

Nunca viram PASS:
  - citação com elipse (pode esconder negação, condição ou resultado);
  - diferença só nos dígitos (25 ≠ 15, mesmo com o resto casando);
  - casamento apenas nos primeiros N caracteres (borda divergente);
  - casamento apenas removendo espaços (hifenização da extração);
  - literal que existe em outra âncora.

Nenhuma unidade é descartada por falha do pareamento: o inventário conta citações, âncoras,
pares e o que sobrou de cada lado. MAS a detecção lê UM marcador por obra — citação escrita
no outro marcador não é encontrada, não é contada e não aparece em lugar nenhum.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import math
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

PASS, REV, FAIL, SEM_PAR, NAO_INT = "PASS", "REVISAR", "FAIL", "SEM_ANCORA", "NAO_INTERPRETADO"
ESTADOS = (PASS, REV, FAIL, SEM_PAR, NAO_INT)
ROTULO = {PASS: "correspondência literal", REV: "revisar", FAIL: "sem correspondência",
          SEM_PAR: "sem pareamento", NAO_INT: "âncora não interpretada"}
COR = {PASS: "#1f6f5c", REV: "#c98a1b", FAIL: "#a8322d", SEM_PAR: "#6b6b6b", NAO_INT: "#7a4e8a"}


# variantes tipográficas do MESMO sinal: unificar é leitura, não é edição
EQUIV = {"\u2013": "-", "\u2014": "-", "\u2212": "-", "\u2010": "-", "\u2011": "-",
         "\u2018": "'", "\u2019": "'", "\u00b4": "'",
         "\u201c": '"', "\u201d": '"', "\u201e": '"', "\u00ab": '"', "\u00bb": '"',
         "\u2026": "..."}


def norm(s: str) -> str:
    """Minúsculas, sem acento canônico, **com a pontuação**.

    Apagar a pontuação não é normalização, é edição: "não—aprovado" vira
    "nao aprovado", indistinguível de "não aprovado", e a fronteira de palavra e de
    frase desaparece. Aqui só se unificam variantes do mesmo sinal. NÃO remove dígitos.
    """
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if c not in ACENTOS)
    s = s.replace("\u00a0", " ")
    for de, para in EQUIV.items():
        s = s.replace(de, para)
    return re.sub(r"\s+", " ", s.lower()).strip()


def norm_mapa(s: str) -> tuple[str, list[int]]:
    """Normaliza (NFD canônico) e devolve, por caractere normalizado, a posição no original.

    Existe porque a peça compara texto normalizado e precisa MOSTRAR texto bruto: sem o
    mapa, o trecho exibido sai em minúsculas e sem acento, que não é o que a fonte diz.
    """
    saida, mapa = [], []
    for i, c in enumerate(s):
        d = unicodedata.normalize("NFD", c)
        d = "".join(x for x in d if x not in ACENTOS)
        d = EQUIV.get(d, d).lower()
        for x in d:
            if x.isspace():
                if not saida or saida[-1] == " ":
                    continue
                saida.append(" ")
                mapa.append(i)
            else:
                saida.append(x)
                mapa.append(i)
    while saida and saida[-1] == " ":
        saida.pop()
        mapa.pop()
    return "".join(saida), mapa


def norm_frouxo(s: str) -> str:
    """Sem pontuação nenhuma — só para CLASSIFICAR uma divergência, nunca para dar PASS."""
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", norm(s))).strip()


# duas formas convivem nas fichas: "(p.33)" e "[p.10]". Ler só a primeira faz o
# pareamento procurar âncora onde ela não está — e some com a metade das citações.
RE_ANCORA = re.compile(
    r"[\(\[](p{1,2}\.\s?\d{1,3}(?:\s*[–-]\s*\d{1,3})?|l\.\s?\d{1,4}(?:\s*[–-]\s*\d{1,4})?)[\)\]]")
RE_LISTA = re.compile(r"\(\s*[pl]\.\s?\d{1,4}(?:\s*(?:,|;|e|/)\s*(?:[pl]\.\s?)?\d{1,4})+\s*\)")

# Referência de conceito: `(cf. l. N)` aponta ONDE o conceito é tratado, não promete
# citação literal. Contá-la como citação reprovava a ficha por uma promessa que ela não fez.
# A distinção precisa ser da NOTAÇÃO, não do julgamento do instrumento: se o instrumento
# adivinhasse "isto parece referência", o mesmo texto poderia virar citação ou não conforme
# o humor da heurística — e um PASS deixaria de provar qualquer coisa.
RE_REFERENCIA = re.compile(r"\(\s*cf\.\s*l\.\s?\d{1,4}(?:\s*(?:,|;|e|/)\s*(?:l\.\s?)?\d{1,4})*\s*\)")


def indexar(extrato: Path) -> dict[str, dict[int, str]]:
    """{'pagina': {n: norm}, 'linha': {n: norm}} — linha com janela de 3 pela quebra de reflow."""
    d = json.loads(extrato.read_text(encoding="utf-8"))
    paginas: dict[int, list[str]] = {}
    linhas: dict[int, list[str]] = {}
    if d["ancoragem"] == "pdf_bloco":
        for p in d["conteudo"]:
            paginas.setdefault(p["pagina"], []).extend(b["texto"] for b in p["blocos"])
            for b in p["blocos"]:
                if b.get("linha"):
                    linhas.setdefault(b["linha"], []).append(b["texto"])
    else:
        for b in d["conteudo"]:
            if b.get("pagina"):
                paginas.setdefault(b["pagina"], []).append(b["texto"])
            if b.get("linha"):
                linhas.setdefault(b["linha"], []).append(b["texto"])
    janelas, janelas_bruto, limites = {}, {}, {}
    for k in linhas:
        # SÓ linhas CONSECUTIVAS a partir de k: se l.11 não existe, a janela para em l.10.
        # Antes ela colava l.10 em l.12, e uma citação podia casar através da lacuna —
        # contiguidade fabricada por ausência.
        pedacos = []
        for d_ in (0, 1, 2):
            if k + d_ not in linhas:
                break
            pedacos.append(" ".join(linhas[k + d_]))
        bruto = " ".join(pedacos)
        janelas[k] = norm(bruto)
        janelas_bruto[k] = bruto
        # a janela existe porque a extração reflui a frase por várias linhas. Mas só a
        # PRIMEIRA linha é a âncora declarada: o que casa a partir da segunda é continuação,
        # e o pareamento tem de dizer isso em vez de dar PASS na linha declarada.
        limites[k] = len(norm(" ".join(linhas[k])) if k in linhas else "")
    pag_norm = {k: norm(" ".join(v)) for k, v in paginas.items()}
    pag_bruto = {k: " ".join(v) for k, v in paginas.items()}
    # o bruto é o que a peça MOSTRA; o normalizado é o que ela COMPARA
    return {"pagina": pag_norm, "linha": janelas,
            "pagina_bruto": pag_bruto, "linha_bruto": janelas_bruto,
            "linha_limite": limites}


@dataclass
class Unidade:
    oid: str
    tipo_ancora: str
    ancora: str
    pagina: int | None
    fim: int | None
    literal: str
    traducao: str
    onde: str
    decisao: str = ""
    motivo: str = ""
    distancia: int = 0
    parcial: bool = False
    omitido: str = ""
    fonte_trecho: str = ""      # o pedaço da extração contra o qual esta unidade foi conferida
    pareamento: str = ""


@dataclass
class Obra:
    sigla: str
    titulo: str
    autor: str
    ano: str
    ficha: Path
    extrato: Path | None
    natureza: str
    estado_git: str
    marcador: str = "guillemet"
    achados: list[str] = field(default_factory=list)


@dataclass
class Inventario:
    citacoes: int = 0
    ancoras: int = 0
    pareadas: int = 0
    citacoes_sem_par: int = 0
    ancoras_sem_par: int = 0
    listas_nao_interpretadas: int = 0
    unidades: int = 0
    descartadas_curtas: int = 0
    descartadas_lista: list = field(default_factory=list)
    ancoras_lista: list = field(default_factory=list)
    referencias: int = 0
    referencias_lista: list = field(default_factory=list)


PADRAO = {"guillemet": re.compile(r"«([^»]{10,})»"), "aspas": re.compile(r'"([^"]{25,400})"')}


def _util(s: str) -> bool:
    if len(s.strip()) < 18 or "**" in s or "`" in s or "\n\n" in s:
        return False
    if s.strip().startswith("*") or s.strip().endswith("*"):
        return False
    return not re.search(r"\b(?:p{1,2}|l)\.\s?\d", s)


def _limpar(s: str) -> str:
    return re.sub(r"\n\s*>\s?", " ", s).strip()


def _cabecalho(linhas: list[str], i: int) -> str:
    for j in range(i, -1, -1):
        m = re.match(r"^#{2,4}\s+(.+)$", linhas[j])
        if m:
            return re.sub(r"[*_`]", "", m.group(1)).strip()
    return "síntese — antes da primeira seção"


def extrair_citacoes(texto: str, marcador: str):
    """Só citações verificáveis viram unidade.

    O que o filtro descarta (curta demais, com markdown dentro, com âncora embutida)
    não é conferível e por isso NÃO entra no total — mas também não pode desaparecer
    em silêncio: `contar_descartadas` mede esse resto para a peça declará-lo.
    """
    return [(m.start(), m.end(), _limpar(m.group(1)))
            for m in PADRAO[marcador].finditer(texto) if _util(m.group(1))]


def listar_descartadas(texto: str, marcador: str) -> list[str]:
    """As citações que a peça NÃO conferiu, uma por uma.

    `contar_descartadas` só dava o número; o parecer pediu auditoria individual, e um total
    que não se abre é um total em que não se pode confiar.
    """
    # compara POSIÇÃO, não conteúdo: duas ocorrências do mesmo texto podem ter destinos
    # diferentes (uma útil, outra curta) e a descartada sumia da lista
    uteis = {c[0] for c in extrair_citacoes(texto, marcador)}
    return [m.group(1) for m in PADRAO[marcador].finditer(texto) if m.start() not in uteis]


def contar_descartadas(texto: str, marcador: str) -> int:
    return len(listar_descartadas(texto, marcador))


def extrair_ancoras(texto: str):
    listas = [(m.start(), m.end()) for m in RE_LISTA.finditer(texto)]
    referencias = [(m.start(), m.end()) for m in RE_REFERENCIA.finditer(texto)]
    ancoras = []
    for m in RE_ANCORA.finditer(texto):
        if any(a <= m.start() < b for a, b in listas):
            continue
        # `(cf. l. N)` é referência de conceito, não âncora de citação. Fica fora do
        # pareamento — e não some: `extrair_referencias` a devolve para a peça declarar
        # quantas são e onde estão, em vez de contá-las como citação que falhou.
        if any(a <= m.start() < b for a, b in referencias):
            continue
        bruto = m.group(1).replace(" ", "")
        tipo = "pagina" if bruto[0] == "p" else "linha"
        num = re.match(r"[pl]{1,2}\.(\d+)", bruto)
        if not num:
            continue
        fim = re.search(r"[–-](?:[pl]\.)?(\d{1,4})", bruto)
        ancoras.append((m.start(), m.end(), tipo, int(num.group(1)),
                        int(fim.group(1)) if fim else None, m.group(1)))
    return ancoras, listas


def extrair_referencias(texto: str) -> list[dict]:
    """As `(cf. l. N)`: onde o conceito é tratado, sem promessa de literal.

    Contadas e declaradas, não conferidas como citação. O instrumento não julga se a
    referência é boa; ele só impede que ela seja lida como promessa que a ficha não fez.
    """
    refs = []
    for m in RE_REFERENCIA.finditer(texto):
        nums = re.findall(r"\d{1,4}", m.group(0))
        refs.append({"pos": m.start(), "bruto": m.group(0)[:40], "linhas": nums})
    return refs


# ---- pareamento por estrutura explícita ----
# A citação pertence à âncora que está na MESMA frase; ou, quando ela encerra o
# parágrafo. Distância deixa de ser critério
# e passa a diagnóstico: proximidade não prova que a âncora seja daquela citação.
# SÓ marcas de acento. `unicodedata.combining` cobre também U+0338 (barra sobreposta) e
# outras marcas de notação: removê-las fazia "e̸xato" casar com "exato" e receber PASS.
ACENTOS = set("\u0300\u0301\u0302\u0303\u0304\u0306\u0307\u0308\u030a\u030b\u030c"
              "\u0327\u0328\u0309\u031b\u0323\u032d\u032e")

# Antes exigia maiúscula depois do sinal: «…». a frase seguinte (p.10) não criava limite e a
# âncora era lida como 'mesma frase'. Qualquer sinal final seguido de espaço encerra frase —
# abreviaturas partem frase a mais, e isso só torna o pareamento mais estreito, nunca frouxo.
FIM_FRASE = re.compile(r"[.!?][\"»”’)\]]?\s+")
# quebra de bloco: linha em branco, item de lista, cabeçalho — o parágrafo acabou aqui
QUEBRA = re.compile(r"\n\s*\n|\n\s*(?:[-*+]|\d+\.)\s|^#{1,6}\s", re.M)
# âncora que abre o trecho, na forma do Atlas: [p.10]
ANCORA_DE_TRECHO = re.compile(r"\[\s*p\.\s?\d+\s*\]")


def _so_sinal(trecho: str, limite: int = 25) -> bool:
    """True se entre a citação e a âncora não há TEXTO — só aspas, pontuação e espaço.

    É o que sustenta dizer que a âncora abre o parágrafo seguinte. Qualquer palavra no meio
    significa que a âncora pode pertencer a outra afirmação, e aí não há vínculo provado.
    """
    limpo = re.sub(r"[\s\"»“”'’«()[\]().,!?;:…—–\-–]", "", trecho)
    # ZERO caractere residual: antes sobrava até dois, e 'xy' entre a citação e a âncora
    # passava como se ali não houvesse texto — associação estrutural falsa.
    return limpo == "" and len(trecho.strip()) <= limite





def _fins_de_frase(texto: str) -> list[int]:
    return [m.start() for m in FIM_FRASE.finditer(texto)]


def parear_por_estrutura(texto: str, citacoes, ancoras):
    """Devolve (pares, citacoes_sem_par, ancoras_sem_par, motivos)."""
    fins = _fins_de_frase(texto)
    pares: list[tuple[int, int, str]] = []
    motivos: dict[int, str] = {}

    quebras = [m.start() for m in QUEBRA.finditer(texto)]

    def frase_entre(a: int, b: int) -> bool:
        """True se não há fim de frase nem quebra de bloco em [a, b)."""
        return not any(a <= f < b for f in fins) and not any(a <= q < b for q in quebras)

    def outra_citacao(a: int, b: int, ci: int) -> bool:
        """True se OUTRA citação cai entre a citação `ci` e a âncora.

        Sem isso, a âncora da segunda citação da frase podia ser lida como âncora da primeira
        — mesma frase, mas a referência é da outra afirmação.
        """
        return any(cj != ci and c2_ini < b and c2_fim > a
                   for cj, (c2_ini, c2_fim, _l) in enumerate(citacoes))

    usados_c: dict[int, int] = {}
    usados_a: set[int] = set()

    # regra 1 — mesma frase, nas duas direções (citação antes ou depois da âncora)
    for ci, (c_ini, c_fim, _lit) in enumerate(citacoes):
        candidatos = []
        for ai, a in enumerate(ancoras):
            a_ini, a_fim = a[0], a[1]
            if a_fim <= c_ini:
                if frase_entre(a_fim, c_ini) and not outra_citacao(a_fim, c_ini, ci):
                    candidatos.append((c_ini - a_fim, ai, "mesma frase, âncora antes da citação"))
            elif c_fim <= a_ini:
                if frase_entre(c_fim, a_ini) and not outra_citacao(c_fim, a_ini, ci):
                    candidatos.append((a_ini - c_fim, ai, "mesma frase, âncora depois da citação"))
            else:
                candidatos.append((0, ai, "mesma frase, âncora dentro da citação"))
        if not candidatos:
            motivos[ci] = "nenhuma âncora na mesma frase"
            continue
        candidatos.sort()
        # empate por estrutura é ambíguo: fica sem par
        if len(candidatos) > 1 and candidatos[1][0] == candidatos[0][0]:
            motivos[ci] = f"duas âncoras igualmente estruturais ({candidatos[0][1]}, {candidatos[1][1]})"
            continue
        d, ai, como = candidatos[0]
        if len(candidatos) > 1:
            como += (f" — havia {len(candidatos)} âncoras nesta frase; escolhida a mais próxima "
                     f"({candidatos[1][0] - d} caracteres mais distante a outra)")
        if ai in usados_a:
            motivos[ci] = f"âncora {ai} já pertence a outra citação na mesma frase"
            continue
        pares.append((ci, ai, como))
        usados_c[ci] = ai
        usados_a.add(ai)

    # regra 2 — citação que fecha a frase, âncora que abre o parágrafo seguinte,
    # sem outra citação no meio
    for ci, (c_ini, c_fim, _lit) in enumerate(citacoes):
        if ci in usados_c:
            continue
        # próxima âncora adiante
        adiante = [(a[0], ai) for ai, a in enumerate(ancoras) if a[0] > c_fim and ai not in usados_a]
        if not adiante:
            continue
        a_ini, ai = min(adiante)
        # citação intermediária só bloqueia quando ela mesma reivindica a âncora —
        # citação sem par no meio não é dona da âncora seguinte
        # A citação intermediária só bloqueia se ela AINDA reivindica esta âncora — isto é,
        # se está sem par. Antes, qualquer citação já pareada no meio bloqueava, mesmo que
        # ela estivesse pareada com uma âncora ANTERIOR: uma citação com âncora antes de si
        # não impede a seguinte de usar a âncora que vem depois. Isso custava 72 citações
        # legítimas em SEM_ANCORA.
        donas = {ci2 for ci2, _ai2, _c in pares}
        intermediarias = [ci2 for ci2, (c_ini2, c_fim2, _l) in enumerate(citacoes)
                          if c_ini2 > c_fim and c_fim2 <= a_ini and ci2 not in donas]
        if intermediarias:
            motivos[ci] = f"a citação {intermediarias[0] + 1} entre esta e a âncora seguinte está sem par e reivindica esta âncora"
            continue
        # a citação tem de fechar frase, e o trecho intermediário tem de ser curto.
        # OU a âncora pode estar no fim da MESMA frase, depois de mais prosa: quando o autor
        # escreve "havia procura grande (animais ferrados «por dezenas de milhares»), minério
        # abundante — «o desenvolvimento...»", a citação do meio pertence à frase que a âncora
        # fecha. Exigir que a citação feche a frase reprovava 31 citações legítimas.
        fecha = re.search(r"[.!?][\"»”’)\]]?\s*$", texto[c_ini:c_fim + 3].split("»")[0]
                        + texto[c_fim:c_fim + 3])
        trecho = texto[c_fim:a_ini]
        na_mesma_frase = (not any(c_fim <= f < a_ini for f in fins)
                          and not any(c_fim <= q < a_ini for q in quebras)
                          and not any(c_fim <= a[0] < a_ini for a in ancoras))
        if not fecha and not na_mesma_frase:
            motivos[ci] = "citação não fecha a frase — a âncora seguinte pode ser de outra afirmação"
            continue
        if fecha and not _so_sinal(trecho):
            motivos[ci] = ("há texto entre a citação e a âncora seguinte: não se prova que a "
                           "âncora abra o parágrafo da citação")
            continue
        if len(trecho.strip(" »\"“”'.!?—–-\n")) > 200 \
                or sum(1 for f in fins if c_fim <= f < a_ini) > 1 \
                or any(c_fim <= a[0] < a_ini for a in ancoras):
            motivos[ci] = "âncora seguinte está longe demais para ser o parágrafo desta citação"
            continue
        # marcar ANTES de sair: com o 'continue' no meio, a citação e a âncora
        # ficavam livres e a regra 3 podia reutilizá-las — par contado duas vezes
        usados_c[ci] = ai
        usados_a.add(ai)
        pares.append((ci, ai, "citação fecha o parágrafo; âncora abre o seguinte"))

    # REMOVIDA a "regra 3". Ela exigia exatamente UMA marca [p.N] no intervalo entre o fim
    # da citação e a âncora escolhida — intervalo que, por construção, não contém essa marca
    # nem outra. A condição era impossível: a regra nunca pareou uma única citação, embora a
    # peça a anunciasse como caminho disponível. O que ela prometia (citação seguida de
    # [p.N]) já é resolvido pela regra 2, porque a marca é lida como âncora em RE_ANCORA.
    # Fica o registro, para que ninguém a reintroduza com a mesma condição.

    sem_c = [i for i in range(len(citacoes)) if i not in usados_c]
    sem_a = [i for i in range(len(ancoras)) if i not in usados_a]
    return pares, sem_c, sem_a, motivos


def parear(citacoes, ancoras, maximo: int = 120):
    """Vizinho mútuo mais próximo: a citação é a mais perto da âncora E vice-versa.

    Proximidade não prova associação; exigi-la nos dois sentidos evita o cruzamento em
    que a citação 2 casa com a âncora 1 só porque a distância total era menor.
    """
    def dist(ci, ai):
        c_ini, c_fim, _ = citacoes[ci]
        a_ini, a_fim = ancoras[ai][0], ancoras[ai][1]
        if c_fim <= a_ini:
            return a_ini - c_fim
        if a_fim <= c_ini:
            return c_ini - a_fim
        return 0

    pares = []
    for ci in range(len(citacoes)):
        ord_anc = sorted((dist(ci, ai), ai) for ai in range(len(ancoras)))
        if not ord_anc or ord_anc[0][0] > maximo:
            continue
        ai = ord_anc[0][1]
        ord_cit = sorted((dist(cj, ai), cj) for cj in range(len(citacoes)))
        if ord_cit[0][1] != ci or (len(ord_cit) > 1 and ord_cit[1][0] == ord_cit[0][0]):
            continue          # empate: ambíguo, fica sem par
        pares.append((ci, ai))
    usados_c = {p[0] for p in pares}
    usados_a = {p[1] for p in pares}
    return (pares, [i for i in range(len(citacoes)) if i not in usados_c],
            [i for i in range(len(ancoras)) if i not in usados_a])


def _fragmentos(literal: str) -> list[str]:
    return [norm(p) for p in re.split(r"…|\.\.\.|\[\.\.\.\]|\[…\]", literal) if len(norm(p)) >= 4]


def _janela(corpo: str, trecho: str, bruto: str = "", folga: int = 180) -> str:
    """Pedaço da FONTE em volta do que foi comparado, no texto original.

    `corpo` está normalizado (é contra ele que se compara); `bruto` é o texto da extração
    como está. Mostrar o normalizado seria exibir minúsculas sem acento e chamar aquilo de
    transcrição. O mapa devolve a posição real no bruto.
    """
    if not trecho:
        return ""
    if not bruto:
        return trecho[:400]
    norm_bruto, mapa = norm_mapa(bruto)
    i = norm_bruto.find(trecho)
    if i < 0:
        return bruto[:400]
    ini_bruto = mapa[i]
    fim_norm = min(len(norm_bruto) - 1, i + len(trecho) - 1)
    fim_bruto = mapa[fim_norm] + 1
    de, ate = max(0, ini_bruto - folga), min(len(bruto), fim_bruto + folga)
    return ("…" if de > 0 else "") + bruto[de:ate].strip() + ("…" if ate < len(bruto) else "")


def _em_ordem(frags, corpo):
    cursor, ini, fim = 0, -1, -1
    for p in frags:
        j = corpo.find(p, cursor)
        if j < 0:
            return False, ""
        if ini < 0:
            ini = j
        fim = j + len(p)
        cursor = fim
    return True, corpo[ini:fim] if ini >= 0 else ""


def _corpo(u: Unidade, mapa, mapa_bruto=None):
    """Faixa resolve a faixa INTEIRA, não só as pontas. Devolve (normalizado, bruto, faixa).

    `mapa` é o dicionário de UMA forma de âncora (página ou linha); o texto bruto vem de
    `mapa_bruto`, do mesmo tipo. Passar o índice inteiro aqui devolvia corpo vazio.

    Numa âncora de LINHA, `mapa[n]` já é a janela de n, n+1, n+2 — porque a extração reflui
    a frase por várias linhas. Então somar todas as âncoras da faixa REPETE o texto: em
    l.3156–3159, l.3157 já traz l.3158, e o corpo virava
    "…teve portugal naquele responsabilidade pelo grande atraso…" — a frase colada nela
    mesma. Uma faixa de linha é resolvida pela janela da PRIMEIRA âncora, que já vai até
    dois adiante; só se estende quando o fim declarado passa dessa janela.

    Isso vale SÓ para `ancoragem: "linha"`. Em `pdf_bloco` a chave é a página e o valor são
    os blocos daquela página, sem janela — estender a regra para lá derrubou o Marini de 44
    para 41 PASS. O tipo de âncora é que decide, não o formato do mapa.
    """
    if u.pagina is None:
        return "", "", ""
    bruto = mapa_bruto or {}
    if u.fim is None or u.fim == u.pagina:
        return mapa.get(u.pagina, ""), bruto.get(u.pagina, ""), ""
    if u.tipo_ancora == "linha" and u.fim > u.pagina:
        alcance = u.pagina + 2          # a janela do índice cobre página, +1 e +2
        if u.fim <= alcance:
            return mapa.get(u.pagina, ""), bruto.get(u.pagina, ""), f"{u.pagina}–{u.fim}"
    passo = 1 if u.fim > u.pagina else -1
    alvos = list(range(u.pagina, u.fim + passo, passo))
    return (" ".join(mapa.get(a, "") for a in alvos),
            " ".join(bruto.get(a, "") for a in alvos), f"{u.pagina}–{u.fim}")


def verificar(u: Unidade, idx) -> None:
    mapa = idx[u.tipo_ancora]
    mapa_bruto = idx.get(u.tipo_ancora + "_bruto", {})
    frags = _fragmentos(u.literal)
    if not frags:
        u.decisao, u.motivo = FAIL, "citação sem fragmento legível"
        return
    # elipse em QUALQUER posição é citação parcial. Antes só contava fragmento múltiplo, e
    # '…trecho' ou 'trecho…' caíam como citação completa e recebiam PASS — a peça prometia
    # que elipse nunca passa.
    tem_elipse = "…" in u.literal or "..." in u.literal or "…" in "".join(frags)
    u.parcial = len(frags) > 1 or tem_elipse
    if u.fim is not None and u.fim != u.pagina:
        passo = 1 if u.fim > u.pagina else -1
        faltam = [p for p in range(u.pagina, u.fim + passo, passo) if p not in mapa]
        if faltam:
            u.decisao = REV
            u.motivo = (f"a faixa declarada inclui página{'s' if len(faltam) > 1 else ''} "
                        f"{', '.join('p.' + str(p) for p in faltam)} que não existe"
                        f"{'m' if len(faltam) > 1 else ''} na extração — a faixa não foi "
                        "conferida inteira")
            return
    corpo, corpo_bruto, faixa = _corpo(u, mapa, mapa_bruto)
    if not corpo:
        u.decisao, u.motivo = FAIL, f"âncora {u.ancora} não existe na extração"
        return

    ok, trecho = _em_ordem(frags, corpo)
    # extrato por linha: a janela tem 3 linhas, mas a âncora declara uma. Citação que só
    # existe da segunda linha em diante NÃO é literal da âncora declarada.
    if ok and u.tipo_ancora == "linha":
        limite = (idx.get("linha_limite") or {}).get(u.pagina)
        ini_na_janela = corpo.find(frags[0]) if frags else -1
        if limite is not None and ini_na_janela > limite:
            u.decisao = REV
            u.fonte_trecho = _janela(corpo, trecho, corpo_bruto)
            u.motivo = (f"a citação começa depois de {u.ancora} — ela atravessa a quebra de "
                        "linha da extração; a âncora declarada é a primeira linha do trecho")
            return
    # faixa: PASS exige que o trecho esteja contíguo DENTRO DE UMA página. A junção das
    # páginas com espaço deixa uma citação "atravessar" a quebra e passar — texto que não
    # existe contíguo em lugar nenhum da extração.
    if ok and u.fim is not None and u.fim != u.pagina:
        passo = 1 if u.fim > u.pagina else -1
        paginas = range(u.pagina, u.fim + passo, passo)
        if not any(all(f in mapa.get(p, "") for f in frags) for p in paginas):
            u.decisao = REV
            u.fonte_trecho = _janela(corpo, trecho, corpo_bruto)
            u.motivo = ("a citação só casa atravessando a quebra de página: não há página da "
                        "faixa em que o trecho esteja contíguo")
            return
    # espaçamento: `norm` colapsa espaços, então "O  conselho" e "O conselho" ficam iguais e
    # recebiam PASS — contra a regra documentada de que diferença só de espaço é REVISAR.
    if ok and corpo_bruto:
        _nb, _mapa = norm_mapa(corpo_bruto)
        _i = _nb.find(trecho)
        if _i >= 0:
            _ini = _mapa[_i]
            _fim = _mapa[min(len(_nb) - 1, _i + len(trecho) - 1)] + 1
            _bruto = corpo_bruto[_ini:_fim]
            if bool(re.search(r"\S {2,}\S", _bruto)) != bool(re.search(r"\S {2,}\S", u.literal)):
                u.decisao = REV
                u.fonte_trecho = _janela(corpo, trecho, corpo_bruto)
                u.motivo = ("espaço duplo ou tab na fonte onde a citação traz espaço simples — "
                            "conferir no PDF (o instrumento não distingue duas de três espaços)")
                return
    if ok and not u.parcial:
        u.fonte_trecho = _janela(corpo, trecho, corpo_bruto)
        u.decisao = PASS
        u.motivo = "texto contíguo, idêntico após normalização de acento e pontuação"
        if faixa:
            u.motivo += f" — faixa {faixa} conferida inteira"
        return
    if ok and u.parcial:
        u.decisao = REV
        u.omitido = trecho[:600]
        u.fonte_trecho = _janela(corpo, frags[0], corpo_bruto)
        u.motivo = ("citação parcial: os fragmentos estão presentes e na ordem, mas a elipse "
                    "suprime trecho — negação, condição ou resultado podem estar no omitido")
        return

    if ok:
        u.fonte_trecho = _janela(corpo, trecho, corpo_bruto)
    faltando = [p for p in frags if p not in corpo]
    if not faltando:
        u.decisao = REV
        u.motivo = "fragmentos presentes na página, mas fora da ordem em que a citação os apresenta"
        return

    # pontuação contada: se só ela diverge, a citação foi reescrita — não é literal
    if all(norm_frouxo(p) in norm_frouxo(corpo) for p in frags):
        u.decisao = REV
        u.motivo = ("difere só em pontuação — trocar um sinal muda a leitura "
                    "(um travessão por vírgula, um ponto por vírgula); conferir no PDF")
        return
    # removido o dígito, o espaço duplo que sobra não pode derrubar a comparação
    semdig = lambda s: re.sub(r"\s+", " ", re.sub(r"\d", "", s)).strip()
    if all(semdig(p) in semdig(corpo) for p in frags):
        u.decisao = REV
        u.motivo = ("difere apenas nos dígitos — a extração pode ter intercalado número de página, "
                    "mas número trocado muda o dado: conferir no PDF")
        return
    # hífen suave (U+00AD) e quebra hifenizada da extração: idêntico só depois de
    # apagar o sinal — logo NÃO é literal contíguo, e o veredito é REVISAR
    semhifen = lambda s: s.replace("\u00ad", "").replace("- ", "")
    if all(semhifen(p) in semhifen(corpo) for p in frags):
        u.decisao = REV
        u.motivo = ("difere só por hífen suave ou quebra hifenizada da extração "
                    "(«ad- ministração»); conferir no PDF")
        return
    # sem espaços E sem hífen suave: é o caso da quebra hifenizada da extração
    # ligadura tipográfica (ﬁ, ﬂ) e formas de compatibilidade: mesma palavra no PDF, mas
    # não é o mesmo texto. Casar só assim é REVISAR, nunca PASS.
    comp = lambda t: re.sub(r"\s+", " ",
                            "".join(c for c in unicodedata.normalize("NFKD", t)
                                    if not unicodedata.combining(c)).lower()).strip()
    if all(comp(p) in comp(corpo) for p in frags):
        u.decisao = REV
        u.motivo = ("difere só por ligadura ou forma de compatibilidade Unicode da extração "
                    "(ﬁ, ﬂ, ²) — a grafia do PDF não é a da citação; conferir no PDF")
        return
    colado = re.sub(r"[\s\u00ad]", "", corpo)
    if all(re.sub(r"[\s\u00ad]", "", p) in colado for p in frags):
        u.decisao = REV
        u.motivo = "idêntico desconsiderando espaços — hifenização da extração; conferir no PDF"
        return
    # a borda pode divergir no fim de uma citação parcial também: o excerto foi
    # cortado no meio de uma palavra e apresentado como se terminasse ali
    for p in reversed(frags):
        for corte in (60, 40, 24):
            if len(p) > corte and p[:corte] in corpo:
                parte = "final da citação" if p is frags[-1] else "borda do excerto"
                u.decisao = REV
                u.motivo = (f"{parte} diverge: o começo casa nos primeiros {corte} caracteres, "
                            "o resto não — não é citação literal")
                return
    for tipo_mapa in ("pagina", "linha"):
        achados = [n for n, c in idx[tipo_mapa].items() if all(p in c for p in frags)]
        if achados:
            perto = min(achados, key=lambda n: abs(n - (u.pagina or 0)))
            letra = "p" if tipo_mapa == "pagina" else "l"
            u.decisao = REV
            u.motivo = f"literal existe na fonte em {letra}.{perto} — a âncora declarada ({u.ancora}) está deslocada"
            return
    u.decisao = FAIL
    u.motivo = "literal não encontrado em parte alguma da fonte — paráfrase apresentada como citação"


def analisar_obra(o: Obra):
    texto = o.ficha.read_text(encoding="utf-8")
    if o.extrato is None:
        # sem extrato não há como medir — mas as citações da ficha EXISTEM. Contá-las como
        # zero apagava do total o que o leitor pode ver na própria ficha (Furtado).
        cit = extrair_citacoes(texto, o.marcador)
        inv = Inventario()
        inv.descartadas_lista = listar_descartadas(texto, o.marcador)
        inv.descartadas_curtas = len(inv.descartadas_lista)
        inv.citacoes = len([c for c in cit if _util(c[2])])
        return [], inv
    idx = indexar(o.extrato)
    cit = extrair_citacoes(texto, o.marcador)
    anc, listas = extrair_ancoras(texto)
    refs = extrair_referencias(texto)
    pares_crus, sem_c, sem_a, motivos = parear_por_estrutura(texto, cit, anc)
    pares = [(ci, ai) for ci, ai, _como in pares_crus]
    como = {ci: c for ci, _ai, c in pares_crus}

    linhas_txt = texto.split("\n")
    inicios = [0] + [m.end() for m in re.finditer(r"\n", texto)]

    def linha_de(pos):
        lo, hi = 0, len(inicios) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if inicios[mid] <= pos:
                lo = mid
            else:
                hi = mid - 1
        return lo

    us = []
    for n, (ci, ai) in enumerate(sorted(pares, key=lambda p: p[1]), 1):
        c_ini, c_fim, literal = cit[ci]
        a_ini, a_fim, tipo, alvo, fim, ancora_txt = anc[ai]
        entre = texto[c_fim:a_ini] if c_fim <= a_ini else ""
        u = Unidade(oid=f"{o.sigla}-U{n:03d}", tipo_ancora=tipo, ancora=ancora_txt, pagina=alvo,
                    fim=fim, literal=literal,
                    traducao=entre.strip(" —–-\u2014*\n")[:300],
                    onde=_cabecalho(linhas_txt, linha_de(a_ini)),
                    distancia=(a_ini - c_fim) if c_fim <= a_ini else (c_ini - a_fim),
                    pareamento=como.get(ci, ""))
        verificar(u, idx)
        us.append(u)

    # Citação que CONTINUA outra citação da mesma frase herda a âncora dela.
    # Caso real (Rousseau/DIS): «Le premier qui… Ceci est à moi» (l.106). O parágrafo
    # segue: "é uma alegação aceita por «gens assez simples pour le croire»" — a segunda
    # citação é o fim da MESMA frase da fonte, e o autor não repete a âncora. Tratá-la como
    # sem pareamento inventava defeito em 72 unidades.
    # Não é PASS de graça: a herança só vale para a citação que vem DEPOIS, na mesma frase,
    # sem outra âncora entre as duas — e o texto continua sendo conferido contra a fonte.
    herdadas = 0
    for ci, (c_ini, c_fim, literal) in enumerate(cit):
        if ci in como:
            continue
        # `como` mapeia citação -> DESCRIÇÃO do pareamento; o índice da âncora vem de `pares`.
        # Procura a última citação PAREADA antes desta, ignorando as sem par: no Rousseau a
        # citação 11 é precedida pela 10, que também está sem par, e a base real é a 10? não —
        # é a citação anterior que TEM âncora, e o texto entre elas precisa ser só pontuação
        # e explicação curta, não outro parágrafo inteiro.
        indice_ancora = {ci2: ai2 for ci2, ai2 in pares}
        anterior = [(ci2, indice_ancora[ci2]) for ci2, (c2i, c2f, _l) in enumerate(cit)
                    if c2f <= c_ini and ci2 in indice_ancora]
        if not anterior:
            continue
        ci2, ai2 = anterior[-1]
        ponte = texto[cit[ci2][1]:c_ini]
        # a ponte pode conter a âncora repetida e pontuação; não pode conter um parágrafo
        if len(ponte.strip()) > 220 or "\n\n" in ponte.strip():
            continue
        # ... e a âncora herdada tem de estar PERTO da citação-base. Sem isso, a herança
        # pegava a citação lá de cima do documento (ATL-X01, no front matter) e herdava a
        # âncora de 300 linhas abaixo.
        a_ini0 = anc[ai2][0]
        if not (cit[ci2][0] - 400 <= a_ini0 <= cit[ci2][1] + 400):
            continue
        a_ini, a_fim, tipo, alvo, fim, ancora_txt = anc[ai2]
        herdadas += 1
        u = Unidade(oid=f"{o.sigla}-H{herdadas:02d}", tipo_ancora=tipo, ancora=ancora_txt,
                    pagina=alvo, fim=fim, literal=literal, traducao="",
                    onde=_cabecalho(linhas_txt, linha_de(c_ini)),
                    distancia=0,
                    pareamento=f"continuação literal da citação anterior, que tem a âncora {ancora_txt}")
        verificar(u, idx)
        us.append(u)
        # a citação herdou âncora: sai da lista de sem-par, senão ela aparece DUAS vezes na
        # peça — uma conferida como H, outra declarada sem âncora — e o leitor conta o mesmo
        # defeito duas vezes.
        sem_c = [k for k in sem_c if k != ci]

    # Citação sem par NÃO desaparece: vira unidade com estado próprio. Unidade que some
    # por falha de pareamento é o defeito que transforma cobertura em ilusão.
    for k, ci in enumerate(sem_c, 1):
        c_ini, _c_fim, literal = cit[ci]
        us.append(Unidade(oid=f"{o.sigla}-X{k:02d}", tipo_ancora="—", ancora="sem âncora",
                          pagina=None, fim=None, literal=literal, traducao="",
                          onde=_cabecalho(linhas_txt, linha_de(c_ini)),
                          decisao=SEM_PAR,
                          motivo=(motivos.get(ci, "citação sem âncora estruturalmente ligada")
                                  + " — NÃO é defeito da ficha: a âncora pode existir, mas a "
                                    "ligação estrutural não se provou, e o instrumento se recusa "
                                    "a conferir contra uma página que não é comprovadamente a dela")))
    # lista de âncoras reconhecida mas não interpretada
    for k, (pos, _fim_) in enumerate(listas, 1):
        us.append(Unidade(oid=f"{o.sigla}-L{k:02d}", tipo_ancora="—", ancora="lista de âncoras",
                          pagina=None, fim=None,
                          literal=texto[pos:pos + 120].replace("\n", " "),
                          traducao="", onde=_cabecalho(linhas_txt, linha_de(pos)),
                          decisao=NAO_INT,
                          motivo="forma de âncora não interpretada por este instrumento"))

    inv = Inventario(citacoes=len(cit), ancoras=len(anc), pareadas=len(pares),
                     citacoes_sem_par=len(sem_c), ancoras_sem_par=len(sem_a),
                     ancoras_lista=[(texto[anc[i][0]:anc[i][1]],
                                     _cabecalho(linhas_txt, linha_de(anc[i][0])))
                                    for i in sem_a],
                     listas_nao_interpretadas=len(listas), unidades=len(us),
                     descartadas_curtas=contar_descartadas(texto, o.marcador),
                     descartadas_lista=listar_descartadas(texto, o.marcador),
                     referencias=len(refs),
                     referencias_lista=[(r["bruto"], r["linhas"],
                                         _cabecalho(linhas_txt, linha_de(r["pos"])))
                                        for r in refs])
    return us, inv


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def conferir_manifesto(obras, caminho: Path | None) -> list[dict]:
    """Compara bytes e sha256 de cada ficha e extrato com o manifesto.

    Exibir o hash não é conferir o hash: sem esta comparação, a peça afirma integridade
    que ninguém mediu. O manifesto é a testemunha do que foi conferido; se o arquivo
    mudou depois dele, a peça tem de dizer isso em vez de mostrar um hash bonito.
    """
    if caminho is None or not Path(caminho).exists():
        return []
    man = json.loads(Path(caminho).read_text(encoding="utf-8"))
    por_sigla = {o["sigla"]: o for o in man.get("obras", [])}
    achados: list[dict] = []
    for o in obras:
        m = por_sigla.get(o.sigla)
        if not m:
            achados.append({"sigla": o.sigla, "arquivo": o.ficha.name, "tipo": "ficha",
                            "estado": "não consta do manifesto", "declarado": "—", "atual": "—"})
            continue
        for tipo, arq in (("ficha", o.ficha), ("extrato", o.extrato)):
            decl = m.get(tipo)
            if arq is None and decl is None:
                continue
            if arq is None or decl is None:
                achados.append({"sigla": o.sigla, "arquivo": Path(arq).name if arq else "—",
                                "tipo": tipo, "estado": "ausente de um dos lados",
                                "declarado": str(decl and decl.get("sha256", "—"))[:16],
                                "atual": "—"})
                continue
            at = sha256(Path(arq))
            tam = Path(arq).stat().st_size
            if at != decl.get("sha256") or tam != decl.get("bytes"):
                achados.append({"sigla": o.sigla, "arquivo": Path(arq).name, "tipo": tipo,
                                "estado": "difere do manifesto",
                                "declarado": f"{decl.get('sha256','—')[:16]}… · {decl.get('bytes')} B",
                                "atual": f"{at[:16]}… · {tam} B"})
    return achados


CSS = """
:root{--ink:#1c1c1c;--mut:#6b6b6b;--lin:#d8d3c8;--bg:#fbf9f4;--ok:#1f6f5c;--rev:#c98a1b;--fail:#a8322d}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
 font:16px/1.62 -apple-system,BlinkMacSystemFont,"Helvetica Neue",Georgia,serif}
header{padding:38px 26px 26px;background:#f2ede2;border-bottom:3px solid var(--ink)}
.kicker{font:600 11.5px/1 ui-monospace,Menlo,monospace;letter-spacing:.18em;text-transform:uppercase;color:var(--mut)}
h1{font-size:31px;line-height:1.16;margin:.35em 0 .2em;max-width:22ch}
.sub{font-size:16px;color:var(--mut);max-width:62ch;margin:0}
.chips{margin-top:16px;display:flex;flex-wrap:wrap;gap:8px}
.chip{font:600 11.5px/1 ui-monospace,Menlo,monospace;padding:6px 10px;border:1px solid var(--lin);
 border-radius:999px;background:#fff;color:var(--ink);text-decoration:none}
nav{position:sticky;top:0;z-index:5;background:#fbf9f4;border-bottom:1px solid var(--lin);
 padding:10px 26px;display:flex;gap:14px;flex-wrap:wrap;font-size:14px}
nav a{color:#1a4f8a;text-decoration:none;border-bottom:1px solid transparent}
main{max-width:1080px;margin:0 auto;padding:0 26px 80px}
section{padding:34px 0 8px;border-bottom:1px solid var(--lin);scroll-margin-top:64px}
h2{font-size:24px;margin:.2em 0 .5em;display:flex;align-items:baseline;gap:12px}
h2 .badge{font:700 12px/1 ui-monospace,monospace;background:var(--ink);color:#fff;padding:5px 8px;border-radius:4px}
h3{font-size:18px;margin:1.5em 0 .4em}h4{font-size:15.5px;margin:1.3em 0 .3em;color:#3a3a3a}
p,li,dd,dt{overflow-wrap:break-word}
code{overflow-wrap:anywhere}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:16px 0}
.card{background:#fff;border:1px solid var(--lin);border-radius:8px;padding:14px}
.card .n{font:700 26px/1 ui-monospace,monospace;display:block}
.card .l{font-size:12.5px;color:var(--mut);margin-top:5px;display:block}
.note,.ok,.danger,.rev{border-left:4px solid;padding:12px 14px;margin:16px 0;background:#fff;border-radius:0 6px 6px 0}
.note{border-color:#1a4f8a}.ok{border-color:var(--ok)}.danger{border-color:var(--fail)}.rev{border-color:var(--rev)}
.tab{overflow-x:auto;max-width:100%;margin:14px 0;border:1px solid var(--lin);border-radius:6px;background:#fff}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{padding:8px 10px;border-bottom:1px solid #ece7db;text-align:left;vertical-align:top;
 overflow-wrap:anywhere;max-width:340px}
th{background:#f5f1e7;font:600 12.5px/1.3 ui-monospace,monospace;text-transform:uppercase;letter-spacing:.04em}
tr:last-child td{border-bottom:none}
code{font:13px/1.4 ui-monospace,Menlo,monospace;background:#f2ede2;padding:1px 5px;border-radius:3px}
article.ficha{border:1px solid var(--lin);border-radius:10px;background:#fff;margin:20px 0;overflow:hidden}
article.ficha>.cab{padding:16px 18px;background:#f5f1e7;border-bottom:1px solid var(--lin)}
article.ficha>.cab .meta{font:12px/1.5 ui-monospace,Menlo,monospace;color:var(--mut);margin-top:6px;overflow-wrap:anywhere}
article.ficha>.corpo{padding:6px 18px 18px}
.un{border:1px solid var(--lin);border-radius:8px;margin:14px 0;overflow:hidden}
.un .topo{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:9px 12px;background:#f5f1e7;
 border-bottom:1px solid var(--lin);font:600 12px/1 ui-monospace,monospace}
.selo{padding:4px 8px;border-radius:4px;color:#fff;font:700 11px/1 ui-monospace,monospace}
.selo.PASS{background:var(--ok)}.selo.REVISAR{background:var(--rev)}.selo.FAIL{background:var(--fail)}
.selo.SEM_ANCORA{background:#6b6b6b}.selo.NAO_INTERPRETADO{background:#7a4e8a}
.un .orig{padding:10px 12px;background:#fcfaf5;border-bottom:1px dashed var(--lin);font-size:14.5px}
.un .orig .rot,.un .depois .rot{font:600 11.5px/1 ui-monospace,monospace;letter-spacing:.08em;
 text-transform:uppercase;color:var(--mut);display:block;margin-bottom:6px}
.un .orig q{font-family:Georgia,serif}
.un .orig .fonte{display:block;font:15px/1.55 Georgia,serif;color:#2f2f2f;background:#fff;
 border-left:3px solid #cfc6b2;padding:8px 11px;margin-top:4px;overflow-wrap:break-word}
.un .orig q::before{content:"\\201C"}.un .orig q::after{content:"\\201D"}
.un .depois{padding:10px 12px;font-size:14px}
.kv{display:grid;grid-template-columns:150px 1fr;gap:2px 12px;font-size:13px}
.kv dt{font:600 11.5px/1.5 ui-monospace,monospace;color:var(--mut);text-transform:uppercase}
.kv dd{margin:0;overflow-wrap:break-word}
.legenda{display:flex;flex-wrap:wrap;gap:10px;margin-top:8px;font-size:12.5px}
.lg{display:inline-flex;align-items:center;gap:5px}
.lg i{width:11px;height:11px;border-radius:2px;display:inline-block}
svg.svg{display:block;max-width:100%;height:auto}
details{margin:18px 0;border:1px solid var(--lin);border-radius:8px;background:#fcfaf5}
details>summary{cursor:pointer;padding:12px 14px;font:600 13px/1.3 ui-monospace,monospace}
details .txt{padding:0 16px 18px;font-size:15px}
details .txt h1{font-size:22px;max-width:none}details .txt h2{font-size:19px}
details .txt h3{font-size:16.5px}details .txt h4{font-size:15px}
details .txt blockquote{margin:.8em 0;padding:8px 12px;border-left:3px solid var(--lin);background:#fff;color:#3a3a3a}
details .txt table{font-size:13px}
details .txt pre{font:12px/1.45 ui-monospace,monospace;background:#242424;color:#e8e3d8;padding:12px;
 border-radius:6px;overflow-x:auto;white-space:pre-wrap;overflow-wrap:anywhere}
footer{padding:26px;background:#f2ede2;border-top:3px solid var(--ink);font-size:13.5px;color:#3a3a3a}
footer .in{max-width:1080px;margin:0 auto}
@media(max-width:760px){
 /* no celular o menu não fica preso: em duas linhas ele come metade da tela e cobre
    justamente a unidade que o leitor está conferindo */
 nav{position:static}
 h1{font-size:24px}main,header,nav,footer{padding-left:16px;padding-right:16px}
 .kv{grid-template-columns:1fr}.kv dt{margin-top:9px;font-size:12px}
 th,td{max-width:200px}
 .kicker{font-size:12px}.chip{font-size:12px;line-height:1.35;padding:7px 11px}
 .selo{font-size:12px;line-height:1.2;padding:5px 9px}
 article.ficha>.corpo{padding:4px 13px 14px}
 .un .orig{font-size:15px}.un .depois{font-size:14.5px}
}
@media print{nav{display:none}section{break-inside:avoid}}
"""


def escape(s: str) -> str:
    return html.escape(s, quote=False)


def donut(cont: Counter) -> str:
    total = sum(cont.values()) or 1
    r, ac, partes = 56, 0.0, []
    for estado in ESTADOS:
        qtd = cont.get(estado, 0)
        if not qtd:
            continue
        frac = qtd / total
        a0, a1 = ac * 2 * math.pi - math.pi / 2, (ac + frac) * 2 * math.pi - math.pi / 2
        x0, y0 = 90 + r * math.cos(a0), 78 + r * math.sin(a0)
        x1, y1 = 90 + r * math.cos(a1), 78 + r * math.sin(a1)
        partes.append(f'<path d="M 90 78 L {x0:.2f} {y0:.2f} A {r} {r} 0 {1 if frac>0.5 else 0} 1 '
                      f'{x1:.2f} {y1:.2f} Z" fill="{COR[estado]}"/>')
        ac += frac
    return ('<svg viewBox="0 0 180 160" width="170" class="svg" role="img">' + "".join(partes) +
            f'<text x="90" y="84" text-anchor="middle" font-size="17" fill="#fff">{total}</text>'
            f'<text x="90" y="99" text-anchor="middle" font-size="9" fill="#e8e2d4">unidades</text></svg>')


def barras(itens, cor, largura_rot: int = 180) -> str:
    if not itens:
        return ""
    maxv = max(v for _, v in itens) or 1
    x0, disp = largura_rot, 560 - largura_rot - 60
    out = [f'<svg viewBox="0 0 560 {26*len(itens)+12}" width="100%" role="img" class="svg">']
    for i, (rot, v) in enumerate(itens):
        y, w = 9 + i * 26, disp * v / maxv
        out.append(f'<text x="0" y="{y+12}" font-size="11.5" fill="#2b2b2b">{escape(rot[:34])}</text>')
        out.append(f'<rect x="{x0}" y="{y}" width="{w:.1f}" height="16" rx="3" fill="{cor}"/>')
        out.append(f'<text x="{x0+w+6:.1f}" y="{y+12}" font-size="11.5" fill="#2b2b2b">{v}</text>')
    out.append("</svg>")
    return "".join(out)


def md_para_html(md: str) -> str:
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)
    out, lista, tabela = [], None, None

    def inline(s):
        s = escape(s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
        s = re.sub(r"`([^`\n]+)`", r"<code>\1</code>", s)
        return re.sub(r"«([^»]+)»", r"<q>\1</q>", s)

    def fecha():
        nonlocal tabela
        if tabela is None:
            return
        out.append('<div class="tab"><table>')
        for i, cels in enumerate(tabela):
            tag = "th" if i == 0 else "td"
            out.append("<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in cels) + "</tr>")
        out.append("</table></div>")
        tabela = None

    for linha in md.split("\n"):
        l = linha.rstrip()
        if re.match(r"^\|.*\|$", l):
            if not re.match(r"^\|[\s:|-]+\|$", l):
                tabela = (tabela or []) + [[c.strip() for c in l.strip("|").split("|")]]
            continue
        fecha()
        m = re.match(r"^(#{1,4})\s+(.*)$", l)
        if m:
            if lista:
                out.append(f"</{lista}>"); lista = None
            n = min(len(m.group(1)), 4)
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
            continue
        if re.match(r"^>\s?", l):
            out.append(f"<blockquote>{inline(re.sub(r'^>\s?', '', l))}</blockquote>")
            continue
        m = re.match(r"^(\d+)\.\s+(.*)$", l)
        if m:
            if lista != "ol":
                if lista:
                    out.append(f"</{lista}>")
                out.append("<ol>"); lista = "ol"
            out.append(f"<li>{inline(m.group(2))}</li>")
            continue
        m = re.match(r"^[-*]\s+(.*)$", l)
        if m:
            if lista != "ul":
                if lista:
                    out.append(f"</{lista}>")
                out.append("<ul>"); lista = "ul"
            out.append(f"<li>{inline(m.group(1))}</li>")
            continue
        if lista:
            out.append(f"</{lista}>"); lista = None
        if l.strip():
            out.append(f"<p>{inline(l)}</p>")
    if lista:
        out.append(f"</{lista}>")
    fecha()
    return "\n".join(out)


def construir(obras, achados_curadoria, divergencias=None, manifesto_conferido=0):
    divergencias = divergencias or []
    dados = []
    for o in obras:
        us, inv = analisar_obra(o)
        dados.append({"o": o, "texto": o.ficha.read_text(encoding="utf-8"), "us": us, "inv": inv,
                      "sem": o.extrato is None})
    nao_conferidas = [d["o"] for d in dados if d["sem"]]
    conferidas = [d for d in dados if not d["sem"]]
    todas = [u for d in dados for u in d["us"]]
    c = Counter(u.decisao for u in todas)
    total = len(todas)
    it = Inventario(citacoes=sum(d["inv"].citacoes for d in dados),
                    ancoras=sum(d["inv"].ancoras for d in dados),
                    pareadas=sum(d["inv"].pareadas for d in dados),
                    citacoes_sem_par=sum(d["inv"].citacoes_sem_par for d in dados),
                    ancoras_sem_par=sum(d["inv"].ancoras_sem_par for d in dados),
                    listas_nao_interpretadas=sum(d["inv"].listas_nao_interpretadas for d in dados),
                    descartadas_curtas=sum(d["inv"].descartadas_curtas for d in dados),
                    unidades=total)
    por_obra = sorted(((d["o"].titulo[:30], len(d["us"])) for d in dados), key=lambda x: -x[1])
    por_onde = Counter(u.onde.split("—")[0].strip()[:32] for u in todas).most_common(10)

    p, A = [], None
    A = p.append
    A('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">')
    A('<meta name="viewport" content="width=device-width,initial-scale=1">')
    A("<title>Homologação · eixo Soberania Social</title>")
    A(f'<meta name="description" content="As {len(dados)} fichas do eixo com o literal de cada afirmação '
      'ao lado do ponto da ficha onde ela é usada. Mede fidelidade documental, não sustentação científica.">')
    A(f"<style>{CSS}</style></head><body><header>")
    A('<div class="kicker">Acervo Soberania Tecnológica · gaveta soberania-social · peça de homologação</div>')
    A("<h1>O que foi curado, onde está na fonte, e como a ficha usa</h1>")
    A(f'<p class="sub">As {len(dados)} fichas do eixo em um documento só. Cada afirmação traz o literal da '
      "página (ou da linha) de onde veio, ao lado do ponto da ficha em que aparece. Esta peça mede "
      "<strong>fidelidade documental</strong> — se a frase está onde se disse que está. Não mede se a fonte "
      "sustenta a conclusão.</p>")
    A('<div class="chips">')
    A(f'<span class="chip">{len(dados)} obras</span>')
    A(f'<span class="chip">{total} unidades</span>')
    A(f'<span class="chip">{c.get(PASS,0)} PASS · {c.get(REV,0)} REVISAR · {c.get(FAIL,0)} FAIL</span>')
    A('<span class="chip">documento único, offline</span>')
    A('<span class="chip">estado: EM REVIEW — aguardando homologação</span>')
    A("</div></header>")

    A('<nav><a href="#camadas">Duas camadas</a><a href="#panorama">Panorama</a><a href="#graficos">Gráficos</a>'
      '<a href="#comoLer">Como ler</a><a href="#obras">As obras</a><a href="#inventario">Inventário</a>'
      '<a href="#limites">Limites</a></nav><main>')

    A('<section id="camadas"><h2><span class="badge">1</span>Duas camadas, e esta peça mede uma</h2>')
    A('<div class="tab"><table><thead><tr><th>camada</th><th>pergunta</th><th>medida aqui?</th></tr></thead><tbody>')
    A('<tr><td><strong>Fidelidade documental</strong></td><td>o texto citado é o da fonte na âncora declarada, '
      'na íntegra e sem rearranjo?</td><td><strong>sim</strong> — é o que os selos dizem</td></tr>')
    A('<tr><td><strong>Avaliação científica R4</strong></td><td>o trecho sustenta a afirmação, e a ficha preserva '
      'negação, modalidade, condição, alcance e limite?</td><td><strong>não</strong> — exige leitura do '
      'argumento, não comparação de strings</td></tr>')
    A("</tbody></table></div>")
    A('<div class="danger"><strong>Correspondência literal não aprova ficha.</strong> Ela elimina a hipótese de '
      'citação inventada ou deslocada — nada além. Um trecho pode ser literal e estar sendo usado para dizer o '
      'que a fonte não disse.</div>')
    A("</section>")

    A('<section id="panorama"><h2><span class="badge">2</span>Panorama</h2><div class="grid">')
    A(f'<div class="card"><span class="n">{len(dados)}</span><span class="l">obras fichadas</span></div>')
    A(f'<div class="card"><span class="n">{total}</span><span class="l">unidades medidas</span></div>')
    for estado in ESTADOS:
        if c.get(estado):
            A(f'<div class="card"><span class="n">{c[estado]}</span>'
              f'<span class="l">{estado} — {ROTULO[estado]}</span></div>')
    A("</div>")
    A('<div class="note"><strong>O que a curadoria encontrou, em uma linha:</strong> ' +
      " ".join(achados_curadoria) + "</div>")
    if nao_conferidas:
        nomes = ", ".join(o.titulo for o in nao_conferidas)
        A(f'<div class="danger"><strong>{len(nao_conferidas)} obra(s) NÃO reconferida(s) nesta execução:</strong> '
          f'{escape(nomes)}. O texto-fonte ancorado dessa obra foi perdido junto com o diretório de trabalho, e '
          'não foi possível reconstruí-lo. As unidades dela <strong>não estão contadas</strong> nos totais abaixo — '
          'contar o que não se mediu seria pior do que declarar a falta.</div>')
    A("</section>")

    A('<section id="graficos"><h2><span class="badge">3</span>Gráficos</h2>')
    A("<h3>Distribuição das decisões — todas as categorias, fecha no total</h3>")
    A('<div style="display:flex;gap:26px;align-items:center;flex-wrap:wrap">')
    A(donut(Counter({e: c.get(e, 0) for e in ESTADOS})))
    A('<div class="legenda">')
    for estado in ESTADOS:
        if c.get(estado):
            A(f'<span class="lg"><i style="background:{COR[estado]}"></i>{estado} {c[estado]}</span>')
    A("</div></div>")
    A("<h3>Unidades por obra</h3>")
    A(barras(por_obra, "#1f6f5c"))
    A("<h3>Onde as afirmações aparecem na ficha</h3>")
    A(barras(por_onde, "#7a4e8a"))
    A("</section>")

    A('<section id="comoLer"><h2><span class="badge">4</span>Como ler cada unidade</h2>')
    A('<div class="tab"><table><thead><tr><th>selo</th><th>o que significa</th><th>o que fazer</th></tr></thead><tbody>')
    A(f'<tr><td><span class="selo PASS">PASS</span></td><td>texto contíguo, idêntico após normalização de acento '
      'e pontuação, na âncora declarada</td><td><strong>confere a frase; não aprova a ficha</strong></td></tr>')
    A(f'<tr><td><span class="selo REVISAR">REVISAR</span></td><td>citação parcial, diferença só em dígitos, borda '
      'divergente, hifenização da extração ou âncora deslocada</td><td>leia o motivo: ele diz qual dos casos é</td></tr>')
    A(f'<tr><td><span class="selo FAIL">FAIL</span></td><td>literal não encontrado em parte alguma da fonte</td>'
      '<td>paráfrase apresentada como citação — confirme a exclusão do uso</td></tr>')
    A(f'<tr><td><span class="selo SEM_ANCORA">SEM PAR</span></td><td>citação ou âncora sem pareamento confirmado</td>'
      '<td>limite do pareamento automático, não acusação à ficha</td></tr>')
    A(f'<tr><td><span class="selo NAO_INTERPRETADO">N/I</span></td><td>forma de âncora que o instrumento não '
      'interpreta — listas como <code>(p.33, p.35)</code></td><td>conferir à mão</td></tr>')
    A("</tbody></table></div>")
    A('<div class="rev"><strong>Por que a elipse nunca vira PASS.</strong> Uma citação com «…» pode ter suprimido '
      'justamente a negação, a condição ou o resultado. Os fragmentos podem estar todos na página, na ordem certa, '
      'e a frase citada ainda dizer o contrário da fonte. Por isso elipse é sempre REVISAR, com o trecho da fonte '
      'entre os fragmentos reproduzido ao lado.</div>')
    A("</section>")

    A(f'<section id="obras"><h2><span class="badge">5</span>As {len(dados)} obras</h2>')
    for i, d in enumerate(dados, 1):
        o, us, inv = d["o"], d["us"], d["inv"]
        cw = Counter(u.decisao for u in us)
        A(f'<article class="ficha" id="{escape(o.sigla.lower())}"><div class="cab">')
        A(f'<h3 style="margin:0">{i}. {escape(o.titulo)}</h3>')
        A(f'<div class="meta">{escape(o.autor)} · {escape(o.ano)} · {escape(o.natureza)}</div>')
        A(f'<div class="meta">ficha: <code>{escape(o.ficha.name)}</code> · sha256 {sha256(o.ficha)[:16]}… · '
          f'{len(us)} unidades · literal em {"«»" if o.marcador=="guillemet" else chr(34)*2} · {escape(o.estado_git)}</div>')
        A(f'<div class="meta">inventário: {inv.citacoes} citações · {inv.ancoras} âncoras · {inv.pareadas} pareadas · '
          f'{inv.citacoes_sem_par} citações sem par · {inv.ancoras_sem_par} âncoras sem par'
          + (f' · {inv.listas_nao_interpretadas} listas não interpretadas' if inv.listas_nao_interpretadas else '')
          + (f' · {inv.descartadas_curtas} citações curtas NÃO conferidas' if inv.descartadas_curtas else '')
          + '</div>')
        if inv.ancoras_lista:
            A(f'<details style="margin:6px 0"><summary style="cursor:pointer;font-size:13px;'
              f'color:#444">{inv.ancoras_sem_par} âncoras sem par — clique para ver cada uma e '
              f'onde está</summary><ul style="font-size:13px">')
            for anc_txt, onde in inv.ancoras_lista:
                A(f'<li><code>{escape(anc_txt)}</code> — {escape(onde)}</li>')
            A('</ul></details>')
        if inv.descartadas_lista:
            A(f'<details style="margin:6px 0"><summary style="cursor:pointer;font-size:13px;'
              f'color:#444">{inv.descartadas_curtas} citações NÃO conferidas — clique para ver '
              f'cada uma</summary><ul style="font-size:13px">')
            for dc in inv.descartadas_lista:
                A(f'<li><code>{escape(dc[:90])}</code></li>')
            A('</ul></details>')
        if o.extrato is None:
            A(f'<div class="meta" style="color:#8a1c1c;font-weight:600">sem extrato: '
              f'{inv.citacoes} citações detectadas nesta ficha e ZERO medidas — elas não entram '
              'em nenhum total desta peça; o que se segue é o aviso, não uma conferência</div>')
        A('<div style="margin-top:9px;display:flex;gap:7px;flex-wrap:wrap">')
        for estado in ESTADOS:
            if cw.get(estado):
                A(f'<span class="selo {estado}">{estado} {cw[estado]}</span>')
        A('</div></div><div class="corpo">')
        if d.get("sem"):
            A('<h4>não reconferida nesta execução</h4>')
            A('<div class="danger">O extrato ancorado desta obra foi perdido e não pôde ser reconstruído. '
              'As unidades dela não entram nos totais. O texto integral da ficha continua disponível abaixo.</div>')
        else:
            A(f'<h4>{len(us)} unidades conferidas contra a fonte</h4>')
            if not us:
                A('<p>Nenhuma unidade pareada nesta ficha. Ver o inventário.</p>')
        for u in us:
            A('<div class="un">')
            A(f'<div class="topo"><span class="selo {u.decisao}">{u.decisao}</span>'
              f'<span>{escape(u.oid)}</span><span>·</span><span>{escape(u.ancora)}</span>'
              f'<span>·</span><span>{escape(u.onde[:52])}</span></div>')
            A('<div class="orig"><span class="rot">Como a ficha cita</span>'
              f'<q>{escape(u.literal)}</q></div>')
            if u.fonte_trecho:
                A('<div class="orig"><span class="rot">O que a fonte diz em '
                  f'{escape(u.ancora)} — com contexto</span>'
                  f'<span class="fonte">{escape(u.fonte_trecho)}</span></div>')
            else:
                A('<div class="orig"><span class="rot">O que a fonte diz</span>'
                  '<span class="fonte mut">não foi possível extrair o trecho desta unidade — '
                  'a unidade está sem confronto direto nesta peça</span></div>')
            A('<div class="depois"><span class="rot">Na ficha</span><dl class="kv">')
            A(f'<dt>âncora</dt><dd>{escape(u.ancora)}</dd>')
            A(f'<dt>onde na ficha</dt><dd>{escape(u.onde[:90])}</dd>')
            if u.traducao:
                A(f'<dt>tradução</dt><dd>{escape(u.traducao[:300])}</dd>')
            if u.omitido:
                A(f'<dt>fonte entre os fragmentos</dt><dd>{escape(u.omitido[:400])}</dd>')
            A(f'<dt>verificação</dt><dd>{escape(u.motivo)}</dd>')
            if u.pareamento:
                A(f'<dt>como foi pareada</dt><dd>{escape(u.pareamento)} — a ligação é por '
                  'estrutura — mesma frase, ou âncora imediatamente após a citação; a distância '
                  'só aparece quando havia mais de uma candidata, e aí está declarada</dd>')
            A(f'<dt>distância citação↔âncora</dt><dd>{u.distancia} caracteres (diagnóstico, não critério)</dd>')
            A("</dl></div></div>")
        A('<details><summary>Texto integral da ficha</summary><div class="txt">')
        A(md_para_html(d["texto"]))
        A("</div></details></div></article>")
    A("</section>")

    A('<section id="inventario"><h2><span class="badge">6</span>Inventário — o que não pareou</h2>')
    A("<p>Nenhuma unidade é descartada por falha de pareamento — o que sobra aparece aqui, inclusive "
      "citação por citação e âncora por âncora. Isto NÃO vale para marcador: a detecção lê um único "
      "marcador por obra, declarado no config; citação escrita no outro marcador não é encontrada "
      "nem contada.</p>")
    A('<div class="tab"><table><thead><tr><th>obra</th><th>citações</th><th>âncoras</th><th>pareadas</th>'
      '<th>citações sem par</th><th>âncoras sem par</th><th>listas não interpretadas</th></tr></thead><tbody>')
    for d in dados:
        i_ = d["inv"]
        A(f'<tr><td>{escape(d["o"].titulo[:34])}</td><td>{i_.citacoes}</td><td>{i_.ancoras}</td>'
          f'<td>{i_.pareadas}</td><td>{i_.citacoes_sem_par}</td><td>{i_.ancoras_sem_par}</td>'
          f'<td>{i_.listas_nao_interpretadas}</td></tr>')
    A(f'<tr><td><strong>total</strong></td><td><strong>{it.citacoes}</strong></td><td><strong>{it.ancoras}</strong></td>'
      f'<td><strong>{it.pareadas}</strong></td><td><strong>{it.citacoes_sem_par}</strong></td>'
      f'<td><strong>{it.ancoras_sem_par}</strong></td><td><strong>{it.listas_nao_interpretadas}</strong></td></tr>')
    A("</tbody></table></div>")
    A('<div class="note"><strong>Como ler.</strong> Âncora sem par é referência no texto sem citação reconhecida '
      'colada; citação sem par é o inverso. Listas de âncora — <code>(p.33, p.35)</code> — não são interpretadas '
      'por este instrumento e por isso aparecem contadas, não ignoradas.</div>')
    A("</section>")

    A('<section id="limites"><h2><span class="badge">7</span>Limites desta peça</h2><ul>')
    A("<li><strong>Mede fidelidade documental, não sustentação científica.</strong> Nenhum selo aprova uma ficha.</li>")
    A("<li><strong>Elipse é sempre REVISAR.</strong> Citação parcial pode esconder negação, condição ou resultado.</li>")
    A("<li><strong>Diferença de espaçamento tem regra estreita, e o limite dela está aqui:</strong> "
      "espaço duplo ou tab onde a citação traz um espaço simples é REVISAR. Quebra de linha da "
      "extração conta como espaço e NÃO é diferença. O instrumento não distingue duas de três "
      "espaços — se a fonte tem corrida de espaços e a citação também, o selo pode ser PASS.</li>")
    A("<li><strong>O trecho da fonte é transcrito da extração</strong>, com as marcas dela. Diferença só de espaçamento ou de dígito "
      "continua sendo REVISAR, com o motivo escrito.</li>")
    A("<li><strong>Não há análise por unidade no padrão MTCC/FICHA/2.</strong> As fichas deste eixo não carregam "
      "sujeito, verbo, modalidade, valor tipado, denominador ou confiança por unidade — e esta peça não inventa "
      "esses campos.</li>")
    if divergencias:
        A("<li><strong>Integridade: a peça NÃO corresponde ao manifesto.</strong> "
          f"{len(divergencias)} arquivo(s) diferem do que o manifesto declara — a conferência abaixo "
          "foi feita sobre os arquivos <em>como estão agora</em>, e o manifesto é anterior a eles:</li>")
        A('<div class="tab"><table><thead><tr><th>obra</th><th>arquivo</th><th>estado</th>'
          '<th>no manifesto</th><th>agora</th></tr></thead><tbody>')
        for dv in divergencias:
            A(f"<tr><td>{escape(dv['sigla'])}</td><td><code>{escape(dv['arquivo'])}</code> "
              f"<span class=\"mut\">({escape(dv['tipo'])})</span></td>"
              f"<td><strong>{escape(dv['estado'])}</strong></td>"
              f"<td><code>{escape(str(dv['declarado']))}</code></td>"
              f"<td><code>{escape(str(dv['atual']))}</code></td></tr>")
        A("</tbody></table></div>")
    elif manifesto_conferido:
        A(f"<li><strong>Integridade conferida contra o manifesto:</strong> os {manifesto_conferido} "
          "arquivos de ficha e extrato batem em bytes e sha256 com o que o manifesto declara. "
          "Isso prova que a conferência foi feita sobre estes arquivos, não que os arquivos estão certos.</li>")
    else:
        A("<li><strong>Integridade não conferida nesta execução:</strong> sem manifesto, a peça não "
          "afirma que os arquivos são os declarados — apenas mostra o hash do que está em disco.</li>")
    A("<li><strong>Os números vêm das fichas e extratos lidos do disco</strong>, e o gráfico fecha no total <em>de unidades "
      "medidas</em> — não no total de citações existentes: as curtas, que o instrumento não "
      "consegue conferir, são contadas à parte e ficam fora do gráfico, declaradas em cada obra.</li>")
    A("<li><strong>Quando há mais de uma âncora na mesma frase</strong>, o pareamento escolhe a "
      "mais próxima e a unidade declara isso. A escolha é por estrutura, mas o desempate é por "
      "proximidade — e proximidade não prova que aquela âncora seja a daquela citação.</li>")
    A("<li><strong>A detecção de citações usa um marcador por obra</strong> (« » ou aspas retas), "
      "declarado no config. Citação escrita com o outro marcador não é encontrada — nem contada "
      "como descartada. O total mede o que o marcador declarado alcança, não toda citação do "
      "texto.</li>")
    A("<li><strong>Âncoras sem par aparecem só no inventário</strong>, como contagem por obra: "
      "elas não viram linha individual porque não há citação a que pertençam nesta conferência.</li>")
    A("</ul></section></main>")

    A('<footer><div class="in"><strong>Peça de homologação — não homologa.</strong> Gerada por script. '
      f'{len(dados)} obras, {total} unidades. Documento offline: nenhuma fonte externa, nenhum script remoto.')
    A('<div style="margin-top:10px;font:11.5px/1.6 ui-monospace,monospace;color:#6b6b6b">'
      "Gaveta: soberania-social · frente SOBERANIA-SOCIAL · curadoria Fabio Takwara · "
      "assistência documental por agente de IA, sujeita a revisão humana</div></div></footer>")
    A("</body></html>")
    return "\n".join(p)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--obras", required=True)
    ap.add_argument("--manifesto", default=None,
                    help="manifesto com bytes e sha256; sem ele a peça NÃO afirma integridade")
    args = ap.parse_args(argv)
    cfg = json.loads(Path(args.obras).read_text(encoding="utf-8"))
    obras = []
    for o in cfg["obras"]:
        o = dict(o)
        o["ficha"] = Path(o["ficha"])
        o["extrato"] = Path(o["extrato"]) if o.get("extrato") else None
        obras.append(Obra(**o))
    divergencias = conferir_manifesto(obras, args.manifesto)
    conferidos = 0
    if args.manifesto and Path(args.manifesto).exists():
        man = json.loads(Path(args.manifesto).read_text(encoding="utf-8"))
        conferidos = sum(1 + (1 if o.get("extrato") else 0) for o in man.get("obras", []))
        conferidos -= len(divergencias)
    doc = construir(obras, cfg.get("achados", []), divergencias, conferidos)
    if divergencias:
        print(f"AVISO: {len(divergencias)} arquivo(s) diferem do manifesto — a peça declara isso")
    elif args.manifesto:
        print(f"integridade: {conferidos} arquivos batem com o manifesto")
    Path(args.out).write_text(doc, encoding="utf-8")
    print(f"escrito {args.out} ({len(doc):,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
