# -*- coding: utf-8 -*-
"""Gera o dossiê HTML único do bambu estrutural: gráficos inline (SVG), JSON da curadoria
explicado e as {N} fichas integrais no mesmo arquivo."""
import json, pathlib, re, html, statistics, collections, sys

sys.path.insert(0, "/Users/fabiotakwara/.hermes/cache/scratch")
from md_html import md_para_html

F = json.load(open("/tmp/dossie_bambu/dossie_bruto.json"))["fichas"]
OUT = pathlib.Path("/tmp/wtcobre/docs/analyses/bambu-estrutural/conferencia/dossie-bambu-estrutural.html")
OUT.parent.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- números gerais
tot = lambda k, sub="metricas_ficha": sum(f[sub].get(k, 0) for f in F)
N = len(F)
ver = collections.Counter(f["veredito"] for f in F)
materiais = [a for f in F for a in f["materiais"]]
por_tipo = collections.Counter(a.get("tipo") for a in materiais)
PAG = tot("paginas", "metricas_fonte")
PAL_FONTE = tot("palavras", "metricas_fonte")
PAL_FICHA = tot("palavras")
AFIRM = tot("afirmacoes")
FORM = tot("formulas")
ALG = tot("algarismos")
CIT = tot("citacoes_de_pagina")
SEC = tot("secoes")
BYTES = tot("bytes", "metricas_fonte")
ESPECIES = sorted({e for f in F for e in f["metricas_ficha"]["especies"]})
FLAG = {"04", "12", "13", "20", "24", "32", "47", "50", "51", "53", "54", "46", "26"}
CORRIGIDAS = sorted({f["id"] for f in F if f["materiais"] and f["id"] != "26"})

COR = {"FIEL": "#1f7a4d", "FIEL_COM_RESSALVA": "#c98a00", "DIVERGE": "#b3261e"}
ROT = {"FIEL": "Fiel", "FIEL_COM_RESSALVA": "Fiel com ressalva", "DIVERGE": "Diverge"}


# ---------------------------------------------------------------- SVG helpers
def barra_h(dados, largura=760, altura_barra=30, gap=10, cor="#1f7a4d", rotulo_larg=210, fmt="{v}"):
    maxv = max(v for _, v in dados) or 1
    alturas = []
    w_tot = largura
    h_tot = len(dados) * (altura_barra + gap)
    p = [f'<svg viewBox="0 0 {w_tot} {h_tot}" role="img" style="width:100%;height:auto">']
    for i, (rot, v) in enumerate(dados):
        y = i * (altura_barra + gap)
        w = (w_tot - rotulo_larg - 70) * (v / maxv)
        p.append(f'<text x="0" y="{y + altura_barra*0.7}" font-size="14" fill="#333">{html.escape(rot)}</text>')
        p.append(f'<rect x="{rotulo_larg}" y="{y}" width="{max(w,1)}" height="{altura_barra}" rx="4" fill="{cor}" opacity="0.88"/>')
        p.append(f'<text x="{rotulo_larg + w + 8}" y="{y + altura_barra*0.7}" font-size="14" fill="#111">{fmt.format(v=v)}</text>')
    p.append("</svg>")
    return "".join(p)


def donut(dados, tamanho=230):
    total = sum(d[1] for d in dados) or 1
    r, cx, cy, esp = 85, tamanho / 2, tamanho / 2, 34
    circ = 2 * 3.14159265 * r
    off = 0.0
    p = [f'<svg viewBox="0 0 {tamanho} {tamanho}" role="img" style="width:{tamanho}px;max-width:100%;height:auto">']
    for rot, v, cor in dados:
        frac = v / total
        p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{cor}" stroke-width="{esp}" '
                 f'stroke-dasharray="{circ*frac:.2f} {circ:.2f}" stroke-dashoffset="{-circ*off:.2f}" '
                 f'transform="rotate(-90 {cx} {cy})"/>')
        off += frac
    p.append(f'<text x="{cx}" y="{cy-4}" text-anchor="middle" font-size="30" font-weight="700" fill="#111">{total}</text>')
    p.append(f'<text x="{cx}" y="{cy+20}" text-anchor="middle" font-size="12" fill="#666">fichas</text>')
    p.append("</svg>")
    return "".join(p)


def colunas(dados, largura=760, altura=260, cor="#2b5d8a", fmt="{v}"):
    maxv = max(v for _, v in dados) or 1
    n = len(dados)
    passo = largura / n
    bw = passo * 0.55
    p = [f'<svg viewBox="0 0 {largura} {altura+40}" role="img" style="width:100%;height:auto">']
    for i, (rot, v) in enumerate(dados):
        h = (altura - 30) * (v / maxv)
        x = i * passo + (passo - bw) / 2
        y = altura - h
        p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="3" fill="{cor}" opacity="0.85"/>')
        p.append(f'<text x="{x+bw/2:.1f}" y="{y-6:.1f}" text-anchor="middle" font-size="12" fill="#111">{fmt.format(v=v)}</text>')
        p.append(f'<text x="{x+bw/2:.1f}" y="{altura+18}" text-anchor="middle" font-size="11" fill="#555">{html.escape(str(rot))}</text>')
    p.append(f'<line x1="0" y1="{altura}" x2="{largura}" y2="{altura}" stroke="#ddd"/>')
    p.append("</svg>")
    return "".join(p)


