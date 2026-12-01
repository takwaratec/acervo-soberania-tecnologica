# -*- coding: utf-8 -*-
"""Página de leitura para o soberano ler o estado da arte como texto, não como tabela.

Gera HTML autônomo, mobile-first, com sumário lateral, tipografia de leitura longa
e as âncoras (ficha + página) preservadas em nota discreta ao fim de cada afirmação.

Uso:
  python3 estado-da-arte-pagina.py            # da versão em conferencia/estado-eixos/estado-da-arte-v4.txt
Saída: conferencia/estado-da-arte-estrutural.html
"""
import pathlib, re, sys, html

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from md_html import md_para_html

CONF = pathlib.Path(__file__).resolve().parent.parent
FONTE = CONF / "estado-eixos" / "estado-da-arte-v4.txt"
SAIDA = CONF / "estado-da-arte-estrutural.html"

CSS = """
:root{--tinta:#191817;--papel:#fbf9f5;--linha:#e2dbd0;--suave:#6d665c;--destaque:#1f5b3d}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--papel);color:var(--tinta);
     font:18px/1.72 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;
     -webkit-font-smoothing:antialiased}
.wrap{max-width:760px;margin:0 auto;padding:0 22px 120px}
.capa{display:flex;flex-direction:column;padding:56px 0 8px}
.kicker{font:600 11px/1 ui-monospace,Menlo,monospace;letter-spacing:.2em;text-transform:uppercase;
        color:var(--suave);margin-bottom:26px}
h1{font:700 clamp(30px,5.4vw,46px)/1.14 "Iowan Old Style",Georgia,serif;letter-spacing:-.02em;margin:0 0 22px}
.linha{width:64px;height:2px;background:var(--destaque);margin:0 0 24px}
.sub{font-size:19px;color:#3b3731;max-width:56ch;margin:0 0 34px}
.dados{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;border-top:1px solid var(--linha);padding:20px 0 0;margin-top:26px;
       font:13px/1.5 ui-monospace,Menlo,monospace;color:#5a544b}
.dados b{display:block;font-size:31px;line-height:1.1;margin-bottom:4px;color:var(--tinta);font-family:"Iowan Old Style",Georgia,serif}
nav.sumario{border-top:1px solid var(--linha);border-bottom:1px solid var(--linha);
            margin:26px 0 46px;padding:22px 0}
nav.sumario .rot{font:600 10.5px/1 ui-monospace,Menlo,monospace;letter-spacing:.16em;
                 text-transform:uppercase;color:var(--suave);margin-bottom:12px}
nav.sumario ol{list-style:none;counter-reset:s;margin:0;padding:0}
nav.sumario li{counter-increment:s;margin:0 0 7px}
nav.sumario a{color:var(--tinta);text-decoration:none;font-size:16px;line-height:1.4}
nav.sumario a::before{content:counter(s) ".";font:600 11px/1 ui-monospace,Menlo,monospace;
                      color:var(--destaque);margin-right:9px}
nav.sumario a:hover{color:var(--destaque)}
article h2{font:700 clamp(23px,3.4vw,29px)/1.25 "Iowan Old Style",Georgia,serif;
           letter-spacing:-.01em;margin:64px 0 6px;scroll-margin-top:24px}
article h2::after{content:"";display:block;width:44px;height:2px;background:var(--destaque);margin:16px 0 26px}
article p{margin:0 0 1.15em;text-align:left;hyphens:none;overflow-wrap:break-word}
article p:first-of-type::first-letter{font-size:3.2em;float:left;line-height:.86;padding:.06em .09em 0 0;
                                      color:var(--destaque);font-weight:700}
article strong{font-weight:700}
article em{font-style:italic}
code{font:0.7em/1 ui-monospace,Menlo,monospace;color:#746c60;background:transparent;
     white-space:normal;overflow-wrap:anywhere;word-break:break-word}
article p:has(code){}
.apoio{font-size:14px;color:var(--suave)}
.fecho{border-top:1px solid var(--linha);margin-top:70px;padding-top:26px;font-size:14px;color:var(--suave)}
.voltar{position:fixed;right:18px;bottom:18px;background:#191817;color:#fff;text-decoration:none;
        font:600 12px/1 ui-monospace,Menlo,monospace;padding:11px 14px;border-radius:999px;opacity:0;
        pointer-events:none;transition:opacity .25s}
.voltar.vis{opacity:.92;pointer-events:auto}
.selo{align-self:flex-start;display:inline-block;font:600 10.5px/1 ui-monospace,Menlo,monospace;letter-spacing:.1em;
      text-transform:uppercase;color:var(--destaque);border:1px solid var(--destaque);
      border-radius:3px;padding:4px 7px;margin-bottom:18px}
@media(max-width:640px){
  .dados{grid-template-columns:repeat(2,1fr);gap:20px}
  body{font-size:17px;line-height:1.68}
  .wrap{padding:0 16px 90px}
  article p:first-of-type::first-letter{font-size:2.7em}
  .capa{min-height:auto;padding:44px 0 20px}
}
@media print{
  body{background:#fff;font-size:11.5pt;line-height:1.5}
  nav.sumario,.voltar{display:none}
  article h2{page-break-after:avoid}
}
"""


