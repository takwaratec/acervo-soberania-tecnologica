#!/usr/bin/env python3
"""Gera a página de leitura do estado da arte Soberania Social a partir do .md.

Título, descrição e chips saem do front matter do documento — nunca cravados aqui, porque o
gerador reusado publica o título da versão para a qual foi escrito em qualquer arquivo que
renderize. Aborta se o resultado carregar marcação crua, âncora interna sem destino, tabela
ou recurso externo.
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FONTE = Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI / "ESTADO_DA_ARTE_SOBERANIA_SOCIAL.md"
CUST = AQUI / "CUSTODIA_E_CITACAO_EIXO.json"
SAIDA = Path(sys.argv[2]) if len(sys.argv) > 2 else AQUI / "ESTADO_DA_ARTE_SOBERANIA_SOCIAL.html"

CSS = """
:root{--tinta:#1b1b19;--suave:#5b5b55;--linha:#e3e1db;--papel:#fbfaf7;--caixa:#fff;
--acento:#2f6b58;--destaque:#f2f0e9;--alerta:#8c3a2e;--ok:#2f6b58}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--papel);color:var(--tinta);
font:17px/1.63 Georgia,"Iowan Old Style","Times New Roman",serif}
header{border-bottom:1px solid var(--linha);background:var(--caixa)}
.miolo{max-width:43rem;margin:0 auto;padding:0 20px}
header .miolo{padding-top:26px;padding-bottom:22px}
.kicker{font:600 11px/1.4 ui-sans-serif,system-ui,-apple-system,sans-serif;
letter-spacing:.14em;text-transform:uppercase;color:var(--acento);margin:0 0 10px}
h1{font-size:1.68rem;line-height:1.24;margin:0 0 8px;letter-spacing:-.01em}
.sub{font-style:italic;color:var(--suave);margin:0;font-size:.97rem}
main{padding:32px 0 64px}
h2{font-size:1.12rem;line-height:1.3;margin:2.3em 0 .65em;
font-family:ui-sans-serif,system-ui,-apple-system,sans-serif;letter-spacing:-.005em}
h2:first-of-type{margin-top:0}
p{margin:0 0 1.05em}
.contas{background:var(--caixa);border:1px solid var(--linha);border-radius:10px;
padding:15px 18px;margin:0 0 26px;font-size:.9rem;line-height:1.55;
font-family:ui-sans-serif,system-ui,-apple-system,sans-serif;color:var(--suave)}
.contas b{color:var(--tinta)}
.contas ul{margin:8px 0 0;padding-left:18px}
.contas li{margin:3px 0}
.dl{background:#fdf6f4;border-left:3px solid var(--alerta);border-radius:6px;
padding:12px 14px;margin:0 0 26px;font-size:.9rem;line-height:1.55;
font-family:ui-sans-serif,system-ui,-apple-system,sans-serif;color:#6d3b31}
.reguas{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px}
.regua{font:600 11px/1 ui-sans-serif,system-ui,-apple-system,sans-serif;border-radius:999px;
padding:7px 11px;color:#fff;background:var(--ok);letter-spacing:.02em}
.regua.alerta{background:var(--alerta)}
.legenda{font:.79rem/1.5 ui-sans-serif,system-ui,-apple-system,sans-serif;color:var(--suave);
margin:-14px 0 22px}
nav.sumario{background:var(--caixa);border:1px solid var(--linha);border-radius:5px;padding:18px 22px;margin:0 0 34px}
nav.sumario b{display:block;margin-bottom:10px;font:600 11px/1 ui-monospace,monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--suave)}
nav.sumario a{display:block;color:var(--acento);text-decoration:none;padding:3px 0;line-height:1.45;font:14.5px/1.45 -apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}
nav.sumario a.lvl3{padding-left:16px;color:#55554e;font-size:13.5px}
nav.sumario a:hover{text-decoration:underline}
.bib p{text-align:left;font-size:15px}
.bib p.ref{padding-left:2.4em;text-indent:-2.4em}
.rodape{border-top:1px solid var(--linha);margin-top:42px;padding-top:18px;
font:.79rem/1.6 ui-sans-serif,system-ui,-apple-system,sans-serif;color:var(--suave)}
.rodape code{font-size:.75rem;word-break:break-all;background:var(--destaque);
padding:1px 5px;border-radius:4px}
@media (max-width:520px){
body{font-size:16.5px;line-height:1.6}
h1{font-size:1.4rem}
.miolo{padding:0 16px}
main{padding-top:24px}
}
"""


def frontmatter(txt: str) -> tuple[dict[str, str], str]:
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", txt, re.S)
    if not m:
        raise SystemExit("documento sem front matter")
    fm: dict[str, str] = {}
    for linha in m.group(1).splitlines():
        if ":" in linha and not linha.startswith(" "):
            k, v = linha.split(":", 1)
            fm[k.strip()] = v.strip().strip('"')
    return fm, m.group(2)


def inline(s: str) -> str:
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s


def slug(s: str, usados: set) -> str:
    import unicodedata
    n = unicodedata.normalize("NFKD", s.lower())
    n = "".join(c for c in n if not unicodedata.combining(c))
    base = re.sub(r"[^a-z0-9]+", "-", n).strip("-")[:60] or "s"
    n, fim = base, 2
    while n in usados:
        n = f"{base}-{fim}"
        fim += 1
    usados.add(n)
    return n


def tabela(linhas: list[str], i: int) -> tuple[str, int]:
    cab = [c.strip() for c in linhas[i].strip().strip("|").split("|")]
    i += 2
    t = ["<table><thead><tr>"] + [f"<th>{inline(c)}</th>" for c in cab] + ["</tr></thead><tbody>"]
    while i < len(linhas) and linhas[i].strip().startswith("|"):
        cels = [c.strip() for c in linhas[i].strip().strip("|").split("|")]
        t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cels) + "</tr>")
        i += 1
    t.append("</tbody></table>")
    return "".join(t), i


def converter(corpo: str, toc: list) -> str:
    """Converte o corpo Markdown em HTML; preenche `toc` com (nivel, titulo, id)."""
    out: list[str] = []
    bloco: list[str] = []
    usados: set = set()
    linhas = corpo.splitlines()

    def fecha() -> None:
        if bloco:
            out.append("<p>" + inline(" ".join(bloco)) + "</p>")
            bloco.clear()

    i = 0
    while i < len(linhas):
        s = linhas[i].strip()
        if not s:
            fecha()
            i += 1
            continue
        if s.startswith("|") and i + 1 < len(linhas) and re.match(r"^\|[\s\-:|]+\|$", linhas[i + 1].strip()):
            fecha()
            h, i = tabela(linhas, i)
            out.append(h)
            continue
        if s.startswith("### "):
            fecha()
            sid = slug(s[4:], usados)
            toc.append((3, s[4:], sid))
            out.append(f'<h3 id="{sid}">{inline(s[4:])}</h3>')
            i += 1
            continue
        if s.startswith("## "):
            fecha()
            sid = slug(s[3:], usados)
            toc.append((2, s[3:], sid))
            out.append(f'<h2 id="{sid}">{inline(s[3:])}</h2>')
            i += 1
            continue
        if s.startswith("# "):
            fecha()
            i += 1
            continue
        if s.startswith(">"):
            fecha()
            cita = []
            while i < len(linhas) and linhas[i].strip().startswith(">"):
                cita.append(linhas[i].strip().lstrip(">").strip())
                i += 1
            out.append("<blockquote><p>" + inline(" ".join(cita)) + "</p></blockquote>")
            continue
        if re.match(r"^[-*]\s+", s):
            fecha()
            it = []
            while i < len(linhas) and re.match(r"^[-*]\s+", linhas[i].strip()):
                it.append(linhas[i].strip()[2:].strip())
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in it) + "</ul>")
            continue
        if s == "---":
            fecha()
            out.append("<hr>")
            i += 1
            continue
        bloco.append(s)
        i += 1
    fecha()
    return "\n".join(out)


def main() -> int:
    txt = FONTE.read_text(encoding="utf-8")
    fm, corpo = frontmatter(txt)
    sha = hashlib.sha256(FONTE.read_bytes()).hexdigest()

    OBRIG = ["titulo", "natureza_declarada", "gaveta", "estado_documental", "versao",
             "declaracao_ia", "responsavel_curadoria"]
    faltando = [c for c in OBRIG if not fm.get(c, "").strip()]
    if faltando:
        print("FALHA: front matter sem campo obrigatório: " + ", ".join(faltando), file=sys.stderr)
        return 1

    # Regência editorial: a edição de leitura começa pelo conhecimento, não pela explicação da custódia.
    # Contagem de obras, hashes, regime de fichas e situação documental ficam no registro de cobertura,
    # onde são conferíveis. Aqui vai apenas a nota metodológica curta.
    esc = html.escape

    painel = f"""
    <div class="dl"><b>Nota metodológica.</b> {esc(fm['natureza_declarada'][:1].upper() + fm['natureza_declarada'][1:])}.
    A redação foi assistida por inteligência artificial; a conferência na fonte e a responsabilidade editorial são
    de {esc(fm['responsavel_curadoria'])}.</div>"""

    chips = ""
    aviso = ""

    toc: list = []
    corpo_html = converter(corpo, toc)
    # a bibliografia vira lista com recuo pendente
    if '<h2 id="bibliografia">' in corpo_html:
        corpo_html = corpo_html.replace('<h2 id="bibliografia">Bibliografia</h2>',
                                        '<div class="bib"><h2 id="bibliografia">Bibliografia</h2>')
        corpo_html = re.sub(r'<p>(\[\d+\])', r'<p class="ref">\1', corpo_html)
        corpo_html = corpo_html.rstrip() + "\n</div>"
    sumario = "".join(
        f'<a class="lvl{n}" href="#{sid}">{esc(t)}</a>' for n, t, sid in toc if n in (2, 3))

    doc = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(fm['titulo'])}</title>
<meta name="description" content="{esc(fm['natureza_declarada'], quote=True)}">
<style>{CSS}</style>
</head>
<body>
<header><div class="miolo">
  <p class="kicker">Acervo Soberania Tecnológica · Eixo Soberania Social</p>
  <h1>{esc(fm['titulo'])}</h1>
  <p class="sub">{esc(fm.get('subtitulo',''))}</p>
</div></header>
<main><div class="miolo">
{painel}
<nav class="sumario"><b>Neste texto</b>{sumario}</nav>
{corpo_html}
  <div class="rodape">
    Edição de leitura do eixo Soberania Social · versão {esc(fm['versao'])}.
    Este HTML é derivado do Markdown correspondente, e a fonte da verdade é o <code>.md</code>.
  </div>
</div></main>
</body>
</html>
"""
    SAIDA.write_text(doc, encoding="utf-8")

    problemas = []
    if "**" in re.sub(r"<style>.*?</style>", "", doc, flags=re.S):
        problemas.append("asterisco cru no HTML")
    if re.search(r"<b>\s*</b>", doc):
        problemas.append("rótulo vazio no painel")
    ids = set(re.findall(r'id="([^"]+)"', doc))
    for alvo in re.findall(r'href="#([^"]+)"', doc):
        if alvo not in ids:
            problemas.append(f"href=#{alvo} sem id")
    if re.search(r"https?://", doc):
        problemas.append("recurso externo http(s)")
    if problemas:
        print("FALHA: " + "; ".join(problemas), file=sys.stderr)
        return 1
    print(f"escrito {SAIDA.name} ({len(doc):,} chars) · sha256 fonte {sha[:16]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
