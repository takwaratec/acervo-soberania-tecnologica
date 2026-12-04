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
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FONTE = AQUI / "ESTADO_DA_ARTE_SOBERANIA_SOCIAL.md"
SAIDA = AQUI / "ESTADO_DA_ARTE_SOBERANIA_SOCIAL.html"

CSS = """
:root{--tinta:#1b1b19;--suave:#5b5b55;--linha:#e3e1db;--papel:#fbfaf7;--caixa:#fff;
--acento:#2f6b58;--destaque:#f2f0e9;--alerta:#8c3a2e}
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
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s


def converter(corpo: str) -> str:
    out: list[str] = []
    bloco: list[str] = []

    def fecha() -> None:
        if bloco:
            out.append("<p>" + inline(" ".join(bloco)) + "</p>")
            bloco.clear()

    for linha in corpo.splitlines():
        s = linha.strip()
        if not s:
            fecha()
            continue
        if s.startswith("# "):
            fecha()
            continue
        if s.startswith("## "):
            fecha()
            out.append(f"<h2>{inline(s[3:])}</h2>")
            continue
        bloco.append(s)
    fecha()
    return "\n".join(out)


def main() -> int:
    txt = FONTE.read_text(encoding="utf-8")
    fm, corpo = frontmatter(txt)
    sha = hashlib.sha256(FONTE.read_bytes()).hexdigest()

    titulo = fm.get("titulo", "Estado da Arte")
    natureza = fm.get("natureza_declarada", "")
    gaveta = fm.get("gaveta", "")
    estado = fm.get("estado_documental", "")
    corpus = fm.get("fichas_no_eixo", "")
    citadas = fm.get("obras_citadas", "")
    fora = fm.get("fichas_com_ancora_fora_do_texto", "")
    com_anc = fm.get("obras_com_ancora", "")
    sem_loc = fm.get("obras_sem_localizador", "")
    registro = fm.get("fichas_de_registro", "")
    ancoras = fm.get("ancoras_no_texto", "")
    versao = fm.get("versao", "")

    contas = f"""
    <div class="contas">
      <b>A conta do corpus, antes da leitura.</b> {html.escape(natureza[:1].upper() + natureza[1:])}
      <ul>
        <li><b>{html.escape(corpus)} fichas</b> no eixo · <b>{html.escape(citadas)}</b> citadas aqui
            (<b>{html.escape(com_anc)}</b> com localizador e <b>{html.escape(sem_loc)}</b> com
            localizador declarado ausente)</li>
        <li><b>{html.escape(registro)}</b> sem âncora alguma, que este texto não cita, e
            <b>{html.escape(fora)}</b> com âncora que ficaram fora desta versão</li>
        <li><b>{html.escape(ancoras)} âncoras</b> conferidas por script contra a ficha de origem</li>
        <li>Estado das fichas: <b>{html.escape(estado)}</b> — nenhuma homologada · versão {html.escape(versao)}</li>
        <li>Gaveta: <code>{html.escape(gaveta)}</code> · tecnologia própria ou agenda: <b>nenhuma</b></li>
      </ul>
    </div>
    <div class="dl"><b>O que este texto declara de si.</b> As 99 fichas de registro não sustentam
    afirmação aqui e aparecem pela ausência, não pelo conteúdo. Os quatro pilares do eixo — Darcy
    Ribeiro, Florestan Fernandes, Paulo Freire e Milton Santos — têm ficha e não têm uma única
    citação localizável.</div>"""

    doc = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)}</title>
<meta name="description" content="{html.escape(natureza, quote=True)}">
<style>{CSS}</style>
</head>
<body>
<header><div class="miolo">
  <p class="kicker">Acervo Soberania Tecnológica · Eixo Soberania Social</p>
  <h1>{html.escape(titulo)}</h1>
  <p class="sub">O que {html.escape(citadas)} obras sustentam sobre desigualdade, território e política
  pública, e o que outras {html.escape(registro)} apenas registram</p>
</div></header>
<main><div class="miolo">
{contas}
{converter(corpo)}
  <div class="rodape">
    Gerado por <code>gerar_html_estado_da_arte_soberania.py</code> a partir do Markdown fonte.
    sha256 do fonte: <code>{sha}</code><br>
    Este HTML é derivado; a fonte da verdade é o <code>.md</code>.
  </div>
</div></main>
</body>
</html>
"""
    SAIDA.write_text(doc, encoding="utf-8")

    problemas = []
    if "**" in re.sub(r"<style>.*?</style>", "", doc, flags=re.S):
        problemas.append("asterisco cru no HTML")
    ids = set(re.findall(r'id="([^"]+)"', doc))
    for alvo in re.findall(r'href="#([^"]+)"', doc):
        if alvo not in ids:
            problemas.append(f"href=#{alvo} sem id")
    if re.search(r"https?://", doc):
        problemas.append("recurso externo http(s)")
    if re.search(r"^\|<", doc, re.M):
        problemas.append("tabela no corpo")
    if problemas:
        print("FALHA: " + "; ".join(problemas), file=sys.stderr)
        return 1
    print(f"escrito {SAIDA.name} ({len(doc):,} chars) · sha256 fonte {sha[:16]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