def corpo(md: str) -> str:
    linhas = md.splitlines()
    partes, buf, titulo_pulado = [], [], False
    for l in linhas:
        if l.startswith("# ") and not titulo_pulado:
            titulo_pulado = True
            continue
        buf.append(l)
    return md_para_html("\n".join(buf))


def main():
    md = FONTE.read_text(encoding="utf-8")
    # sumário a partir dos H2
    secoes = re.findall(r"^## (.+)$", md, flags=re.M)
    sumario = "".join(
        f'<li><a href="#s{i+1}">{html.escape(s.strip())}</a></li>' for i, s in enumerate(secoes)
    )
    corpo_html = corpo(md)
    # ids nas seções, na ordem
    contador = {"n": 0}

    def _id(m):
        contador["n"] += 1
        return f'<h2 id="s{contador["n"]}">{m.group(1)}</h2>'

    corpo_html = re.sub(r"<h3[^>]*>(.*?)</h3>", _id, corpo_html, flags=re.S)

    palavras = len(md.split())
    def fmt(n):
        return f"{n:,}".replace(",", ".")
    ancoras = len(re.findall(r"`([a-z0-9\-]+)`\s*\(", md))

    H = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>O que vinte e três obras dizem sobre construir com bambu</title>
<meta name="description" content="Estado da arte do bambu estrutural, escrito a partir de 23 obras auditadas contra o original.">
<style>{CSS}</style></head><body><div class="wrap">

<header class="capa">
  <div class="kicker">Acervo Soberania Tecnológica · frente bambu estrutural</div>
  <span class="selo">estado da arte · versão 4</span>
  <h1>O que vinte e três obras dizem<br>— e não dizem —<br>sobre construir com bambu</h1>
  <div class="linha"></div>
  <p class="sub">Um material com resistência suficiente e um sistema com desempenho insuficiente:
  é isso que a literatura reunida neste acervo autoriza afirmar, e é aqui que ela se cala.</p>
  <div class="dados">
    <div><b>23</b>obras lidas na íntegra</div>
    <div><b>2.497</b>páginas de original</div>
    <div><b>{ancoras}</b>afirmações ancoradas</div>
    <div><b>{fmt(palavras)}</b>palavras</div>
  </div>
</header>

<nav class="sumario">
  <div class="rot">Neste texto</div>
  <ol>{sumario}</ol>
</nav>

<article>{corpo_html}</article>

<footer class="fecho">
  <p>Texto derivado de 23 fichas conferidas contra o original, com auditoria adversarial em três rodadas.
  Cada afirmação traz a ficha e a página ao lado; quando a ficha não imprimia localizador, a página foi
  conferida por extração do PDF.</p>
  <p>Estado documental: em revisão. Não homologado. Nada aqui é citação de segunda mão: onde a fonte
  divergiu de si mesma, a divergência está escrita.</p>
</footer>

<a href="#" class="voltar" id="topo-btn">↑ início</a>
<script>window.addEventListener("scroll",()=>{{document.getElementById("topo-btn").classList.toggle("vis",window.scrollY>500)}});</script>
</div></body></html>"""
    SAIDA.write_text(H, encoding="utf-8")
    print(f"HTML: {SAIDA} {len(H.encode())} bytes")
    print(f"seções: {len(secoes)} · âncoras: {ancoras} · palavras: {palavras}")


if __name__ == "__main__":
    main()
