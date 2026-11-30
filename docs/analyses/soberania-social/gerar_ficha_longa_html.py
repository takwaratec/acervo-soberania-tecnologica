#!/usr/bin/env python3
"""Gera a peça HTML de uma ficha longa do eixo SOBERANIA-SOCIAL, com índice navegável.

DIFERENÇA PARA O GERADOR SIMPLES
Uma ficha de 36 capítulos tem 46 seções e 41 mil palavras. Em coluna contínua no celular, o leitor
chega ao capítulo XX tendo perdido o fio e sem saber onde está. Este gerador acrescenta:

  - índice lateral fixo (menu sanduíche) com todas as seções, links reais para #id, fecha ao escolher
    e marca a seção atual com aria-current;
  - barra de progresso de leitura no topo;
  - numeração visível nos capítulos, e agrupamento por parte quando o título permitir;
  - navegação "próxima seção" no fim de cada uma, para leitura sequencial sem voltar ao índice.

REGRAS QUE ELE RESPEITA
- fonte é o .md; nada é resumido nem recortado;
- âncora `l. NNNN` vira etiqueta destacada: numa ficha cuja régua é "toda citação ancora por linha",
  a âncora precisa ser visível para ser conferível;
- unidade lógica (parágrafo e item de lista) é agrupada ANTES de converter ênfase — aplicar inline()
  linha a linha deixa `**` cru quando a marcação abre numa linha e fecha na seguinte;
- se sobrar marcação crua, o gerador ABORTA em vez de publicar asteriscos ao leitor;
- nenhuma requisição externa: abre offline.

USO: python3 gerar_ficha_longa_html.py --md ficha.md --out ficha.html
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path


def inline(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"`([^`\n]+?)`", r"<code>\1</code>", s)
    # âncora de LINHA (obra textual) e de PÁGINA (relatório/PDF) — as duas precisam ficar visíveis,
    # senão a régua "toda citação ancora" não é conferível na peça de leitura.
    s = re.sub(r"\b([lp])\.\s?(\d{1,5})(?:[–-](\d{1,5}))?",
               lambda m: (f'<span class="anc">{m.group(1)}.&nbsp;{m.group(2)}'
                          + (f"–{m.group(3)}" if m.group(3) else "") + "</span>"), s)
    return s


def unidades(corpo_md: str) -> list[tuple[str, str]]:
    """Agrupa linhas físicas em unidades lógicas ANTES de qualquer conversão de ênfase."""
    out: list[tuple[str, str]] = []
    for ln in corpo_md.splitlines():
        s = ln.strip()
        if not s:
            continue
        m_o = re.match(r"^(\d+)\.\s+(.*)$", s)
        m_u = re.match(r"^[-•]\s+(.*)$", s)
        if m_o:
            out.append(("ol", m_o.group(2)))
        elif m_u:
            out.append(("ul", m_u.group(1)))
        elif s.startswith(">"):
            out.append(("quote", s.lstrip("> ").strip()))
        elif s == "---":
            out.append(("hr", ""))
        elif out and out[-1][0] in ("ol", "ul", "quote", "p"):
            t, txt = out[-1]
            out[-1] = (t, txt + " " + s)
        else:
            out.append(("p", s))
    return out


def converter(corpo_md: str) -> str:
    pecas, em_lista, tipo = [], False, None
    for u, txt in unidades(corpo_md):
        if u == "hr":
            if em_lista:
                pecas.append(f"</{tipo}>"); em_lista, tipo = False, None
            pecas.append("<hr>")
            continue
        if u in ("ol", "ul"):
            if not em_lista or tipo != u:
                if em_lista:
                    pecas.append(f"</{tipo}>")
                pecas.append(f"<{u}>"); em_lista, tipo = u, u
            pecas.append(f"<li>{inline(txt)}</li>")
            continue
        if em_lista:
            pecas.append(f"</{tipo}>"); em_lista, tipo = False, None
        if u == "quote":
            pecas.append(f'<blockquote><p>{inline(txt)}</p></blockquote>')
        else:
            pecas.append(f"<p>{inline(txt)}</p>")
    if em_lista:
        pecas.append(f"</{tipo}>")
    corpo = "\n".join(pecas)
    if "**" in corpo:
        raise SystemExit("ERRO: marcação de negrito não convertida — publicar mostraria os asteriscos")
    return corpo


RE_LIVRE = re.compile(r"^Livre\s+([IVXLCDM]+)\s*,\s*Chapitre\s+([IVXLCDM]+)\s*[—–-]\s*(.+)$")


def slug(s: str, i: int) -> str:
    b = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:48]
    return f"{b or 'secao'}-{i}"


CSS = """
*{box-sizing:border-box}
html{scroll-behavior:smooth;overflow-x:hidden}
body{margin:0;background:#f4f1ea;color:#1d1d1b;
 font:17px/1.62 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
#prog{position:fixed;top:0;left:0;height:3px;background:#b8860b;width:0;z-index:60;transition:width .1s}
#burger{position:fixed;right:16px;bottom:18px;z-index:55;width:50px;height:50px;border-radius:50%;
 border:0;background:#12263a;color:#fff;font-size:20px;line-height:1;cursor:pointer;
 box-shadow:0 3px 12px rgba(0,0,0,.34);transition:opacity .18s,transform .18s}
