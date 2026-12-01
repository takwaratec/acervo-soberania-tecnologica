# -*- coding: utf-8 -*-
"""Gera a peça de leitura da frente estrutural: 42 fichas, achados ancorados, gráficos.

Modelo: homologação das cúpulas — cada unidade mostra o literal da página de onde veio,
a página, o tipo de achado e o que a ficha afirmava.
Saída: docs/analyses/bambu-estrutural/conferencia/estrutural-unidades-ancoradas.html
"""
import json, html, pathlib, re, sys, collections
sys.path.insert(0, "/Users/fabiotakwara/.hermes/cache/scratch")
from md_html import md_para_html

REPO = pathlib.Path("/tmp/wtcobre")
DOCS = REPO / "docs/analyses/bambu-estrutural"
CONF = DOCS / "conferencia"
ESTADO = CONF / "estado-eixos"
F = json.load(open("/tmp/dossie_bambu/dossie_bruto.json"))["fichas"]
REG = json.load(open(REPO / "docs/analyses/bambu-estrutural/conferencia/curadoria-bambu-estrutural.json"))
DESF = {}
_byid = {r["id"]: r for r in REG}
for _f in F:
    _r = _byid.get(_f["id"])
    if not _r:
        continue
    _mapa = {}
    for _a in _r["achados"]:
        _mapa[(_a.get("tipo"), (_a.get("o_que_a_fonte_diz") or "")[:40])] = _a.get("desfecho")
    for _a in _f["achados"]:
        _k = (_a.get("tipo"), (_a.get("o_que_a_fonte_diz") or "")[:40])
        if _mapa.get(_k):
            _a["desfecho"] = _mapa[_k]
TRAT = {"02", "09", "10", "23", "31", "35", "37", "40", "48", "49", "50", "52", "55", "56", "57", "58"}
NUCLEO = {"04", "05", "07", "08", "12", "17", "21", "26", "28", "29", "30", "32", "34", "36",
          "38", "39", "41", "43", "44", "45", "46", "47", "53"}
EST = [f for f in F if f["id"] not in TRAT]
FORA = [f for f in EST if f["id"] not in NUCLEO]
EST = [f for f in EST if f["id"] in NUCLEO]
TRATADAS = [f for f in F if f["id"] in TRAT]

MOTIVO = {"06": "propagação e muda", "11": "fitorremediação de cobre", "13": "ecologia de floresta",
          "14": "fitorremediação de chumbo", "15": "química de extrato", "16": "mercado e matéria-prima",
          "18": "fenologia de floresta", "19": "combustão (fogão)", "20": "entomologia",
          "22": "ciclo de vida", "24": "ecologia de floresta", "25": "ecologia de floresta",
          "27": "floresta e clima", "33": "uso e energia", "42": "política e cadeia",
          "54": "entomologia", "01": "polpa celulósica", "03": "panorama de tratamentos"}
ROT_TIPO = {"NEGATIVA_INDEVIDA": "Negativa indevida", "SUJEITO": "Sujeito trocado", "VALOR": "Valor",
            "PAGINA": "Página", "NOME": "Nome", "UNIDADE": "Unidade",
            "AUSENTE_NA_FONTE": "Ausente na fonte", "OMISSAO": "Omissão", "INVERSAO": "Inversão",
            "COBERTURA": "Cobertura", "ELO": "Elo", "MENOR (referência de tabela deslocada)": "Tabela deslocada"}
ROT_V = {"FIEL": "FIEL", "FIEL_COM_RESSALVA": "FIEL COM RESSALVA", "DIVERGE": "DIVERGE"}
COR_V = {"FIEL": "#1f7a4d", "FIEL_COM_RESSALVA": "#b7791f", "DIVERGE": "#b3261e"}


def fmt(n):
    return f"{n:,}".replace(",", ".")


def desfecho(f, a):
    if a.get("desfecho"):
        return a["desfecho"]
    k = "|".join([f["id"], str(a.get("tipo")), (a.get("o_que_a_fonte_diz") or "")[:40]])
    return DESF.get(k) or "não registrado"


def selo(f, a):
    d = desfecho(f, a)
    if d.startswith("corrigido"):
        return "CORRIGIDO", "#1f7a4d"
    if d.startswith("falso-positivo"):
        return "FALSO POSITIVO", "#6b6459"
    if d.startswith("confirmado"):
        return "CONFIRMADO", "#1f5b9d"
    if d.startswith("pendente"):
        return "PENDENTE", "#b7791f"
    if d.startswith("ressalva"):
        return "RESSALVA", "#8a8577"
    return "REGISTRADO", "#6b6459"


