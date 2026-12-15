#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LEITURA — a peça do estado da arte do tratamento do bambu (v12) com os três apêndices,
num único HTML navegável. Casca, CSS e conversor vêm do gerador da prévia: não se reescreve o casco.

Fontes: docs/analyses/bambu-tratamento/
  estado-da-arte-tratamento-bambu.md      (peça v12)
  APENDICE_CADEIA_E_RISCO_20261213.md
  APENDICE_ACABAMENTOS_20261214.md
  CAMADA3_CAMADA4_IPBC_20261214.md
Saída: LEITURA_tratamento-bambu-peca-e-apendices.html

Uso:
  python3 docs/analyses/bambu-tratamento/gerar_leitura_com_apendices.py
"""
import html as H
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gerar_previa_tratamento as P  # noqa: E402

GAVETA = P.GAVETA
SAIDA = os.path.join(GAVETA, "LEITURA_tratamento-bambu-peca-e-apendices.html")

PECA = "estado-da-arte-tratamento-bambu.md"
APENDICES = [
    ("A", "ap-cadeia", "Apêndice A — Cadeia de risco dos insumos", "APENDICE_CADEIA_E_RISCO_20261213.md"),
    ("B", "ap-acabamentos", "Apêndice B — Acabamentos e preservativos externos", "APENDICE_ACABAMENTOS_20261214.md"),
    ("C", "ap-ipbc", "Apêndice C — Camadas 3 e 4 do IPBC", "CAMADA3_CAMADA4_IPBC_20261214.md"),
]


def secoes(corpo):
    """Divide em blocos (nível, título, corpo) nas fronteiras de '## ' e '### '."""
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


def preambulo(corpo):
    """Texto entre o título do arquivo e a primeira seção: o '> **O que esta peça é**' dos apêndices."""
    corte = corpo.find("\n## ")
    if corte < 0:
        return ""
    txt = corpo[:corte]
    txt = re.sub(r"^#\s+.*$", "", txt, flags=re.M)
    return txt.strip()


def com_tabela_rolavel(html):
    """Toda tabela entra em div com rolagem horizontal: tabela larga vira barra na página inteira."""
    return re.sub(r"<table>.*?</table>",
                  lambda m: '<div class="tw" style="overflow-x:auto">' + m.group(0) + "</div>",
                  html, flags=re.S)


def montar():
    bruto = open(os.path.join(GAVETA, PECA), encoding="utf-8").read()
    fm, corpo_peca = P.frontmatter(bruto)
    refs = P.refmap(corpo_peca)

    molde = open(P.MOLDE, encoding="utf-8").read()
    m_css = re.search(r"<style>(.*?)</style>", molde, re.S)
    if not m_css:
        raise SystemExit("ABORTADO: molde sem bloco <style>")
    css = m_css.group(1)

    html_corpo = []
    for nivel, titulo, texto in secoes(corpo_peca):
        sid = P.slug(titulo)
        if nivel == 2:
            html_corpo.append(f'<h1 id="{sid}">{H.escape(titulo)}</h1>\n{com_tabela_rolavel(P.md(texto, refs))}')
        else:
            html_corpo.append(f'<h2 id="{sid}">{H.escape(titulo)}</h2>\n{com_tabela_rolavel(P.md(texto, refs))}')

    n_peca = len(secoes(corpo_peca))

    for letra, prefixo, rotulo, arquivo in APENDICES:
        raw = open(os.path.join(GAVETA, arquivo), encoding="utf-8").read()
        fma, corpo = P.frontmatter(raw)
        blocos = secoes(corpo)
        pre = preambulo(corpo)
        html_corpo.append(f'<div class="fronteira"></div>')
        html_corpo.append(f'<p class="parte">{H.escape(rotulo)}</p>')
        if pre:
            html_corpo.append(com_tabela_rolavel(P.md(pre, refs)))
        for nivel, titulo, texto in blocos:
            sid = prefixo + "--" + P.slug(titulo)
            if nivel == 2:
                html_corpo.append(f'<h1 id="{sid}">{H.escape(titulo)}</h1>\n{com_tabela_rolavel(P.md(texto, refs))}')
            else:
                html_corpo.append(f'<h2 id="{sid}">{H.escape(titulo)}</h2>\n{com_tabela_rolavel(P.md(texto, refs))}')

    n_total = n_peca + sum(len(secoes(P.frontmatter(open(os.path.join(GAVETA, a), encoding="utf-8").read())[1]))
                           for _, _, _, a in APENDICES)

    # ---- índice
    nav = []
    for nivel, titulo, _ in secoes(corpo_peca):
        sid = P.slug(titulo)
        if nivel == 2:
            nav.append(f'<a class="lvl1" href="#{sid}">{H.escape(titulo)}</a>')
        else:
            nav.append(f'<a class="lvl2" href="#{sid}">{H.escape(titulo)}</a>')
    nav.append('<a class="lvl1 grupo" href="#abertura">Apêndices</a>')
    for letra, prefixo, rotulo, arquivo in APENDICES:
        raw = open(os.path.join(GAVETA, arquivo), encoding="utf-8").read()
        _, corpo = P.frontmatter(raw)
        prim = True
        for nivel, titulo, _ in secoes(corpo):
            if nivel != 2:
                continue
            sid = prefixo + "--" + P.slug(titulo)
            if prim:
                nav.append(f'<a class="lvl2 forte" href="#{sid}">{H.escape(rotulo)}</a>')
                prim = False
            nav.append(f'<a class="lvl3" href="#{sid}">{H.escape(titulo)}</a>')

    titulo = fm.get("titulo", "Estado da arte")
    subtitulo = ("O que as obras reunidas medem sobre durabilidade, exposição, perdas por lixiviação e destino do "
                 "resíduo no tratamento químico do bambu — com os apêndices de cadeia de risco, de acabamentos "
                 "e de cadeia do IPBC.")

    doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(titulo)} — peça e apêndices — Acervo Soberania Tecnológica</title>
<meta name="description" content="Peça de leitura do estado da arte do tratamento químico do bambu, com os três apêndices.">
<style>{css}
#barra {{ position:fixed; top:0; left:0; height:3px; background:var(--destaque); width:0; z-index:9; }}
.cit {{ color:var(--suave); }}
.lead {{ font-size:1.04rem; color:#333; }}
.chips {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:11px;
  letter-spacing:.06em; text-transform:uppercase; color:var(--suave); margin:0 0 2.2rem;
  padding-bottom:1rem; border-bottom:1px solid var(--linha); }}
.chips span {{ display:inline; margin-right:14px; }}
.chips .alerta {{ color:#8a3d1e; font-weight:700; }}
footer {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:12px; }}
main p.ref {{ text-indent:-1.4em; padding-left:1.4em; margin-bottom:.7rem; font-size:.94rem; }}
.fronteira {{ margin:3.4rem 0 1.2rem; border-top:2px solid var(--destaque); }}
p.parte {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:.78rem;
  letter-spacing:.14em; text-transform:uppercase; color:var(--destaque); margin:.2rem 0 1.4rem; font-weight:700; }}
nav a.lvl3 {{ padding-left:1.9rem; font-size:.84em; opacity:.82; }}
nav a.lvl2.forte {{ font-weight:600; }}
nav a.grupo {{ margin-top:.8rem; font-weight:700; }}
#grupo-apendices {{ scroll-margin-top:1rem; }}
main {{ min-width:0; }}
.tw {{ max-width:100%; }}
@media (max-width:900px) {{ #barra {{ height:2px; }} }}
@media print {{ #barra {{ display:none; }} .fronteira {{ page-break-before:always; border:0; }} }}
</style></head><body>
<div id="barra"></div>
<div class="wrap">
<nav aria-label="Índice do documento">
<h4>Neste documento</h4>
{chr(10).join(nav)}
</nav>
<main>
<h1 id="abertura">{H.escape(titulo)}</h1>
<p class="lead">{H.escape(subtitulo)}</p>
<div class="chips"><span class="alerta">Em revisão documental · não homologado</span><span>{n_total} seções</span><span>{len(APENDICES)} apêndices</span><span>versão {fm.get('versao','?')} da peça</span></div>
<span id="grupo-apendices"></span>
{chr(10).join(html_corpo)}
<footer>Acervo Soberania Tecnológica — peça de leitura do estado da arte do tratamento químico do bambu.
Reúne o manuscrito e os três apêndices; não substitui o registro da gaveta.</footer>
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
    return doc, {"secoes": n_total, "peca": n_peca}


def validar(doc, med):
    print("=" * 68)
    print("VALIDAÇÃO — leitura com apêndices")
    print("=" * 68)
    falhas = []

    def chk(nome, ok, det=""):
        print(f" {nome:<36} {'OK ' if ok else 'FALHA'} {det}")
        if not ok:
            falhas.append(nome)

    chk("1. arquivo único", not re.findall(r'(?:src|href)\s*=\s*["\'](?:https?:)?//', doc))
    ids = re.findall(r'<a class="lvl[123][^"]*" href="#([^"]+)">', doc)
    quebrados = [i for i in ids if f'id="{i}"' not in doc]
    chk("2. índice -> âncoras", bool(ids) and not quebrados, f"{len(ids)} entradas {quebrados[:3]}")
    chk("3. sem tarja de cabeçalho", "<header" not in doc)
    chk("4. markdown cru", "**" not in doc and "<p>#" not in doc, str(doc.count("**")))
    chk("5. caminho de máquina", "/Users/" not in doc)
    crus = re.findall(r"\{\{?\[\d+\]|\{\{\[", doc)
    chk("6. marca crua convertida", not crus, str(len(crus)))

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
    chk("7. estrutura HTML", not (v.e or v.p), f"fecha-errado={len(v.e)} abertas={len(v.p)}")
    chk("8. estado não homologado", "não homologado" in doc)

    # contagem: toda seção-fonte (## e ###) vira âncora própria
    n_ids = len(set(re.findall(r'<h[12] id="([^"]+)"', doc)))
    n_ids -= 1 if 'id="abertura"' in doc else 0
    chk("9. uma âncora por seção", n_ids == med["secoes"], f"{n_ids}/{med['secoes']}")

    print(f"\n  seções: {med['secoes']} (peça {med['peca']}) | {os.path.getsize(SAIDA):,} bytes")
    print(f"  saída: {SAIDA}")
    print(f"\nRESULTADO: {'TODOS OS CHECKS VERDES' if not falhas else 'VERMELHO em ' + ', '.join(falhas)}")
    return falhas


if __name__ == "__main__":
    doc, med = montar()
    sys.exit(0 if not validar(doc, med) else 1)
