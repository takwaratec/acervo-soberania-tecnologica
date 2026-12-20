#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
REVISÃO EM HTML do capítulo da mamona (gaveta mamona-agroenergia), no molde editorial da casa.

Fonte única: docs/analyses/mamona-agroenergia/CAPITULO_MAMONA_GRAXAS_COMBUSTIVEL_RICINA_20261216.md
Molde (CSS): docs/analyses/cupulas-geodesicas/estado-da-arte.html
Conversor:   docs/analyses/bambu-tratamento/gerar_previa_tratamento.py (P.md, P.frontmatter, P.slug)
Saída:       docs/analyses/mamona-agroenergia/REVISAO_capitulo-mamona.html

Uso:
  python3 docs/analyses/mamona-agroenergia/gerar_revisao_mamona.py
"""
import html as H
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "bambu-tratamento"))
import gerar_previa_tratamento as P  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
GAVETA = os.path.join(RAIZ, "docs", "analyses", "mamona-agroenergia")
FONTE = os.path.join(GAVETA, "CAPITULO_MAMONA_GRAXAS_COMBUSTIVEL_RICINA_20261216.md")
MOLDE = os.path.join(RAIZ, "docs", "analyses", "cupulas-geodesicas", "estado-da-arte.html")
SAIDA = os.path.join(GAVETA, "REVISAO_capitulo-mamona.html")

SUBTITULO = ("A planta e o óleo que dão origem ao PU vegetal; o sabão da graxa de lítio; os motores "
             "rotativos; o biodiesel e a barreira da viscosidade; o mercado (Índia ~90%, Brasil ~2%); "
             "a ricina e a distinção com o antraz.")


def secoes(corpo):
    blocos, atual, buf = [], None, []
    for ln in corpo.split("\n"):
        m = re.match(r"^(#{2,3})\s+(.*)$", ln)
        if m:
            if atual:
                blocos.append((atual[0], atual[1], "\n".join(buf).strip()))
            atual = (len(m.group(1)), m.group(2).strip())
            buf = []
        else:
            buf.append(ln)
    if atual:
        blocos.append((atual[0], atual[1], "\n".join(buf).strip()))
    return blocos


def abertura(corpo):
    corte = corpo.find("\n## ")
    if corte < 0:
        return ""
    txt = corpo[:corte]
    txt = re.sub(r"^#\s+.*$", "", txt, flags=re.M)
    return txt.strip()


def links(html):
    """Converte [texto](alvo.md) que o conversor não trata em âncora relativa (mesma pasta da gaveta)."""
    return re.sub(r"\[([^\]\n]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', html)


def tabela_rolavel(html):
    html = links(html)
    return re.sub(r"<table>.*?</table>",
                  lambda m: '<div class="tw" style="overflow-x:auto">' + m.group(0) + "</div>",
                  html, flags=re.S)


def montar():
    bruto = open(FONTE, encoding="utf-8").read()
    fm, corpo = P.frontmatter(bruto)
    # 17/12/2026: o conversor da casa (gerar_previa_tratamento) passou a citaçao ABNT autor-data;
    # refmap() saiu da API e entrou bibliografia(). O capítulo já está em autor-data.
    refs = P.bibliografia(corpo) if hasattr(P, "bibliografia") else None

    molde = open(MOLDE, encoding="utf-8").read()
    m = re.search(r"<style>(.*?)</style>", molde, re.S)
    if not m:
        raise SystemExit("ABORTADO: molde sem bloco <style>")
    css = m.group(1)

    titulo = fm.get("titulo", "A mamona por inteiro")
    if ":" in titulo:
        titulo_curto = titulo.split(":")[0].strip()
    else:
        titulo_curto = titulo

    blocos = secoes(corpo)
    pre = abertura(corpo)

    html_corpo, nav = [], []
    for nivel, t, texto in blocos:
        sid = P.slug(t)
        tag = "h2" if nivel == 2 else "h3"
        html_corpo.append(f'<{tag} id="{sid}">{H.escape(t)}</{tag}>\n{tabela_rolavel(P.md(texto, refs))}')
        nav.append(f'<a class="lvl{1 if nivel == 2 else 2}" href="#{sid}">{H.escape(t)}</a>')

    n_palavras = len(re.findall(r"\w+", corpo))
    n_tabelas = len(re.findall(r"<table>", "\n".join(html_corpo)))
    n_sec = sum(1 for n, _, _ in blocos if n == 2)

    doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(titulo_curto)} — revisão</title>
<meta name="author" content="Fabio F. Resck">
<meta name="description" content="{H.escape(SUBTITULO)}">
<style>{css}
#barra {{ position:fixed; top:0; left:0; height:3px; background:var(--destaque); width:0; z-index:9; }}
.cit {{ color:var(--suave); }}
.lead {{ font-size:1.04rem; color:#333; }}
main p.ref {{ text-indent:-1.4em; padding-left:1.4em; margin-bottom:.7rem; font-size:.94rem; }}
main {{ min-width:0; }}
.tw {{ max-width:100%; }}
.kicker {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:.72rem;
  letter-spacing:.16em; text-transform:uppercase; color:var(--destaque); font-weight:700; margin:0 0 .7rem; }}
.chips {{ display:flex; flex-wrap:wrap; gap:6px; margin:.2rem 0 2rem; }}
.chips span {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:11.5px;
  color:var(--suave); border:1px solid var(--linha); border-radius:999px; padding:3px 10px; }}
footer {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:12px; }}
@media (max-width:900px) {{ #barra {{ height:2px; }} }}
@media print {{ #barra {{ display:none; }} }}
</style></head><body>
<div id="barra"></div>
<div class="wrap">
<nav aria-label="Índice do documento">
<h4>Neste documento</h4>
{chr(10).join(nav)}
</nav>
<main>
<p class="kicker">Revisão · MAMONA-AGROENERGIA · 16 de dezembro de 2026</p>
<h1 id="abertura">{H.escape(titulo)}</h1>
<div class="chips"><span>{n_sec} seções</span><span>{n_tabelas} tabelas</span><span>{n_palavras} palavras</span><span>texto em revisão documental</span></div>
<div class="lead">{tabela_rolavel(P.md(pre, refs))}</div>
{chr(10).join(html_corpo)}
<footer>
<p>Texto em revisão documental, não homologado. Fonte canônica: <code>docs/analyses/mamona-agroenergia/CAPITULO_MAMONA_GRAXAS_COMBUSTIVEL_RICINA_20261216.md</code>.
Preparado por Fabio F. Resck com assistência documental de agente de IA, sujeito a revisão humana.</p>
</footer>
</main></div>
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
</body></html>
"""
    open(SAIDA, "w", encoding="utf-8").write(doc)
    return doc, {"secoes": len(blocos), "sec": n_sec, "tabelas": n_tabelas}