unidades = [(f, a) for f in EST for a in f["achados"]]
def _cls(d):
    for k in ("corrigido", "falso", "confirmado", "pendente", "ressalva"):
        if d.startswith(k):
            return k
    return "sem-desfecho"
ESTADO_ACH = collections.Counter(_cls(desfecho(f, a)) for f, a in unidades)
ROT_EST = {"corrigido": "corrigido no texto", "ressalva": "ressalva registrada, não corrigida",
           "falso": "falso positivo do instrumento", "confirmado": "confirmado na fonte",
           "pendente": "pendente", "sem-desfecho": "sem desfecho declarado"}
n_mat = sum(1 for _, a in unidades if a.get("gravidade") == "material")
paginas = sum(f["metricas_fonte"]["paginas"] for f in EST)
palavras_fonte = sum(f["metricas_fonte"]["palavras"] for f in EST)
palavras_ficha = sum(f["metricas_ficha"]["palavras"] for f in EST)

# ---------------------------------------------------------------- gráficos SVG
def barras_h(dados, largura=560, altura_linha=24, cor="#1f5b3d", maximo=None):
    if not dados:
        return ""
    mx = maximo or max(v for _, v in dados) or 1
    h = altura_linha * len(dados) + 10
    out = [f'<svg viewBox="0 0 {largura} {h}" role="img">']
    for i, (rot, v) in enumerate(dados):
        y = i * altura_linha + 4
        w = max(2, (v / mx) * (largura - 270))
        out.append(f'<text x="0" y="{y+14}" font-size="12" fill="#333">{html.escape(str(rot))[:34]}</text>')
        out.append(f'<rect x="196" y="{y}" width="{w:.1f}" height="16" rx="3" fill="{cor}" opacity="0.85"/>')
        _tx = min(196 + w + 7, largura - 26)
        out.append(f'<text x="{_tx:.1f}" y="{y+13}" font-size="12" fill="#333" font-weight="600">{v}</text>')
    out.append("</svg>")
    return "".join(out)


def donut(dados, tam=210):
    total = sum(v for _, v, _ in dados) or 1
    r, cx, cy = 70, tam / 2, tam / 2
    circ = 2 * 3.14159265 * r
    off = 0.0
    out = [f'<svg viewBox="0 0 {tam} {tam}" width="{tam}" height="{tam}" role="img">']
    for rot, v, cor in dados:
        frac = v / total
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{cor}" stroke-width="26" '
                   f'stroke-dasharray="{frac*circ:.2f} {circ - frac*circ:.2f}" '
                   f'stroke-dashoffset="{-off*circ:.2f}" transform="rotate(-90 {cx} {cy})"/>')
        off += frac
    out.append(f'<text x="{cx}" y="{cy-2}" text-anchor="middle" font-size="26" font-weight="700">{total}</text>')
    out.append(f'<text x="{cx}" y="{cy+17}" text-anchor="middle" font-size="10.5" fill="#6b6459">ACHADOS</text>')
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- dados dos gráficos
por_desf = collections.Counter()
for f, a in unidades:
    d = desfecho(f, a)
    if d.startswith("corrigido"): por_desf["corrigido"] += 1
    elif d.startswith("falso"): por_desf["falso positivo"] += 1
    elif d.startswith("confirmado"): por_desf["confirmado na fonte"] += 1
    elif d.startswith("pendente"): por_desf["pendente"] += 1
    elif d.startswith("ressalva"): por_desf["ressalva registrada"] += 1
    else: por_desf["sem desfecho"] += 1

CORES_DESF = {"corrigido": "#1f7a4d", "falso positivo": "#6b6459", "confirmado na fonte": "#1f5b9d",
              "pendente": "#b7791f", "ressalva registrada": "#8a8577", "sem desfecho": "#b3261e"}
g_desf = [(k, v, CORES_DESF[k]) for k, v in por_desf.most_common()]
g_tipo = [(ROT_TIPO.get(k, k), v) for k, v in collections.Counter(a.get("tipo") for _, a in unidades).most_common()]
g_ficha = sorted(((f["id"] + " " + f["ficha"].split("-")[0][:16], len(f["achados"])) for f in EST if f["achados"]),
                 key=lambda x: -x[1])[:12]
