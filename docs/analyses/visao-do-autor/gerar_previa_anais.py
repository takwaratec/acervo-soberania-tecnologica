#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Prévia de leitura do estado da arte dos Anais da pesquisa (2018-2024), no
formato editorial da casa: o mesmo das pr&eacute;vias de bambu-tratamento e
cúpulas geodésicas. O CSS é extraído do molde, não reescrito.

Fonte única: docs/analyses/visao-do-autor/estado-da-arte-anais-da-pesquisa.md
Molde:      docs/analyses/cupulas-geodesicas/estado-da-arte.html
Saída:      docs/analyses/visao-do-autor/PREVIA_estado-da-arte-anais-da-pesquisa.html

Uso:
  python3 docs/analyses/visao-do-autor/gerar_previa_anais.py
  python3 docs/analyses/visao-do-autor/gerar_previa_anais.py --self-test
"""
import html as H
import os
import re
import sys
import unicodedata

def _raiz(caminho):
    atual = os.path.dirname(os.path.abspath(caminho))
    while atual != os.path.dirname(atual):
        if os.path.isdir(os.path.join(atual, "docs", "analyses")):
            return atual
        atual = os.path.dirname(atual)
    raise SystemExit("ABORTADO: raiz do repositório não encontrada")


REPO = _raiz(__file__)
GAVETA = os.path.join(REPO, "docs", "analyses", "visao-do-autor")
FONTE_MD = os.path.join(GAVETA, "estado-da-arte-anais-da-pesquisa.md")
MOLDE = os.path.join(REPO, "docs", "analyses", "cupulas-geodesicas", "estado-da-arte.html")
SAIDA = os.path.join(GAVETA, "PREVIA_estado-da-arte-anais-da-pesquisa.html")

PISO_SECOES = 8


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


# Marca de unidade do corpus: {{[U07], §2.6}} -> span de citação
CIT = re.compile(r"\{\{\[(\w+)\](\s*,\s*([^{}]+?))?\s*\}\}")


def md(md_txt, refs):
    linhas = junta(md_txt.strip().split("\n"))
    out, i, n = [], 0, len(linhas)

    def render(t):
        def subcit(x):
            u, pag = x.group(1), re.sub(r"\s+", " ", (x.group(3) or "").strip())
            pag = re.sub(r"^\s*,\s*", "", pag)
            loc = f", {pag}" if pag else ""
            if u in refs:
                return f' <a class="cit" href="#ref-{u}" title="{H.escape(refs[u], quote=True)}">{u}{loc}</a>'
            return f' <span class="cit">({u}{loc})</span>'

        # troca a marca por sentinelas que sobrevivem ao escape do inline
        marcados = []
        def troca(x):
            marcados.append(subcit(x))
            return f"\x05{len(marcados)-1}\x06"
        t = CIT.sub(troca, t)
        t = inline(t)
        for idx, html in enumerate(marcados):
            t = t.replace(f"\x05{idx}\x06", html)
        return t

        return CIT.sub(rep, t).replace('<span class="cit"> ', '<span class="cit">')

    while i < n:
        s = linhas[i].strip()
        if not s or s in ("---", "***"):
            i += 1
            continue
        mref = re.match(r"^\{\{\[(U\d+)\]\}\}(\s|$)", s)
        if mref and f'id="ref-{mref.group(1)}"' not in "".join(out):
            out.append(f'<span id="ref-{mref.group(1)}"></span>')

        m = re.match(r"^(#{1,6}) ([^\n]+)$", s)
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
                r"^(#{1,6}\s|>|\||```|[-*]\s+|\d+\.\s+|\{\{\[)", linhas[i].strip()):
            buf.append(linhas[i].strip())
            i += 1
        if not buf:
            # nenhum ramo tratou a linha: emite como parágrafo e avança (evita laço infinito)
            buf = [linhas[i].strip()]
            i += 1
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


def refmap(corpo):
    """Unidades citadas: Uxx -> rótulo curto (o texto antes do ponto meio)."""
    refs = {}
    for ln in corpo.split("\n"):
        m = re.match(r"^\{\{\[(U\d+)\]\}\}\s+(.*)$", ln.strip())
        if m:
            rot = m.group(2).split("·")[0].strip().rstrip(".")
            refs[m.group(1)] = rot.replace("`", "")
    return refs


def montar():
    bruto = open(FONTE_MD, encoding="utf-8").read()
    fm, corpo = frontmatter(bruto)
    refs = refmap(corpo)
    if len(refs) < 15:
        raise SystemExit(f"ABORTADO: só {len(refs)} unidades referenciadas")

    molde = open(MOLDE, encoding="utf-8").read()
    m_css = re.search(r"<style>(.*?)</style>", molde, re.S)
    if not m_css:
        raise SystemExit("ABORTADO: molde sem bloco <style>")
    css = m_css.group(1)

    linhas = corpo.split("\n")
    blocos, atual, buf = [], None, []
    for ln in linhas:
        m = re.match(r"^(#{2,3})\s+(.*)$", ln)
        if m and len(m.group(1)) in (2, 3):
            if atual:
                blocos.append((atual[0], atual[1], "\n".join(buf).strip()))
            atual = (len(m.group(1)), m.group(2).strip())
            buf = []
        else:
            buf.append(ln)
    if atual:
        blocos.append((atual[0], atual[1], "\n".join(buf).strip()))

    if len(blocos) < PISO_SECOES:
        raise SystemExit(f"ABORTADO: {len(blocos)} seções, piso {PISO_SECOES}")

    # cada linha de referência "{{[Uxx]}} Rótulo" recebe id próprio para o salto


    html_corpo, nav = [], []
    for nivel, titulo, texto in blocos:
        sid = slug(titulo)
        if nivel == 2:
            html_corpo.append(f'<h1 id="{sid}">{H.escape(titulo)}</h1>\n{md(texto, refs)}')
            nav.append((1, sid, titulo))
        else:
            html_corpo.append(f'<h2 id="{sid}">{H.escape(titulo)}</h2>\n{md(texto, refs)}')
            nav.append((2, sid, titulo))

    nav_html, dentro = [], False
    for lvl, sid, rot in nav:
        if lvl == 1:
            nav_html.append(f'<a class="lvl1" href="#{sid}">{H.escape(rot)}</a>')
            dentro = True
        elif dentro:
            nav_html.append(f'<a class="lvl2" href="#{sid}">{H.escape(rot)}</a>')

    n_cit = len(re.findall(r"\{\{\[U\d+\]", corpo))
    palavras = len(re.findall(r"[A-Za-zÀ-ÿ]{2,}", re.sub(r"`[^`]*`", " ", corpo)))
    titulo = fm.get("titulo", "Estado da arte")
    subtitulo = ("Leitura de conjunto dos Anais da pesquisa e trajetória de extensão (2018–2024): "
                 "o que o corpus sustenta, o que ele derruba e o que fica aberto.")

    doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(titulo)} — prévia — Acervo Soberania Tecnológica</title>
<meta name="description" content="Prévia de leitura do estado da arte dos Anais da pesquisa 2018-2024.">
<style>{css}
#barra {{ position:fixed; top:0; left:0; height:3px; background:var(--destaque); width:0; z-index:9; }}
.cit {{ color:var(--suave); font-size:.86em; }}
.lead {{ font-size:1.04rem; color:#333; }}
.chips {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:11px;
  letter-spacing:.06em; text-transform:uppercase; color:var(--suave); margin:0 0 2.2rem;
  padding-bottom:1rem; border-bottom:1px solid var(--linha); }}
.chips span {{ display:inline; margin-right:14px; }}
.chips .alerta {{ color:#8a3d1e; font-weight:700; }}
footer {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:12px; }}
@media (max-width:900px) {{ #barra {{ height:2px; }} }}
@media print {{ #barra {{ display:none; }} }}
</style></head><body>
<div id="barra"></div>
<div class="wrap">
<nav aria-label="Índice do documento">
<h4>Neste documento</h4>
{chr(10).join(nav_html)}
</nav>
<main>
<h1 id="abertura">{H.escape(titulo)}</h1>
<p class="lead">{H.escape(subtitulo)}</p>
<div class="chips"><span class="alerta">Em revisão documental · não homologado</span><span>{len(refs)} unidades referenciadas</span><span>{n_cit} citações no texto</span><span>{f'{palavras:,}'.replace(',', '.')} palavras</span><span>versão {fm.get('versao','?')}</span></div>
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
    return doc, {"palavras": palavras, "citacoes": n_cit, "secoes": len(blocos), "refs": len(refs)}


def validar_falhas(doc, med):
    print("=" * 68)
    print("VALIDAÇÃO — prévia do estado da arte dos Anais")
    print("=" * 68)
    falhas = []

    def chk(nome, ok, det=""):
        print(f" {nome:<34} {'OK ' if ok else 'FALHA'} {det}")
        if not ok:
            falhas.append(nome)

    chk("1. arquivo único", not re.findall(r'(?:src|href)\s*=\s*["\'](?:https?:)?//', doc), "")

    bruto = open(FONTE_MD, encoding="utf-8").read()
    blocos = len(re.findall(r"^###? ", bruto, flags=re.M))
    chk("2. seções da fonte", med["secoes"] == blocos, f"{med['secoes']}/{blocos}")

    cits = re.findall(r'class="cit"[^>]*>([^<]+)</', doc)
    orfas = [c for c in cits if not re.match(r"U\d+", c)]
    sem_alvo = [u for u in set(re.findall(r'class="cit"[^>]*>(U\d+)', doc)) if f'id="ref-{u}"' not in doc]
    chk("3. citação com unidade e alvo", bool(cits) and not orfas and not sem_alvo,
        f"{len(cits)} citações" + (f" ORFAS={len(orfas)}" if orfas else "") + (f" SEM ALVO={sem_alvo[:3]}" if sem_alvo else ""))

    chk("4. piso de citações", len(cits) >= 20, f"{len(cits)} (piso 20)")

    crus = re.findall(r"\{\{?\[U\d+\]", doc)
    chk("5. marca crua convertida", not crus, f"{len(crus)}")

    chk("6. índice lateral fixo", "position:sticky" in doc, "position:sticky")

    ids = re.findall(r'<a class="lvl[12]" href="#([^"]+)">', doc)
    quebrados = [i for i in ids if f'id="{i}"' not in doc]
    chk("7. índice -> âncoras", bool(ids) and not quebrados, f"{len(ids)} entradas" + (f" {quebrados[:3]}" if quebrados else ""))

    chk("8. sem tarja de cabeçalho", "<header" not in doc, "zero <header>")

    chk("9. markdown cru", "**" not in doc and "<p>#" not in doc, str({"**": doc.count("**")}))

    chk("10. caminho de máquina", "/Users/" not in doc, str(doc.count("/Users/")))

    herdados = sorted(set(re.findall(r"BAM-\d+", doc)))
    chk("11. sem código de ficha herdada", not herdados, str(herdados[:3]))

    andaime = re.findall(r"truncad|extra[cç][aã]o|bastidor|discípulos", doc, flags=re.I)
    chk("12. sem andaime nem bastidor", not andaime, str(sorted(set(andaime))[:3]))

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
    chk("13. estrutura HTML", not (v.e or v.p), f"fecha-errado={len(v.e)} abertas={len(v.p)}")

    chk("14. estado não homologado", "não homologado" in doc, "etiqueta da capa")

    print(f"\n  seções: {med['secoes']} | citações: {med['citacoes']} | unidades: {med['refs']} | "
          f"palavras: {med['palavras']:,} | {os.path.getsize(SAIDA):,} bytes")
    print(f"  saída: {SAIDA}")
    print(f"\nRESULTADO: {'TODOS OS CHECKS VERDES' if not falhas else 'VERMELHO em ' + ', '.join(falhas)}")
    return falhas


def validar(doc, med):
    return not validar_falhas(doc, med)


def self_test():
    doc, med = montar()
    casos = [
        ("citação órfã", "3.", re.sub(r'id="ref-U01"', 'id="ref-U01x"', doc, count=1), med),
        ("marca crua", "5.", doc.replace("</main>", "<p>{{[U01]}}</p></main>", 1), med),
        ("âncora quebrada", "7.", doc.replace('href="#', 'href="#nao-', 1), med),
        ("tarja de cabeçalho", "8.", doc.replace("<main>", '<header class="top"></header><main>', 1), med),
        ("markdown cru", "9.", doc.replace("</main>", "<p>**cru**</p></main>", 1), med),
        ("caminho de máquina", "10.", doc.replace("</main>", "<p>/Users/x</p></main>", 1), med),
        ("tag órfã", "13.", doc.replace("</main>", "<p><section></main>", 1), med),
        ("estado homologado", "14.", doc.replace("não homologado", "homologado"), med),
        ("código de ficha herdada", "11.", doc.replace("</main>", "<p>BAM-055</p></main>", 1), med),
        ("andaime de bastidor", "12.", doc.replace("</main>", "<p>a tabela saiu truncada na extração</p></main>", 1), med),
    ]
    base = validar_falhas(doc, med)
    print(f"\n  base: {len(base)} falha(s)" + (f" — {base}" if base else " (nenhuma)"))
    ok = True
    for nome, esperado, alt, m in casos:
        if alt == doc:
            print(f"  AUTO-TESTE INCONCLUSIVO: {nome} (a injeção não alterou o documento)")
            ok = False
            continue
        novas = [f for f in validar_falhas(alt, m) if f not in base]
        if not novas:
            print(f"  AUTO-TESTE FALHOU: '{nome}' não produziu falha nova")
            ok = False
        elif not any(f.startswith(esperado) for f in novas):
            print(f"  AUTO-TESTE FALHOU: '{nome}' caiu em {novas}, esperado check {esperado}")
            ok = False
        else:
            acusado = [f for f in novas if f.startswith(esperado)][0]
            print(f"  ok  {nome:<26} → {acusado}")
    print(f"\nAUTO-TESTE: {'todo defeito caiu no check que devia acusá-lo' if ok else 'HÁ CHECK CEGO OU CASO MAL ATRIBUÍDO'}")
    return ok


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(0 if self_test() else 1)
    doc, med = montar()
    sys.exit(0 if validar(doc, med) else 1)