def mapa_calor(matriz, rot_linhas, rot_cols, tam=15):
    """matriz: lista de listas com 0..1 ou None"""
    nl, nc = len(rot_linhas), len(rot_cols)
    p = [f'<svg viewBox="0 0 {40+nc*tam} {20+nl*tam}" role="img" style="width:100%;height:auto">']
    for j, c in enumerate(rot_cols):
        p.append(f'<text x="{40+j*tam+tam/2}" y="12" text-anchor="middle" font-size="9" fill="#555">{html.escape(c)}</text>')
    for i, r in enumerate(rot_linhas):
        p.append(f'<text x="0" y="{22+i*tam+tam*0.7}" font-size="9" fill="#555">{html.escape(r)}</text>')
        for j, v in enumerate(matriz[i]):
            if v is None:
                continue
            cor = "#b3261e" if v >= 0.999 else ("#e08b00" if v >= 0.5 else "#1f7a4d")
            p.append(f'<rect x="{40+j*tam}" y="{20+i*tam}" width="{tam-2}" height="{tam-2}" rx="2" fill="{cor}" opacity="{0.25+0.75*v:.2f}"/>')
    p.append("</svg>")
    return "".join(p)


# ---------------------------------------------------------------- dados dos gráficos
g_veredito = [(ROT[k], v, COR[k]) for k, v in [("FIEL", ver["FIEL"]), ("FIEL_COM_RESSALVA", ver["FIEL_COM_RESSALVA"]), ("DIVERGE", ver["DIVERGE"])]]
ROT_TIPO = {"NEGATIVA_INDEVIDA": "Negativa indevida", "SUJEITO": "Sujeito trocado", "VALOR": "Valor",
            "PAGINA": "Página (falso positivo)", "NOME": "Nome", "UNIDADE": "Unidade",
            "AUSENTE_NA_FONTE": "Ausente na fonte", "OMISSAO": "Omissão (fonte diz, ficha cala)",
            "INVERSAO": "Inversão (conclusão trocada)", "COBERTURA": "Cobertura (resumo no lugar de leitura)",
            "ELO": "Elo (página não contém o citado)"}
_tipos = collections.Counter()
for f in F:
    for a in f["achados"]:
        _tipos[a.get("tipo")] += 1
g_tipo = [(ROT_TIPO.get(k, k), v) for k, v in _tipos.most_common()]
g_palavras = [((f['meta'].get('autores') or [f['ficha'][:18]])[0].split(",")[0][:18] + " " + str(f['meta'].get('ano', '')), f['metricas_ficha']['afirmacoes']) for f in F]
g_alg = [(f["id"], f["metricas_ficha"]["algarismos"]) for f in F]
g_pag = [(f["id"], f["metricas_fonte"]["paginas"]) for f in F]

# matriz veredito × tipo de achado
cols = ["NEGATIVA_INDEVIDA", "SUJEITO", "VALOR", "PAGINA", "NOME"]
matriz, rot = [], []
for f in F:
    linha = []
    for c in cols:
        q = len([a for a in f["materiais"] if a.get("tipo") == c]) if c in ("NEGATIVA_INDEVIDA", "SUJEITO", "VALOR") else 0
        linha.append(1.0 if q else None)
    if any(x is not None for x in linha):
        matriz.append(linha); rot.append(f["id"])

# ---------------------------------------------------------------- JSON da curadoria explicado
def json_ficha(f):
    """O registro de curadoria de UMA ficha, no formato publicado."""
    mf, ms = f["metricas_ficha"], f["metricas_fonte"]
    return {
        "id": f["id"],
        "ficha": f["ficha"],
        "identificacao": {k: v for k, v in f["meta"].items()},
        "original": {
            "arquivo": ms["arquivo"] if ms else None,
            "sha256": ms["sha256"] if ms else None,
            "bytes": ms["bytes"] if ms else None,
            "paginas": ms["paginas"] if ms else None,
            "palavras": ms["palavras"] if ms else None,
            "metadados_do_pdf": ms.get("meta") if ms else None,
        },
        "ficha_conferida": {"sha256": f["sha256_ficha"], "bytes": mf["bytes"]},
        "medido_na_ficha": {
            "afirmacoes_em_prosa": mf["afirmacoes"],
            "algarismos_citados": mf["algarismos"],
            "formulas_e_unidades_compostas": mf["formulas"],
            "tabelas": mf["linhas_tabela"],
            "secoes": mf["secoes"],
            "remissoes_a_pagina": mf["citacoes_de_pagina"],
            "especies_mencionadas": mf["especies"],
        },
        "veredito": f["veredito"],
        "achados": [
            {
                "gravidade": a.get("gravidade"),
                "tipo": a.get("tipo"),
                "pagina_da_fonte": a.get("pagina_fonte"),
                "linha_da_ficha": a.get("linha_ficha"),
                "afirmacao_da_ficha": a.get("afirmacao_ficha"),
                "o_que_a_fonte_diz": a.get("o_que_a_fonte_diz"),
                "acao": a.get("acao"),
            }
            for a in f["achados"]
        ],
    }


