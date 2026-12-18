#!/usr/bin/env python3
"""Gera a pagina de leitura do estado da arte da gaveta reforma-agraria-agrofloresta.

Molde: tres partes (prosa, glossario, bibliografia ABNT), barra lateral de navegacao,
tipografia serif de leitura. Sem dependencia externa, sem script no HTML, sem imagem
remota. Raiz por `git rev-parse --show-toplevel` — nunca embute commit.
"""
import hashlib
import html as _html
import pathlib
import re
import subprocess

RAIZ = pathlib.Path(subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], text=True).strip())
import sys as _sys
_SRC_PADRAO = "docs/analyses/reforma-agraria-agrofloresta/estado-da-arte.md"
_OUT_PADRAO = "docs/analyses/reforma-agraria-agrofloresta/estado-da-arte.html"
_SRC_ARG = _sys.argv[1] if len(_sys.argv) > 1 else _SRC_PADRAO
_OUT_ARG = _sys.argv[2] if len(_sys.argv) > 2 else _OUT_PADRAO
SRC = RAIZ / _SRC_ARG
OUT = RAIZ / _OUT_ARG
EDICAO_DE_LEITURA = True

CSS = """
:root { --tinta:#1a1a1a; --papel:#fbfaf7; --suave:#6b6b6b; --linha:#dcd8cf; --destaque:#4a5d4e; }
* { box-sizing:border-box; }
html { scroll-behavior:smooth; }
body { margin:0; background:var(--papel); color:var(--tinta);
  font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;
  font-size:18px; line-height:1.68; }
.wrap { display:grid; grid-template-columns:270px minmax(0,1fr); gap:0; max-width:1240px; margin:0 auto; }
nav { position:sticky; top:0; align-self:start; max-height:100vh; overflow:auto;
  padding:32px 20px 40px 24px; border-right:1px solid var(--linha);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:13px; }
nav h4 { margin:0 0 10px; font-size:11px; letter-spacing:.12em; text-transform:uppercase; color:var(--suave); }
nav a { display:block; color:var(--tinta); text-decoration:none; padding:3px 0 3px 8px;
  border-left:2px solid transparent; }
nav a:hover { border-left-color:var(--destaque); color:var(--destaque); }
nav a.lvl1 { font-weight:600; margin-top:14px; }
nav a.lvl2 { color:var(--suave); font-size:12.5px; }
main { padding:56px 64px 120px; max-width:760px; }
h1 { font-size:2.05rem; line-height:1.2; margin:0 0 .5rem; letter-spacing:-.01em; }
h1 + h1 { margin-top:3.4rem; padding-top:2.2rem; border-top:2px solid var(--linha); }
h2 { font-size:1.32rem; margin:2.6rem 0 .7rem; line-height:1.3; }
h3 { font-size:1.08rem; margin:1.9rem 0 .5rem; color:#333; }
p { margin:0 0 1.05rem; text-align:justify; hyphens:auto; }
blockquote { margin:1.4rem 0; padding:14px 18px; background:#f3efe6; border-left:3px solid var(--destaque);
  font-size:.95rem; }
blockquote p:last-child { margin-bottom:0; }
table { width:100%; border-collapse:collapse; margin:1.4rem 0; font-size:.87rem;
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; }
th, td { text-align:left; padding:8px 10px; border-bottom:1px solid var(--linha); vertical-align:top; }
th { background:#f2eee5; font-weight:600; }
strong { color:#000; }
code { font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:.86em;
  background:#f0ece2; padding:1px 5px; border-radius:3px; }
ol, ul { margin:0 0 1.05rem; padding-left:1.4rem; }
li { margin-bottom:.45rem; }
hr { border:0; border-top:1px solid var(--linha); margin:3rem 0; }
a { color:var(--destaque); }
footer { margin-top:4rem; padding-top:1.4rem; border-top:1px solid var(--linha);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:11.5px; color:var(--suave); }
footer code { font-size:11px; }
@media (max-width:900px) { .wrap { grid-template-columns:1fr; } nav { display:none; } main { padding:32px 22px 80px; } }
@media print { nav { display:none; } .wrap { display:block; } main { max-width:none; padding:0; }
  body { font-size:11pt; background:#fff; } h1 + h1 { page-break-before:always; } }
"""