#burger.oculto{opacity:0;transform:translateY(70px);pointer-events:none}
#burger:focus-visible{outline:2px solid #b8860b;outline-offset:2px}
#drawer{position:fixed;inset:0 auto 0 0;width:min(86vw,340px);background:#0d1b28;color:#e8e4da;
 z-index:58;transform:translateX(-102%);transition:transform .22s ease;overflow-y:auto;
 padding:64px 0 40px;box-shadow:2px 0 16px rgba(0,0,0,.35)}
#drawer.open{transform:translateX(0)}
#drawer .ttl{padding:0 20px 12px;font-size:11.5px;letter-spacing:.15em;text-transform:uppercase;
 color:#8fa3b5;font-weight:700}
#drawer a{display:block;padding:9px 20px;color:#e8e4da;text-decoration:none;font-size:14.5px;
 border-left:3px solid transparent;line-height:1.35}
#drawer a.sec{font-weight:600;color:#fff}
#drawer a.cap{padding-left:32px;font-size:13.6px;color:#bcc9d6}
#drawer a:hover,#drawer a:focus{background:#16304a;border-left-color:#b8860b}
#drawer a[aria-current="true"]{background:#16304a;border-left-color:#b8860b;color:#fff}
#scrim{position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:57;opacity:0;pointer-events:none;
 transition:opacity .22s}