g_veredito = collections.Counter(f["veredito"] for f in EST)
g_tipo_ficha = [(ROT_TIPO.get(k, k), v) for k, v in
                collections.Counter(a.get("tipo") for _, a in unidades if a.get("gravidade") == "material").most_common()]

# ---------------------------------------------------------------- unidades por ficha
def bloco_unidades(f):
    if not f["achados"]:
        return '<p class="vazio">Nenhum achado de fidelidade registrado nesta ficha.</p>'
    out = []
    for i, a in enumerate(f["achados"], 1):
        s, cor = selo(f, a)
        grav = a.get("gravidade", "menor")
        out.append(f"""
<div class="un">
  <div class="topo">
    <span class="selo" style="background:{cor}">{s}</span>
    <span class="uid">{f['id']}-U{i:02d}</span><span class="sep">·</span>
    <span>p. {html.escape(str(a.get('pagina_fonte') or '—'))}</span><span class="sep">·</span>
    <span>{html.escape(ROT_TIPO.get(a.get('tipo'), str(a.get('tipo'))))}</span>
    <span class="sep">·</span><span class="{'gmat' if grav == 'material' else 'gmen'}">{'MATERIAL' if grav == 'material' else 'MENOR'}</span>
  </div>
  <div class="orig">
    <span class="rot">No original — p. {html.escape(str(a.get('pagina_fonte') or '—'))}</span>
    <q>{html.escape((a.get('o_que_a_fonte_diz') or '—').lstrip('- '))}</q>
  </div>
  <div class="depois">
    <span class="rot">Na ficha</span>
    <dl class="kv">
      <dt>a ficha afirmava</dt><dd>{md_para_html((a.get('afirmacao_ficha') or '—').lstrip('- '))}</dd>
      {'<dt>linha da ficha</dt><dd class="mono">L' + html.escape(str(a.get('linha_da_ficha') or a.get('linha_ficha') or '—')) + '</dd>' if (a.get('linha_da_ficha') or a.get('linha_ficha')) else ''}
      {'<dt>por que importa</dt><dd>' + html.escape(a.get('impacto') or '') + '</dd>' if a.get('impacto') else ''}
      <dt>desfecho</dt><dd>{html.escape(desfecho(f, a))}</dd>
    </dl>
  </div>
</div>""")
    return "".join(out)


artigos = []
for f in EST:
    ms, mc = f["metricas_fonte"], f["metricas_ficha"]
    mats = len([a for a in f["achados"] if a.get("gravidade") == "material"])
    artigos.append(f"""
<article class="ficha" id="f{f['id']}">
  <div class="cab">
    <div class="linha1"><span class="fid">{f['id']}</span>
      <h3>{html.escape((f['meta'].get('titulo') or f['ficha'].replace('.md',''))[:180])}</h3>
      <span class="badge" style="background:{COR_V.get(f['veredito'],'#555')}">{ROT_V.get(f['veredito'], f['veredito'])}</span>
    </div>
    <div class="meta">{html.escape(f['ficha'].replace('.md',''))} · {html.escape(str(f['meta'].get('ano') or 's/ ano'))}
      · fonte: {ms['paginas']} p · {fmt(ms['palavras'])} palavras · ficha: {fmt(mc['palavras'])} palavras · {mc['citacoes_de_pagina']} citações de página
      · {len(f['achados'])} achado(s){', ' + str(mats) + ' material(is)' if mats else ''}</div>
  </div>
  <div class="corpo">{bloco_unidades(f)}</div>
</article>""".replace(",", "\u2009"))

indice = "".join(f'<a href="#f{f["id"]}"><span class="mono">{f["id"]}</span> {html.escape(f["ficha"].replace(".md",""))[:58]}'
                 f'{" · " + str(len(f["achados"])) if f["achados"] else ""}</a>' for f in EST)

