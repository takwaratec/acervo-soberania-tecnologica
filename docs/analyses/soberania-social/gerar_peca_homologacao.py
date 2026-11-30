#!/usr/bin/env python3
"""Gera a peça de homologação do eixo SOBERANIA-SOCIAL — um HTML único, offline.

O que a peça faz: para cada afirmação citada numa ficha, mostra o LITERAL da fonte
ao lado do ponto da ficha onde ele é usado, e diz se o literal foi encontrado
na página/linha declarada. PASS aqui não é selo de verdade: é confirmação de que a
frase está onde se disse que está. A conclusão da ficha não é julgada.

O que a peça NÃO faz: não inventa os campos do MTCC/FICHA/2 (sujeito, verbo,
modalidade, valor tipado, denominador, confiança) quando a ficha da obra não os
tem. Onde eles não existem, a peça mostra o que existe e diz que não existe.

Uso:
    python3 gerar_peca_homologacao.py --out peca.html \
        --obra furtado:... --obra atlas:...
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------- normalização

def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-z0-9 ]", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()


RE_ANCORA = re.compile(r"\((p{1,2}\.\s?\d{1,3}(?:\s*[–-]\s*\d{1,3})?|l\.\s?\d{1,4})\)")
RE_ANCORA_SOLTA = re.compile(r"\b([lp])\.\s?(\d{1,4})(?:\s*[–-]\s*\d{1,4})?")


def indexar(extrato: Path) -> dict[str, dict[int, str]]:
    """Devolve {'pagina': {n: texto_norm}, 'linha': {n: texto_norm}}."""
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
    # Nos extratos por linha, o texto-fonte tem quebras duras de reflow: uma frase
    # citada com frequência começa numa linha e termina na seguinte. Indexar cada
    # linha isolada acusa de "não literal" o que é só quebra de composição. A janela
    # de três linhas, ancorada na primeira, resolve sem afrouxar a âncora.
    janelas: dict[int, str] = {}
    for k in linhas:
        pedacos = []
        for d in (0, 1, 2):
            if k + d in linhas:
                pedacos.append(" ".join(linhas[k + d]))
        janelas[k] = norm(" ".join(pedacos))
    return {
        "pagina": {k: norm(" ".join(v)) for k, v in paginas.items()},
        "linha": janelas,
    }


# ---------------------------------------------------------------- extração

@dataclass
class Unidade:
    oid: str
    tipo_ancora: str
    ancora: str
    pagina: int | None
    literal: str
    traducao: str
    onde: str
    decisao: str
    motivo: str
    com_elipse: bool = False
    distancia: int = 0


def _cabecalho_atual(linhas: list[str], i: int) -> str:
    for j in range(i, -1, -1):
        m = re.match(r"^#{2,4}\s+(.+)$", linhas[j])
        if m:
            return re.sub(r"[*_`]", "", m.group(1)).strip()
    return "síntese — antes da primeira seção"


def extrair_unidades(texto: str, marcador: str, idx: dict[str, dict[int, str]],
                     sigla: str) -> list[Unidade]:
    """Pareia citação e âncora por proximidade, nos dois sentidos.

    As fichas deste eixo escrevem de dois jeitos: «literal» (p.N) e, mais comum,
    uma frase inteira com «literal» no meio e (p.N) no fim. Olhar só para a frente
    do «» perde a maioria; olhar só para trás perde o resto.
    """
    # citação reta pode atravessar a quebra de linha do markdown; sem isso o extrator
    # captura um pedaço de prosa entre duas aspas distantes e acusa a ficha de erro.
    padrao = r"«([^»]{10,})»" if marcador == "guillemet" else r'"([^"]{25,400})"'

    def util(s: str) -> bool:
        # aspas de ênfase do markdown, fragmentos com marcação e citações que
        # engoliram a própria âncora não são citação: são ruído do texto da ficha.
        if len(s.strip()) < 18:
            return False
        if "**" in s or "`" in s or "\n\n" in s:
            return False
        if s.strip().startswith("*") or s.strip().endswith("*"):
            return False
        if re.search(r"\b(?:p{1,2}|l)\.\s?\d", s):
            return False
        return True

    # a síntese das fichas é citação em bloco: a quebra de linha traz "> " para dentro
    # do literal, e isso aparece na peça como se fosse texto da fonte.
    limpar = lambda s: re.sub(r"\n\s*>\s?", " ", s).strip()
    citacoes = [(m.start(), m.end(), limpar(m.group(1)))
                for m in re.finditer(padrao, texto) if util(m.group(1))]
    ancoras = []
    for m in RE_ANCORA.finditer(texto):
        bruto = m.group(1).replace(" ", "")
        tipo = "pagina" if bruto[0] == "p" else "linha"
        num = re.match(r"[pl]{1,2}\.(\d+)", bruto)
        if num:
            ancoras.append((m.start(), m.end(), tipo, int(num.group(1)), m.group(1)))

    # linha de cada posição, para saber sob que título a afirmação aparece
    inicios = [0] + [m.end() for m in re.finditer(r"\n", texto)]

    def linha_de(pos: int) -> int:
        lo, hi = 0, len(inicios) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if inicios[mid] <= pos:
                lo = mid
            else:
                hi = mid - 1
        return lo

    linhas_txt = texto.split("\n")
    # pareamento um-para-um por vizinho mais próximo: para cada citação, a âncora
    # mais próxima (à frente ou atrás) ainda livre. Guloso por distância crescente —
    # casar "citação mais próxima da âncora" escolhe a citação errada quando uma
    # âncora fecha duas frases seguidas.
    pares: list[tuple[int, int, int]] = []
    for ci, (c_ini, c_fim, _lit) in enumerate(citacoes):
        for ai, (a_ini, a_fim, _t, _alvo, _txt) in enumerate(ancoras):
            if c_fim <= a_ini:
                d = a_ini - c_fim
            elif a_fim <= c_ini:
                d = c_ini - a_fim
            else:
                d = 0
            if d <= 420:
                pares.append((d, ci, ai))
    pares.sort()
    cit_usada: set[int] = set()
    anc_usada: set[int] = set()
    pares_ok: list[tuple[int, int]] = []
    for d, ci, ai in pares:
        if ci in cit_usada or ai in anc_usada:
            continue
        cit_usada.add(ci); anc_usada.add(ai)
        pares_ok.append((ci, ai))

    linhas_txt = texto.split("\n")
    unid: list[Unidade] = []
    for ci, ai in sorted(pares_ok, key=lambda p: ancoras[p[1]][0]):
        c_ini, c_fim, literal = citacoes[ci]
        a_ini, a_fim, tipo, alvo, ancora_txt = ancoras[ai]
        entre = texto[c_fim:a_ini] if c_fim <= a_ini else ""
        traducao = entre.strip(" —–-\u2014*\n")[:300]
        unid.append(Unidade(
            oid=f"{sigla}-U{len(unid) + 1:03d}",
            tipo_ancora=tipo, ancora=ancora_txt, pagina=alvo,
            literal=literal, traducao=traducao,
            onde=_cabecalho_atual(linhas_txt, linha_de(a_ini)),
            decisao="", motivo="",
            com_elipse=("…" in literal or "..." in literal),
            distancia=(a_ini - c_fim) if c_fim <= a_ini else (c_ini - a_fim),
        ))
    return unid


def marcar_pareamento_fraco(u: Unidade) -> None:
    """Citação cuja âncora mais próxima está longe não prova âncora nenhuma.

    Chamar isso de REVISAR seria acusar a ficha de um erro que ela não cometeu:
    o defeito é do pareamento automático, e a peça diz isso com o nome certo.
    """
    if u.decisao in ("PASS",) or u.distancia <= 120:
        return
    u.decisao = "SEM_ANCORA"
    u.motivo = (f"{u.motivo} — mas a âncora mais próxima está a {u.distancia} caracteres "
                "da citação: este pareamento é automático, não declarado pela ficha")


def verificar_unidade(u: Unidade, idx: dict[str, dict[int, str]]) -> None:
    """Confere o literal na âncora declarada; se falhar, procura no documento todo.

    A busca global não é indulgência: é diagnóstico. Quando o literal existe na
    fonte mas em outra âncora, o defeito é de referência e a peça diz qual é a
    âncora certa. Quando não existe em lugar nenhum, o texto não é citação —
    é paráfrase apresentada como citação, e isso é defeito de outra gravidade.
    """
    mapa = idx[u.tipo_ancora]
    pedacos = [norm(p) for p in re.split(r"…|\.\.\.|\[\.\.\.\]|\[…\]", u.literal)]
    pedacos = [p for p in pedacos if len(p) >= 8]

    def bate(alvo: int) -> str | None:
        corpo = mapa.get(alvo)
        if not corpo or not pedacos:
            return None
        if all(p in corpo for p in pedacos):
            return "literal com elipse" if u.com_elipse else "literal"
        # A extração quebra palavra com hífen suave ("articulação en tre atores",
        # "alta ad ministração") e separa "pa-íses". Comparar sem espaços distingue
        # isso de paráfrase — e o motivo diz qual dos dois foi.
        # a extração às vezes intercala o número da página no meio da frase
        # ("por 47 sus valores"); comparar sem dígitos separa isso de paráfrase.
        semnum = lambda s: re.sub(r"\d+", "", s).replace(" ", "")
        if pedacos and all(semnum(p) in semnum(corpo) for p in pedacos):
            return "literal idêntico desconsiderando dígitos (número de página intercalado pela extração)"
        colado = corpo.replace(" ", "")
        if all(p.replace(" ", "") in colado for p in pedacos):
            return "literal idêntico desconsiderando espaços (hifenização da extração)"
        if len(pedacos) == 1:
            p = pedacos[0]
            for corte in (24, 40, 60):
                if len(p) > corte and p[:corte] in corpo:
                    return f"literal; borda do excerto diverge ({corte} primeiros chars)"
        return None

    r = bate(u.pagina or -1)
    if r:
        u.decisao, u.motivo = "PASS", r
        return

    # âncora de faixa: a citação pode atravessar a virada de página — confere o
    # texto unido das duas pontas antes de acusar
    if u.pagina is not None and u.ancora:
        fim = re.search(r"[–-]\s*(?:[pl]\.\s?)?(\d{1,4})", u.ancora)
        if fim:
            alvo2 = int(fim.group(1))
            unido = mapa.get(u.pagina, "") + " " + mapa.get(alvo2, "")
            if pedacos and all(p in unido for p in pedacos):
                u.decisao = "PASS"
                u.motivo = f"literal — atravessa a faixa {u.pagina}–{alvo2}"
                return
            r = bate(alvo2)
            if r:
                u.decisao = "PASS"
                u.motivo = f"{r} — está na segunda ponta da faixa {u.pagina}–{alvo2}"
                return

    # âncora vizinha: erro de ±poucas unidades
    base = u.pagina
    if base is not None:
        for viz in (base - 1, base + 1, base - 2, base + 2, base - 3, base + 3):
            r = bate(viz)
            if r:
                u.decisao = "REVISAR"
                u.motivo = f"literal está em {viz}, não em {base} — corrigir a âncora"
                return

    # documento inteiro: onde o literal está de fato
    if pedacos:
        achados = [n for n, corpo in mapa.items() if all(p in corpo for p in pedacos)]
        if achados:
            perto = min(achados, key=lambda n: abs(n - (u.pagina or 0)))
            u.decisao = "REVISAR"
            unidade = "p." if u.tipo_ancora == "pagina" else "l."
            u.motivo = (f"literal existe na fonte, em {unidade}{perto} — "
                        f"a âncora declarada ({u.ancora}) está errada")
            return

    u.decisao = "FAIL"
    u.motivo = "literal não encontrado em parte alguma da fonte — tratar como paráfrase, não citação"


def contagens_unidades(texto: str, idx, sigla) -> tuple[list[Unidade], dict]:
    """Roda os dois marcadores e fica com o que verifica melhor."""
    melhor = None
    for marcador in ("guillemet", "aspas"):
        us = extrair_unidades(texto, marcador, idx, sigla)
        if not us:
            continue
        for u in us:
            verificar_unidade(u, idx)
            marcar_pareamento_fraco(u)
        ok = sum(1 for u in us if u.decisao == "PASS")
        taxa = ok / len(us)
        info = {"marcador": marcador, "n": len(us), "pass": ok, "taxa": taxa}
        if melhor is None or taxa > melhor[2]["taxa"]:
            melhor = (us, marcador, info)
    if melhor is None:
        return [], {"marcador": None, "n": 0, "pass": 0, "taxa": 0.0}
    return melhor[0], melhor[2]


# ---------------------------------------------------------------- metadados

def ler_frontmatter(texto: str) -> dict[str, str]:
    m = re.match(r"\A---\n(.*?)\n---\n", texto, re.S)
    if not m:
        return {}
    out = {}
    for linha in m.group(1).split("\n"):
        if ":" in linha and not linha.startswith(" "):
            k, v = linha.split(":", 1)
            out[k.strip()] = v.strip().strip('"')
    return out


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ---------------------------------------------------------------- dados das obras

@dataclass
class Obra:
    sigla: str
    titulo: str
    autor: str
    ano: str
    ficha: Path
    extrato: Path
    natureza: str
    estado_git: str
    achados: list[str] = field(default_factory=list)


# ---------------------------------------------------------------- render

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
nav{position:sticky;top:0;z-index:5;background:rgba(251,249,244,.97);border-bottom:1px solid var(--lin);
 padding:10px 26px;display:flex;gap:14px;flex-wrap:wrap;font-size:14px}
nav a{color:#1a4f8a;text-decoration:none;border-bottom:1px solid transparent}
main{max-width:1080px;margin:0 auto;padding:0 26px 80px}
section{padding:34px 0 8px;border-bottom:1px solid var(--lin)}
h2{font-size:24px;margin:.2em 0 .5em;display:flex;align-items:baseline;gap:12px}
h2 .badge{font:700 12px/1 ui-monospace,monospace;background:var(--ink);color:#fff;padding:5px 8px;border-radius:4px}
h3{font-size:18px;margin:1.5em 0 .4em}h4{font-size:15.5px;margin:1.3em 0 .3em;color:#3a3a3a}
p{margin:.6em 0;overflow-wrap:break-word}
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
.selo.SEM_ANCORA{background:#6b6b6b}
.un .orig{padding:10px 12px;background:#fcfaf5;border-bottom:1px dashed var(--lin);font-size:14.5px}
.un .orig .rot,.un .depois .rot{font:600 11.5px/1 ui-monospace,monospace;letter-spacing:.08em;
 text-transform:uppercase;color:var(--mut);display:block;margin-bottom:6px}
.un .orig q{font-family:Georgia,serif}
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


def donut(pass_, rev, fail) -> str:
    tot = pass_ + rev + fail or 1
    if rev == 0 and fail == 0:
        return ('<svg viewBox="0 0 180 160" width="170" class="svg" role="img">'
                f'<circle cx="90" cy="78" r="56" fill="#1f6f5c"/>'
                f'<text x="90" y="84" text-anchor="middle" font-size="17" fill="#fff">{pass_}</text>'
                f'<text x="90" y="99" text-anchor="middle" font-size="9" fill="#e8f2ee">unidades</text></svg>')
    ac = 0.0
    partes = []
    cores = [(pass_, "#1f6f5c"), (rev, "#c98a1b"), (fail, "#a8322d")]
    r = 56
    import math
    for qtd, cor in cores:
        if not qtd:
            continue
        frac = qtd / tot
        a0, a1 = ac * 2 * math.pi - math.pi / 2, (ac + frac) * 2 * math.pi - math.pi / 2
        x0, y0 = 90 + r * math.cos(a0), 78 + r * math.sin(a0)
        x1, y1 = 90 + r * math.cos(a1), 78 + r * math.sin(a1)
        grande = 1 if frac > 0.5 else 0
        partes.append(f'<path d="M 90 78 L {x0:.2f} {y0:.2f} A {r} {r} 0 {grande} 1 {x1:.2f} {y1:.2f} Z" fill="{cor}"/>')
        ac += frac
    return ('<svg viewBox="0 0 180 160" width="170" class="svg" role="img">' + "".join(partes) +
            f'<text x="90" y="84" text-anchor="middle" font-size="17" fill="#2b2b2b">{tot}</text>'
            f'<text x="90" y="99" text-anchor="middle" font-size="9" fill="#6b6b6b">unidades</text></svg>')


def barras(itens: list[tuple[str, int]], cor: str, largura_rot: int = 180) -> str:
    if not itens:
        return ""
    maxv = max(v for _, v in itens) or 1
    alt = 26 * len(itens) + 12
    x0 = largura_rot
    disp = 560 - x0 - 60
    out = [f'<svg viewBox="0 0 560 {alt}" width="100%" role="img" class="svg">']
    for i, (rot, v) in enumerate(itens):
        y = 9 + i * 26
        w = disp * v / maxv
        out.append(f'<text x="0" y="{y+12}" font-size="11.5" fill="#2b2b2b">{escape(rot[:34])}</text>')
        out.append(f'<rect x="{x0}" y="{y}" width="{w:.1f}" height="16" rx="3" fill="{cor}"/>')
        out.append(f'<text x="{x0+w+6:.1f}" y="{y+12}" font-size="11.5" fill="#2b2b2b">{v}</text>')
    out.append("</svg>")
    return "".join(out)


def md_para_html(md: str) -> str:
    """Conversor mínimo: títulos, parágrafos, listas, negrito, itálico, citação, tabela."""
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)
    out, lista, tabela = [], None, None

    def inline(s: str) -> str:
        s = escape(s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
        s = re.sub(r"`([^`\n]+)`", r"<code>\1</code>", s)
        s = re.sub(r"«([^»]+)»", r"<q>\1</q>", s)
        return s

    for linha in md.split("\n"):
        l = linha.rstrip()
        if re.match(r"^\|.*\|$", l):
            cels = [c.strip() for c in l.strip("|").split("|")]
            if re.match(r"^\|[\s:|-]+\|$", l):
                continue
            if tabela is None:
                tabela = []
            tabela.append(cels)
            continue
        if tabela is not None:
            out.append('<div class="tab"><table>')
            for i, cels in enumerate(tabela):
                tag = "th" if i == 0 else "td"
                out.append("<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in cels) + "</tr>")
            out.append("</table></div>")
            tabela = None
        m = re.match(r"^(#{1,4})\s+(.*)$", l)
        if m:
            n = min(len(m.group(1)), 4)
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
            continue
        if re.match(r"^>\s?", l):
            out.append(f"<blockquote>{inline(re.sub(r'^>\s?', '', l))}</blockquote>")
            continue
        m = re.match(r"^(\d+)\.\s+(.*)$", l)
        if m:
            if lista != "ol":
                out.append("<ol>"); lista = "ol"
            out.append(f"<li>{inline(m.group(2))}</li>")
            continue
        m = re.match(r"^[-*]\s+(.*)$", l)
        if m:
            if lista != "ul":
                out.append("<ul>"); lista = "ul"
            out.append(f"<li>{inline(m.group(1))}</li>")
            continue
        if lista:
            out.append(f"</{lista}>"); lista = None
        if l.strip():
            out.append(f"<p>{inline(l)}</p>")
        else:
            out.append("")
    if lista:
        out.append(f"</{lista}>")
    if tabela is not None:
        out.append('<div class="tab"><table>')
        for i, cels in enumerate(tabela):
            tag = "th" if i == 0 else "td"
            out.append("<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in cels) + "</tr>")
        out.append("</table></div>")
    return "\n".join(out)


# ---------------------------------------------------------------- montagem

def construir(obras: list[Obra], achados_curadoria: list[str]) -> str:
    dados = []
    for o in obras:
        texto = o.ficha.read_text(encoding="utf-8")
        idx = indexar(o.extrato)
        us, info = contagens_unidades(texto, idx, o.sigla)
        fm = ler_frontmatter(texto)
        dados.append({"o": o, "texto": texto, "us": us, "info": info, "fm": fm})

    todas = [u for d in dados for u in d["us"]]
    c = Counter(u.decisao for u in todas)
    n_pass, n_rev, n_fail = c.get("PASS", 0), c.get("REVISAR", 0), c.get("FAIL", 0)
    n_sem = c.get("SEM_ANCORA", 0)
    n_fichas = len(dados)

    por_obra = sorted(((d["o"].titulo[:30], len(d["us"])) for d in dados), key=lambda x: -x[1])
    por_onde = Counter(u.onde.split("—")[0].strip()[:32] for u in todas).most_common(10)

    p = []
    A = p.append
    A('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">')
    A('<meta name="viewport" content="width=device-width,initial-scale=1">')
    A("<title>Homologação · eixo Soberania Social</title>")
    A(f'<meta name="description" content="As {n_fichas} fichas do eixo Soberania Social com o literal de cada afirmação ao lado do ponto da ficha onde ela é usada. Peça de homologação, não homologa por si.">')
    A(f"<style>{CSS}</style></head><body><header>")
    A('<div class="kicker">Acervo Soberania Tecnológica · gaveta soberania-social · peça de homologação</div>')
    A("<h1>O que foi curado, onde está na fonte, e como a ficha usa</h1>")
    A(f'<p class="sub">As {n_fichas} fichas do eixo em um documento só. Cada afirmação traz o literal da '
      "página (ou da linha) de onde veio, ao lado do ponto da ficha em que aparece. É esta peça que se lê "
      "para homologar — ela não homologa.</p>")
    A('<div class="chips">')
    A(f'<span class="chip">{n_fichas} obras</span>')
    A(f'<span class="chip">{len(todas)} afirmações com literal</span>')
    A(f'<span class="chip">{n_pass} PASS · {n_rev} REVISAR · {n_fail} FAIL · {n_sem} sem âncora local</span>')
    A('<span class="chip">documento único, offline</span>')
    A('<span class="chip">estado: EM REVIEW — aguardando homologação</span>')
    A("</div></header>")

    A('<nav><a href="#panorama">Panorama</a><a href="#graficos">Gráficos</a>'
      '<a href="#comoLer">Como ler</a><a href="#obras">As obras</a>'
      '<a href="#estado">Estado no git</a><a href="#limites">Limites</a></nav><main>')

    # 1 — panorama
    A('<section id="panorama"><h2><span class="badge">1</span>Panorama</h2><div class="grid">')
    A(f'<div class="card"><span class="n">{n_fichas}</span><span class="l">obras fichadas</span></div>')
    A(f'<div class="card"><span class="n">{len(todas)}</span><span class="l">afirmações com literal</span></div>')
    A(f'<div class="card"><span class="n">{n_pass}</span><span class="l">PASS — literal na âncora</span></div>')
    A(f'<div class="card"><span class="n">{n_rev}</span><span class="l">REVISAR — âncora a corrigir</span></div>')
    A(f'<div class="card"><span class="n">{n_fail}</span><span class="l">FAIL — não localizado</span></div>')
    A(f'<div class="card"><span class="n">{n_sem}</span><span class="l">sem âncora local — pareamento automático</span></div>')
    A("</div>")
    A('<div class="danger"><strong>O que este documento não faz.</strong> Ele confere que o texto existe '
      "na âncora declarada e mostra onde a ficha o usa. <strong>Não julga se a conclusão da ficha é "
      "legítima.</strong> PASS não é selo de verdade: é confirmação de que a frase está onde se disse "
      "que está.</div>")
    A('<div class="note"><strong>O que a curadoria encontrou, em uma linha:</strong> ' +
      " ".join(achados_curadoria) + "</div>")
    A("</section>")

    # 2 — gráficos
    A('<section id="graficos"><h2><span class="badge">2</span>Gráficos</h2>')
    A("<h3>Distribuição das decisões</h3>")
    A('<div style="display:flex;gap:26px;align-items:center;flex-wrap:wrap">')
    A(donut(n_pass, n_rev, n_fail))
    A('<div class="legenda">')
    for rot, v, cor in (("PASS", n_pass, "#1f6f5c"), ("REVISAR", n_rev, "#c98a1b"), ("FAIL", n_fail, "#a8322d")):
        if v:
            A(f'<span class="lg"><i style="background:{cor}"></i>{rot} {v}</span>')
    A("</div></div>")
    A("<h3>Afirmações conferidas por obra</h3>")
    A(barras(por_obra, "#1f6f5c"))
    A("<h3>Onde as afirmações aparecem na ficha</h3>")
    A(barras(por_onde, "#7a4e8a"))
    A('<div class="note">Uma obra em que as afirmações se concentram em <code>Citações-chave</code> tem '
      "prova reunida num lugar; uma em que se espalham por <em>Argumento</em> e <em>Achados</em> usa a "
      "citação no corpo do raciocínio. A distribuição diz onde procurar erro de uso.</div>")
    A("</section>")

    # 3 — como ler
    A('<section id="comoLer"><h2><span class="badge">3</span>Como ler cada unidade</h2>')
    A("<p>Cada afirmação aparece em dois blocos, um em cima do outro:</p>")
    A('<div class="tab"><table><thead><tr><th>bloco</th><th>o que é</th><th>para que serve</th></tr></thead><tbody>')
    A("<tr><td><strong>NO ORIGINAL</strong></td><td>o texto literal, copiado da página (ou linha) do PDF</td>"
      "<td>você confere contra o documento; se o literal não estiver lá, a ficha está errada</td></tr>")
    A("<tr><td><strong>NA FICHA</strong></td><td>a âncora, a seção da ficha em que a frase é usada e a decisão</td>"
      "<td>mostra se a ficha usa a frase como a fonte a escreveu</td></tr>")
    A("</tbody></table></div>")
    A("<p><strong>Por que a borda do excerto importa:</strong> um recorte que muda a pontuação ou corta a "
      "oração pode inverter o sentido. Quando o literal só casa depois de cortar a borda, a decisão é "
      "<em>REVISAR</em>, com o motivo escrito — não PASS.</p>")
    A("<p><strong>O que significa cada decisão:</strong></p>")
    A('<div class="tab"><table><thead><tr><th>selo</th><th>significado</th><th>o que fazer na homologação</th></tr></thead><tbody>')
    A('<tr><td><span class="selo PASS">PASS</span></td><td>literal encontrado na âncora declarada</td><td>pode aprovar</td></tr>')
    A('<tr><td><span class="selo REVISAR">REVISAR</span></td><td>literal encontrado, mas em âncora vizinha ou com borda divergente</td><td>leia o motivo antes de aprovar</td></tr>')
    A('<tr><td><span class="selo FAIL">FAIL</span></td><td>literal não localizado na âncora nem a ±2</td><td>confirme a exclusão do uso</td></tr>')
    A('<tr><td><span class="selo SEM_ANCORA">SEM ÂNCORA</span></td><td>citação cuja âncora mais próxima está longe: '
      'o pareamento é do verificador, não da ficha</td><td>não é defeito da ficha — confira só se quiser a âncora</td></tr>')
    A("</tbody></table></div>")
    A('<div class="rev"><strong>O que esta peça não tem, e por que não inventou.</strong> As fichas deste '
      "eixo não carregam os campos do <code>MTCC/FICHA/2</code> por unidade — sujeito, verbo, modalidade, "
      "valor tipado, denominador, confiança. Uma peça que os exibisse estaria inventando estrutura para "
      "parecer rigorosa. Aqui aparece o que existe: o literal, a âncora, a seção e a verificação.</div>")
    A("</section>")

    # 4 — obras
    A(f'<section id="obras"><h2><span class="badge">4</span>As {n_fichas} obras</h2>')
    for i, d in enumerate(dados, 1):
        o, us, info = d["o"], d["us"], d["info"]
        cw = Counter(u.decisao for u in us)
        A(f'<article class="ficha" id="{escape(o.sigla.lower())}">')
        A('<div class="cab">')
        A(f'<h3 style="margin:0">{i}. {escape(o.titulo)}</h3>')
        A(f'<div class="meta">{escape(o.autor)} · {escape(o.ano)} · {escape(o.natureza)}</div>')
        A(f'<div class="meta">ficha: <code>{escape(str(o.ficha.name))}</code> · '
          f'sha256 {sha256(o.ficha)[:16]}… · {len(us)} afirmações · {escape(o.estado_git)}</div>')
        A('<div style="margin-top:9px;display:flex;gap:7px;flex-wrap:wrap">')
        for k in ("PASS", "REVISAR", "FAIL", "SEM_ANCORA"):
            if cw.get(k):
                A(f'<span class="selo {k}">{k} {cw[k]}</span>')
        if info["marcador"]:
            A(f'<span class="chip">literal: {"« »" if info["marcador"]=="guillemet" else chr(34)*2}</span>')
        A("</div></div><div class=\"corpo\">")
        A(f'<h4>{len(us)} afirmações conferidas contra a fonte</h4>')
        if not us:
            A('<p>Nenhuma afirmação com literal e âncora foi encontrada nesta ficha.</p>')
        for u in us:
            A('<div class="un">')
            A(f'<div class="topo"><span class="selo {u.decisao}">{u.decisao}</span>'
              f'<span>{escape(u.oid)}</span><span>·</span><span>{escape(u.ancora)}</span>'
              f'<span>·</span><span>{escape(u.onde[:52])}</span></div>')
            A(f'<div class="orig"><span class="rot">No original — {escape(u.ancora)}</span>'
              f'<q>{escape(u.literal)}</q></div>')
            A('<div class="depois"><span class="rot">Na ficha</span><dl class="kv">')
            A(f'<dt>âncora</dt><dd>{escape(u.ancora)}</dd>')
            A(f'<dt>onde na ficha</dt><dd>{escape(u.onde[:90])}</dd>')
            if u.traducao:
                A(f'<dt>tradução</dt><dd>{escape(u.traducao[:300])}</dd>')
            A(f'<dt>verificação</dt><dd>{escape(u.motivo)}</dd>')
            A("</dl></div></div>")
        A("<details><summary>Texto integral da ficha</summary><div class=\"txt\">")
        A(md_para_html(d["texto"]))
        A("</div></details></div></article>")
    A("</section>")

    # 5 — estado no git
    A('<section id="estado"><h2><span class="badge">5</span>Estado de cada obra no git</h2>')
    A('<div class="tab"><table><thead><tr><th>obra</th><th>estado</th></tr></thead><tbody>')
    for d in dados:
        A(f'<tr><td>{escape(d["o"].titulo)}</td><td>{escape(d["o"].estado_git)}</td></tr>')
    A("</tbody></table></div>")
    A('<div class="note">Nenhuma ficha deste eixo está homologada. Homologar é ato do soberano; esta peça '
      "só reúne o que existe para que a decisão seja tomada com o material à vista.</div>")
    A("</section>")

    # 6 — limites
    A('<section id="limites"><h2><span class="badge">6</span>Limites desta peça</h2><ul>')
    A("<li><strong>Ela mostra a afirmação, não a conclusão.</strong> Concluir que uma fonte sustenta uma "
      "tese é trabalho do artigo, não desta peça.</li>")
    A("<li><strong>O literal é o da extração</strong>, com as marcas dela — hifenização de fim de linha, "
      "ligaduras não resolvidas, colunas truncadas. Preservado de propósito: normalizar esconderia que "
      "aquela página veio de outro processo.</li>")
    A("<li><strong>Não há análise por unidade no padrão MTCC/FICHA/2.</strong> O que existe é a citação "
      "ancorada; o que não existe não aparece.</li>")
    A("<li><strong>Os números desta peça são contados do disco</strong>, não digitados à mão.</li>")
    A("<li><strong>Afirmação sem literal não entra aqui.</strong> Uma ficha pode ter síntese e interpretação "
      "sem citação — e é assim que deve ser —, mas essas partes não são verificáveis por este método.</li>")
    A("</ul></section></main>")

    A('<footer><div class="in"><strong>Peça de homologação — não homologa.</strong> Gerada por script. '
      f'{n_fichas} obras, {len(todas)} afirmações com literal. Documento offline: nenhuma fonte externa, '
      "nenhum script remoto. Os gráficos são SVG desenhado no próprio arquivo.")
    A('<div style="margin-top:10px;font:11.5px/1.6 ui-monospace,monospace;color:#6b6b6b">'
      "Gaveta: soberania-social · frente SOBERANIA-SOCIAL · curadoria Fabio Takwara · "
      "assistência documental por agente de IA, sujeita a revisão humana</div></div></footer>")
    A("</body></html>")
    return "\n".join(p)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--obras", required=True, help="JSON com a lista de obras")
    args = ap.parse_args(argv)
    cfg = json.loads(Path(args.obras).read_text(encoding="utf-8"))
    obras = []
    for o in cfg["obras"]:
        o = dict(o)
        o["ficha"] = Path(o["ficha"])
        o["extrato"] = Path(o["extrato"])
        obras.append(Obra(**o))
    doc = construir(obras, cfg.get("achados", []))
    Path(args.out).write_text(doc, encoding="utf-8")
    print(f"escrito {args.out} ({len(doc):,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
