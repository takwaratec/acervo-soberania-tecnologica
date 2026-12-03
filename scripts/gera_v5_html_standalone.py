#!/usr/bin/env python3
"""Gera o HTML autônomo do estado da arte em prosa (v5).

Regra de fidelidade do artefato: o HTML é derivado do .md, nunca editado à mão. Se o .md mudar,
rode de novo — a página traz o sha256 do fonte no rodapé, de modo que uma cópia antiga é
identificável pelo hash.

Uso:
  python3 gera_v5_html_standalone.py docs/analyses/bambu-estrutural/ESTADO_DA_ARTE_ESTRUTURAL_V5.md saida.html
"""
import hashlib
import pathlib
import re
import subprocess
import sys
import unicodedata

CSS = """
:root { --tinta:#1a1a1a; --papel:#fbfaf7; --suave:#6b6b6b; --linha:#dcd8cf; --destaque:#7c4d2a; }
* { box-sizing:border-box; }
html { scroll-behavior:smooth; }
body { margin:0; background:var(--papel); color:var(--tinta);
  font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;
  font-size:18px; line-height:1.68; }
.wrap { display:grid; grid-template-columns:270px minmax(0,1fr); gap:0; max-width:1240px; margin:0 auto; min-width:0; }
nav { position:sticky; top:0; align-self:start; max-height:100vh; overflow:auto;
  padding:32px 20px 40px 24px; border-right:1px solid var(--linha);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:13px; }
nav h4 { margin:0 0 10px; font-size:11px; letter-spacing:.12em; text-transform:uppercase; color:var(--suave); }
nav a { display:block; color:var(--tinta); text-decoration:none; padding:3px 0 3px 8px;
  border-left:2px solid transparent; }
nav a:hover { border-left-color:var(--destaque); color:var(--destaque); }
nav a.lvl1 { font-weight:600; margin-top:14px; }
nav a.lvl2 { color:var(--suave); font-size:12.5px; }
main { padding:56px 64px 120px; max-width:760px; min-width:0; }
h1 { font-size:2.05rem; line-height:1.2; margin:0 0 .5rem; letter-spacing:-.01em; }
h1 + h1 { margin-top:3.4rem; padding-top:2.2rem; border-top:2px solid var(--linha); }
h2 { font-size:1.32rem; margin:2.6rem 0 .7rem; line-height:1.3; }
h3 { font-size:1.08rem; margin:1.9rem 0 .5rem; color:#333; }
p { margin:0 0 1.05rem; text-align:justify; hyphens:auto; overflow-wrap:break-word; }
li, blockquote { overflow-wrap:break-word; }
.tabela { width:100%; overflow-x:auto; -webkit-overflow-scrolling:touch; }
.tabela table { min-width:100%; }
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
hr { border:0; border-top:1px solid var(--linha); margin:3rem 0; }
a { color:var(--destaque); }
footer { margin-top:4rem; padding-top:1.4rem; border-top:1px solid var(--linha);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:11.5px; color:var(--suave); }
footer code { font-size:11px; }
@media (max-width:900px) { .wrap { grid-template-columns:minmax(0,1fr); } nav { display:none; } main { padding:32px 22px 80px; } }
@media print { nav { display:none; } .wrap { display:block; } main { max-width:none; padding:0; }
  body { font-size:11pt; background:#fff; } h1 + h1 { page-break-before:always; } }
"""


def slug(texto: str) -> str:
    t = re.sub(r"<[^>]+>", "", texto)
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:60]