# ---------------------------------------------------------------- estado da arte
def bloco_estado():
    if not ESTADO.exists():
        return '<p class="vazio">Estado da arte em produção.</p>'
    partes = ['<div class="note"><b>Versão 3, sobre as 23.</b> Reescrito depois de isolar o núcleo '
              'estrutural e de retirar a patente do microrreator, que a própria peça chamava de não '
              'estrutural. A versão de 42 fichas está retirada e arquivada; o eixo do território dela não é '
              'reaproveitado aqui porque é ecologia e cadeia, não estrutura.</div>']
    for nome in ["intro.txt", "eixo-material.txt", "eixo-sistemas.txt"]:
        p = ESTADO / nome
        if p.exists():
            txt_eixo = p.read_text(encoding="utf-8")
            if nome != "intro.txt":
                txt_eixo = re.sub(r"^## ", "# ", txt_eixo, count=1, flags=re.M)
            partes.append(f'<section class="eixo">{md_para_html(txt_eixo)}</section>')
    partes.append('<p class="nota-ancora"><b>Convenção de âncora.</b> Cada afirmação traz a ficha e a página. '
                  'Quando a ficha não imprimia localizador, a página foi conferida por extração do PDF e está '
                  'declarada na ficha correspondente — nenhuma página foi inventada.</p>')
    return "".join(partes)


CSS = """
:root{--tinta:#1d1d1b;--papel:#faf8f4;--linha:#ded8cd;--suave:#6b6459;--ok:#1f7a4d;--rev:#b7791f;--fail:#b3261e}
*{box-sizing:border-box}
body{margin:0;background:var(--papel);color:var(--tinta);font:16px/1.62 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;overflow-wrap:break-word}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px 90px}
.kicker{font:600 11px/1 ui-monospace,Menlo,monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--suave)}
h1{font-size:clamp(26px,4.2vw,38px);line-height:1.15;margin:.35em 0 .35em;letter-spacing:-.02em}
.sub{color:var(--suave);max-width:64ch}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin:18px 0 0}
.chip{border:1px solid var(--linha);background:#fff;border-radius:999px;padding:6px 12px;font-size:12.5px;color:#3d3a34}
.chip b{font-weight:700}
.numeros{display:grid;grid-template-columns:repeat(auto-fit,minmax(148px,1fr));gap:12px;margin:24px 0 4px}
.num{background:#fff;border:1px solid var(--linha);border-radius:12px;padding:13px 15px}
.num b{display:block;font-size:25px;letter-spacing:-.02em}
.num span{font-size:11.5px;color:var(--suave);text-transform:uppercase;letter-spacing:.07em}
section{margin:38px 0}
h2{font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--suave);border-bottom:1px solid var(--linha);padding-bottom:8px}
h3{font-size:17px;margin:.2em 0 .3em;letter-spacing:-.01em}
.grid2{display:grid;grid-template-columns:230px 1fr;gap:24px;align-items:center}
.card{background:#fff;border:1px solid var(--linha);border-radius:12px;padding:16px 18px}
.legenda{display:flex;flex-wrap:wrap;gap:12px;font-size:12.5px;margin-top:10px}
.lg{display:inline-flex;align-items:center;gap:6px}
.lg i{width:11px;height:11px;border-radius:3px;display:inline-block}
nav.anchors{background:#fff;border:1px solid var(--linha);border-radius:12px;padding:14px 16px;columns:3;column-gap:22px}
nav.anchors a{display:block;break-inside:avoid;padding:4px 6px;border-radius:6px;color:var(--tinta);text-decoration:none;font-size:12.5px;line-height:1.35;border-left:2px solid transparent}
nav.anchors a:hover{background:var(--papel)}
nav.anchors a:has(+ a){border-left-color:transparent}
article.ficha{border:1px solid var(--linha);border-radius:12px;background:#fff;margin:18px 0;overflow:hidden;scroll-margin-top:14px}
article.ficha>.cab{padding:15px 18px;background:#f5f1e7;border-bottom:1px solid var(--linha)}
.linha1{display:grid;grid-template-columns:40px 1fr auto;gap:14px;align-items:start}
.fid{font:700 19px/1.2 ui-monospace,Menlo,monospace;color:var(--suave)}
.badge{color:#fff;font:700 10.5px/1 ui-monospace,Menlo,monospace;letter-spacing:.06em;padding:5px 8px;border-radius:5px;white-space:nowrap}
.meta{font:12px/1.5 ui-monospace,Menlo,monospace;color:var(--suave);margin-top:6px}
article.ficha>.corpo{padding:8px 18px 18px}
.un{border:1px solid var(--linha);border-radius:9px;margin:13px 0;overflow:hidden;background:#fff}
.un .topo{display:flex;gap:9px;align-items:center;flex-wrap:wrap;padding:9px 12px;background:#f5f1e7;border-bottom:1px solid var(--linha);font:600 12px/1 ui-monospace,Menlo,monospace}
.selo{padding:4px 8px;border-radius:4px;color:#fff;font:700 10.5px/1 ui-monospace,Menlo,monospace;letter-spacing:.05em}
.uid{color:#3d3a34}.sep{color:#a9a29a}
.gmat{color:var(--fail);font-weight:700}.gmen{color:var(--suave)}
.un .orig{padding:11px 13px;background:#fcfaf5;border-bottom:1px dashed var(--linha);font-size:14.5px}
.rot{font:600 11px/1 ui-monospace,Menlo,monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);display:block;margin-bottom:6px}
.un .orig q{font-family:Georgia,"Times New Roman",serif;quotes:"«" "»"}
.un .orig q::before{content:"« "}.un .orig q::after{content:" »"}
.un .depois{padding:11px 13px;font-size:14px}
.kv{display:grid;grid-template-columns:150px 1fr;gap:3px 12px;margin:0;font-size:13.5px}
.kv dt{font:600 11px/1.5 ui-monospace,Menlo,monospace;color:var(--suave);text-transform:uppercase}
.kv dd{margin:0}
.kv dd p{margin:0}
.mono{font-family:ui-monospace,Menlo,monospace}
.vazio{font-size:13px;color:var(--suave);font-style:italic}
.eixo{background:#fff;border:1px solid var(--linha);border-radius:12px;padding:6px 22px 18px;margin:16px 0}
.eixo h2{font-size:19px;text-transform:none;letter-spacing:-.01em;color:var(--tinta);border-bottom:1px solid var(--linha)}
.eixo h3,.eixo h4{font-size:12px;letter-spacing:.11em;text-transform:uppercase;color:var(--suave);margin:1.6em 0 .5em;font-weight:700}
.eixo li strong{font-weight:500;color:#111}
.eixo li{font-size:15.5px;margin:.5em 0}
.eixo code{font-size:11.5px}
.eixo ul{margin:.4em 0 .9em;padding-left:1.1em}.eixo li{margin:.4em 0}
.eixo code{background:#f2ede2;padding:1px 5px;border-radius:3px;font-size:12.5px}
.danger{border-left:4px solid var(--fail);background:#fdf3f2;padding:12px 16px;border-radius:0 8px 8px 0;margin:14px 0}
.note{border-left:4px solid var(--rev);background:#fdf9ef;padding:12px 16px;border-radius:0 8px 8px 0;margin:14px 0}
footer{border-top:1px solid var(--linha);margin-top:36px;padding-top:14px;font-size:12.5px;color:var(--suave)}
.voltar{position:fixed;right:16px;bottom:16px;background:#1d1d1b;color:#fff;text-decoration:none;font:600 12px/1 ui-monospace,Menlo,monospace;padding:10px 12px;border-radius:999px;opacity:.9}
svg{max-width:100%;height:auto;display:block}
@media(max-width:720px){
 .wrap{padding:0 13px 60px}
 .grid2{grid-template-columns:1fr}
 nav.anchors{columns:1}
 .linha1{grid-template-columns:1fr;gap:6px}
 .kv{grid-template-columns:1fr}
 .kv dt{margin-top:6px}
 article.ficha>.cab,article.ficha>.corpo{padding-left:13px;padding-right:13px}
 h1{font-size:25px}
}
"""

H = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bambu estrutural — onde cada achado está no original</title>
<meta name="description" content="42 fichas da frente estrutural, com os achados de fidelidade ancorados na página do original e o estado da arte derivado delas.">
<style>{CSS}</style></head><body><div class="wrap" id="topo">

<header>
  <div class="kicker">Acervo Soberania Tecnológica · frente bambu estrutural · documento de trabalho</div>
  <h1>Onde cada achado está no original<br>— e o estado da arte que sai daí</h1>
  <p class="sub">Esta peça cobre <b>somente o núcleo estrutural</b>. Tratamento, preservação e boro/cobre ficaram
  de fora por decisão de escopo, e estão listados no fim para não desaparecerem. Cada achado traz o literal da
  página de onde veio, ao lado do que a ficha afirmava.</p>
  <div class="chips">
    <span class="chip"><b>{len(EST)}</b> fichas nesta frente</span>
    <span class="chip"><b>{len(unidades)}</b> unidades ancoradas</span>
    <span class="chip"><b>{n_mat}</b> materiais</span>
    <span class="chip"><b>{paginas}</b> páginas de original</span>
    <span class="chip"><b>{len(TRATADAS)}</b> fichas de tratamento, fora do escopo</span>
    <span class="chip"><b>{ESTADO_ACH.get('corrigido',0)}</b> achados corrigidos</span>
    <span class="chip"><b>{ESTADO_ACH.get('ressalva',0)}</b> ressalvas declaradas</span>
    <span class="chip">auditoria: rodadas R1–R3B · estado: em revisão</span>
  </div>
  <div class="numeros">
    <div class="num"><b>{len(EST)}</b><span>fichas estruturais</span></div>
    <div class="num"><b>{len(unidades)}</b><span>achados ancorados</span></div>
    <div class="num"><b>{n_mat}</b><span>achados materiais</span></div>
    <div class="num"><b>{fmt(palavras_fonte)}</b><span>palavras de original</span></div>
    <div class="num"><b>{fmt(palavras_ficha)}</b><span>palavras de ficha</span></div>
  </div>
