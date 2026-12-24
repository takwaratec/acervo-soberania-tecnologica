#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera docs/analyses/bambu-estrutural/estado-da-arte.html a partir de estado-da-arte.md.

Peça de leitura autossuficiente (sem recurso externo): uma única folha, CSS embutido,
sem script. Layout P&B de leitura; barra de navegação em linha única, rolável no celular.
Uso:
    python3 docs/analyses/bambu-estrutural/gerar_estado_da_arte.py
    python3 .../gerar_estado_da_arte.py <md> <html>
Procedência: o rodapé declara o sha256 dos bytes do .md de origem.
"""
import hashlib
import html
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[3]
PADRAO_MD = RAIZ / "docs/analyses/bambu-estrutural/estado-da-arte.md"
PADRAO_HTML = RAIZ / "docs/analyses/bambu-estrutural/estado-da-arte.html"
GERADOR = "docs/analyses/bambu-estrutural/gerar_estado_da_arte.py"

CSS = """
:root{--tinta:#171717;--papel:#fbfaf7;--suave:#666;--linha:#d9d4c8;--destaque:#3f4f45}
*{box-sizing:border-box}
body{margin:0;background:var(--papel);color:var(--tinta);
  font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;font-size:18px;line-height:1.68}
.barra{position:sticky;top:0;z-index:2;background:var(--papel);border-bottom:1px solid var(--linha)}
.barra-in{max-width:78ch;margin:0 auto;padding:10px 22px;display:flex;gap:18px;align-items:baseline;
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:12.5px;letter-spacing:.04em}
.selo{font-weight:700;text-transform:uppercase;white-space:nowrap}
.nav{display:flex;gap:16px;overflow-x:auto;white-space:nowrap;-webkit-overflow-scrolling:touch;padding-bottom:2px}
.nav a{color:var(--suave);text-decoration:none}
.nav a:hover{color:var(--destaque)}
main{max-width:78ch;margin:0 auto;padding:34px 22px 60px}
h1{font-size:2.05rem;line-height:1.2;font-weight:700;margin:.2em 0 .6em;letter-spacing:-.01em}
h2.secao{font-size:1.32rem;line-height:1.28;margin:2.4em 0 .8em;padding-top:.6em;border-top:1px solid var(--linha)}
h3.sub{font-size:1.13rem;line-height:1.3;margin:1.9em 0 .6em}
h4{font-size:1rem;line-height:1.35;margin:1.5em 0 .5em;font-style:italic}
p{margin:0 0 1.05em}
blockquote.nota{margin:1.2em 0;padding:.1em 0 .1em 1.1em;border-left:3px solid var(--destaque);color:#2b2b2b}
blockquote.nota p{font-size:.96rem}
code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.86em;
  background:#f0ede5;padding:1px 4px;border-radius:3px}
.tw{overflow-x:auto;margin:1.4em 0;border:1px solid var(--linha)}
table{border-collapse:collapse;width:100%;min-width:640px;font-size:.9rem}
th,td{padding:8px 10px;border-bottom:1px solids var(--linha);text-align:left;vertical-align:top}
thead th{background:#f1eee6;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:.8rem;text-transform:uppercase;letter-spacing:.04em}
ul,ol{margin:.2em 0 1.1em;padding-left:1.4em}
li{margin:.25em 0}
footer{max-width:78ch;margin:0 auto;padding:18px 22px 40px;border-top:1px solid var(--linha);
  color:var(--suave);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:.78rem;line-height:1.5}
footer code{font-size:.95em}
@media (max-width:640px){body{font-size:17px}h1{font-size:1.6rem}main{padding:22px 16px 48px}}
""".replace("border-bottom:1px solids","border-bottom:1px solid")


def front_matter(txt):
    if not txt.startswith("---"):
        return {}, txt
    i = txt.find("\n---", 3)
    bloco, resto = txt[3:i], txt[i + 4:]
    d = {}
    for linha in bloco.splitlines():
        if ":" in linha and not linha.lstrip().startswith("#"):
            k, _, v = linha.partition(":")
            d[k.strip()] = v.strip().strip('"').strip("'")
    return d, resto.lstrip("\n")


def inline(t):
    partes = t.split("`")
    saida = []
    for i, parte in enumerate(partes):
        if i % 2 == 1:
            saida.append("<code>" + html.escape(parte, quote=False) + "</code>")
            continue
        e = html.escape(parte, quote=False)
        e = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e)
        e = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", e)
        e = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', e)
        saida.append(e)
    return "".join(saida)


def eh_tabela(l):
    return l.lstrip().startswith("|")


def eh_sep(l):
    return bool(re.match(r"^\s*\|?[\s:|-]+\|?\s*$", l)) and "-" in l


def celulas(l):
    return [c.strip() for c in l.strip().strip("|").split("|")]


def render(md):
    fm, corpo = front_matter(md)
    linhas = corpo.splitlines()
    n = len(linhas)
    out = []
    nav = []
    ids = [0]

    def novo_id():
        ids[0] += 1
        return "s%d" % ids[0]

    i = 0
    while i < n:
        l = linhas[i]
        if not l.strip():
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", l)
        if m:
            nivel = len(m.group(1))
            texto = inline(m.group(2).strip())
            if nivel == 1:
                out.append("<h1>%s</h1>" % texto)
            elif nivel == 2:
                h = novo_id()
                out.append('<h2 class="secao" id="%s">%s</h2>' % (h, texto))
                nav.append((h, re.sub(r"<[^>]+>", "", texto)))
            elif nivel == 3:
                out.append('<h3 class="sub" id="%s">%s</h3>' % (novo_id(), texto))
            else:
                out.append('<h4 id="%s">%s</h4>' % (novo_id(), texto))
            i += 1
            continue
        if l.startswith(">"):
            paragrafos, atual = [], []
            while i < n and linhas[i].startswith(">"):
                t = linhas[i][1:].strip()
                if t:
                    atual.append(t)
                elif atual:
                    paragrafos.append(" ".join(atual))
                    atual = []
                i += 1
            if atual:
                paragrafos.append(" ".join(atual))
            out.append('<blockquote class="nota">' + "".join("<p>%s</p>" % inline(p) for p in paragrafos) + "</blockquote>")
            continue
        if eh_tabela(l) and i + 1 < n and eh_sep(linhas[i + 1]):
            cab = celulas(l)
            i += 2
            body_rows = []
            while i < n and eh_tabela(linhas[i]):
                body_rows.append(celulas(linhas[i]))
                i += 1
            t = ['<div class="tw"><table><thead><tr>']
            t += ["<th>%s</th>" % inline(c) for c in cab]
            t.append("</tr></thead><tbody>")
            for r in body_rows:
                t.append("<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
            continue
        if re.match(r"^\s*[-*]\s+", l):
            itens = []
            while i < n and re.match(r"^\s*[-*]\s+", linhas[i]):
                itens.append(re.sub(r"^\s*[-*]\s+", "", linhas[i]))
                i += 1
                while i < n and linhas[i].strip() and not re.match(r"^\s*[-*]\s+", linhas[i]) and not re.match(r"^#{1,4}\s|^>|^\|", linhas[i]):
                    itens[-1] += " " + linhas[i].strip()
                    i += 1
            out.append("<ul>" + "".join("<li>%s</li>" % inline(x) for x in itens) + "</ul>")
            continue
        if re.match(r"^\s*\d{1,2}\.\s+", l):
            itens = []
            while i < n and re.match(r"^\s*\d{1,2}\.\s+", linhas[i]):
                itens.append(re.sub(r"^\s*\d{1,2}\.\s+", "", linhas[i]))
                i += 1
                while i < n and linhas[i].strip() and not re.match(r"^\s*\d{1,2}\.\s+", linhas[i]) and not re.match(r"^#{1,4}\s|^>|^\||^\s*[-*]\s", linhas[i]):
                    itens[-1] += " " + linhas[i].strip()
                    i += 1
            out.append("<ol>" + "".join("<li>%s</li>" % inline(x) for x in itens) + "</ol>")
            continue
        par = [l.strip()]
        i += 1
        while i < n and linhas[i].strip() and not re.match(r"^#{1,4}\s|^>|^\|", linhas[i]) \
                and not re.match(r"^\s*[-*]\s", linhas[i]) and not re.match(r"^\s*\d{1,2}\.\s+", linhas[i]):
            par.append(linhas[i].strip())
            i += 1
        out.append("<p>%s</p>" % inline(" ".join(par)))
    return fm, "\n".join(out), nav


def main():
    src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else PADRAO_MD
    dst = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else PADRAO_HTML
    bruto = src.read_bytes()
    md = bruto.decode("utf-8")
    sha = hashlib.sha256(bruto).hexdigest()
    fm, corpo_html, nav = render(md)
    titulo = html.escape(fm.get("titulo", "Estado da arte"), quote=False)
    estado = html.escape(fm.get("estado_documental", "em-revisao-documental"), quote=False)
    data_rev = html.escape(fm.get("data_revisao", ""), quote=False)
    gaveta = html.escape(fm.get("gaveta", ""), quote=False)
    links = "".join('<a href="#%s">%s</a>' % (h, html.escape(t)) for h, t in nav)
    pag = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<style>{CSS}</style>
</head>
<body>
<div class="barra"><div class="barra-in"><span class="selo">Revisão · candidata · não homologada</span><nav class="nav">{links}</nav></div></div>
<main>
{corpo_html}
</main>
<footer>
<p>Peça de revisão gerada de <code>estado-da-arte.md</code> (sha256 <code>{sha}</code>) por <code>{GERADOR}</code> — candidata, não homologada; estado documental: {estado}; data_revisao {data_rev}; gaveta {gaveta}. Nada publicado.</p>
</footer>
</body>
</html>
"""
    dst.write_text(pag, encoding="utf-8")
    print(f"gerado {dst} ({len(pag)} B) de {src} sha256={sha[:16]}…")


if __name__ == "__main__":
    main()