def main(origem: str, destino: str) -> int:
    md = pathlib.Path(origem)
    texto = md.read_text(encoding="utf-8")
    corpo = re.sub(r"^---\n.*?\n---\n", "", texto, count=1, flags=re.S)
    tmp = pathlib.Path("/tmp/_v5_corpo.md")
    tmp.write_text(corpo, encoding="utf-8")
    html = subprocess.run(
        ["pandoc", str(tmp), "-f", "markdown+pipe_tables+footnotes", "-t", "html5"],
        capture_output=True, text=True, check=True).stdout

    html = html.replace("<table>", '<div class="tabela"><table>').replace("</table>", "</table></div>")

    # id estável em cada título, derivado do texto (não do índice)
    html = re.sub(
        r"<(h[1-3])[^>]*>(.*?)</\1>",
        lambda m: f'<{m.group(1)} id="{slug(m.group(2))}">{m.group(2)}</{m.group(1)}>',
        html, flags=re.S)

    itens = []
    for m in re.finditer(r"<(h[12])[^>]*>(.*?)</\1>", html, re.S):
        nivel = 1 if m.group(1) == "h1" else 2
        titulo = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(2))).strip()
        itens.append(f'<a class="lvl{nivel}" href="#{slug(m.group(2))}">{titulo}</a>')
    nav = "\n".join(itens)

    # --- portão do render: mede o artefato, não o gerador --------------------
    texto = re.sub(r"<[^>]+>", "", re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S))
    problemas = []
    if "**" in texto:
        ctx = re.sub(r"\s+", " ", texto[max(0, texto.find("**") - 80):texto.find("**") + 40])
        problemas.append("markdown não convertido ('**' cru) em: …" + ctx + "…")
    for tag in ("div", "table", "tr", "td", "th", "p", "blockquote", "strong", "em", "ul", "li", "ol"):
        abertos = len(re.findall(rf"<{tag}[ >]", html))
        fechados = len(re.findall(rf"</{tag}>", html))
        if abertos != fechados:
            problemas.append(f"tag desbalanceada: <{tag}> {abertos} abertas, {fechados} fechadas")
    ids = set(re.findall(r'id="([^"]+)"', html))
    semdestino = sorted(set(re.findall(r'href="#([^"]+)"', html)) - ids)
    if semdestino:
        problemas.append(f"âncoras sem destino: {semdestino[:5]}")
    externos = len(re.findall(r'(?:src|href)="https?://', html))
    if externos:
        problemas.append(f"{externos} recursos externos — a peça deve ser offline")
    if problemas:
        for pr in problemas:
            print("ERRO:", pr)
        raise SystemExit("render reprovado: " + str(len(problemas)) + " problema(s)")
    print(f"pilha: OK · ** cru: 0 · externos: 0 · links resolvem: True · travessões no texto: {texto.count(chr(8212))}")

    # título e descrição vêm do front matter: peça de outro documento não herda o título da v5
    _fm = re.match(r"^---\n(.*?)\n---\n", md.read_text(encoding="utf-8"), flags=re.S)
    _fm = _fm.group(1) if _fm else ""
    _t = re.search(r"^titulo:\s*\"?(.+?)\"?$", _fm, flags=re.M)
    titulo = _t.group(1) if _t else md.stem
    _n = re.search(r"^gaveta:\s*(.+?)$", _fm, flags=re.M)
    gaveta = _n.group(1).strip() if _n else ""
    _refs = re.search(r"^referencias:\s*(\d+)$", _fm, flags=re.M)
    nrefs = _refs.group(1) if _refs else ""

    origem = str(md).split("/docs/")[-1]

    sha = hashlib.sha256(md.read_bytes()).hexdigest()
    palavras = len(corpo.split())
    pagina = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title>
<meta name="author" content="Fabio Takwara">
<meta name="description" content="{titulo} · gaveta {gaveta} · {palavras} palavras em prosa, {nrefs} referências em ABNT NBR 6023.">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<nav><h4>Neste documento</h4>
{nav}
</nav>
<main>
{html}
<footer>
<p><strong>Fabio Takwara</strong> · Acervo Soberania Tecnológica · gaveta {gaveta} · {titulo}</p>
<p>{palavras} palavras. Documento derivado por script de
<code>{origem}</code>.
sha256 do fonte: <code>{sha}</code></p>
<p>Produção assistida por inteligência artificial. Cada afirmação numérica foi ancorada em ficha e página, e a
âncora foi testada contra o PDF por script. PASS não é homologação.</p>
</footer>
</main>
</div>
</body>
</html>
"""
    pathlib.Path(destino).write_text(pagina, encoding="utf-8")
    print(f"{destino}\n{palavras} palavras · {len(itens)} títulos · sha256 fonte {sha[:16]}…")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