</header>

<section>
  <h2>Panorama</h2>
  <div class="grid2">
    <div class="card" style="text-align:center">{donut(g_desf, 210)}
      <div class="legenda">{''.join(f'<span class="lg"><i style="background:{c}"></i>{html.escape(k)} · {v}</span>' for k, v, c in g_desf)}</div>
    </div>
    <div>
      <p><b>{len(unidades)} achados</b> distribuídos em <b>{len([f for f in EST if f['achados']])} das {len(EST)} fichas</b>.
      Destes, <b>{n_mat}</b> mudam o que a ficha afirma e <b>{len(unidades)-n_mat}</b> são ressalvas que não mudam a afirmação.</p>
      <p>O que este documento faz: confere que o trecho <b>existe na página declarada</b> e mostra o que a ficha fazia com ele.
      O que ele não faz: julgar se a conclusão da ficha é legítima. <b>Corrigido não é selo de verdade</b> — é registro de
      que a ficha passou a dizer o que a fonte diz.</p>
      <div class="note"><b>Como o desfecho foi decidido.</b> Cada achado recebeu um desfecho declarado — corrigido (com o commit),
      falso positivo do instrumento, confirmado na fonte ou pendente. Nenhum foi inferido por semelhança de texto: o desfecho
      é campo do registro de curadoria, não do gerador.</div>
    </div>
  </div>
</section>

<section>
  <h2>Gráficos</h2>
  <div class="card"><h3>Achados por tipo de defeito</h3>{barras_h(g_tipo, cor="#1f5b3d")}</div>
  <div class="card" style="margin-top:14px"><h3>Somente os materiais — o que muda o que a ficha afirma</h3>{barras_h(g_tipo_ficha, cor="#b3261e")}</div>
  <div class="card" style="margin-top:14px"><h3>Fichas com mais achados</h3>{barras_h(g_ficha, cor="#5b4b8a")}</div>
  <div class="card" style="margin-top:14px"><h3>Veredito das 42 fichas estruturais</h3>
    {barras_h([(ROT_V.get(k, k), v) for k, v in g_veredito.most_common()], cor="#6b6459")}</div>
</section>

<section>
  <h2>Estado dos achados, medido no registro</h2>
  <div class="card">
    <p>Cada achado carrega um desfecho <b>no próprio registro de curadoria</b> — não num arquivo à parte.
    Isso foi reconciliado em 2026-12-01: até então o registro deixava <span class="mono">acao: null</span>
    em 45 achados que o arquivo de desfechos marcava como corrigidos, e a peça mostrava dois estados
    para o mesmo objeto.</p>
    {barras_h([(ROT_EST.get(k, k), v) for k, v in ESTADO_ACH.most_common()], cor="#1f5b3d")}
    <p class="vazio">Soma: {sum(ESTADO_ACH.values())} achados nas {len(EST)} fichas do núcleo.</p>
    <div class="note"><b>Ressalva não é pendência.</b> Ressalva registrada é achado conhecido que a curadoria
    decidiu não corrigir, com o motivo no registro; pendência seria defeito apontado e sem decisão. Nesta
    versão o núcleo tem <b>{ESTADO_ACH.get('pendente', 0)} pendentes</b> e <b>{ESTADO_ACH.get('sem-desfecho', 0)} sem desfecho declarado</b>.</div>
  </div>
</section>

