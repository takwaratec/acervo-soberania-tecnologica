#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LEITURA PÚBLICA — o estado da arte do tratamento sustentável do bambu, na edição de leitura: sem nota de
governança, sem bastidor de produção e sem declaração de auditoria.

Texto-fonte: LEITURA_estado-da-arte-tratamento-sustentavel.md (derivado, em linguagem de leitor; o registro
auditado fica em estado-da-arte-tratamento-sustentavel.md, que este gerador não lê).
Casco, CSS e conversor vêm do molde da prévia: o casco não se reescreve.

Saída: LEITURA_tratamento-sustentavel.html
Uso:   python3 docs/analyses/bambu-tratamento-sustentavel/gerar_leitura_tratamento_sustentavel.py
"""
import html as H
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))


def _raiz(caminho):
    atual = os.path.dirname(os.path.abspath(caminho))
    while atual != os.path.dirname(atual):
        if os.path.isdir(os.path.join(atual, "docs", "analyses")):
            return atual
        atual = os.path.dirname(atual)
    raise SystemExit("ABORTADO: raiz do repositório não encontrada")


REPO = _raiz(__file__)
GAVETA = os.path.join(REPO, "docs", "analyses", "bambu-tratamento-sustentavel")
MOLDE = os.path.join(REPO, "docs", "analyses", "cupulas-geodesicas", "estado-da-arte.html")
PECA = "LEITURA_estado-da-arte-tratamento-sustentavel.md"
SAIDA = os.path.join(GAVETA, "LEITURA_tratamento-sustentavel.html")

# termos que não podem aparecer no texto do leitor
PROIBIDOS = ["não homologado", "nao homologado", "homologação", "homologacao", "gaveta", "acervo",
             "custódia", "custodia", "sha-256", "sha256", "auditor", "revisão documental",
             "revisao documental", "edição de leitura", "backstage", "bastidor"]


def slug(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()


def inline(s):
    s = re.sub(r"\*\*(.+?)\*\*", lambda m: "\x03" + m.group(1) + "\x04", s)
    s = re.sub(r"`([^`]+)`", lambda m: "\x01" + H.escape(m.group(1)) + "\x02", s)
    s = H.escape(s, quote=False)
    s = re.sub(r"(?<![\w*\x03])\*([^*\n\x03\x04]+?)\*(?![\w*])", r"<em>\1</em>", s)
    s = s.replace("\x03", "<strong>").replace("\x04", "</strong>")
    return s.replace("\x01", "<code>").replace("\x02", "</code>")


def junta(linhas):
    abre = re.compile(r"^(#{1,6}\s|>|\||```|[-*]\s+|\d+\.\s+|\{\{\[)")
    out = []
    for ln in linhas:
        if ln.strip() and not abre.match(ln.strip()) and out and out[-1].strip():
            out[-1] = out[-1].rstrip() + " " + ln.strip()
        else:
            out.append(ln)
    return out


# A peça cita no corpo em Autor-ano-página (ABNT autor-data). A leitura não reescreve a citação: só a
# embrulha em <span class="cit"> para a mesma tipografia e para os checks.
CIT = re.compile(
    r"\(([A-ZÁÉÍÓÚÂÊÔÃÕÇ][^()]*?"
    r"(?:,\s*(?:1[89]|20)\d\d[a-z]?|,\s*s\.\s*d\.)[^()]*)\)"
)


def md(md_txt, refs=None):
    linhas = junta(md_txt.strip().split("\n"))
    out, i, n = [], 0, len(linhas)

    def render(t):
        t = inline(t)
        return CIT.sub(lambda m: f'<span class="cit">({m.group(1)})</span>', t)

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
            corpo = []
            while i < n and linhas[i].strip().startswith("|"):
                c = cels(linhas[i])
                if len(c) == len(cab):
                    corpo.append(c)
                i += 1
            th = "".join(f"<th>{render(c)}</th>" for c in cab)
            tr = "".join("<tr>" + "".join(f"<td>{render(x)}</td>" for x in r) + "</tr>" for r in corpo)
            out.append(f"<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>")
            continue
        if s.startswith(">"):
            buf = []
            while i < n and linhas[i].strip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", linhas[i]))
                i += 1
            out.append("<blockquote>" + md("\n".join(buf), refs) + "</blockquote>")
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


def frontmatter(t):
    if not t.startswith("---"):
        return {}, t
    fim = t.find("\n---", 3)
    d = {}
    for ln in t[3:fim].split("\n"):
        m = re.match(r"^([a-z_]+):\s*(.*)$", ln.strip())
        if m:
            d[m.group(1)] = m.group(2).strip().strip('"')
    return d, t[fim + 4:].lstrip("\n")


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


def montar():
    bruto = open(os.path.join(GAVETA, PECA), encoding="utf-8").read()
    fm, corpo = frontmatter(bruto)

    molde = open(MOLDE, encoding="utf-8").read()
    m_css = re.search(r"<style>(.*?)</style>", molde, re.S)
    if not m_css:
        raise SystemExit("ABORTADO: molde sem bloco <style>")
    css = m_css.group(1)

    blocos = secoes(corpo)
    html_corpo, nav = [], []
    for nivel, titulo, texto in blocos:
        sid = slug(titulo)
        tag = "h1" if nivel == 2 else "h2"
        html_corpo.append(f'<{tag} id="{sid}">{H.escape(titulo)}</{tag}>\n{md(texto)}')
        nav.append(f'<a class="lvl{1 if nivel == 2 else 2}" href="#{sid}">{H.escape(titulo)}</a>')

    titulo = fm.get("titulo", "Estado da arte")
    subtitulo = fm.get("subtitulo", "Estado da arte para leitor não especialista")

    doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(titulo)}</title>
<meta name="description" content="Leitura do estado da arte do tratamento sustentável do bambu: pirolenhoso, vinagre pirolisado e bi-óleo.">
<style>{css}
#barra {{ position:fixed; top:0; left:0; height:3px; background:var(--destaque); width:0; z-index:9; }}
.cit {{ color:var(--suave); }}
.lead {{ font-size:1.04rem; color:#333; }}
footer {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:12px; }}
main p.ref {{ text-indent:-1.4em; padding-left:1.4em; margin-bottom:.7rem; font-size:.94rem; }}
main {{ min-width:0; }}
.tw {{ max-width:100%; }}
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
    return doc, {"secoes": len(blocos), "peca": len(blocos)}


def validar(doc, med):
    print("=" * 68)
    print("VALIDAÇÃO — leitura pública do tratamento sustentável")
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

    print(f"\n  seções: {med['secoes']} | {os.path.getsize(SAIDA):,} bytes")
    print(f"  saída: {SAIDA}")
    print(f"\nRESULTADO: {'TODOS OS CHECKS VERDES' if not falhas else 'VERMELHO em ' + ', '.join(falhas)}")
    return falhas


if __name__ == "__main__":
    doc, med = montar()
    sys.exit(0 if not validar(doc, med) else 1)
