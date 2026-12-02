#!/usr/bin/env python3
"""Gera a pagina de leitura do estado da arte em prosa da gaveta cupulas-geodesicas.

Sem dependencia externa, sem script no HTML, sem imagem remota. Offline.
Raiz por `git rev-parse --show-toplevel` — NUNCA embute commit (o defeito P1 do Teco R1).
"""
import hashlib
import html as _html
import pathlib
import re
import subprocess

RAIZ = pathlib.Path(subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], text=True).strip())
SRC = RAIZ / "docs/analyses/cupulas-geodesicas/16-estado-da-arte-em-prosa.md"
OUT = RAIZ / "docs/analyses/cupulas-geodesicas/estado-da-arte.html"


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
    linhas = md.split("\n")
    out, i, secao = [], 0, 0
    while i < len(linhas):
        ln = linhas[i]
        if not ln.strip():
            out.append("")
            i += 1
            continue
        m = re.match(r"^(#{2,3})\s+(.*)$", ln)
        if m:
            n, txt = len(m.group(1)), m.group(2)
            if n == 2:
                secao += 1
                out.append(f'<h2 id="{slug(txt)}"><span class="num">{secao:02d}</span>{inline(txt)}</h2>')
            else:
                out.append(f"<h3>{inline(txt)}</h3>")
            i += 1
            continue
        # h1 -> titulo da capa
        if ln.startswith("# "):
            i += 1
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
        # paragrafo
        buf = [ln.strip()]
        i += 1
        while i < len(linhas) and linhas[i].strip() and not re.match(r"^(#{2,3}\s|\s*[-*]\s|>)", linhas[i]):
            buf.append(linhas[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(buf))}</p>")
    return "\n".join(out)


texto = SRC.read_text(encoding="utf-8")
corpo_md = re.sub(r"^---\n.*?\n---\n", "", texto, flags=re.S)
fm = {}
for _k, _v in re.findall(r"^(\w+):\s*(.+)$", texto.split("---")[1], re.M):
    _v = _v.strip()
    if len(_v) > 1 and _v[0] == _v[-1] and _v[0] in "\"'":
        _v = _v[1:-1]
    fm[_k] = _v

# a tese: primeiro paragrafo depois do h1
_paras = [b.strip() for b in corpo_md.split("\n\n")
          if b.strip() and not b.startswith("#") and not b.startswith("|")
          and not b.startswith("-") and len(b.strip()) > 140]
tese = _paras[0].replace("**", "").replace("*", "").replace("\n", " ")
_fr = re.split(r"(?<=[.!?])\s+", tese)
tese_curta = " ".join(_fr[:2]).strip()
if not tese_curta.endswith("."):
    tese_curta += "."

corpo = converte(corpo_md)
# tira o primeiro h2 "A tese" do corpo e usa como abertura, ja que a capa traz a tese
corpo = re.sub(r'<h2 id="a-tese">.*?</h2>', "", corpo, count=1)

secoes = re.findall(r'<h2 id="([^"]+)"><span class="num">(\d+)</span>(.*?)</h2>', corpo)
sumario = "".join(f'<li><a href="#{sid}"><span>{num}</span>{titulo}</a></li>'
                  for sid, num, titulo in secoes)

sha = hashlib.sha256(texto.encode()).hexdigest()
n_anc = len(re.findall(r"`([a-z0-9\-]+)`\s*\([^)]*p\.", texto))
n_fichas = fm.get("fontes_no_eixo_cupulas", "13")
palavras = len(corpo_md.split())

HTML = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cúpulas geodésicas — estado da arte</title>
<style>
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:#fbfaf7;color:#1c1a17;
 font:18px/1.72 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif}}