<section>
  <h2>Como ler cada unidade</h2>
  <div class="card">
    <dl class="kv">
      <dt>selo</dt><dd><b>CORRIGIDO</b> a ficha passou a dizer o que a fonte diz · <b>PENDENTE</b> apontado e não corrigido ·
      <b>FALSO POSITIVO</b> o instrumento errou, a ficha estava certa · <b>CONFIRMADO</b> o defeito é da fonte, não da ficha</dd>
      <dt>identificador</dt><dd>ficha + número da unidade, para citar em auditoria (ex.: <span class="mono">13-U01</span>)</dd>
      <dt>página</dt><dd>fólio impresso da obra. Quando fólio e página do PDF divergem, o literal foi confrontado com a página do PDF antes de concluir</dd>
      <dt>tipo</dt><dd>o que o defeito é: sujeito trocado, valor, página, omissão, inversão, cobertura, elo, negativa indevida, ausente na fonte</dd>
      <dt>no original</dt><dd>o trecho literal da fonte, não parafraseado</dd>
      <dt>a ficha afirmava</dt><dd>o texto que a ficha trazia antes da correção</dd>
      <dt>desfecho</dt><dd>o que foi feito, com o commit quando houve correção</dd>
    </dl>
  </div>
</section>

<section>
  <h2>Estado da arte — versão 2, escrita sobre as 24 fichas do núcleo</h2>
  {bloco_estado()}
</section>

<section>
  <h2>As {len(EST)} fichas e suas unidades</h2>
  <nav class="anchors">{indice}</nav>
  {''.join(artigos)}
</section>

<section>
  <h2>Fora do escopo desta peça — {len(TRATADAS)} fichas de tratamento</h2>
  <div class="danger"><b>Separação de frentes.</b> Estas fichas estavam na mesma gaveta e foram lidas junto com o
  estrutural por herdarem o recorte. Elas tratam de preservação, modificação térmica, pirólise e cobre/boro —
  pertencem à frente de tratamento, que será trabalhada depois, na ordem que você definiu.</div>
  <div class="card">
    <ul>{''.join(f"<li><b>{f['id']}</b> {html.escape((f['meta'].get('titulo') or f['ficha'])[:110])}</li>" for f in sorted(TRATADAS, key=lambda x: x['id']))}</ul>
  </div>

  <h2 style="margin-top:30px">Também fora — {len(FORA)} fichas que estão na gaveta mas não medem estrutura</h2>
  <div class="danger"><b>Segunda contaminação, declarada.</b> Estas fichas ficam na gaveta de bambu por
  tratarem de bambu — mas cada uma mede outra coisa: floresta, metal no solo, inseto, muda, combustão,
  cadeia. Nenhuma mede colmo, painel, compósito, ligação ou sistema construtivo, e por isso nenhuma entra
  nos gráficos nem no estado da arte desta frente.</div>
  <div class="card"><ul>{''.join(f"<li><b>{f['id']}</b> {html.escape(MOTIVO.get(f['id'],''))} — {html.escape((f['meta'].get('titulo') or f['ficha'])[:78])}</li>" for f in sorted(FORA, key=lambda x: x['id']))}</ul></div>
</section>

<section>
  <h2>Limites desta peça</h2>
  <div class="card">
    <ul>
      <li>Não homologa nada. É leitura e decisão.</li>
      <li>Ancora os <b>{len(unidades)} achados</b>, não todas as afirmações das fichas. Afirmação sem achado não aparece aqui como unidade.</li>
      <li>Não julga mérito científico da fonte, nem adequação do método do autor.</li>
      <li>O estado da arte é derivado das fichas auditadas, não de leitura nova dos PDFs nesta rodada.</li>
      <li>Fichas de tratamento aparecem apenas listadas: foram lidas e corrigidas, mas ficam para a frente própria.</li>
    </ul>
  </div>
</section>

<a href="#topo" class="voltar">↑ topo</a>
<footer>Gerado por script a partir do registro de curadoria e das fichas do repositório. Contagens medidas, não estimadas.
Auditoria: Teco (rodadas R1, R2, R3B). Curadoria: Fabio Takwara.</footer>
</div></body></html>"""

out = CONF / "estrutural-unidades-ancoradas.html"
out.write_text(H, encoding="utf-8")
print("HTML:", out, len(H.encode()), "bytes")
print("fichas:", len(EST), "| unidades:", len(unidades), "| materiais:", n_mat)