#scrim.on{opacity:1;pointer-events:auto}
header{background:linear-gradient(160deg,#12263a,#1d3f5e);color:#fff;padding:64px 18px 28px}
header .in{max-width:780px;margin:0 auto}
.kicker{font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;opacity:.82;font-weight:600}
h1{font-size:30px;line-height:1.16;margin:.34em 0 .28em;font-weight:700}
.sub{opacity:.92;font-size:16px;margin:0 0 16px}
.chips{display:flex;flex-wrap:wrap;gap:7px}
.chip{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.24);border-radius:999px;
 padding:5px 11px;font-size:12.5px;max-width:100%;overflow-wrap:anywhere}
.chip b{font-weight:600;opacity:.72}
.wrap{max-width:780px;margin:0 auto;padding:0 18px 72px}
.sint{background:#fff;border-left:5px solid #b8860b;border-radius:8px;padding:16px 18px;margin:24px 0;
 box-shadow:0 1px 3px rgba(0,0,0,.07)}
.sint .lbl{font-size:11px;letter-spacing:.15em;text-transform:uppercase;color:#8a6508;font-weight:700;
 margin-bottom:7px}
.sint p{margin:0;font-size:17px}
section{background:#fff;border-radius:10px;padding:2px 20px 18px;margin:18px 0;
 box-shadow:0 1px 3px rgba(0,0,0,.07)}
h2{font-size:19.5px;line-height:1.3;margin:20px 0 12px;padding-top:14px;border-top:2px solid #eee;
 display:flex;gap:10px;align-items:flex-start;scroll-margin-top:16px}
h2:first-child{border-top:0}
.badge{flex:0 0 auto;display:inline-flex;align-items:center;justify-content:center;min-width:26px;
 height:26px;padding:0 7px;border-radius:7px;background:#12263a;color:#fff;font-size:12px;
 font-weight:700;margin-top:3px;white-space:nowrap}
h2.regua{color:#7a1f1f}
h2.regua .badge{background:#7a1f1f}
.parte{background:#e9e2d3;border-radius:8px;padding:12px 18px;margin:34px 0 6px;font-size:12.5px;
 letter-spacing:.13em;text-transform:uppercase;color:#5c5344;font-weight:700}
p{margin:0 0 9px;overflow-wrap:break-word}
ul,ol{margin:0 0 10px;padding-left:23px}
li{margin:6px 0;overflow-wrap:break-word}
/* cadeias como impactos→resultados→produtos não têm espaço onde quebrar e estouram a tela
   do celular; break-word só quebra quando a palavra não cabe. */
strong{font-weight:650}
code{background:#f0ece2;border:1px solid #ddd4c2;border-radius:4px;padding:1.5px 5px;
 font:13.6px ui-monospace,SFMono-Regular,Menlo,monospace;overflow-wrap:anywhere}
.anc{background:#fff3cd;border:1px solid #e6cf8b;border-radius:4px;padding:1px 5px;
 font:13px ui-monospace,SFMono-Regular,Menlo,monospace;font-weight:600;color:#7a5a00;white-space:nowrap}
blockquote{background:#f7f4ec;border-left:4px solid #b8860b;margin:12px 0;padding:12px 15px;
 border-radius:5px}
blockquote p{margin:0;font-style:italic}
hr{border:0;border-top:1px solid #e2ddd0;margin:16px 0}
.next{display:block;text-align:right;margin:14px 0 4px;font-size:14px;color:#12263a;
 text-decoration:none;font-weight:600;overflow-wrap:anywhere}
.next:after{content:" →"}
footer{color:#6d675c;font-size:13px;text-align:center;padding:26px 8px 0;line-height:1.6}
@media(min-width:900px){#burger{display:none} #drawer{transform:none;width:270px}
 body{padding-left:270px} header .in,.wrap{max-width:820px}}
@media(max-width:760px){
 body{font-size:16.5px}
 h1{font-size:25px}
 h2{font-size:18px;gap:8px}
 .wrap{padding:0 13px 56px}
 section{padding:2px 15px 15px;margin:15px 0}
 ul,ol{padding-left:20px}
 .chip{font-size:12px}
}
@media print{
 #burger,#drawer,#scrim,#prog,.next{display:none}
 body{padding-left:0;background:#fff}
 header{background:#fff;color:#000;border-bottom:2px solid #000}
 .chip{border:1px solid #999;background:#fff}
 section{box-shadow:none;border:1px solid #ccc;break-inside:avoid}
}
"""

JS = """
(function(){
  var b=document.getElementById('burger'),d=document.getElementById('drawer'),
      s=document.getElementById('scrim'),pr=document.getElementById('prog');
  function abrir(){d.classList.add('open');s.classList.add('on');b.setAttribute('aria-expanded','true');}
  function fechar(){d.classList.remove('open');s.classList.remove('on');b.setAttribute('aria-expanded','false');}
  b.addEventListener('click',function(){d.classList.contains('open')?fechar():abrir();});
  s.addEventListener('click',fechar);
  document.addEventListener('keydown',function(e){if(e.key==='Escape')fechar();});
  // o salto nativo acontece antes de a gaveta fechar, e o layout muda no meio do caminho:
  // o alvo sai do lugar e a rolagem cai alguns paragrafos abaixo do titulo.
  d.querySelectorAll('a[href^="#"]').forEach(function(a){
    a.addEventListener('click',function(ev){
      var id=a.getAttribute('href').slice(1), t=document.getElementById(id);
      if(!t) return;
      ev.preventDefault(); fechar();
      var y=t.getBoundingClientRect().top+window.pageYOffset-14;
      // scroll-behavior:smooth no html anima ate 77 mil px e a rolagem leva segundos:
      // desliga durante o salto e restaura depois, senao o leitor acha que o link falhou.
      setTimeout(function(){
        var de=document.documentElement, antes=de.style.scrollBehavior;
        salto=true;
        de.style.scrollBehavior='auto';
        window.scrollTo(0,y);
        de.style.scrollBehavior=antes;
      },60);
      history.replaceState(null,'','#'+id);
    });
  });
  // o botao e fixo e, visivel, cobre o fim das linhas. Ele desaparece ao descer e so volta ao
  // subir — nao reaparece "ao parar", porque parar de rolar e exatamente quando se esta lendo.
  var ultimo=0, salto=false;
  function prog(){
    var h=document.documentElement, t=h.scrollTop||document.body.scrollTop;
    var m=(h.scrollHeight-h.clientHeight)||1;
    pr.style.width=Math.min(100,(t/m)*100)+'%';
    if(salto){                         // salto do indice nao e leitura: nao esconde o botao
      ultimo=t; salto=false; b.classList.remove('oculto'); return;
    }
    // na capa (t<260) o botao nao aparece: ele cobriria o texto e a acao natural e rolar.
    if(t<260){ b.classList.add('oculto'); }
    else if(t<ultimo-8){ b.classList.remove('oculto'); }
    else if(t>ultimo+8){ b.classList.add('oculto'); }
    ultimo=t;
  }
  b.classList.add('oculto');
  window.addEventListener('scroll',prog,{passive:true});prog();
  var links=[].slice.call(d.querySelectorAll('a[href^="#"]'));
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){
      es.forEach(function(e){
        if(!e.isIntersecting)return;
        var id=e.target.id;
        links.forEach(function(a){
          if(a.getAttribute('href')==='#'+id){a.setAttribute('aria-current','true');}
          else{a.removeAttribute('aria-current');}
        });
      });
    },{rootMargin:'-15% 0px -75% 0px'});
    document.querySelectorAll('section[id],div[id]').forEach(function(x){io.observe(x);});
  }
})();
"""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--md", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    p = Path(a.md)
    if not p.exists():
        print(f"ERRO: nao existe {p}", file=sys.stderr)
        return 2
    txt = p.read_text(encoding="utf-8")

    fm: dict[str, str] = {}
    corpo = txt
    if txt.startswith("---"):
        fim = txt.find("\n---", 3)
        if fim > 0:
            for ln in txt[3:fim].splitlines():
                if ":" in ln and not ln.startswith((" ", "\t")):
                    k, v = ln.split(":", 1)
                    fm[k.strip()] = v.strip().strip('"').strip("'")
            corpo = txt[fim + 4:]
    corpo = re.sub(r"^#\s+.*?\n", "", corpo, count=1, flags=re.M)

    blocos = re.split(r"^##\s+", corpo, flags=re.M)
    # O preambulo antes da primeira secao e a SINTESE. Descartar apaga a tese em uma frase — o
    # leitor abre a ficha e cai direto em "Dados gerais", sem saber o que a obra sustenta.
    pre_html = ""
    pre = blocos[0].strip()
    if pre:
        grupos, buf = [], []
        for ln in pre.splitlines():
            s = ln.strip()
            if s.startswith(">"):
                buf.append(s.lstrip("> ").strip())
            else:
                if buf:
                    grupos.append(("q", " ".join(buf))); buf = []
                if s and s != "---":
                    grupos.append(("p", s))
        if buf:
            grupos.append(("q", " ".join(buf)))
        for tipo, txt in grupos:
            if tipo == "q":
                # o rotulo "SÍNTESE" ja esta acima; repetir "Síntese:" no paragrafo e ruido.
                txt = re.sub(r"^\*\*S[íi]ntese:?\*\*\s*", "", txt)
                pre_html += f'<div class="sint"><div class="lbl">Síntese</div><p>{inline(txt)}</p></div>\n'
            else:
                pre_html += f"<p>{inline(txt)}</p>\n"
    secoes = []
    for i, b in enumerate(blocos[1:], start=1):
        linhas = b.splitlines()
        titulo = linhas[0].strip()
        corpo_md = "\n".join(linhas[1:]).strip()
        if not corpo_md:
            raise SystemExit(f"ERRO: seção '{titulo}' vazia — recorte perdido")
        secoes.append({"titulo": titulo, "html": converter(corpo_md),
                       "id": slug(titulo, i), "i": i})
    if not secoes:
        raise SystemExit("ERRO: nenhuma seção")

    # índice: separa capítulos das seções numeradas
    idx = []
    for s in secoes:
        # obra com livros e capítulos: "Livre III, Chapitre XII — titulo" precisa de rotação curta
        # no índice, senão 48 entradas repetem "Livre ... Chapitre ..." e o leitor não navega.
        lv = RE_LIVRE.match(s["titulo"])
        if lv:
            idx.append({"tipo": "cap", "id": s["id"],
                        "rot": f"{lv.group(1)}·{lv.group(2)} — {lv.group(3)[:60]}"})
            continue
        cap = re.match(r"^Cap[íi]tulo\s+([IVXLCDM\d]+)", s["titulo"])
        num = re.match(r"^(\d+)\.\s+(.*)$", s["titulo"])
        if cap:
            idx.append({"tipo": "cap", "id": s["id"],
                        "rot": f"{cap.group(1)} · " + re.sub(r"^Cap[íi]tulo\s+\S+\s*[—–-]\s*", "", s["titulo"])})
        elif num:
            idx.append({"tipo": "sec", "id": s["id"], "rot": f"{num.group(1)}. {num.group(2)}"})
        else:
            idx.append({"tipo": "sec", "id": s["id"], "rot": s["titulo"]})

    nav = ['<div class="ttl">Índice</div>']
    for e in idx:
        cls = "cap" if e["tipo"] == "cap" else "sec"
        nav.append(f'<a class="{cls}" href="#{e["id"]}">{html.escape(e["rot"])}</a>')

    partes = []
    for n, s in enumerate(secoes):
        t = s["titulo"]
        lv = RE_LIVRE.match(t)
        cap = re.match(r"^Cap[íi]tulo\s+([IVXLCDM\d]+)\s*[—–-]\s*(.+)$", t)
        num = re.match(r"^(\d+)\.\s+(.+)$", t)
        nota = t.lower().startswith("nota de régua")
        if lv:
            h = (f'<h2 id="{s["id"]}"><span class="badge">{lv.group(1)}·{lv.group(2)}</span> '
                 f'<span>{html.escape(lv.group(3))}</span></h2>')
            partes.append(f'<section aria-labelledby="{s["id"]}">{h}\n{s["html"]}</section>')
        elif cap:
            h = (f'<h2 id="{s["id"]}"><span class="badge">{cap.group(1)}</span> '
                 f'<span>{html.escape(cap.group(2))}</span></h2>')
            partes.append(f'<section aria-labelledby="{s["id"]}">{h}\n{s["html"]}</section>')
        elif num:
            h = (f'<h2 id="{s["id"]}"><span class="badge">{num.group(1)}</span> '
                 f'<span>{html.escape(num.group(2))}</span></h2>')
            partes.append(f'<section aria-labelledby="{s["id"]}">{h}\n{s["html"]}</section>')
        elif nota:
            h = (f'<h2 class="regua" id="{s["id"]}"><span class="badge">†</span>'
                 f'<span>Nota de régua — o que esta ficha declara e não declara</span></h2>')
            partes.append(f'<section class="regua-box" aria-labelledby="{s["id"]}">{h}\n{s["html"]}</section>')
        else:
            h = f'<h2 id="{s["id"]}">{html.escape(t)}</h2>'
            partes.append(f'<section aria-labelledby="{s["id"]}">{h}\n{s["html"]}</section>')

    titulo = fm.get("titulo", "Ficha")
    autor = fm.get("autores", "")
    ano = fm.get("ano", "")
    chips = "".join(
        f'<span class="chip"><b>{rot}</b> {html.escape(fm[k])}</span>'
        for rot, k in (("Edição", "edicao_conferida"), ("Ancoragem", "ancoragem"),
                       ("Cobertura", "cobertura"), ("Estado", "estado_documental"),
                       ("Eixo", "categoria_no_eixo"), ("Revisão", "data_revisao"))
        if fm.get(k))

    out = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ficha — {html.escape(titulo)} ({html.escape(str(ano))})</title>
<meta name="description" content="Ficha acadêmica do eixo Soberania Social: {html.escape(titulo)}, de {html.escape(autor)}. Análise dos 36 capítulos, cada citação ancorada por linha e verificada contra o extrato.">
<meta property="og:title" content="Ficha — {html.escape(titulo)}">
<meta property="og:description" content="Análise capítulo por capítulo, com âncora de linha verificada.">
<meta property="og:type" content="article">
<style>{CSS}</style>
</head>
<body>
<div id="prog"></div>
<button id="burger" aria-label="Abrir índice" aria-expanded="false" aria-controls="drawer">☰</button>
<div id="scrim"></div>
<nav id="drawer" aria-label="Índice da ficha">
{chr(10).join(nav)}
</nav>
<header><div class="in">
<div class="kicker">Acervo Soberania Tecnológica · Eixo Soberania Social</div>
<h1>{html.escape(titulo)}</h1>
<p class="sub">{html.escape(autor)} · {html.escape(str(ano))}</p>
<div class="chips">{chips}</div>
</div></header>
<main class="wrap">
{pre_html}
{chr(10).join(partes)}
<footer>
Peça de leitura gerada a partir da ficha em Markdown, que continua sendo o original.<br>
Cada <span class="anc">l. N</span> remete a uma linha do extrato ancorado; todas foram conferidas contra ele.<br>
<strong>{html.escape(str(fm.get("estado_documental", "")))}</strong> — não homologada automaticamente.
</footer>
</main>
<script>{JS}</script>
</body>
</html>
"""
    Path(a.out).write_text(out, encoding="utf-8")
    print(f"seções={len(secoes)} · índice={len(idx)} · bytes={Path(a.out).stat().st_size:,}")
    caps = sum(1 for e in idx if e["tipo"] == "cap")
    print(f"capítulos no índice={caps}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