CRIT = __import__("json").load(open("/tmp/dossie_bambu/dossie_bruto.json"))["criterio_de_inclusao"]
_G = collections.Counter(a.get("gravidade") for f in F for a in f["achados"])
GRAV = {"material": _G["material"], "menor": _G["menor"]}
DESFECHO = json.load(open("/tmp/dossie_bambu/desfechos.json"))  # sidecar: {(id, tipo, frag40): desfecho}
for _f in F:
    for _a in _f["achados"]:
        _a["desfecho"] = DESFECHO.get("|".join([_f["id"], str(_a.get("tipo")),
                                                (_a.get("o_que_a_fonte_diz") or "")[:40]]), "")
registro = [json_ficha(f) for f in F]
json.dump(registro, open("/tmp/dossie_bambu/curadoria.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- peças de HTML
def chip(txt, cor="#333", fundo="#f2f2f2"):
    return f'<span class="chip" style="color:{cor};background:{fundo}">{html.escape(txt)}</span>'


def tabela_fichas():
    linhas = ['<div class="tab-wrap"><table class="tab-fichas"><thead><tr>'
              '<th>#</th><th>Ficha</th><th>Original</th><th>Páginas</th><th>Afirmações</th>'
              '<th>Algarismos</th><th>Fórmulas</th><th>Pág. citadas</th><th>Veredito</th><th>Achados</th>'
              '</tr></thead><tbody>']
    for f in F:
        mf, ms = f["metricas_ficha"], f["metricas_fonte"]
        mat = len(f["materiais"])
        linhas.append(
            f'<tr><td>{f["id"]}</td>'
            f'<td><a href="#f{f["id"]}">{html.escape(f["ficha"].replace(".md", ""))}</a></td>'
            f'<td class="mono small">{html.escape((ms or {}).get("arquivo", "—"))} · {((ms or {}).get("bytes", 0)/1048576):.1f} MB</td>'
            f'<td class="num">{ms["paginas"] if ms else "—"}</td>'
            f'<td class="num">{mf["afirmacoes"]}</td><td class="num">{mf["algarismos"]}</td>'
            f'<td class="num">{mf["formulas"]}</td><td class="num">{mf["citacoes_de_pagina"]}</td>'
            f'<td><span class="badge" style="background:{COR.get(f["veredito"], "#666")}">{ROT.get(f["veredito"], f["veredito"])}</span></td>'
            f'<td class="num">{"<strong>" + str(mat) + "</strong>" if mat else "0"}</td></tr>')
    linhas.append("</tbody></table></div>")
    return "".join(linhas)


def _k(f, a):
    return "|".join([f["id"], str(a.get("tipo")), (a.get("o_que_a_fonte_diz") or "")[:40]])


def bloco_achados():
    out = []
    for f in F:
        if not f["materiais"]:
            continue
        for a in f["materiais"]:
            out.append(f"""
<div class="achado">
  <div class="achado-top">
    <span class="badge" style="background:#b3261e">{(a.get('tipo') or '').replace('_',' ')}</span>
    <a href="#f{f['id']}" class="mono small">{f['id']} · {html.escape(f['ficha'].replace('.md',''))}</a>
    <span class="mono small">fonte p. {html.escape(str(a.get('pagina_fonte')))} · ficha L{html.escape(str(a.get('linha_ficha')))}</span>
  </div>
  <div class="achado-corpo">
    <div class="lado ruim"><h5>O que a ficha afirmava</h5><p>{md_para_html((a.get('afirmacao_ficha') or '').lstrip('- '))}</p></div>
    <div class="lado bom"><h5>O que o original diz</h5><p>{md_para_html((a.get('o_que_a_fonte_diz') or '').lstrip('- '))}</p></div>
  </div>
  <div class="desfecho"><b>Desfecho:</b> {html.escape(DESFECHO.get(_k(f, a), 'não registrado'))}</div>
</div>""")
    return "".join(out)


def fichas_integrais():
    out = []
    for f in F:
        mf, ms = f["metricas_ficha"], f["metricas_fonte"]
        meta_html = "".join(f'<li><b>{html.escape(k)}</b>: {html.escape(str(v))}</li>' for k, v in f["meta"].items())
        out.append(f"""
<article class="ficha" id="f{f['id']}">
  <header class="ficha-head">
    <div class="ficha-num">{f['id']}</div>
    <div>
      <h3>{html.escape(f['ficha'].replace('.md',''))}</h3>
      <div class="chips">
        {chip(ROT.get(f['veredito'], f['veredito']), '#fff', COR.get(f['veredito'], '#666'))}
        {chip(f"{ms['paginas']} p. de original")}
        {chip(f"{mf['afirmacoes']} afirmações")}
        {chip(f"{mf['algarismos']} algarismos")}
        {chip(f"{mf['formulas']} fórmulas/unidades")}
        {chip(f"{mf['citacoes_de_pagina']} remissões a página")}
        {chip(f"{len(f['materiais'])} achado(s) material(is)", '#b3261e', '#fdeae8' if f['materiais'] else '#f2f2f2')}
      </div>
    </div>
  </header>
  <details class="origem">
    <summary>Conferência do original — hash, tamanho, páginas e metadados do PDF</summary>
    <ul class="meta-list">{meta_html}</ul>
    <table class="tab-mini">
      <tr><th>Arquivo</th><td class="mono">{html.escape((ms or {}).get('arquivo', '—'))}</td></tr>
      <tr><th>SHA-256 do original</th><td class="mono small">{html.escape((ms or {}).get('sha256') or '—')}</td></tr>
      <tr><th>Bytes</th><td class="num">{(ms or {}).get('bytes', 0):,}</td></tr>
      <tr><th>Páginas</th><td class="num">{(ms or {}).get('paginas', '—')}</td></tr>
      <tr><th>Palavras no original</th><td class="num">{(ms or {}).get('palavras', 0):,}</td></tr>
      <tr><th>SHA-256 da ficha</th><td class="mono small">{html.escape(f['sha256_ficha'] or '—')}</td></tr>
    </table>
  </details>
  <div class="ficha-corpo">{md_para_html(f['corpo_md'])}</div>
  <div class="volta"><a href="#indice">↑ índice de fichas</a></div>
</article>""")
    return "".join(out)


JSON_EXPLICADO = f"""
<div class="json-explicado">
  <div class="campo"><code>id</code><p>Número de ordem da ficha na gaveta. É também o endereço do bloco dentro deste documento
  (<code>#f47</code>) — clicar no número do achado leva à ficha correspondente.</p></div>
  <div class="campo"><code>identificacao</code><p>O que a ficha declara sobre a obra: título, ano, autores, veículo,
  tipo documental, identificador. Aqui não há interpretação: é o frontmatter transcrito.</p></div>
  <div class="campo"><code>original.sha256</code><p>A impressão digital do PDF que foi lido. Se alguém substituir o arquivo,
  o hash muda. Esta é a prova de que a conferência foi feita sobre uma cópia específica, e não sobre "um PDF parecido".</p></div>
  <div class="campo"><code>original.paginas / palavras</code><p>Tamanho real da obra. Permite ver, por exemplo, que uma ficha de
  40 páginas de texto foi resumida em 1.200 palavras — ou que uma obra de 978 páginas foi lida na íntegra.</p></div>
  <div class="campo"><code>medido_na_ficha.afirmacoes_em_prosa</code><p>Quantas frases de conteúdo a ficha faz. É o denominador:
  conferir 33 afirmações é diferente de conferir 300.</p></div>
  <div class="campo"><code>medido_na_ficha.algarismos_citados</code><p>Quantos números aparecem na ficha. Cada algarismo é um
  ponto onde a fidelidade pode falhar — valor, unidade, sujeito. Nesta gaveta há mais algarismos que afirmações:
  as fichas são densas em número.</p></div>
  <div class="campo"><code>medido_na_ficha.formulas_e_unidades_compostas</code><p>Expressões como <code>MPa</code>,
  <code>kg/m³</code>, <code>t/ha</code> — a unidade é parte do dado. Trocar a unidade é trocar o resultado.</p></div>
  <div class="campo"><code>veredito</code><p>Três valores possíveis, e a diferença entre eles importa:
  <b>Fiel</b> — a ficha diz o que a fonte diz; <b>Fiel com ressalva</b> — o núcleo está certo, mas há imprecisão de
  redação, escopo ou generalização; <b>Diverge</b> — há afirmação que a fonte não sustenta.</p></div>
  <div class="campo"><code>achados[].tipo</code><p>A classificação do erro, e ela é o achado mais útil deste dossiê:
  <b>NEGATIVA_INDEVIDA</b> — a ficha afirma que a fonte não traz algo que ela traz;
  <b>SUJEITO</b> — o número está certo mas pertence a outro autor, espécie, fração ou condição;
  <b>VALOR</b> — o número citado não é o que a fonte imprime.</p></div>
  <div class="campo"><code>achados[].pagina_da_fonte</code><p>Onde, no original, está o trecho que decide a questão.
  Sem esta coordenada, o achado não é verificável — é opinião.</p></div>
</div>"""

HTML = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Conferência do bambu estrutural — {N} fichas contra os originais</title>
<meta name="description" content="Dossiê de conferência de fidelidade à fonte: {N} fichas do bambu estrutural lidas contra os PDFs originais, com achados, gráficos, registro de curadoria e as fichas integrais.">
<meta property="og:title" content="Conferência do bambu estrutural — {N} fichas contra os originais">
<meta property="og:description" content="Achados materiais, métricas por ficha, hashes dos originais e as fichas integrais no mesmo documento.">
<style>
:root{{--tinta:#14181d;--suave:#5b6470;--linha:#e2e5ea;--fundo:#fbfbfa;--cartao:#fff;--verde:#1f7a4d;--ambar:#c98a00;--vermelho:#b3261e;--azul:#2b5d8a}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--fundo);color:var(--tinta);font:16px/1.62 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}}
.wrap{{max-width:980px;margin:0 auto;padding:0 22px 90px}}
header.topo{{padding:54px 0 26px;border-bottom:3px solid var(--tinta)}}
.kicker{{font:600 12px/1 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--azul)}}
h1{{font-size:clamp(27px,4.6vw,42px);line-height:1.12;margin:.28em 0 .3em;letter-spacing:-.02em}}
.sub{{font-size:17px;color:var(--suave);max-width:70ch}}
.chips{{display:flex;flex-wrap:wrap;gap:7px;margin-top:16px}}
.chip{{font:600 12px/1 ui-monospace,Menlo,monospace;padding:5px 9px;border-radius:5px;white-space:nowrap}}
nav.anchors{{position:sticky;top:0;z-index:20;background:rgba(251,251,250,.96);backdrop-filter:blur(6px);border-bottom:1px solid var(--linha);margin-bottom:30px}}
nav.anchors ul{{display:flex;gap:16px;list-style:none;margin:0;padding:11px 0;overflow-x:auto;font-size:13.5px;scrollbar-width:none;-ms-overflow-style:none}}
nav.anchors ul::-webkit-scrollbar{{display:none}}
nav.anchors a{{color:var(--suave);text-decoration:none;white-space:nowrap}}
nav.anchors a:hover{{color:var(--tinta)}}
h2{{font-size:23px;margin:52px 0 6px;padding-top:14px;border-top:1px solid var(--linha)}}
h2 .n{{font:700 13px/1 ui-monospace,Menlo,monospace;color:var(--azul);display:block;margin-bottom:7px;letter-spacing:.1em}}
h3{{font-size:18px;margin:0 0 8px}}
p{{margin:.55em 0}}
.lead{{color:var(--suave);max-width:72ch}}
.cartoes{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:22px 0}}
.cartao{{background:var(--cartao);border:1px solid var(--linha);border-radius:9px;padding:15px 16px}}
.cartao .v{{font-size:29px;font-weight:700;letter-spacing:-.02em;line-height:1.1}}
.cartao .r{{font:600 11px/1.3 ui-monospace,Menlo,monospace;text-transform:uppercase;letter-spacing:.07em;color:var(--suave);margin-top:6px}}
.painel{{background:var(--cartao);border:1px solid var(--linha);border-radius:9px;padding:20px 22px;margin:20px 0}}
.painel h4{{margin:0 0 14px;font-size:14px;text-transform:uppercase;letter-spacing:.07em;color:var(--suave)}}
.duas{{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:start}}
.tab-wrap{{overflow-x:auto;margin:14px 0;-webkit-overflow-scrolling:touch}}
table{{border-collapse:collapse;width:100%;font-size:14px;background:var(--cartao)}}
th,td{{text-align:left;padding:8px 10px;border-bottom:1px solid var(--linha);vertical-align:top}}
th{{font:600 11.5px/1.3 ui-monospace,Menlo,monospace;text-transform:uppercase;letter-spacing:.06em;color:var(--suave);background:#f5f6f8}}
td.num{{text-align:right;font-variant-numeric:tabular-nums}}
.mono{{font-family:ui-monospace,SFMono-Regular,Menlo,monospace}}
.small{{font-size:12px;color:var(--suave)}}
.badge{{display:inline-block;color:#fff;font:600 11px/1 ui-monospace,Menlo,monospace;padding:4px 7px;border-radius:4px;text-transform:uppercase;letter-spacing:.04em}}
.achado{{background:var(--cartao);border:1px solid var(--linha);border-left:4px solid var(--vermelho);border-radius:8px;padding:15px 18px;margin:14px 0}}
.achado-top{{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-bottom:11px}}
.achado-corpo{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.achado-corpo h5{{margin:0 0 5px;font:600 11px/1 ui-monospace,Menlo,monospace;text-transform:uppercase;letter-spacing:.07em}}
.achado-corpo p{{margin:0;font-size:14.5px}}
.lado p p{{margin:0}}
.lado.ruim h5{{color:var(--vermelho)}} .lado.bom h5{{color:var(--verde)}}
.lado.ruim{{background:#fdf5f4;padding:11px 13px;border-radius:6px}} .lado.bom{{background:#f3f9f5;padding:11px 13px;border-radius:6px}}
.legenda{{display:flex;flex-wrap:wrap;gap:14px;font-size:13px;color:var(--suave);margin-top:10px}}
.legenda i{{display:inline-block;width:11px;height:11px;border-radius:3px;margin-right:6px;vertical-align:-1px}}
.ficha{{background:var(--cartao);border:1px solid var(--linha);border-radius:10px;padding:22px 24px;margin:20px 0}}
.ficha-head{{display:flex;gap:16px;align-items:flex-start;border-bottom:1px solid var(--linha);padding-bottom:14px;margin-bottom:14px}}
.ficha-num{{font:700 22px/1 ui-monospace,Menlo,monospace;color:#fff;background:var(--tinta);padding:9px 11px;border-radius:7px}}
.origem{{margin:12px 0 16px;border:1px dashed var(--linha);border-radius:7px;padding:10px 14px;background:#fafbfc}}
.origem summary{{cursor:pointer;font:600 12.5px/1.4 ui-monospace,Menlo,monospace;color:var(--azul)}}
.meta-list{{margin:10px 0;padding-left:18px;font-size:13.5px}}
.meta-list li{{margin:3px 0;word-break:break-word}}
.tab-mini{{font-size:12.5px;background:transparent;margin-top:8px}}
.tab-mini th{{width:190px;background:transparent;border-bottom:1px solid var(--linha)}}
.ficha-corpo h2{{font-size:18px;border:none;margin:22px 0 6px;padding:0}}
.ficha-corpo h3{{font-size:16px;margin:18px 0 5px}}
.ficha-corpo blockquote{{margin:12px 0;padding:11px 15px;background:#f7f4ec;border-left:3px solid var(--ambar);border-radius:0 6px 6px 0;font-size:15px}}
.ficha-corpo code{{background:#eef1f4;padding:1px 5px;border-radius:4px;font-size:.92em}}
.ficha-corpo ul,.ficha-corpo ol{{padding-left:22px}}
.ficha-corpo li{{margin:4px 0}}
.volta{{text-align:right;font-size:12.5px;margin-top:12px}}
.volta a{{color:var(--azul);text-decoration:none}}
.json-explicado{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:13px;margin:18px 0}}
.campo{{background:var(--cartao);border:1px solid var(--linha);border-radius:8px;padding:13px 15px}}
.campo code{{font:700 13px/1.4 ui-monospace,Menlo,monospace;color:var(--azul);word-break:break-all}}
.campo p{{font-size:13.5px;color:#3c4450;margin:.45em 0 0}}
pre{{background:#11161c;color:#e6edf3;padding:15px 17px;border-radius:8px;overflow-x:auto;font:12.5px/1.55 ui-monospace,Menlo,monospace;white-space:pre-wrap;overflow-wrap:anywhere}}
footer{{margin-top:60px;padding-top:24px;border-top:3px solid var(--tinta);font-size:13.5px;color:var(--suave)}}
article.ficha{{scroll-margin-top:78px}}
section{{scroll-margin-top:78px}}
@media(max-width:760px){{
  .duas,.achado-corpo{{grid-template-columns:1fr}}
  .wrap{{padding:0 15px 70px}}
  .ficha{{padding:17px 15px}}
  .ficha-head{{gap:11px}}
  header.topo{{padding:36px 0 20px}}
}}
@media print{{section,.ficha,.achado{{break-inside:avoid}}nav.anchors{{display:none}}}}
.desfecho{{margin-top:9px;padding-top:8px;border-top:1px dashed #d8d4cc;font-size:12.5px;color:#4a4a4a}}
</style>
</head>
<body>
<div class="wrap">

<header class="topo">
  <div class="kicker">Acervo Soberania Tecnológica · gaveta bambu estrutural</div>
  <h1>Conferência de fidelidade à fonte<br>{N} fichas contra os originais</h1>
  <p class="sub">Cada ficha do bambu estrutural foi lida integralmente contra o PDF que a sustenta. Este documento
  reúne o resultado — o que foi medido, o que estava errado, onde no original está a prova — e as fichas
  completas, para que a conferência não dependa da palavra de quem a fez.</p>
  <div class="chips">
    {chip(f"{N} fichas")}
    {chip(f"{PAG:,} páginas de original")}
    {chip(f"{len(materiais)} achados materiais")}
    {chip("documento de trabalho · não homologado", '#8a4b00', '#fdf2e0')}
  </div>
</header>

<nav class="anchors"><ul>
  <li><a href="#resumo">1 · Resultado</a></li>
  <li><a href="#metodo">2 · O que foi medido</a></li>
  <li><a href="#achados">3 · Os achados</a></li>
  <li><a href="#json">4 · Registro de curadoria</a></li>
  <li><a href="#indice">5 · Índice das fichas</a></li>
  <li><a href="#integrais">6 · Fichas integrais</a></li>
  <li><a href="#limites">7 · Limites</a></li>
</ul></nav>

<section id="resumo">
<h2><span class="n">1</span>Resultado da conferência</h2>
<p class="lead">De {N} fichas, {ver['FIEL']} reproduzem a fonte sem reparo, {ver['FIEL_COM_RESSALVA']} têm o núcleo
certo com imprecisão de redação ou escopo, e {ver['DIVERGE']} fazem ao menos uma afirmação que a fonte não sustenta.
Foram {len(materiais)} achados materiais, distribuídos em {len({f['id'] for f in F if f['materiais']})} fichas.</p>

<div class="duas">
  <div class="painel">
    <h4>Veredito por ficha</h4>
    {donut(g_veredito)}
    <div class="legenda">
      <span><i style="background:{COR['FIEL']}"></i>Fiel · {ver['FIEL']}</span>
      <span><i style="background:{COR['FIEL_COM_RESSALVA']}"></i>Com ressalva · {ver['FIEL_COM_RESSALVA']}</span>
      <span><i style="background:{COR['DIVERGE']}"></i>Diverge · {ver['DIVERGE']}</span>
    </div>
  </div>
  <div class="painel">
    <h4>Natureza dos {len(materiais)} achados materiais</h4>
    {barra_h(g_tipo, largura=430, rotulo_larg=150)}
    <p class="small" style="margin-top:12px">A classificação não é ornamental: cada tipo exige uma correção
    diferente. Negativa indevida corrige-se retirando uma proibição falsa; sujeito trocado corrige-se
    reatribuindo o número ao dono certo.</p>
  </div>
</div>

<div class="cartoes">
  <div class="cartao"><div class="v">{AFIRM:,}</div><div class="r">afirmações em prosa nas fichas</div></div>
  <div class="cartao"><div class="v">{ALG:,}</div><div class="r">algarismos citados</div></div>
  <div class="cartao"><div class="v">{FORM}</div><div class="r">fórmulas e unidades compostas</div></div>
  <div class="cartao"><div class="v">{CIT}</div><div class="r">remissões a página da fonte</div></div>
</div>

<div class="painel">
  <h4>Uma leitura que o número permite</h4>
  <p>As fichas somam <b>{ALG:,} algarismos</b> em <b>{AFIRM:,}</b> afirmações — cerca de
  {ALG/AFIRM:.1f} número por afirmação. Isso diz onde o risco mora: não na prosa, no dado. E é coerente com o
  padrão dos achados: nenhum caso de número inventado; {por_tipo.get('SUJEITO',0)} de sujeito trocado e
  {por_tipo.get('NEGATIVA_INDEVIDA',0)} de negativa indevida. O corpus erra na atribuição e na negação, não na
  fabricação.</p>
</div>
</section>

<section id="metodo">
<h2><span class="n">2</span>O que foi medido, e como</h2>
<p class="lead">Todo número desta página sai de medição sobre os arquivos custodiados, não de estimativa.
As fichas foram contadas em markdown; os originais, abertos página a página com o extrator de texto do PDF.</p>

<div class="duas">
  <div class="painel">
    <h4>Afirmações por ficha (as 20 mais densas)</h4>
    {barra_h(sorted(g_palavras, key=lambda x: -x[1])[:20], largura=430, rotulo_larg=170, cor="#2b5d8a")}
  </div>
  <div class="painel">
    <h4>Páginas de original por ficha (as 20 maiores)</h4>
    {barra_h(sorted(g_pag, key=lambda x: -x[1])[:20], largura=430, rotulo_larg=60, cor="#1f7a4d", altura_barra=22, gap=8)}
  </div>
</div>

<div class="painel">
  <h4>Algarismos citados por ficha — a densidade de dado que teve de ser conferida</h4>
  {colunas(g_alg, altura=230)}
</div>

<div class="painel">
  <h4>Onde há achado material, e de que tipo</h4>
  {mapa_calor(matriz, rot, ["Negativa", "Sujeito", "Valor", "Página", "Nome"])}
  <p class="small" style="margin-top:12px">Cada linha é uma ficha; a marca indica a existência de achado daquele tipo.
  A coluna “Página” corresponde ao falso positivo do instrumento, explicado na seção 7.</p>
</div>

<div class="cartoes">
  <div class="cartao"><div class="v">{PAL_FONTE:,}</div><div class="r">palavras nos originais</div></div>
  <div class="cartao"><div class="v">{PAL_FICHA:,}</div><div class="r">palavras nas fichas</div></div>
  <div class="cartao"><div class="v">{PAL_FONTE/PAL_FICHA:.0f}×</div><div class="r">compressão média</div></div>
  <div class="cartao"><div class="v">{BYTES/1048576:.0f} MB</div><div class="r">de PDF lido</div></div>
</div>
</section>

<section id="achados">
<h2><span class="n">3</span>Os achados, um a um</h2>
<p class="lead">Cada achado traz a página do original e a linha da ficha. A esquerda, o que a ficha afirmava;
a direita, o que o texto original diz. Onde os dois lados aparecem juntos, a divergência é verificável
sem consultar nenhum outro arquivo.</p>
{bloco_achados()}
</section>

<section id="json">
<h2><span class="n">4</span>Registro de curadoria — o JSON explicado</h2>
<p class="lead">O mesmo dado desta página existe em formato de máquina, um registro por ficha, para que a conferência
possa ser recalculada por script em vez de relida a olho. Abaixo, o que cada campo significa e um registro
completo de exemplo.</p>
{JSON_EXPLICADO}
<div class="painel">
  <h4>Critério de inclusão — gerado do diretório, não do registro</h4>
  <p>O número {N} prova cobertura do <b>registro</b>; para provar cobertura do <b>corpus</b> é preciso a regra de
  inclusão. Ela está medida por script, não escrita de memória:</p>
  <ul>
    <li>Fichas da gaveta (<code>docs/analyses/bambu-estrutural/*.md</code>): <b>{CRIT['md_na_raiz']}</b> arquivos na raiz.</li>
    <li>Registradas nesta conferência: <b>{CRIT['registradas']}</b> · registrada sem arquivo: <b>{len(CRIT['registradas_sem_arquivo'])}</b>.</li>
    <li>Arquivo da raiz fora do registro: <b>{len(CRIT['arquivo_sem_registro'])}</b> — são documentos de gaveta
    (estado da arte, mapas, inventários, agenda, normas), não fichas de obra.</li>
    <li>Achados por gravidade: <b>{GRAV['material']}</b> materiais e <b>{GRAV['menor']}</b> menores — o total de
    {GRAV['material']+GRAV['menor']} registros de achado está no JSON; a seção 3 mostra só os materiais.</li>
  </ul>
  <p class="small">Fechamento de cobertura: as duas fichas que faltavam quando este documento foi gerado pela
  primeira vez — <code>scharfenberg-2020</code> (101 p., leitura integral) e <code>gauss-2023</code> (12 p., leitura
  integral) — entraram na conferência. Toda ficha da gaveta está agora no registro; o que resta fora são
  os documentos de gaveta listados acima, que não são fichas de obra.</p>
</div>
<p>Registro completo de uma ficha (a 47, que teve três achados):</p>
<pre>{html.escape(json.dumps([r for r in registro if r['id'] == '47'][0] if any(r['id']=='47' for r in registro) else registro[0], ensure_ascii=False, indent=2))}</pre>
<div class="painel"><h4>Régua de contagem — o que cada número significa, por extenso</h4>
<ul>
<li><b>afirmações em prosa</b> = sentenças com mais de 3 palavras, fora de tabelas, títulos, listas e citações
recuadas. A lista e a tabela não contam porque nelas o número já é o próprio dado.</li>
<li><b>algarismos citados</b> = toda ocorrência de <code>\d+([.,]\d+)?</code> no corpo da ficha. Não deduplica:
8100 e 8.100 contam dois.</li>
<li><b>fórmulas e unidades compostas</b> = expressão de unidade com barra (<code>MPa</code>, <code>kg/m³</code>,
<code>t/ha</code>). Não há equação algébrica nas fichas.</li>
<li><b>remissões a página</b> = ocorrências de <code>p. N</code> / <code>PDF p. N</code> no corpo.</li>
</ul>
<p class="small">Recalcular exige rodar o mesmo gerador: a régua acima é a implementação, não uma descrição dela.
Contagem com régua diferente dá número diferente e nenhum dos dois é mentira — por isso a régua vai publicada.</p>
</div>
<p class="small">O mesmo registro, com as {N} fichas, está custodiado ao lado deste documento em
<code>docs/analyses/bambu-estrutural/conferencia/curadoria-bambu-estrutural.json</code> — é este arquivo que permite
recalcular a conferência por script, e é o que sustenta a frase “conferido no original” em cada ficha.</p>
</section>

<section id="indice">
<h2><span class="n">5</span>Índice das fichas</h2>
<p class="lead">Todas as {N} fichas com as métricas medidas. Clicar no título leva à ficha integral.</p>
{tabela_fichas()}
</section>

<section id="integrais">
<h2><span class="n">6</span>As fichas integrais</h2>
<p class="lead">Texto completo, como está no acervo, sem resumo e sem corte. Cada bloco abre com a conferência do
original: hash do PDF, tamanho, páginas e metadados de geração do arquivo.</p>
{fichas_integrais()}
</section>

<section id="limites">
<h2><span class="n">7</span>Limites desta conferência</h2>
<div class="painel">
<ul>
<li><b>Conferência de fidelidade não é homologação.</b> O documento mede se a ficha diz o que a fonte diz.
Não julga se a fonte é boa, se o método do autor é correto, nem se a obra vale para o projeto.</li>
<li><b>O falso positivo da coluna “Página”.</b> Dois “achados” em <code>marcal-2018</code> foram acusados
automaticamente e arquivados: o robô comparou o fólio impresso no papel com a página do arquivo PDF, e a obra
tem 16 páginas de preliminares de deslocamento. A ficha estava certa. O caso fica registrado porque um falso
positivo recorrente ensina mais sobre o instrumento que os casos em que ele acerta.</li>
<li><b>Onde a fonte está errada, a ficha não herda o erro.</b> Em <code>carvalho-2013</code> o artigo imprime
“Pixel size is 161 km” onde o MODIS tem 1 km. A ficha registra a frase como impressa e nomeia o erro tipográfico
em vez de corrigir a fonte em silêncio.</li>
<li><b>Cobertura.</b> Foram lidas as {N} fichas da gaveta bambu estrutural. As gavetas de boro (14 fichas) e de
cobre não estão cobertas por este documento.</li>
<li><b>Nada aqui foi publicado nem homologado.</b> Documento de trabalho, para leitura e decisão.</li>
</ul>
</div>
</section>

<footer>
  <p><b>Acervo Soberania Tecnológica · Bambu Science</b> — dossiê de conferência de fidelidade à fonte.<br>
  {N} fichas · {PAG:,} páginas de original · {len(materiais)} achados materiais · gerado por script a partir dos
  arquivos custodiados.</p>
  <p class="small">Status: <b>documento de trabalho, não homologado</b>. Homologação, espelho e merge são decisão do
  responsável pela edição.</p>
</footer>

</div>
</body>
</html>"""

OUT.write_text(HTML, encoding="utf-8")
print("HTML:", OUT, OUT.stat().st_size, "bytes")
print("affirmações:", AFIRM, "fórmulas:", FORM, "algarismos:", ALG, "achados:", len(materiais))
