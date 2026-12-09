#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Prévia do estado da arte do tratamento do bambu, no formato editorial da casa
(o mesmo da peça de estado da arte de cúpulas geodésicas): coluna de leitura com
índice lateral fixo, barra de progresso no topo, citação no corpo com autor, ano
e página, e bibliografia ao final.

Fonte única: docs/analyses/bambu-tratamento/estado-da-arte-tratamento-bambu.md
Molde:      docs/analyses/cupulas-geodesicas/estado-da-arte.html (CSS extraído, não reescrito)
Saída:      docs/analyses/bambu-tratamento/PREVIA_estado-da-arte-tratamento.html
"""
import html as H
import os
import re
import sys
import unicodedata

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAVETA = os.path.join(REPO, "docs", "analyses", "bambu-tratamento")
FONTE_MD = os.path.join(GAVETA, "estado-da-arte-tratamento-bambu.md")
MOLDE = os.path.join(REPO, "docs", "analyses", "cupulas-geodesicas", "estado-da-arte.html")
SAIDA = os.path.join(GAVETA, "PREVIA_estado-da-arte-tratamento.html")

TITULO = "Qual tratamento, para qual uso"
SUBTITULO = (
             "O que 31 obras medem sobre durabilidade, exposição e custo do tratamento químico do bambu, "
             "e por que a escolha se faz pelo uso, não pelo produto.")
PISO_SECOES = 10
PISO_CITACOES = 40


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


def junta_quebras(linhas):
    abre = re.compile(r"^(#{1,6}\s|>|\||```|[-*]\s+|\d+\.\s+|\{\{\[)")
    out = []
    for ln in linhas:
        if ln.strip() and not abre.match(ln.strip()) and out and out[-1].strip():
            out[-1] = out[-1].rstrip() + " " + ln.strip()
        else:
            out.append(ln)
    return out


CIT_RE = re.compile(r"\{\{\[(\d+)\](\s*,\s*p\.\s*[\d,\se]+)?\s*\}\}")


def md_para_html(md, refmap):
    """Markdown do manuscrito para HTML. `{{[n]}}` vira citação com autor, ano e página."""
    md = md.strip()
    linhas = junta_quebras(md.split("\n"))
    out, i, n = [], 0, len(linhas)

    def render(txt):
        txt = inline(txt)

        def multi(m):
            num = int(m.group(1))
            pag = re.sub(r"\s+", " ", (m.group(2) or "").strip()).lstrip(",").strip()
            autor, ano = refmap.get(num, ("?", "?"))
            pag = re.sub(r"p\.\s*", "p. ", pag)
            return f' <span class="cit">({autor}, {ano}{(", " + pag) if pag else ""})</span>'

        return CIT_RE.sub(multi, txt)

    while i < n:
        s = linhas[i].strip()
        if not s:
            i += 1
            continue
        if s in ("---", "***"):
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
            out.append("<blockquote>" + md_para_html("\n".join(buf), refmap) + "</blockquote>")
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


def le_frontmatter(md):
    if not md.startswith("---"):
        return {}, md
    fim = md.find("\n---", 3)
    d = {}
    for ln in md[3:fim].split("\n"):
        m = re.match(r"^([a-z_]+):\s*(.*)$", ln.strip())
        if m:
            d[m.group(1)] = m.group(2).strip().strip('"')
    return d, md[fim + 4:].lstrip("\n")


def autores_curtos(autores):
    """'ARAÚJO, L. M. de; GIANELLI, B. F.' -> 'Araújo et al.'"""
    blocos = [b.strip() for b in autores.split(";") if b.strip()]
    if not blocos:
        return autores.strip()
    prim = blocos[0]
    sobrenome = prim.split(",")[0].strip() if "," in prim else prim.split()[0]
    sobrenome = sobrenome.strip(".").capitalize()
    if len(sobrenome.split()) > 4:
        sobrenome = sobrenome.split()[0]
    return sobrenome + (" et al." if len(blocos) > 1 else "")


def bibliografia(corpo):
    refs = {}
    for ln in corpo.split("\n"):
        m = re.match(r"^\[(\d+)\]\s+(.*)$", ln.strip())
        if not m:
            continue
        num, resto = int(m.group(1)), m.group(2)
        anos = re.findall(r"\b(1[89]\d\d|20\d\d)\b", resto)
        if not anos:
            continue
        antes_titulo = resto.split("*")[0]
        refs[num] = (autores_curtos(antes_titulo), anos[-1] if not antes_titulo else anos[0])
    return refs


def montar():
    md = open(FONTE_MD, encoding="utf-8").read()
    fm, corpo = le_frontmatter(md)
    refmap = bibliografia(corpo)
    if len(refmap) < 10:
        raise SystemExit(f"ABORTADO: só {len(refmap)} entradas de bibliografia lidas")

    molde = open(MOLDE, encoding="utf-8").read()
    m_css = re.search(r"<style>(.*?)</style>", molde, re.S)
    if not m_css:
        raise SystemExit("ABORTADO: molde sem bloco <style>")
    css_base = m_css.group(1)

    if "\n## " not in corpo:
        raise SystemExit("ABORTADO: fonte sem seções '## '")
    preambulo, resto = corpo.split("\n## ", 1)
    resto = "\n## " + resto
    secs = []
    for bloco in re.split(r"^## ", resto, flags=re.M)[1:]:
        titulo, _, texto = bloco.partition("\n")
        secs.append((titulo.strip(), texto.strip()))
    if len(secs) < PISO_SECOES:
        raise SystemExit(f"ABORTADO: {len(secs)} seções, piso {PISO_SECOES}")

    abertura = re.sub(r"^# .+$", "", preambulo, flags=re.M).strip()

    corpo_html, nav2 = [], []
    for tit, texto in secs:
        num = re.match(r"^(\d+)\.\s*(.*)$", tit)
        if num:
            rotulo = f"{num.group(1)}. {num.group(2)}"
            sid = slug(f"{num.group(1)}-{num.group(2)}")
            nav2.append((int(num.group(1)), sid, rotulo))
            corpo_html.append(f'<h2 id="{sid}">{H.escape(rotulo)}</h2>\n{md_para_html(texto, refmap)}')
        else:
            sid = "bibliografia" if tit.startswith("Bibliografia") else slug(tit)
            corpo_html.append(f'<h1 id="{sid}">{H.escape(tit)}</h1>\n{md_para_html(texto, refmap)}')

    grupos = [("Parte I. A conta do custo ambiental", 1, 5),
              ("Parte II. A escolha pelo uso", 6, 7),
              ("Parte III. O que o corpus mostra", 8, 11),
              ("Parte IV. O que se sabe, e o que não", 12, 99)]
    nav = ["<h4>Neste documento</h4>", '<a class="lvl1" href="#abertura">Abertura</a>']
    for g, a, b in grupos:
        itens = [(s, t) for n, s, t in nav2 if a <= n <= b]
        if not itens:
            continue
        nav.append(f'<span class="grupo">{H.escape(g)}</span>')
        nav += [f'<a class="lvl2" href="#{s}">{H.escape(t)}</a>' for s, t in itens]
    nav.append('<a class="lvl1" href="#bibliografia">Bibliografia consultada</a>')
    nav_html = "\n".join(nav)

    n_cit = len(re.findall(r"\{\{\[\d+\]", corpo))
    palavras = len(re.findall(r"[A-Za-zÀ-ÿ]{2,}", re.sub(r"`[^`]*`", " ", corpo)))
    n_refs = len(refmap)

    html = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(TITULO)} — prévia — Acervo Soberania Tecnológica</title>
<meta name="description" content="Prévia de leitura do estado da arte do tratamento do bambu, composta a partir das {fm.get('fontes_custodiadas', '?')} fichas da gaveta.">
<style>{css_base}
/* barra de progresso de leitura, fixa no topo */
#barra {{ position:fixed; top:0; left:0; height:3px; background:var(--destaque); width:0; z-index:9; }}
nav .grupo {{ display:block; margin:16px 0 4px; font-size:10.5px; letter-spacing:.1em;
  text-transform:uppercase; color:var(--suave); }}
.cit {{ color:var(--suave); }}
.lead {{ font-size:1.04rem; color:#333; }}
.chips {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:11px;
  letter-spacing:.06em; text-transform:uppercase; color:var(--suave); margin:0 0 2.2rem;
  padding-bottom:1rem; border-bottom:1px solid var(--linha); }}
.chips span {{ display:inline; margin-right:14px; }}
.chips .alerta {{ color:#8a3d1e; font-weight:700; }}
.rodape-nota {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; font-size:12px; }}
@media (max-width:900px) {{ #barra {{ height:2px; }} }}
@media print {{ #barra {{ display:none; }} }}
</style></head><body>
<div id="barra"></div>
<div class="wrap">
<nav aria-label="Índice do documento">
{nav_html}
</nav>
<main>
<h1 id="abertura">{H.escape(TITULO)}</h1>
<p class="lead">{H.escape(SUBTITULO)}</p>
<div class="chips"><span class="alerta">Em revisão documental · não homologado</span><span>{fm.get('fontes_custodiadas','?')} fichas na gaveta</span><span>{n_refs} obras referenciadas</span><span>{n_cit} citações no texto</span><span>{palavras:,} palavras</span><span>manuscrito v{fm.get('versao','?')}</span></div>
{md_para_html(abertura, refmap) if abertura else ''}
{chr(10).join(corpo_html)}
<footer class="rodape-nota">
<p><strong>Sobre este documento.</strong> Prévia de leitura, em coluna contínua, do manuscrito <code>docs/analyses/bambu-tratamento/estado-da-arte-tratamento-bambu.md</code>. A citação no corpo traz autor, ano e página da obra; a página remete ao PDF da obra custodiada, e a ficha com a citação literal conferida está em <code>docs/analyses/bambu-tratamento/</code>.</p>
<p>Estado <code>em-revisao-documental</code>, homologação automática desativada. Nenhuma ficha da gaveta está homologada. Redação com assistência de agente de IA sob curadoria humana declarada; a leitura interpretativa e a responsabilidade pela versão publicada são do autor.</p>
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
    open(SAIDA, "w", encoding="utf-8").write(html)
    return html, {"palavras": palavras, "citacoes": n_cit, "secoes": len(secs), "refs": n_refs}


def validar(doc, med):
    print("=" * 68)
    print("VALIDAÇÃO — prévia do estado da arte")
    print("=" * 68)
    falhas = []

    def chk(nome, ok, det=""):
        print(f" {nome:<32} {'OK ' if ok else 'FALHA'} {det}")
        if not ok:
            falhas.append(nome)

    ext = re.findall(r'(?:src|href)\s*=\s*["\'](?:https?:)?//', doc)
    chk("1. arquivo único", not ext, f"externos={len(ext)}")

    md = open(FONTE_MD, encoding="utf-8").read()
    blocos = len(re.findall(r"^## ", md, flags=re.M))
    chk("2. seções da fonte", med["secoes"] == blocos, f"{med['secoes']}/{blocos}")

    cits = [re.sub(r"\s+", " ", c) for c in
            re.findall(r'<span class="cit">\(([^()]+(?:p\.\s*\d+)?[^()]*)\)</span>', doc)]
    sem_pag = [c for c in cits if not re.search(r",\s*(p|pp)\.\s*\d", c)]
    sem_ano = [c for c in cits if not re.search(r"(19|20)\d\d", c)]
    sem_autor = [c for c in cits if not re.match(r"^[A-ZÁÉÍÓÚÂÊÔÃÕÇ][^,]{1,40},\s*(19|20)\d\d", c)]
    chk("3. citação com autor, ano e página",
        bool(cits) and not sem_pag and not sem_ano and not sem_autor,
        f"{len(cits)} citações" + (f" sem página={len(sem_pag)}" if sem_pag else "")
        + (f" sem ano={len(sem_ano)}" if sem_ano else "") + (f" sem autor={len(sem_autor)}" if sem_autor else ""))

    chk("4. piso de citações", len(cits) >= PISO_CITACOES, f"{len(cits)} (piso {PISO_CITACOES})")

    crus = re.findall(r"\{\{?\[\d+\]", doc)
    chk("5. marca crua convertida", not crus, f"{len(crus)} restantes")

    chk("6. índice lateral fixo", "position:sticky" in doc, "position:sticky")

    ids_nav = re.findall(r'<a class="lvl[12]" href="#([^"]+)">', doc)
    quebrados = [i for i in ids_nav if f'id="{i}"' not in doc]
    chk("7. índice -> âncoras", bool(ids_nav) and not quebrados,
        f"{len(ids_nav)} entradas" + (f" quebradas={quebrados[:3]}" if quebrados else ""))

    chk("8. sem tarja de cabeçalho", "<header" not in doc, "zero <header>")

    chk("9. markdown cru", "**" not in doc and "<p>#" not in doc,
        str({"**": doc.count("**"), "<p>#": doc.count("<p>#")}))

    chk("10. caminho de máquina", "/Users/" not in doc, str(doc.count("/Users/")))

    from html.parser import HTMLParser
    VOID = {"meta", "br", "hr", "img", "link", "input", "source", "col", "area",
            "base", "embed", "param", "track", "wbr"}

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
    chk("11. estrutura HTML", not (v.e or v.p), f"fecha-errado={len(v.e)} abertas={len(v.p)}")

    herdados = re.findall(r"BAM-\d+", doc)
    chk("12. sem código de ficha herdada", not herdados, str(sorted(set(herdados))[:3]))

    andaime = re.findall(r"truncad|extra[cç][aã]o|caminho local|cola em", doc, flags=re.I)
    chk("13. sem andaime de produção", not andaime, str(andaime[:3]))

    chk("14. estado não homologado", "não homologado" in doc, "etiqueta da capa")

    print(f"\n  seções: {med['secoes']} | citações: {med['citacoes']} | obras: {med['refs']} | "
          f"palavras: {med['palavras']:,} | {os.path.getsize(SAIDA):,} bytes")
    print(f"  saída: {SAIDA}")
    print(f"\nRESULTADO: {'TODOS OS CHECKS VERDES' if not falhas else 'VERMELHO em ' + ', '.join(falhas)}")
    return not falhas


def self_test():
    doc, med = montar()
    casos = [
        ("citação sem página", re.sub(r'<span class="cit">\(([^)]*?)\)</span>',
                                      lambda m: f'<span class="cit">({m.group(1).split(",")[0]}, 2025)</span>', doc, count=1), med),
        ("marca crua", doc.replace("</main>", "<p>{{[1]}}</p></main>", 1), med),
        ("âncora quebrada", doc.replace('href="#', 'href="#nao-', 1), med),
        ("tarja de cabeçalho", doc.replace("<main>", '<header class="top"></header><main>', 1), med),
        ("markdown cru", doc.replace("</main>", "<p>**cru**</p></main>", 1), med),
        ("caminho de máquina", doc.replace("</main>", "<p>/Users/x</p></main>", 1), med),
        ("tag órfã", doc.replace("</main>", "<p><section></main>", 1), med),
        ("estado homologado", doc.replace("não homologado", "homologado"), med),
        ("código de ficha herdada", doc.replace("</main>", "<p>BAM-055</p></main>", 1), med),
        ("andaime de produção", doc.replace("</main>", "<p>tabela truncada</p></main>", 1), med),
    ]
    ok = True
    for nome, alt, m in casos:
        if alt == doc:
            print(f"  AUTO-TESTE INCONCLUSIVO: {nome}")
            ok = False
            continue
        print(f"\n--- injetando: {nome}")
        if validar(alt, m):
            print(f"  AUTO-TESTE FALHOU: check não pegou '{nome}'")
            ok = False
    print(f"\nAUTO-TESTE: {'todo defeito foi recusado' if ok else 'HÁ CHECK CEGO'}")
    return ok


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(0 if self_test() else 1)
    doc, med = montar()
    sys.exit(0 if validar(doc, med) else 1)
