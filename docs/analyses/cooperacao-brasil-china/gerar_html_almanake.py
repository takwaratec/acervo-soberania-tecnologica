#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera a leitura HTML do estado da arte em prosa da gaveta cooperacao-brasil-china
no protocolo do Almanake (E1-E8): leitura de revisao antes da auditoria externa Sol.

Derivado do .md versionado; nunca editado a mao. Se o .md mudar, rode de novo: o
rodape traz o sha256 do fonte.

Uso:
    python3 docs/analyses/cooperacao-brasil-china/gerar_html_almanake.py [SRC] [OUT]
    SRC = docs/analyses/cooperacao-brasil-china/estado-da-arte-em-prosa.md
    OUT = docs/analyses/cooperacao-brasil-china/estado-da-arte-em-prosa-ALMANAKE.html
"""
from __future__ import annotations

import hashlib
import html as H
import pathlib
import re
import subprocess
import sys
import unicodedata

SRC = "docs/analyses/cooperacao-brasil-china/estado-da-arte-em-prosa.md"
OUT = "docs/analyses/cooperacao-brasil-china/estado-da-arte-em-prosa-ALMANAKE.html"

CSS = """
:root{--tinta:#1a1a1a;--papel:#fbfaf7;--suave:#6b6b6b;--linha:#dcd8cf;--destaque:#4a5d4e;}
*{box-sizing:border-box;}
html{scroll-behavior:smooth;}
body{margin:0;background:var(--papel);color:var(--tinta);font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;font-size:18px;line-height:1.68;}
#barra{position:fixed;top:0;left:0;height:3px;background:var(--destaque);width:0;z-index:9;}
.wrap{display:grid;grid-template-columns:270px minmax(0,1fr);gap:0;max-width:1240px;margin:0 auto;min-width:0;}
nav{position:sticky;top:0;align-self:start;max-height:100vh;overflow:auto;padding:32px 20px 40px 24px;border-right:1px solid var(--linha);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:13px;}
nav h4{margin:0 0 10px;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--suave);}
nav a{display:block;color:var(--tinta);text-decoration:none;padding:3px 0 3px 8px;border-left:2px solid transparent;}
nav a:hover{border-left-color:var(--destaque);color:var(--destaque);}
nav a.lvl1{font-weight:600;margin-top:14px;}
main{padding:56px 64px 120px;max-width:760px;min-width:0;}
h1{font-size:2.05rem;line-height:1.2;margin:0 0 .5rem;letter-spacing:-.01em;}
h1 + h1{margin-top:3.4rem;padding-top:2.2rem;border-top:2px solid var(--linha);}
h2{font-size:1.32rem;margin:2.6rem 0 .7rem;line-height:1.3;}
h3{font-size:1.08rem;margin:1.9rem 0 .5rem;color:#333;}
p{margin:0 0 1.05rem;text-align:justify;hyphens:auto;overflow-wrap:break-word;}
li,blockquote{overflow-wrap:break-word;}
blockquote{margin:1.4rem 0;padding:14px 18px;background:#f3efe6;border-left:3px solid var(--destaque);font-size:.95rem;}
blockquote p:last-child{margin-bottom:0;}
strong{color:#000;}
code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.86em;background:#f0ece2;padding:1px 5px;border-radius:3px;}
ol,ul{margin:0 0 1.05rem;padding-left:1.4rem;}
li{margin-bottom:.45rem;}
hr{border:0;border-top:1px solid var(--linha);margin:3rem 0;}
a{color:var(--destaque);}
.lead{font-size:1.04rem;color:#333;}
.cit{color:var(--suave);}
.chips{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--suave);margin:0 0 2.2rem;padding-bottom:1rem;border-bottom:1px solid var(--linha);white-space:normal;}
.chips span{display:inline-block;margin-right:14px;}
.chips .alerta{color:#8a3d1e;font-weight:700;}
.nota{background:#fff;border-left:3px solid var(--destaque);padding:12px 16px;margin:0 0 1.6rem;font-size:.95rem;}
.fontes{column-span:all;margin-top:40px;border-top:3px double var(--tinta);padding-top:18px;}
.fontes h2{font-size:1.05rem;letter-spacing:.08em;text-transform:uppercase;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;}
.fontes ol{padding-left:1.3em;font-size:.9rem;color:#333;}
.fontes li{margin:0 0 .55rem;}
.fim{text-align:center;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:var(--suave);margin:36px 0 0;}
footer{margin-top:4rem;padding-top:1.4rem;border-top:1px solid var(--linha);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:11.5px;color:var(--suave);}
footer code{font-size:11px;}
@media(max-width:900px){.wrap{grid-template-columns:minmax(0,1fr);}nav{display:none;}main{padding:32px 22px 80px;}body{font-size:17.5px;}#barra{height:2px;}}
@media print{nav{display:none;}.wrap{display:block;}main{max-width:none;padding:0;}body{font-size:11pt;background:#fff;}h1 + h1{page-break-before:always;}}
"""


def raiz() -> pathlib.Path:
    aqui = pathlib.Path(__file__).resolve().parent
    return aqui.parents[2]


def sem_acento(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c))


def slug(s: str) -> str:
    s = sem_acento(s).lower()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"\s+", "-", s.strip())
    return re.sub(r"-+", "-", s)[:80]


def inline(s: str) -> str:
    s = H.escape(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\*\w])\*([^\*\n]+?)\*(?![\*\w])", r"<em>\1</em>", s)
    return s


def parse_front(md: str) -> tuple[dict, str]:
    m = re.match(r"^---\n(.*?)\n---\n", md, flags=re.S)
    if not m:
        return {}, md
    fm: dict = {}
    for line in m.group(1).split("\n"):
        mm = re.match(r'^([a-z_]+):\s*"?(.*?)"?\s*$', line)
        if mm:
            fm[mm.group(1)] = mm.group(2)
    return fm, md[m.end():]


def render_body(corpo: str) -> tuple[str, list]:
    """Converte o corpo markdown (h2, blockquote, listas numeradas, paragrafos)."""
    linhas = corpo.split("\n")
    out: list[str] = []
    nav: list = []
    i = 0
    n = len(linhas)
    sec_atual = 0
    lead_usado = False
    while i < n:
        s = linhas[i].strip()
        if not s:
            i += 1
            continue
        if s.startswith("# "):
            # titulo ja renderizado no cabecalho (h1#abertura): nao duplicar
            i += 1
            continue
        if s.startswith("## "):
            titulo = s[3:].strip()
            if sem_acento(titulo).lower().startswith("referencias"):
                sid = "referencias"
                sec_atual += 1
                out.append(f'<h2 id="{sid}" class="secao">{inline(titulo)}</h2>')
                nav.append((1, sid, titulo))
                i += 1
                # lista numerada
                itens = []
                while i < n and not linhas[i].strip().startswith("## "):
                    if linhas[i].strip():
                        itens.append(linhas[i].strip())
                    i += 1
                out.append('<div class="fontes"><ol>')
                for it in itens:
                    t = re.sub(r"^\d+\.\s*", "", it)
                    out.append(f"<li>{inline(t)}</li>")
                out.append("</ol></div>")
                continue
            sid = slug(titulo)
            sec_atual += 1
            n_sec = sec_atual
            out.append(f'<h1 id="{sid}">Parte {n_sec} — {inline(titulo)}</h1>')
            nav.append((1, sid, f"Parte {n_sec} — {titulo}"))
            i += 1
            continue
        if s.startswith(">"):
            buf = []
            while i < n and linhas[i].strip().startswith(">"):
                buf.append(linhas[i].strip().lstrip(">").strip())
                i += 1
            texto = " ".join(x for x in buf if x)
            texto = re.sub(r"^\*\*Nota de leitura\.\*\*\s*", "", texto)
            out.append(f'<div class="nota"><p><strong>Nota de leitura.</strong> {inline(texto)}</p></div>')
            continue
        # paragrafo (linhas consecutivas)
        buf = [s]
        i += 1
        while i < n and linhas[i].strip() and not linhas[i].strip().startswith(("#", ">")):
            buf.append(linhas[i].strip())
            i += 1
        par = " ".join(buf)
        classe = ' class="lead"' if (not lead_usado and len(par) >= 120) else ""
        if classe:
            lead_usado = True
        out.append(f"<p{classe}>{inline(par)}</p>")
    return "\n".join(out), nav


def main() -> int:
    raiz_repo = raiz()
    src = raiz_repo / SRC
    out = raiz_repo / OUT

    md = src.read_text(encoding="utf-8")
    fm, corpo = parse_front(md)
    sha = hashlib.sha256(src.read_bytes()).hexdigest()
    palavras = len(corpo.split())
    titulo = fm.get("titulo", src.stem)
    gaveta = fm.get("gaveta", "")
    estado = fm.get("estado_documental", "")
    revisao = fm.get("data_revisao", "")
    versao = fm.get("versao", "")
    obras = fm.get("obras_citadas", fm.get("referencias", ""))

    html_body, nav = render_body(corpo)
    # tira a prosa do md depois do h2 de referencias -> já incorporado no bloco .fontes
    nav_html = "\n".join(
        f'<a class="lvl1" href="#{sid}">{H.escape(titulo_nav)}</a>' for _, sid, titulo_nav in nav
    )

    pagina = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{H.escape(titulo)} — leitura — Almanakê Takwara</title>
<meta name="description" content="{H.escape(titulo)} · gaveta {H.escape(gaveta)} · {palavras} palavras, {H.escape(str(obras))} obras em ABNT NBR 6023. Leitura para revisão antes da auditoria externa.">
<style>{CSS}</style>
</head>
<body>
<div id="barra"></div>
<div class="wrap">
<nav aria-label="Índice do documento">
<h4>Neste documento</h4>
{nav_html}
</nav>
<main>
<h1 id="abertura">{inline(titulo)}</h1>
<div class="chips"><span class="alerta">Em revisão documental · não homologado</span><span>versão {H.escape(str(versao))}</span><span>{H.escape(str(obras))} obras</span><span>{palavras} palavras</span><span>revisão de {H.escape(revisao)}</span></div>
{html_body}
<p class="fim">Fim da peça</p>
<footer>
<p><strong>Fabio Takwara</strong> · Acervo Soberania Tecnológica · gaveta {H.escape(gaveta)} · {inline(titulo)}</p>
<p>{palavras} palavras · estado documental: {H.escape(estado)} · documento derivado por script de <code>{SRC}</code>.
sha256 do fonte: <code>{sha}</code></p>
<p>Produção assistida por inteligência artificial. Cada afirmação numérica foi ancorada em ficha e página, e a âncora foi testada contra o PDF por script. PASS não é homologação.</p>
</footer>
</main>
</div>
<script>
(function () {{
  var b = document.getElementById('barra');
  function passo() {{
    var h = document.documentElement;
    var p = h.scrollTop / (h.scrollHeight - h.clientHeight || 1);
    b.style.width = (p * 100) + '%';
  }}
  addEventListener('scroll', passo, {{passive:true}});
  addEventListener('resize', passo);
  passo();
}})();
</script>
</body>
</html>
"""
    out.write_text(pagina, encoding="utf-8")
    print(f"{out}\n{palavras} palavras · {len(nav)} seções · sha256 fonte {sha[:16]}… · bytes {len(pagina)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