def validar(doc, med):
    print("=" * 68)
    print("VALIDAÇÃO — revisão HTML do capítulo da mamona")
    print("=" * 68)
    falhas = []

    def chk(nome, ok, det=""):
        print(f" {nome:<36} {'OK ' if ok else 'FALHA'} {det}")
        if not ok:
            falhas.append(nome)

    chk("1. arquivo único", not re.findall(r'(?:src|href)\s*=\s*["\'](?:https?:)?//', doc))
    ids = re.findall(r'<a class="lvl[12]" href="#([^"]+)">', doc)
    quebrados = [i for i in ids if f'id="{i}"' not in doc]
    chk("2. índice -> âncoras", bool(ids) and not quebrados, f"{len(ids)} entradas {quebrados[:3]}")
    chk("3. markdown cru", "**" not in doc and "<p>#" not in doc, str(doc.count("**")))
    # o texto nomeia a pasta local de fontes (_privado/...), que é caminho relativo ao clone; o que não pode
    # aparecer é caminho absoluto de máquina ("/Users/...") nem file://.
    chk("4. sem caminho absoluto de máquina", "/Users/" not in doc and "file://" not in doc, "")
    chk("5. sem tag sem fechar", doc.count("<table>") == doc.count("</table>"), "")

    from html.parser import HTMLParser
    VOID = {"meta", "br", "hr", "img", "link", "input", "source", "col", "area", "base", "embed", "param", "track", "wbr"}

    class V(HTMLParser):
        def __init__(s):
            super().__init__()
            s.p, s.e = [], []

        def handle_starttag(s, tag, attrs):
            if tag not in VOID:
                s.p.append(tag)

        def handle_endtag(s, tag):
            if tag in VOID:
                return
            if s.p and s.p[-1] == tag:
                s.p.pop()
            else:
                s.e.append(tag)

    v = V()
    v.feed(doc)
    chk("6. estrutura HTML", not (v.e or v.p), f"fecha-errado={len(v.e)} abertas={len(v.p)}")

    n_ids = len(set(re.findall(r'<h[23] id="([^"]+)"', doc)))
    chk("7. uma âncora por seção", n_ids == med["secoes"], f"{n_ids}/{med['secoes']}")

    print(f"\n  seções: {med['sec']} (### dentro delas) | tabelas: {med['tabelas']} | {os.path.getsize(SAIDA):,} bytes")
    print(f"  saída: {SAIDA}")
    print(f"\nRESULTADO: {'TODOS OS CHECKS VERDES' if not falhas else 'VERMELHO em ' + ', '.join(falhas)}")
    return falhas


if __name__ == "__main__":
    doc, med = montar()
    sys.exit(0 if not validar(doc, med) else 1)