def esc(s):
    return _html.escape(s, quote=False)


def inline(s):
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    return s


def slug(s):
    s = re.sub(r"[^\w\s-]", "", s.lower())
    return re.sub(r"[\s_]+", "-", s).strip("-")


def converte(md):
    """Converte o subconjunto de markdown usado no texto. Devolve (html, indice)."""
    linhas = md.split("\n")
    out, indice = [], []
    i = 0
    while i < len(linhas):
        ln = linhas[i]
        if not ln.strip():
            i += 1
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", ln)
        if m:
            n, txt = len(m.group(1)), m.group(2).strip()
            sid = slug(txt)
            if n == 1:
                out.append(f'<h1 id="{sid}">{inline(txt)}</h1>')
                indice.append((1, sid, txt))
            elif n == 2:
                out.append(f'<h2 id="{sid}">{inline(txt)}</h2>')
                indice.append((2, sid, txt))
            else:
                out.append(f"<h3>{inline(txt)}</h3>")
            i += 1
            continue
        if ln.startswith(">"):
            buf = []
            while i < len(linhas) and (linhas[i].startswith(">") or
                                       (linhas[i].strip() and buf and not linhas[i].startswith("#"))):
                buf.append(re.sub(r"^>\s?", "", linhas[i]).strip())
                i += 1
                if i < len(linhas) and not linhas[i].startswith(">") and not linhas[i].strip():
                    break
            paras, atual = [], []
            for b in buf:
                if b:
                    atual.append(b)
                elif atual:
                    paras.append(" ".join(atual)); atual = []
            if atual:
                paras.append(" ".join(atual))
            out.append("<blockquote>" + "".join(f"<p>{inline(p)}</p>" for p in paras) + "</blockquote>")
            continue
        if re.match(r"^\s*\d+\.\s+", ln):
            buf = []
            while i < len(linhas) and re.match(r"^\s*\d+\.\s+", linhas[i]):
                buf.append(re.sub(r"^\s*\d+\.\s+", "", linhas[i]))
                i += 1
            out.append("<ol>" + "".join(f"<li>{inline(b)}</li>" for b in buf) + "</ol>")
            continue
        if re.match(r"^\s*[-*]\s+", ln):
            buf = []
            while i < len(linhas) and re.match(r"^\s*[-*]\s+", linhas[i]):
                buf.append(re.sub(r"^\s*[-*]\s+", "", linhas[i]))
                i += 1
                while i < len(linhas) and re.match(r"^\s{2,}\S", linhas[i]) and not re.match(r"^\s*[-*]\s", linhas[i]):
                    buf[-1] += " " + linhas[i].strip()
                    i += 1
            out.append("<ul>" + "".join(f"<li>{inline(b)}</li>" for b in buf) + "</ul>")
            continue
        if ln.strip() in ("---", "***"):
            out.append("<hr>")
            i += 1
            continue
        buf = [ln.strip()]
        i += 1
        while i < len(linhas) and linhas[i].strip() and not re.match(r"^(#{1,3}\s|>|\s*[-*]\s|\s*\d+\.\s)", linhas[i]):
            buf.append(linhas[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(buf))}</p>")
    return "\n".join(out), indice


texto = SRC.read_text(encoding="utf-8")
fm_txt = texto.split("---")[1] if texto.startswith("---") else ""
fm = {}
for _k, _v in re.findall(r"^(\w+):\s*(.+)$", fm_txt, re.M):
    _v = _v.strip()
    if len(_v) > 1 and _v[0] == _v[-1] and _v[0] in "\"'":
        _v = _v[1:-1]
    fm[_k] = _v

corpo_md = re.sub(r"^---\n.*?\n---\n", "", texto, flags=re.S).strip()
titulo = fm.get("titulo", "Estado da arte")
# o primeiro h1 do corpo e o titulo; a capa o renderiza, entao sai do corpo
corpo_md = re.sub(r"^#\s+.*?\n", "", corpo_md, count=1).lstrip()

corpo, indice = converte(corpo_md)

nav = "".join(f'<a class="lvl{n}" href="#{sid}">{esc(txt)}</a>' for n, sid, txt in indice)