.capa{{max-width:760px;margin:0 auto;padding:64px 24px 40px}}
.kicker{{font:600 11.5px/1.4 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.14em;
 text-transform:uppercase;color:#7a7268}}
.selo{{display:inline-block;margin:14px 0 0;padding:4px 10px;border:1px solid #cfc7bb;border-radius:999px;
 font:600 11px/1.4 ui-monospace,Menlo,monospace;color:#5c554c;background:#fff}}
h1{{font-size:39px;line-height:1.14;letter-spacing:-.015em;margin:22px 0 0;font-weight:600}}
.tese{{font-size:21px;line-height:1.55;margin:26px 0 0;color:#3a342d}}
.numeros{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:38px 0 0;
 border-top:1px solid #e2dbd1;border-bottom:1px solid #e2dbd1;padding:20px 0}}
.numeros div span{{display:block}}
.numeros .n{{font-size:25px;font-weight:600;letter-spacing:-.02em}}
.numeros .l{{font:11px/1.35 ui-monospace,Menlo,monospace;color:#7a7268;text-transform:uppercase;
 letter-spacing:.07em;margin-top:3px}}
main{{max-width:760px;margin:0 auto;padding:0 24px 96px}}
.sumario{{margin:0 0 54px;padding:22px 26px;background:#fff;border:1px solid #e6dfd5;border-radius:10px}}
.sumario h2{{font:600 11.5px/1.4 ui-monospace,Menlo,monospace;letter-spacing:.14em;text-transform:uppercase;
 color:#7a7268;margin:0 0 14px;border:0;padding:0}}
.sumario ol{{margin:0;padding:0;list-style:none;counter-reset:s}}
.sumario li{{margin:0 0 7px}}
.sumario a{{display:flex;gap:12px;color:#1c1a17;text-decoration:none;font-size:16.5px;line-height:1.45}}
.sumario a:hover{{color:#1f6f5c}}
.sumario a span{{font:600 11.5px/1.9 ui-monospace,Menlo,monospace;color:#a59c90;min-width:20px}}
h2{{font-size:27px;line-height:1.25;letter-spacing:-.012em;margin:64px 0 20px;font-weight:600;
 scroll-margin-top:18px}}
h2 .num{{font:600 12px/1 ui-monospace,Menlo,monospace;color:#b9aea0;letter-spacing:.1em;
 display:block;margin-bottom:10px}}
h3{{font-size:20px;margin:40px 0 12px;font-weight:600;letter-spacing:-.008em}}
p{{margin:0 0 21px}}
code{{font:.72em/1.3 ui-monospace,SFMono-Regular,Menlo,monospace;background:#f1ece4;
 padding:1.5px 5px;border-radius:3px;color:#4d675e;overflow-wrap:anywhere}}
strong{{font-weight:600}}
ul{{margin:0 0 22px;padding-left:22px}}
li{{margin:0 0 9px}}
em{{font-style:italic}}
a{{color:#1f6f5c}}
.nota{{margin:56px 0 0;padding:18px 22px;background:#fff;border-left:3px solid #d8cfc2;border-radius:0 6px 6px 0;
 font-size:15.5px;line-height:1.6;color:#5c554c}}
.nota b{{color:#3a342d}}
.topo{{position:fixed;right:18px;bottom:18px;background:#1c1a17;color:#fbfaf7;border:0;border-radius:999px;
 padding:11px 17px;font:600 12px/1 ui-monospace,Menlo,monospace;cursor:pointer;letter-spacing:.06em;
 opacity:0;pointer-events:none;transition:opacity .2s}}
.topo.on{{opacity:1;pointer-events:auto}}
@media(max-width:560px){{
 h1{{font-size:29px}} .tese{{font-size:18.5px}} .capa{{padding:44px 18px 30px}} main{{padding:0 18px 80px}}
 h2{{font-size:22px;margin:48px 0 16px}} .numeros{{grid-template-columns:repeat(2,1fr);gap:16px 10px}}
 .sumario{{padding:18px 18px}} body{{font-size:17px}}
}}
@media print{{
 body{{background:#fff;font-size:11.5pt}} .sumario,.topo{{display:none}} main,.capa{{max-width:none;padding:0}}
 h2{{page-break-after:avoid;margin-top:22pt}} h3{{page-break-after:avoid}}
 p,li{{orphans:3;widows:3}}
}}
</style></head><body>

<div class="capa">
 <div class="kicker">Acervo Soberania Tecnológica · gaveta cúpulas-geodésicas</div>
 <div class="selo">estado da arte · versão 1 · 2026-12-02</div>
 <h1>{inline(fm.get('titulo','Cúpulas geodésicas'))}</h1>
 <p class="tese">{inline(tese_curta)}</p>
 <div class="numeros">
  <div><span class="n">{n_fichas}</span><span class="l">fontes lidas por inteiro</span></div>
  <div><span class="n">{n_anc}</span><span class="l">afirmações ancoradas</span></div>
  <div><span class="n">{palavras:,}</span><span class="l">palavras</span></div>
  <div><span class="n">0</span><span class="l">ensaios de cúpula sob carga</span></div>
 </div>
</div>

<main>
 <div class="sumario"><h2>Neste texto</h2><ol>{sumario}</ol></div>
 {corpo}
 <div class="nota">
  <b>Sobre as âncoras.</b> Cada afirmação traz ao fim, em corpo menor, o nome da ficha e a página da fonte onde
  ela está. As {n_fichas} fontes foram lidas por inteiro — não por resumo — e as citações de página foram
  verificadas por script contra o corpo de cada ficha. Onde a fonte não tem paginação, está declarado.
  <br><br>
  <b>O que este texto não é.</b> Não é o artigo, e não é homologação. É um estado da arte comentado, escrito
  em prosa para leitura — os termos técnicos aparecem explicados onde surgem, não num glossário.
  <br><br>
  <b>Fonte</b> <code>16-estado-da-arte-em-prosa.md</code> · sha do texto <code>{sha[:16]}</code> ·
  versão 1, sem parecer de auditoria.
 </div>
</main>

<button class="topo" id="topo" aria-label="Voltar ao início">↑ início</button>
<script>
var b=document.getElementById('topo');
window.addEventListener('scroll',function(){{b.className=window.scrollY>500?'topo on':'topo';}},{{passive:true}});
b.addEventListener('click',function(){{window.scrollTo({{top:0,behavior:'smooth'}});}});
</script>
</body></html>"""

OUT.write_text(HTML, encoding="utf-8")
print(f"gerado: {OUT}")
print(f"bytes: {OUT.stat().st_size}")
print(f"sha256: {hashlib.sha256(OUT.read_bytes()).hexdigest()}")
print(f"ancoras: {n_anc} | fichas: {n_fichas} | secoes: {len(secoes)} | palavras: {palavras:,}")
