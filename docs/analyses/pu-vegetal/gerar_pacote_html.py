#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pacote único em HTML da frente PU-VEGETAL: os documentos da gaveta numa página só.

Insumo: os .md de docs/analyses/pu-vegetal (exceto index.md, que é a porta de entrada) e os dois
documentos do capítulo da mamona que moram em docs/analyses/mamona-agroenergia (capítulo e apêndice).
Saída:  docs/analyses/pu-vegetal/PACOTE_PU_VEGETAL_HTML.html — arquivo único, offline, com
        navegação lateral, busca e um bloco por documento.

O .md de cada documento é transcrição (não resumo); o conversor é
docs/analyses/bambu-tratamento/gerar_previa_tratamento.py (P.md, P.frontmatter, P.bibliografia).

Uso: python3 docs/analyses/pu-vegetal/gerar_pacote_html.py
"""
import html as H
import os
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAIZ = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / "bambu-tratamento"))
import gerar_previa_tratamento as P  # noqa: E402

SAIDA = HERE / "PACOTE_PU_VEGETAL_HTML.html"
EXCLUIR = {"index.md"}
# o capítulo da mamona e o seu apêndice moram na gaveta própria (mamona-agroenergia) desde 20/12/2026
MAMONA = HERE.parent / "mamona-agroenergia"
EXTRAS = ["CAPITULO_MAMONA_GRAXAS_COMBUSTIVEL_RICINA_20261216.md", "LEITURA_apendice-mamona.md"]

PINNED = [
    "estado-da-arte.md",
    "mapa-de-evidencias.md",
    "mapa-de-lacunas.md",
    "agenda-de-pesquisa.md",
    "MAPA_DE_REPROCESSAMENTO_PU_VEGETAL_20261216.md",
    "TESE_AUTORAL_ESPUMA_NO_COLMO_20261216.md",
    "CAPITULO_MAMONA_GRAXAS_COMBUSTIVEL_RICINA_20261216.md",
]


_ORIG_MD = P.md


def _md_seguro(md_txt, refs):
    """Cerca de código e linha que não abre bloco: sem isso P.md entra em laço infinito."""
    if "```" in md_txt:
        partes = md_txt.split("```")
        out = []
        for k, parte in enumerate(partes):
            if k % 2 == 0:
                out.append(_md_seguro(parte, refs) if parte.strip() else "")
            else:
                linhas = parte.split("\n", 1)
                corpo = linhas[1] if len(linhas) > 1 else ""
                out.append("<pre><code>" + H.escape(corpo.strip("\n")) + "</code></pre>")
        return "\n".join(out)
    # linha solta que não casa com nenhum bloco (ex.: começa com ``` ou \\)
    return _ORIG_MD(md_txt, refs)


def _links_md(h, docs_slugs):
    """[texto](alvo.md) que o conversor não trata -> âncora do bloco correspondente no pacote."""
    def rep(m):
        rot, alvo = m.group(1), m.group(2)
        base = os.path.basename(alvo.split("#")[0])
        sl = slug_texto(Path(base).stem) if base.endswith(".md") else None
        if sl and sl in docs_slugs:
            return f'<a href="#doc-{sl}">{rot}</a>'
        if alvo.startswith("http"):
            return f'<a href="{alvo}">{rot}</a>'
        return rot
    return re.sub(r"\[([^\]\n]+)\]\(([^)\s]+)\)", rep, h)


_MATH = {
    r"\mu": "µ", r"\alpha": "α", r"\beta": "β", r"\gamma": "γ", r"\Delta": "Δ",
}


def _matematica(h):
    """$...$ simples das fichas herdadas: converte para texto legível (µ, subscrito, negrito)."""
    def conv(m):
        s = m.group(1)
        s = s.replace("\\mu", "µ").replace("\\", "")
        s = re.sub(r"CaCO_3", "CaCO₃", s)
        s = re.sub(r"\bm\^2\b", "m²", s)
        s = re.sub(r"\b([A-Za-z])\\?_(\d)", r"\1<sub>\2</sub>", s)
        return s
    return re.sub(r"\$([^$\n]{1,120})\$", conv, h)


def slug_texto(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()[:70] or "doc"


def ordem(nomes):
    nomes = [n for n in nomes if n not in EXCLUIR]
    falta = [p for p in PINNED if p in nomes]
    resto = sorted(n for n in nomes if n not in PINNED)
    return falta + resto


def render(nome, bruto):
    fm, corpo = P.frontmatter(bruto)
    refs = P.bibliografia(corpo)
    titulo = (fm.get("titulo") or "").strip().strip('"')
    if not titulo or titulo == nome:
        m = re.search(r"^#\s+(.+)$", bruto, flags=re.M)
        titulo = m.group(1).strip() if m else nome
    corpo = re.sub(r"^#\s+.*\n", "", corpo, count=1, flags=re.M)
    h = _md_seguro(corpo, refs)
    h = _matematica(h)
    # links relativos para .md -> âncora do bloco correspondente no próprio pacote
    def relink(m):
        alvo = m.group(2)
        base = os.path.basename(alvo)
        if base.endswith(".md"):
            return f'href="#doc-{slug_texto(Path(base).stem)}"'
        return f'href="{alvo}"'
    h = re.sub(r'href="([^"]*?)\.md"', lambda m: f'href="#doc-{slug_texto(Path(m.group(1)).stem)}"', h)
    h = re.sub(r"<table>", '<div class="tw"><table>', h)
    h = re.sub(r"</table>", "</table></div>", h)
    return {
        "arquivo": nome,
        "titulo": titulo,
        "tipo": fm.get("tipo_documental", ""),
        "estado": fm.get("estado_documental", ""),
        "ancora": "doc-" + slug_texto(Path(nome).stem),
        "html": h,
        "texto": re.sub(r"<[^>]+>", " ", h),
    }


CSS = """
:root{--fg:#1b1b1b;--mut:#5d5d5d;--bg:#fbfaf7;--card:#fff;--line:#e0dcd2;--ac:#2f5d3a;--ac2:#8a5a2b}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.62 Georgia,"Iowan Old Style",serif}
.wrap{display:grid;grid-template-columns:300px minmax(0,1fr);gap:0;max-width:1400px;margin:0 auto}
nav{position:sticky;top:0;height:100vh;overflow:auto;border-right:1px solid var(--line);background:var(--card);padding:18px 14px 40px}
nav h2{font:700 .72rem/1.3 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--mut);margin:0 0 10px}
nav input{width:100%;padding:7px 9px;border:1px solid var(--line);border-radius:6px;font:inherit;font-size:.82rem;margin:0 0 12px;background:#fff}
nav a{display:block;color:var(--fg);text-decoration:none;font:.82rem/1.32 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;padding:5px 6px;border-radius:5px}
nav a:hover{background:#f1efe9}
nav a .k{display:block;color:var(--mut);font-size:.68rem;letter-spacing:.02em}
nav a.fila{border-left:3px solid var(--ac2);padding-left:8px}
main{padding:26px 34px 80px;min-width:0}
h1{font-size:1.9rem;line-height:1.2;margin:0 0 6px}
.sub{color:var(--mut);font-size:.95rem;margin:0 0 26px}
.doc{border-top:2px solid var(--line);padding-top:22px;margin-top:34px;scroll-margin-top:10px}
.doc>.meta{font:.72rem/1.4 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:var(--mut);letter-spacing:.04em;text-transform:uppercase;margin:0 0 4px}
.doc h2{font-size:1.32rem;line-height:1.25;margin:0 0 14px;color:var(--ac)}
.doc h3{font-size:1.06rem;margin:1.6em 0 .4em}
.doc h4{font-size:.98rem;margin:1.3em 0 .3em}
p{margin:0 0 1em}
ul,ol{margin:0 0 1em;padding-left:1.3em}
li{margin:.28em 0}
table{width:100%;border-collapse:collapse;margin:1em 0 1.4em;font:.82rem/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
th{background:#f1efe9;text-align:left;font-weight:600;border-bottom:2px solid var(--line);padding:7px 9px}
td{border-bottom:1px solid var(--line);padding:7px 9px;vertical-align:top}
tr:nth-child(even) td{background:#fdfcf9}
.tw{overflow-x:auto}
code{background:#f1efe9;padding:1px 5px;border-radius:3px;font:.86em ui-monospace,Menlo,monospace}
pre{background:#f6f4ef;border:1px solid var(--line);border-radius:6px;padding:12px;overflow-x:auto;font:.8rem/1.5 ui-monospace,Menlo,monospace}
blockquote{margin:1em 0;padding:.1em 0 .1em 1em;border-left:3px solid var(--line);color:var(--mut)}
hr{border:0;border-top:1px solid var(--line);margin:2em 0}
.cit{color:var(--mut)}
footer{border-top:1px solid var(--line);margin-top:40px;padding:18px 0 0;color:var(--mut);font:.8rem/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
#barra{position:fixed;top:0;left:0;height:3px;background:var(--ac);width:0;z-index:9}
@media(max-width:920px){
 .wrap{display:block}
 nav{position:static;height:auto;border-right:0;border-bottom:1px solid var(--line)}
 main{padding:20px 16px 60px}
}
@media print{nav,#barra{display:none}.wrap{display:block}main{padding:0}}
"""


def fonte(n):
    """De onde sai o .md: da gaveta ou do capítulo da mamona (mamona-agroenergia)."""
    return (MAMONA / n) if n in EXTRAS else (HERE / n)


def montar():
    nomes = [f for f in os.listdir(HERE) if f.endswith(".md")]
    nomes += [f for f in EXTRAS if (MAMONA / f).exists() and f not in nomes]
    nomes = ordem(nomes)
    docs_slugs = {slug_texto(Path(n).stem) for n in nomes}
    docs = []
    for n in nomes:
        bruto = fonte(n).read_text(encoding="utf-8")
        d = render(n, bruto)
        d["html"] = _links_md(d["html"], docs_slugs)
        docs.append(d)

    nav = "\n".join(
        f'<a class="{"fila" if d["arquivo"] in PINNED else ""}" href="#{d["ancora"]}">'
        f'{H.escape(d["titulo"])}<span class="k">{H.escape(d["tipo"] or "documento")}</span></a>'
        for d in docs
    )
    blocos = "\n".join(
        f'<section class="doc" id="{d["ancora"]}">'
        f'<p class="meta">{H.escape(d["tipo"] or "documento")} · {H.escape(d["estado"] or "")}</p>'
        f'<h2>{H.escape(d["titulo"])}</h2>{d["html"]}</section>'
        for d in docs
    )
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Poliuretano vegetal — o conjunto documental</title>
<meta name="author" content="Fabio F. Resck">
<style>{CSS}
</style></head><body>
<div id="barra"></div>
<div class="wrap">
<nav aria-label="Índice do pacote">
<h2>Documentos</h2>
<input id="busca" type="search" placeholder="filtrar por título ou tipo" aria-label="Filtrar">
{nav}
</nav>
<main>
<h1>Poliuretano vegetal</h1>
<p class="sub">O conjunto documental da frente: síntese, mapas, agenda, o capítulo da mamona e as fichas de cada fonte. {len(docs)} documentos, transcritos na íntegra.</p>
{blocos}
<footer><p>Fabio F. Resck · 16 de dezembro de 2026</p></footer>
</main></div>
<script>
(function(){{
  var b=document.getElementById('barra');
  function passo(){{var h=document.documentElement;var p=h.scrollTop/(h.scrollHeight-h.clientHeight||1);b.style.width=(p*100)+'%';}}
  addEventListener('scroll',passo,{{passive:true}});addEventListener('resize',passo);passo();
  var q=document.getElementById('busca');
  q.addEventListener('input',function(){{
    var v=q.value.toLowerCase();
    document.querySelectorAll('nav a').forEach(function(a){{
      var ok=a.textContent.toLowerCase().indexOf(v)>=0;
      a.style.display=ok?'block':'none';
    }});
  }});
}})();
</script>
</body></html>"""
    SAIDA.write_text(doc, encoding="utf-8")
    return doc, docs


def validar(doc, docs):
    falhas = []

    def chk(nome, ok, det=""):
        print(f" {nome:<34} {'OK ' if ok else 'FALHA'} {det}")
        if not ok:
            falhas.append(nome)

    # arquivo único = nenhum recurso carregado de fora (script/img/css); link de citação (DOI) é conteúdo
    carrega = re.findall(r'<(?:script|img|iframe|link)[^>]+(?:src|href)\s*=\s*["\'](?:https?:)?//', doc)
    chk("1. arquivo único (sem recurso externo)", not carrega, str(len(carrega)))
    ids = re.findall(r'<a class="fila?" href="#([^"]+)"', doc)
    quebrados = [i for i in ids if f'id="{i}"' not in doc]
    chk("2. índice -> âncoras", bool(ids) and not quebrados, f"{len(ids)} links, {len(quebrados)} quebrados")
    # `**` dentro de <code> é path/glob, não negrito perdido
    limpo = re.sub(r"<code>.*?</code>", "", doc, flags=re.S)
    chk("3. markdown cru", "**" not in limpo and re.search(r"<p>#", limpo) is None, str(limpo.count("**")))
    chk("4. sem caminho absoluto", "/Users/" not in doc and "file://" not in doc)
    chk("5. tabelas fechadas", doc.count("<table>") == doc.count("</table>"))
    # htmlparser
    from html.parser import HTMLParser
    VOID = {"meta", "br", "hr", "img", "link", "input", "source", "col", "area", "base", "embed", "param", "track", "wbr"}

    class V(HTMLParser):
        def __init__(s):
            super().__init__()
            s.p, s.e = [], []
        def handle_starttag(s, t, a):
            if t not in VOID:
                s.p.append(t)
        def handle_endtag(s, t):
            if t in VOID:
                return
            if s.p and s.p[-1] == t:
                s.p.pop()
            else:
                s.e.append(t)

    v = V()
    v.feed(doc)
    chk("6. estrutura HTML", not (v.e or v.p), f"fecha-errado={len(v.e)} abertas={len(v.p)}")
    secoes = re.findall(r'<section class="doc" id="', doc)
    chk("7. um bloco por documento", len(secoes) == len(docs), f"{len(secoes)}/{len(docs)}")
    # texto de cada bloco
    vazios = [d["arquivo"] for d in docs if len(re.sub(r"<[^>]+>", "", d["html"]).strip()) < 200]
    chk("8. bloco com texto", not vazios, str(vazios[:3]))
    # travessão: o corpus herdado das fichas ainda tem; mede e informa, não reprova
    print(f" {'9. travessões (informativo)':<34} {'--':<4} {doc.count('—')}")
    print(f"\n  documentos: {len(docs)} | bytes: {len(doc.encode()):,} | saída: {SAIDA}")
    print(f"\nRESULTADO: {'TODOS OS CHECKS VERDES' if not falhas else 'VERMELHO em ' + ', '.join(falhas)}")
    return falhas


if __name__ == "__main__":
    doc, docs = montar()
    sys.exit(0 if not validar(doc, docs) else 1)