sha = hashlib.sha256(texto.encode()).hexdigest()
# DUAS contagens, as duas impressas. O parecer externo de 2026-12-04 comparou a contagem
# do HTML com `split()` cru do markdown e concluiu que o HTML estava velho. Nao estava:
# contava metodo diferente. Numero sem metodo declarado e numero que nao se pode conferir.
palavras = len(re.sub(r"`[^`]+`", "", corpo_md).split())      # sem ancoras
palavras_cru = len(corpo_md.split())                           # split cru, com ancoras
n_anc = (
    len(re.findall(r"`[a-z0-9\-]+`\s*\([^)]*p\.", texto))
    # a edicao de leitura cita por autor e ano, nao por chave de ficha; contar so a forma
    # antiga fazia o rodape anunciar "0 referencias" num texto com cento e dez.
    + len(re.findall(r"\([A-ZÁÉÍÓÚÂÊÔÃÕÇ][^()]{1,60}?,\s*\d{4},\s*(?:[^()]{0,40}?,\s*)?p+\s*\.?\s*\d", texto))
)
n_fichas = fm.get("fichas_no_corpus", "54")
n_lidas = fm.get("fichas_lidas_por_pagina", "53")
n_bloq = fm.get("fichas_com_leitura_bloqueada", "1")
n_obras = fm.get("obras_citadas", "44")
data_revisao = fm.get("data_revisao", "")

_RODAPE_LEITURA = (
    f"{n_anc} referencias de obra e pagina em {n_obras} obras citadas; {n_fichas} fichas R4 no corpus, {n_lidas} com leitura conferida por pagina e {n_bloq} com leitura bloqueada declarada. Producao assistida por inteligencia artificial.\n"
    "Cada numero deste texto vem com a pagina de onde saiu, conferida contra o arquivo custodiado.\n"
    "Onde a fonte nao foi lida na integra, o texto diz; onde o corpus nao mede, o texto nomeia a ausencia. PASS nao e homologacao."
)
rodape = _RODAPE_LEITURA


HTML = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="author" content="Fabio Takwara">
<meta name="description" content="Estado da arte em prosa da gaveta reforma-agraria-agrofloresta: {palavras} palavras, {n_obras} obras citadas, {n_fichas} fichas R4 e bibliografia ABNT.">
<meta property="og:title" content="{esc(titulo)}">
<meta property="og:description" content="Estado da arte da reforma agraria, agroecologia e sistemas agroflorestais: o que 53 leituras medem e o que ainda nao medem.">
<meta property="og:type" content="article">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<nav><h4>Neste documento</h4>
{nav}
</nav>
<main>
<h1 id="capa">{inline(titulo)}</h1>
{corpo}
<footer>
<p><strong>Fabio Takwara</strong> · Acervo Soberania Tecnologica · gaveta reforma-agraria-agrofloresta · {esc(data_revisao)}</p>
<p><strong>{palavras}</strong> palavras (corpo sem frontmatter e sem o titulo H1, ancoras removidas) · <strong>{palavras_cru}</strong> palavras em contagem crua por espaco sobre o mesmo corpo, ancoras incluidas. Documento derivado por script de
<code>{_SRC_ARG}</code>.
sha256 do fonte: <code>{sha}</code></p>
<p>{rodape}</p>
</footer>
</main>
</div>
</body>
</html>
"""

OUT.write_text(HTML, encoding="utf-8")
print(f"OUT={OUT}")
print(f"BYTES={len(HTML.encode())}")
print(f"SHA_FONTE={sha}")
print(f"SHA_HTML={hashlib.sha256(HTML.encode()).hexdigest()}")
print(f"PALAVRAS={palavras}")
print(f"ANCORAS={n_anc}")
print(f"FICHAS={n_fichas} LIDAS={n_lidas} BLOQUEADA={n_bloq} OBRAS={n_obras}")
print(f"H1={corpo.count('<h1')+1} H2={corpo.count('<h2')} H3={corpo.count('<h3')}")
print(f"NAV={len(indice)} BLOCKQUOTE={corpo.count('<blockquote>')} TABELAS={corpo.count('<table>')}")
print(f"SCRIPTS={HTML.count('<script')} IMG_REMOTA={HTML.count('http://')+HTML.count('https://')}")
