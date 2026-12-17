#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LEITURA PÚBLICA — a peça do estado da arte do tratamento do bambu e os três apêndices, na edição de
leitura: sem nota de governança, sem bastidor de produção e sem declaração de auditoria.

Textos-fonte: os arquivos LEITURA_*.md desta gaveta (derivados, em linguagem de leitor; o registro
auditado fica nos arquivos originais, que este gerador não lê).
Casco, CSS e conversor vêm do gerador da prévia: o casco não se reescreve.

Saída: LEITURA_tratamento-bambu-peca-e-apendices.html
Uso:   python3 docs/analyses/bambu-tratamento/gerar_leitura_com_apendices.py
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

PECA = "LEITURA_estado-da-arte-tratamento-bambu.md"
APENDICES = [
    ("A", "ap-cadeia", "Apêndice A · Cadeia de risco dos insumos", "LEITURA_apendice-cadeia-e-risco.md"),
    ("B", "ap-acabamentos", "Apêndice B · Acabamentos e preservativos externos", "LEITURA_apendice-acabamentos.md"),
    ("C", "ap-ipbc", "Apêndice C · Quem fabrica o IPBC e quem detém a patente", "LEITURA_apendice-camada3-camada4-ipbc.md"),
]

# termos que não podem aparecer no texto do leitor
PROIBIDOS = ["não homologado", "nao homologado", "homologação", "homologacao", "gaveta", "acervo",
             "custódia", "custodia", "sha-256", "sha256", "auditor", "revisão documental",
             "revisao documental", "edição de leitura", "backstage", "bastidor"]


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
    """O texto entre o título do arquivo e a primeira seção (nota de fronteira, em citação)."""
    corte = corpo.find("\n## ")
    if corte < 0:
        return ""
    txt = corpo[:corte]
    txt = re.sub(r"^#\s+.*$", "", txt, flags=re.M)
    return txt.strip()


def com_tabela_rolavel(html):
    return re.sub(r"<table>.*?</table>",
                  lambda m: '<div class="tw" style="overflow-x:auto">' + m.group(0) + "</div>",
                  html, flags=re.S)


def montar():
    bruto = open(os.path.join(GAVETA, PECA), encoding="utf-8").read()
    fm, corpo_peca = P.frontmatter(bruto)
    refs = P.bibliografia(corpo_peca)

    molde = open(P.MOLDE, encoding="utf-8").read()
    m_css = re.search(r"<style>(.*?)</style>", molde, re.S)
    if not m_css:
        raise SystemExit("ABORTADO: molde sem bloco <style>")
    css = m_css.group(1)

    html_corpo, nav = [], []
    for nivel, titulo, texto in secoes(corpo_peca):
        sid = P.slug(titulo)
        tag = "h1" if nivel == 2 else "h2"
        html_corpo.append(f'<{tag} id="{sid}">{H.escape(titulo)}</{tag}>\n{com_tabela_rolavel(P.md(texto, refs))}')
        nav.append(f'<a class="lvl{1 if nivel == 2 else 2}" href="#{sid}">{H.escape(titulo)}</a>')

    for letra, prefixo, rotulo, arquivo in APENDICES:
        raw = open(os.path.join(GAVETA, arquivo), encoding="utf-8").read()
        _, corpo = P.frontmatter(raw)
        blocos = secoes(corpo)
        pre = abertura(corpo)
        html_corpo.append('<div class="fronteira"></div>')
        html_corpo.append(f'<p class="parte">{H.escape(rotulo)}</p>')
        if pre:
            html_corpo.append(com_tabela_rolavel(P.md(pre, refs)))
        for nivel, titulo, texto in blocos:
            sid = prefixo + "--" + P.slug(titulo)
            tag = "h1" if nivel == 2 else "h2"
            html_corpo.append(f'<{tag} id="{sid}">{H.escape(titulo)}</{tag}>\n{com_tabela_rolavel(P.md(texto, refs))}')
        achou = False
        for nivel, titulo, _ in blocos:
            if nivel != 2:
                continue
            sid = prefixo + "--" + P.slug(titulo)
            if not achou:
                nav.append(f'<a class="lvl1" href="#{sid}">{H.escape(rotulo)}</a>')
                achou = True
            nav.append(f'<a class="lvl2" href="#{sid}">{H.escape(titulo)}</a>')

    n_peca = len(secoes(corpo_peca))
    n_total = n_peca + sum(len(secoes(P.frontmatter(open(os.path.join(GAVETA, a), encoding="utf-8").read())[1]))
                           for _, _, _, a in APENDICES)

    titulo = fm.get("titulo", "Estado da arte")
    subtitulo = ("O que as obras reunidas medem sobre durabilidade, exposição, perdas por lixiviação e destino do "
                 "resíduo no tratamento químico do bambu.")

    doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(titulo)}</title>
<meta name="description" content="{H.escape(subtitulo)}">
<style>{css}
#barra {{ position:fixed; top:0; left:0; height:3px; background:var(--destaque); width:0; z-index:9; }}
.cit {{ color:var(--suave); }}
.lead {{ font-size:1.04rem; color:#333; }}
footer {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:12px; }}
main p.ref {{ text-indent:-1.4em; padding-left:1.4em; margin-bottom:.7rem; font-size:.94rem; }}
.fronteira {{ margin:3.4rem 0 1.2rem; border-top:2px solid var(--destaque); }}
p.parte {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:.78rem;
  letter-spacing:.14em; text-transform:uppercase; color:var(--destaque); margin:.2rem 0 1.4rem; font-weight:700; }}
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
{chr(10).join(html_corpo)}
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
    print("VALIDAÇÃO — leitura pública, peça e apêndices")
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
    chk("3. sem tarja de cabeçalho", "<header" not in doc)
    chk("4. markdown cru", "**" not in doc and "<p>#" not in doc, str(doc.count("**")))
    chk("5. caminho de máquina", "/Users/" not in doc and "_privado" not in doc)
    crus = re.findall(r"\{\{?\[\d+\]|\{\{\[", doc)
    chk("6. marca crua convertida", not crus, str(len(crus)))

    texto = re.sub(r"<style.*?</style>", " ", doc, flags=re.S)
    texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S)
    texto = re.sub(r"<[^>]+>", " ", texto)
    texto = re.sub(r"\s+", " ", texto).lower()
    achados = [t for t in PROIBIDOS if t in texto]
    chk("7. sem bastidor nem governança", not achados, str(achados[:4]))
    chk("8. sem hash no texto", not re.search(r"\b[0-9a-f]{16,}\b", texto), "")
    chk("9. sem travessão", "—" not in texto and "–" not in texto, "")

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
    chk("10. estrutura HTML", not (v.e or v.p), f"fecha-errado={len(v.e)} abertas={len(v.p)}")

    n_ids = len(set(re.findall(r'<h[12] id="([^"]+)"', doc))) - 1
    chk("11. uma âncora por seção", n_ids == med["secoes"], f"{n_ids}/{med['secoes']}")

    print(f"\n  seções: {med['secoes']} (peça {med['peca']}) | {os.path.getsize(SAIDA):,} bytes")
    print(f"  saída: {SAIDA}")
    print(f"\nRESULTADO: {'TODOS OS CHECKS VERDES' if not falhas else 'VERMELHO em ' + ', '.join(falhas)}")
    return falhas


if __name__ == "__main__":
    doc, med = montar()
    sys.exit(0 if not validar(doc, med) else 1)
