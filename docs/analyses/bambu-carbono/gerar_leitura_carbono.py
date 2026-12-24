#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LEITURA — a edição de leitura do estado da arte do carbono do bambu, em
arquivo único, offline, no molde editorial da casa (o mesmo da peça das cúpulas geodésicas).

Texto-fonte: LEITURA_estado-da-arte-carbono.md (esta gaveta), ou o arquivo passado
como primeiro argumento (e a saída como segundo), para gerar edições derivadas,
por exemplo a versão para leitor leigo:
    python3 gerar_leitura_carbono.py LEITURA_carbono_para_leitor-leigo.md LEITURA_carbono_para_leitor-leigo.html
Casco, CSS e conversor vêm do gerador da prévia de bambu-tratamento.

R2 (2026-12-23): a redação candidata R2 cita o Acervo, as fichas e permalinks do
repositório, e usa travessão. Os checks de conteúdo herdados do lote 1 (lista de
termos proibidos, zero travessão, zero hash) deixam de se aplicar a esta edição e
saem do gate; permanecem os checks estruturais (arquivo único, índice->âncora,
sem tarja de cabeçalho, markdown cru, caminho de máquina, estrutura HTML e uma
âncora por seção). O texto é aplicado como veio do candidato, sem reescrita.

Saída: LEITURA_estado-da-arte-carbono.html
Uso:   python3 docs/analyses/bambu-passivo-ambiental/gerar_leitura_passivo_ambiental.py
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

GAVETA = HERE
SAIDA = os.path.join(GAVETA, "LEITURA_estado-da-arte-carbono.html")
PECA = "LEITURA_estado-da-arte-carbono.md"

LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")


def ligar(html):
    """Converte [texto](url) em âncora externa. O conversor da casa não linka."""
    return LINK.sub(
        lambda m: f'<a href="{m.group(2)}" target="_blank" rel="noopener noreferrer">{m.group(1)}</a>',
        html,
    )


def secoes(corpo):
    return G.secoes(corpo)


def abertura(corpo):
    return G.abertura(corpo)


def com_tabela_rolavel(html):
    return G.com_tabela_rolavel(html)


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
        corpo = ligar(P.md(texto, refs))
        html_corpo.append(f'<{tag} id="{sid}">{H.escape(titulo)}</{tag}>\n{com_tabela_rolavel(corpo)}')
        nav.append(f'<a class="lvl{1 if nivel == 2 else 2}" href="#{sid}">{H.escape(titulo)}</a>')

    pre = ligar(P.md(abertura(corpo_peca), refs)) if abertura(corpo_peca) else ""
    n_peca = len(secoes(corpo_peca))
    titulo = fm.get("titulo", "Bambu preservado")
    subtitulo = fm.get("subtitulo", "Síntese Curatorial Baseada em Evidências — edição de leitura")

    doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(titulo)} — {H.escape(subtitulo)}</title>
<meta name="description" content="{H.escape(subtitulo)}">
<style>{css}
#barra {{ position:fixed; top:0; left:0; height:3px; background:var(--destaque); width:0; z-index:9; }}
.cit {{ color:var(--suave); }}
.lead {{ font-size:1.04rem; color:#333; }}
main a {{ color:var(--destaque); }}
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
{pre}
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
    return doc, {"secoes": n_peca, "peca": n_peca}


def validar(doc, med):
    print("=" * 68)
    print("VALIDAÇÃO — edição de leitura do estado da arte do carbono do bambu")
    print("=" * 68)
    falhas = []

    def chk(nome, ok, det=""):
        print(f" {nome:<36} {'OK ' if ok else 'FALHA'} {det}")
        if not ok:
            falhas.append(nome)

    recursos = re.findall(
        r'<(?:script|img|iframe|link|video|audio|source)[^>]+(?:src|href)\s*=\s*["\'](?:https?:)?//', doc)
    chk("1. arquivo único (sem recurso externo)", not recursos, str(recursos[:2]))
    ids = re.findall(r'<a class="lvl[12]" href="#([^"]+)">', doc)
    quebrados = [i for i in ids if f'id="{i}"' not in doc]
    chk("2. índice -> âncoras", bool(ids) and not quebrados, f"{len(ids)} entradas {quebrados[:3]}")
    chk("3. sem tarja de cabeçalho", "<header" not in doc)
    chk("4. sem markdown cru", "**" not in doc and "](http" not in doc, str(doc.count("**")))
    chk("5. sem caminho de máquina", "/Users/" not in doc and "_privado" not in doc)

    from html.parser import HTMLParser
    VOID = {"meta", "br", "hr", "img", "link", "input", "source", "col", "area", "base", "embed",
            "param", "track", "wbr"}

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

    n_ids = len(set(re.findall(r'<h[12] id="([^"]+)"', doc))) - 1
    chk("7. uma âncora por seção", n_ids == med["secoes"], f"{n_ids}/{med['secoes']}")

    n_ext = len(re.findall(r'href="https?://', doc))
    print(f"\n  seções: {med['secoes']} | links externos: {n_ext} | {os.path.getsize(SAIDA):,} bytes")
    print(f"  saída: {SAIDA}")
    print(f"\nRESULTADO: {'TODOS OS CHECKS VERDES' if not falhas else 'VERMELHO em ' + ', '.join(falhas)}")
    return falhas


if __name__ == "__main__":
    if len(sys.argv) >= 2:
        PECA = sys.argv[1]
    if len(sys.argv) >= 3:
        SAIDA = sys.argv[2]
    doc, med = montar()
    sys.exit(0 if not validar(doc, med) else 1)
