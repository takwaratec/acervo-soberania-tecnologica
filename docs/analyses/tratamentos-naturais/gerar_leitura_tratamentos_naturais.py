#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LEITURA — o estado da arte dos tratamentos naturais do bambu em prosa, na edição de leitor:
arquivo único, offline, no molde do estado da arte de bambu-tratamento.

Textos-fonte: os LEITURA_*.md desta gaveta.
Casco, CSS e conversor vêm do gerador da prévia de bambu-tratamento.

Saída: LEITURA_estado-da-arte-tratamentos-naturais.html
Uso:   python3 docs/analyses/tratamentos-naturais/gerar_leitura_tratamentos_naturais.py
"""
import html as H
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "bambu-tratamento"))
import gerar_previa_tratamento as P  # noqa: E402
sys.path.insert(0, os.path.join(HERE, "..", "bambu-tratamento"))
import gerar_leitura_com_apendices as G  # noqa: E402

P.SIGLAS.update({
    "BELLO BAMBOO": "Bello Bamboo",
    "PESTHAMA": "Pesthama",
    "LIFE WITH BAMBOO": "Life with Bamboo",
    "IMPERVEG": "Imperveg",
    "INDIAN FORESTER": "Indian Forester",
})

GAVETA = HERE
SAIDA = os.path.join(GAVETA, "LEITURA_estado-da-arte-tratamentos-naturais.html")

PECA = "LEITURA_estado-da-arte-tratamentos-naturais.md"
APENDICES = []

PROIBIDOS = ["não homologado", "nao homologado", "homologação", "homologacao", "gaveta", "acervo",
             "custódia", "custodia", "sha-256", "sha256", "auditor", "revisão documental",
             "revisao documental", "edição de leitura", "backstage", "bastidor"]

SUBTITULO = ("O que a pesquisa mede sobre preservar o bambu sem biocida de risco: o regime legal, o campo "
             "eco-friendly, o tanino e o boro, o forno com vapor saturado, o produto de prateleira e os catalisadores.")


def secoes(corpo):
    return G.secoes(corpo)


def abertura(corpo):
    return G.abertura(corpo)


def com_tabela_rolavel(html):
    return G.com_tabela_rolavel(html)


def _refmap(corpo):
    """Mapa [n] -> (autor, ano) da lista numerada do .md.

    Local desde a v13 do gerador de bambu-tratamento, que deixou de expor P.refmap
    (lá a citação passou a Autor-ano-página). Esta gaveta ainda numera {{[n]}}.
    """
    refs = {}
    for ln in corpo.split("\n"):
        m = re.match(r"^\[(\d+)\]\s+(.*)$", ln.strip())
        if not m:
            continue
        num, resto = int(m.group(1)), m.group(2)
        anos = re.findall(r"\b(1[89]\d\d|20\d\d)\b", resto)
        if not anos:
            continue
        refs[num] = (P.autores(resto.split("*")[0]), anos[0])
    return refs



# --- conversor legado {{[n]}} ------------------------------------------------
# A v13 de gerar_previa_tratamento (bambu-tratamento) passou a citar em Autor-ano-página
# e removeu a conversao de {{[n]}} de P.md e P.refmap. Esta gaveta ainda numera {{[n]}},
# entao o conversor vem da versao anterior do gerador (commit 2e32d4fb^).
_CIT_LEGADO = re.compile(r"\{\{\[(\d+)\](\s*,\s*([^{}]+?))?\s*\}\}")


def md_local(md_txt, refs):
    linhas = P.junta(md_txt.strip().split("\n"))
    out, i, n = [], 0, len(linhas)

    def render(t):
        t = P.inline(t)

        def rep(m):
            num = int(m.group(1))
            pag = re.sub(r"\s+", " ", (m.group(3) or "").strip())
            autor, ano = refs.get(num, ("?", "?"))
            pag = re.sub(r"^\s*,\s*", "", pag)
            if re.search(r"pp?\.\s*\d", pag):
                return f' <span class="cit">({autor}, {ano}, {pag})</span>'
            if pag:
                return f' <span class="cit">({autor}, {ano}, ao que se refere {pag})</span>'
            return f' <span class="cit">({autor}, {ano})</span>'

        return _CIT_LEGADO.sub(rep, t).replace('<span class="cit"> ', '<span class="cit">')

    while i < n:
        s = linhas[i].strip()
        if not s or s in ("---", "***"):
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            nivel = min(max(len(m.group(1)), 2), 4)
            out.append(f"<h{nivel}>{render(m.group(2))}</h{nivel}>")
            i += 1
            continue
        if s.startswith("|") and i + 1 < n and re.match(r"^\|[\s:\-|]+\|?$", linhas[i + 1].strip()):
            def cels(lin):
                lin = lin.strip().strip("|")
                r, cur, dentro = [], "", False
                for ch in lin:
                    if ch == "`":
                        dentro = not dentro
                        cur += ch
                    elif ch == "|" and not dentro:
                        r.append(cur.strip())
                        cur = ""
                    else:
                        cur += ch
                r.append(cur.strip())
                return r
            cab = cels(s)
            i += 2
            rows = []
            while i < n and linhas[i].strip().startswith("|"):
                c = cels(linhas[i])
                if len(c) == len(cab):
                    rows.append(c)
                i += 1
            th = "".join(f"<th>{render(c)}</th>" for c in cab)
            tr = "".join("<tr>" + "".join(f"<td>{render(x)}</td>" for x in r) + "</tr>" for r in rows)
            out.append(f"<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>")
            continue
        if s.startswith(">"):
            buf = []
            while i < n and linhas[i].strip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", linhas[i]))
                i += 1
            out.append("<blockquote>" + md_local("\n".join(buf), refs) + "</blockquote>")
            continue
        if re.match(r"^([-*]|\d+\.)\s+", s):
            tag = "ol" if re.match(r"^\d+\.", s) else "ul"
            itens = []
            while i < n and linhas[i].strip() and re.match(r"^([-*]|\d+\.)\s+", linhas[i].strip()):
                itens.append(re.sub(r"^([-*]|\d+\.)\s+", "", linhas[i].strip()))
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{render(x)}</li>" for x in itens) + f"</{tag}>")
            continue
        buf = []
        while i < n and linhas[i].strip() and not re.match(
                r"^(#{1,6}\s|>|\||```|[-*]\s+|\d+\.\s+)", linhas[i].strip()):
            buf.append(linhas[i].strip())
            i += 1
        if buf:
            out.append(f"<p>{render(' '.join(buf))}</p>")
    return "\n".join(out)


def montar():
    bruto = open(os.path.join(GAVETA, PECA), encoding="utf-8").read()
    fm, corpo_peca = P.frontmatter(bruto)
    refs = _refmap(corpo_peca)
    for _ln in corpo_peca.split('\n'):
        _m = re.match(r'^\[(\d+)\]\s+(.*)$', _ln.strip())
        if not _m:
            continue
        _n, _resto = int(_m.group(1)), _m.group(2)
        if _n in refs:
            continue
        _autor = None
        for _chave, _nome in (('PIMENTEL', 'Pimentel'), ('PESTHAMA', 'Pesthama'), ('IMPERVEG', 'Imperveg'), ('TECNOVEG', 'Tecnoveg'), ('NACCACHE', 'Naccache')):
            if _resto.upper().startswith(_chave):
                _autor = _nome
                break
        if _autor:
            refs[_n] = (_autor, 's.d.')

    molde = open(P.MOLDE, encoding="utf-8").read()
    m_css = re.search(r"<style>(.*?)</style>", molde, re.S)
    if not m_css:
        raise SystemExit("ABORTADO: molde sem bloco <style>")
    css = m_css.group(1)

    html_corpo, nav = [], []
    for nivel, titulo, texto in secoes(corpo_peca):
        sid = P.slug(titulo)
        tag = "h1" if nivel == 2 else "h2"
        html_corpo.append(f'<{tag} id="{sid}">{H.escape(titulo)}</{tag}>\n{com_tabela_rolavel(md_local(texto, refs))}')
        nav.append(f'<a class="lvl{1 if nivel == 2 else 2}" href="#{sid}">{H.escape(titulo)}</a>')

    for letra, prefixo, rotulo, arquivo in APENDICES:
        raw = open(os.path.join(GAVETA, arquivo), encoding="utf-8").read()
        _, corpo = P.frontmatter(raw)
        blocos = secoes(corpo)
        pre = abertura(corpo)
        html_corpo.append('<div class="fronteira"></div>')
        html_corpo.append(f'<p class="parte">{H.escape(rotulo)}</p>')
        if pre:
            html_corpo.append(com_tabela_rolavel(md_local(pre, refs)))
        for nivel, titulo, texto in blocos:
            sid = prefixo + "--" + P.slug(titulo)
            tag = "h1" if nivel == 2 else "h2"
            html_corpo.append(f'<{tag} id="{sid}">{H.escape(titulo)}</{tag}>\n{com_tabela_rolavel(md_local(texto, refs))}')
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

    titulo = fm.get("titulo", "Tratamentos naturais do bambu")

    doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(titulo)}</title>
<meta name="description" content="{H.escape(SUBTITULO)}">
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
<p class="lead">{H.escape(SUBTITULO)}</p>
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
    print("VALIDAÇÃO — leitura do estado da arte dos tratamentos naturais")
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
    chk("8. sem hash no texto", not re.search(r"\b(?<![0-9a-f/])[0-9a-f]{32,}\b", re.sub(r"10\.\d{4,9}/[^\s]+", "", texto)), "")
    chk("9. sem travessão", "\u2014" not in texto, f"\u2014={texto.count(chr(8212))} faixas-en={texto.count(chr(8211))}")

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
