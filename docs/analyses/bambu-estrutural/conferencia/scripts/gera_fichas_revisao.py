# -*- coding: utf-8 -*-
"""Gera HTML de avaliação: as 58 fichas integrais, com antes/depois das 15 reescritas.

Saída: docs/analyses/bambu-estrutural/conferencia/fichas-revisao.html
"""
import json, html, pathlib, re, sys
sys.path.insert(0, "/Users/fabiotakwara/.hermes/cache/scratch")
from md_html import md_para_html

REPO = pathlib.Path("/tmp/wtcobre")
DOCS = REPO / "docs/analyses/bambu-estrutural"
ANTES = pathlib.Path("/tmp/teco-bambu-estrutural-r1/ANTES")
BRUTO = json.load(open("/tmp/dossie_bambu/dossie_bruto.json"))["fichas"]
DESF = json.load(open("/tmp/dossie_bambu/desfechos.json"))
REESCRITAS = {p.name for p in pathlib.Path("/tmp/teco-bambu-estrutural-r1/REESCRITA").glob("*.md")}
REESCRITAS = {re.sub(r"^\d+-", "", n) for n in REESCRITAS}

def fmt(n):
    return f"{n:,}".replace(",", ".")


COR = {"FIEL": "#1f7a4d", "FIEL_COM_RESSALVA": "#b7791f", "DIVERGE": "#b3261e"}
ROT = {"FIEL": "FIEL", "FIEL_COM_RESSALVA": "FIEL COM RESSALVA", "DIVERGE": "DIVERGE"}
ROT_TIPO = {"NEGATIVA_INDEVIDA": "Negativa indevida", "SUJEITO": "Sujeito trocado", "VALOR": "Valor",
            "PAGINA": "Página", "NOME": "Nome", "UNIDADE": "Unidade",
            "AUSENTE_NA_FONTE": "Ausente na fonte", "OMISSAO": "Omissão", "INVERSAO": "Inversão",
            "COBERTURA": "Cobertura", "ELO": "Elo"}


def sem_titulo(md):
    """Remove o H1 da ficha: ele já é o título do cartão."""
    linhas = md.splitlines()
    out = []
    pulou = False
    for l in linhas:
        if not pulou and l.startswith("# "):
            pulou = True
            continue
        out.append(l)
    return "\n".join(out)


def corpo(txt):
    if txt.startswith("---"):
        i = txt.find("\n---", 3)
        return txt[i + 4:]
    return txt


def contar(md):
    c = corpo(md)
    return {
        "palavras": len(c.split()),
        "paginas": len(re.findall(r"\(p\. ?\d|PDF p\. ?\d|p\. ?\d", c)),
        "secoes": len(re.findall(r"^## ", c, re.M)),
    }


fichas = []
for f in BRUTO:
    p = DOCS / f["ficha"]
    txt = p.read_text(encoding="utf-8")
    antes = ANTES / f["ficha"]
    a = antes.read_text(encoding="utf-8") if antes.exists() else None
    fichas.append({"f": f, "txt": txt, "antes": a, "reescrita": f["ficha"] in REESCRITAS})

n_reesc = sum(1 for x in fichas if x["reescrita"])
tot_ant = sum(contar(x["antes"])["palavras"] for x in fichas if x["antes"])
tot_dep = sum(contar(x["txt"])["palavras"] for x in fichas if x["antes"])


def bloco_achados(f):
    if not f["achados"]:
        return '<p class="vazio">Nenhum achado registrado nesta ficha.</p>'
    out = []
    for a in f["achados"]:
        k = "|".join([f["id"], str(a.get("tipo")), (a.get("o_que_a_fonte_diz") or "")[:40]])
        desf = DESF.get(k, a.get("desfecho") or "—")
        grav = a.get("gravidade", "menor")
        out.append(f"""
<div class="ach {'mat' if grav == 'material' else ''}">
  <div class="ach-top">
    <span class="tag {'t-mat' if grav == 'material' else 't-men'}">{'MATERIAL' if grav == 'material' else 'menor'}</span>
    <span class="tag t-tipo">{html.escape(ROT_TIPO.get(a.get('tipo'), str(a.get('tipo'))))}</span>
    <span class="mono sm">fonte p. {html.escape(str(a.get('pagina_fonte') or '—'))}</span>
  </div>
  <div class="par">
    <div class="lado ruim"><h6>A ficha afirmava</h6><p>{md_para_html((a.get('afirmacao_ficha') or '—').lstrip('- '))}</p></div>
    <div class="lado bom"><h6>O original diz</h6><p>{md_para_html((a.get('o_que_a_fonte_diz') or '—').lstrip('- '))}</p></div>
  </div>
  {'<p class="imp"><b>Por que importa:</b> ' + html.escape(a.get('impacto') or '') + '</p>' if a.get('impacto') else ''}
  <p class="desf"><b>Desfecho:</b> {html.escape(desf)}</p>
</div>""")
    return "".join(out)


itens = []
for k, x in enumerate(fichas, 1):
    f, txt, antes = x["f"], x["txt"], x["antes"]
    mc, ma = contar(txt), (contar(antes) if antes else None)
    ms = f["metricas_fonte"]
    delta = ""
    if ma:
        delta = (f'<span class="delta">antes {fmt(ma["palavras"])} palavras · {ma["paginas"]} citações → '
                 f'agora {fmt(mc["palavras"])} palavras · {mc["paginas"]} citações</span>').replace(",", ".")
    abas = ""
    if antes:
        abas = f"""
  <div class="abas">
    <button class="aba ativa" data-alvo="atual-{k}">Ficha atual (reescrita)</button>
    <button class="aba" data-alvo="antes-{k}">Versão anterior ({fmt(ma['palavras'])} palavras)</button>
  </div>
  <div class="painel-ficha" id="atual-{k}">{md_para_html(sem_titulo(corpo(txt)))}</div>
  <div class="painel-ficha oculto" id="antes-{k}">{md_para_html(sem_titulo(corpo(antes)))}</div>
  """
    else:
        abas = f'<div class="painel-ficha">{md_para_html(sem_titulo(corpo(txt)))}</div>'

    itens.append(f"""
<article class="ficha" id="f{k}">
  <header class="fh">
    <div class="fid mono">{f['id']}</div>
    <div class="ftit">
      <h3>{html.escape((f['meta'].get('titulo') or f['ficha'].replace('.md',''))[:160])}</h3>
      <p class="sm">{html.escape(f['ficha'].replace('.md',''))} · {html.escape(str(f['meta'].get('ano') or 's/ ano'))}
      {(' · ' + html.escape(str(f['meta'].get('veiculo')))) if f['meta'].get('veiculo') else ''}</p>
      <p class="sm">fonte: {ms['paginas']} p · {fmt(ms['palavras'])} palavras · ficha hoje: {fmt(mc['palavras'])} palavras · {mc['paginas']} citações de página</p>
      {delta}
    </div>
    <div class="fbadges">
      <span class="badge" style="background:{COR.get(f['veredito'], '#555')}">{ROT.get(f['veredito'], f['veredito'])}</span>
      {'<span class="badge b-reesc">REESCRITA</span>' if x['reescrita'] else ''}
      {f'<span class="badge b-mat">{len([a for a in f["achados"] if a.get("gravidade") == "material"])} achado' + ('s' if len([a for a in f['achados'] if a.get('gravidade') == 'material']) > 1 else '') + ' material' + ('is' if len([a for a in f['achados'] if a.get('gravidade') == 'material']) > 1 else '') + '</span>' if any(a.get('gravidade') == 'material' for a in f['achados']) else ''}
    </div>
  </header>
  <section class="achados">
    <h4>Achados de fidelidade</h4>
    {bloco_achados(f)}
  </section>
  {abas}
</article>""".replace(",", "\u202f").replace("\u202f", ",") if False else f"""
<article class="ficha" id="f{k}">
  <header class="fh">
    <div class="fid mono">{f['id']}</div>
    <div class="ftit">
      <h3>{html.escape((f['meta'].get('titulo') or f['ficha'].replace('.md',''))[:160])}</h3>
      <p class="sm">{html.escape(f['ficha'].replace('.md',''))} · {html.escape(str(f['meta'].get('ano') or 's/ ano'))}
      {(' · ' + html.escape(str(f['meta'].get('veiculo')))) if f['meta'].get('veiculo') else ''}</p>
      <p class="sm">fonte: {ms['paginas']} p · {fmt(ms['palavras'])} palavras · ficha hoje: {fmt(mc['palavras'])} palavras · {mc['paginas']} citações de página</p>
      {delta}
    </div>
    <div class="fbadges">
      <span class="badge" style="background:{COR.get(f['veredito'], '#555')}">{ROT.get(f['veredito'], f['veredito'])}</span>
      {'<span class="badge b-reesc">REESCRITA</span>' if x['reescrita'] else ''}
      {f'<span class="badge b-mat">{len([a for a in f["achados"] if a.get("gravidade") == "material"])} achado' + ('s' if len([a for a in f['achados'] if a.get('gravidade') == 'material']) > 1 else '') + ' material' + ('is' if len([a for a in f['achados'] if a.get('gravidade') == 'material']) > 1 else '') + '</span>' if any(a.get('gravidade') == 'material' for a in f['achados']) else ''}
    </div>
  </header>
  <section class="achados">
    <h4>Achados de fidelidade</h4>
    {bloco_achados(f)}
  </section>
  {abas}
</article>""")

indice = "".join(
    f'<a href="#f{k}" class="{"r" if x["reescrita"] else ""}">'
    f'<span class="mono">{f["id"]}</span> {html.escape(f["ficha"].replace(".md",""))}</a>'
    for k, x in enumerate(fichas, 1) for f in [x["f"]])

CSS = """
:root{--tinta:#1d1d1b;--papel:#faf8f4;--linha:#ded8cd;--suave:#6b6459;--verde:#1f7a4d;--vermelho:#b3261e;--ouro:#b7791f}
*{box-sizing:border-box}
body{margin:0;background:var(--papel);color:var(--tinta);font:16px/1.62 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px 90px}
header.topo{padding:44px 0 22px;border-bottom:2px solid var(--tinta)}
.kicker{font:600 11px/1 ui-monospace,Menlo,monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--suave)}
h1{font-size:clamp(26px,4.4vw,40px);line-height:1.14;margin:.34em 0 .3em;letter-spacing:-.02em}
.sub{color:var(--suave);max-width:62ch}
.selo{display:inline-block;margin-top:14px;padding:7px 12px;border:1px solid var(--linha);border-radius:999px;font-size:12.5px;color:var(--suave);background:#fff}
.numeros{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:26px 0 8px}
.num{background:#fff;border:1px solid var(--linha);border-radius:12px;padding:14px 16px}
.num b{display:block;font-size:26px;letter-spacing:-.02em}
.num span{font-size:12px;color:var(--suave);text-transform:uppercase;letter-spacing:.08em}
nav.anchors{background:#fff;border:1px solid var(--linha);border-radius:12px;margin:24px 0 30px;padding:14px 16px;columns:3;column-gap:22px}
nav.anchors::-webkit-scrollbar{display:none}
nav.anchors .tit{column-span:all;font:600 11px/1 ui-monospace,Menlo,monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--suave);margin:0 0 10px}
nav.anchors a{display:block;break-inside:avoid;padding:4px 7px;border-radius:6px;color:var(--tinta);text-decoration:none;font-size:12.5px;border-left:2px solid transparent;line-height:1.35}
nav.anchors a:hover{background:#fff}
nav.anchors a.r{border-left-color:var(--vermelho);font-weight:600}
article.ficha{background:#fff;border:1px solid var(--linha);border-radius:14px;padding:26px 28px;margin:0 0 26px;scroll-margin-top:16px}
.fh{display:grid;grid-template-columns:44px 1fr auto;gap:16px;align-items:start;padding-bottom:16px;border-bottom:1px solid var(--linha)}
.fid{font-size:20px;color:var(--suave);padding-top:3px}
.ftit h3{margin:0 0 6px;font-size:19px;line-height:1.28;letter-spacing:-.01em}
.sm{font-size:12.5px;color:var(--suave);margin:2px 0}
.mono{font-family:ui-monospace,Menlo,monospace}
.delta{display:inline-block;margin-top:6px;font:600 12px/1.4 ui-monospace,Menlo,monospace;color:var(--vermelho);background:#fdf1ef;border:1px solid #f3d3cf;border-radius:6px;padding:4px 8px}
.fbadges{display:flex;flex-direction:column;gap:6px;align-items:flex-end}
.badge{color:#fff;font:600 10.5px/1 ui-monospace,Menlo,monospace;letter-spacing:.06em;padding:5px 8px;border-radius:5px;white-space:nowrap}
.b-reesc{background:#111}.b-mat{background:#7a1d17}
section.achados{margin:20px 0 6px}
section.achados h4{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--suave);margin:0 0 10px}
.ach{border:1px solid var(--linha);border-radius:10px;padding:12px 14px;margin-bottom:10px;background:#fcfbf8}
.ach.mat{border-color:#e8c9c4;background:#fffafa}
.ach-top{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:8px}
.tag{font:600 10px/1 ui-monospace,Menlo,monospace;padding:4px 7px;border-radius:4px;letter-spacing:.06em}
.t-mat{background:var(--vermelho);color:#fff}.t-men{background:#efece5;color:#6b6459}.t-tipo{background:#eef3ef;color:#1f5b3d}
.par{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.lado h6{margin:0 0 4px;font-size:10.5px;letter-spacing:.1em;text-transform:uppercase}
.lado.ruim h6{color:var(--vermelho)}.lado.bom h6{color:var(--verde)}
.lado p{margin:0;font-size:14px}
.imp,.desf{font-size:13px;margin:8px 0 0;color:#3d3a34}
.abas{display:flex;gap:6px;margin:18px 0 0;flex-wrap:wrap}
.aba{font:600 12px/1 inherit;padding:8px 13px;border-radius:8px 8px 0 0;border:1px solid var(--linha);border-bottom:none;background:#f2efe8;color:#4a463f;cursor:pointer}
.aba.ativa{background:#fff;color:var(--tinta);border-color:var(--tinta)}
.painel-ficha{border-top:2px solid var(--tinta);padding-top:18px}
.painel-ficha.oculto{display:none}
.painel-ficha h1{font-size:22px;margin:.2em 0 .5em}.painel-ficha h2{font-size:17px;margin:1.5em 0 .4em;letter-spacing:-.01em}
.painel-ficha h3{font-size:15px;margin:1.2em 0 .3em}
.painel-ficha p{margin:.55em 0}
.painel-ficha blockquote{margin:.9em 0;padding:.6em .9em;border-left:3px solid var(--ouro);background:#fdfaf2;color:#3d3a34}
.painel-ficha ul,.painel-ficha ol{margin:.5em 0 .8em;padding-left:1.15em}
.painel-ficha li{margin:.25em 0}
.tab-wrap{overflow-x:auto;margin:.9em 0;border:1px solid var(--linha);border-radius:8px}
.painel-ficha table{border-collapse:collapse;width:100%;font-size:13px}
.painel-ficha th,.painel-ficha td{border-bottom:1px solid var(--linha);padding:6px 9px;text-align:left;vertical-align:top}
.painel-ficha th{background:#f4f1ea;font-weight:600}
.painel-ficha code{background:#f1eee7;padding:1px 4px;border-radius:3px;font-size:12.5px;overflow-wrap:anywhere;word-break:break-word}
.painel-ficha,.ach,.lado{min-width:0}
.painel-ficha,.painel-ficha p,.painel-ficha li,.painel-ficha blockquote{overflow-wrap:anywhere;word-break:break-word}
.painel-ficha td{overflow-wrap:break-word}
.painel-ficha th{white-space:nowrap}
.painel-ficha td:first-child{min-width:96px}
.vazio{font-size:13px;color:var(--suave);font-style:italic}
.voltar{position:fixed;right:16px;bottom:16px;z-index:30;background:#1d1d1b;color:#fff;text-decoration:none;font:600 12px/1 ui-monospace,Menlo,monospace;padding:10px 12px;border-radius:999px;opacity:.9}
.voltar:hover{opacity:1}
footer{border-top:1px solid var(--linha);margin-top:40px;padding-top:16px;font-size:12.5px;color:var(--suave)}
@media (max-width:720px){
 .wrap{padding:0 13px 60px}
 article.ficha{padding:18px 15px;border-radius:11px}
 .fh{grid-template-columns:1fr;gap:8px}
 .fbadges{flex-direction:row;align-items:center;flex-wrap:wrap}
 .par{grid-template-columns:1fr}
 nav.anchors{margin:18px 0 22px;padding:12px;columns:1}
 h1{font-size:26px}
}
"""

H = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Fichas do bambu estrutural — 58 integrais, {n_reesc} reescritas</title>
<meta name="description" content="As 58 fichas integrais da gaveta bambu estrutural, com antes e depois das 15 reescritas após auditoria de fidelidade à fonte.">
<style>{CSS}</style></head><body><div class="wrap">

<header class="topo" id="topo">
  <div class="kicker">Acervo Soberania Tecnológica · gaveta bambu estrutural · documento de trabalho</div>
  <h1>As 58 fichas integrais, para leitura<br>— e as 15 que foram reescritas, com antes e depois</h1>
  <p class="sub">Cada ficha aqui está inteira, sem resumo intermediário. Nas {n_reesc} reescritas há duas abas: o texto de hoje
  e o texto anterior à auditoria, para você comparar o que mudou. Acima de cada ficha, os achados de fidelidade com
  a página da fonte e o que aconteceu com cada um.</p>
  <div class="selo">Nada aqui foi homologado nem publicado. Leitura e decisão.</div>
  <div class="numeros">
    <div class="num"><b>58</b><span>fichas integrais</span></div>
    <div class="num"><b>{n_reesc}</b><span>reescritas na auditoria</span></div>
    <div class="num"><b>{fmt(tot_ant)}</b><span>palavras nas 15, antes</span></div>
    <div class="num"><b>{fmt(tot_dep)}</b><span>palavras nas 15, agora</span></div>
  </div>
</header>

<nav class="anchors">
  <div class="tit">Ir para a ficha — as marcadas em vermelho são as reescritas</div>
  {indice}
</nav>

{''.join(itens)}

<a href="#topo" class="voltar">↑ índice</a>

<footer>
  Documento gerado por script a partir dos arquivos do repositório e do histórico git (versões anteriores vêm do
  commit 35ac2639). Contagem de palavras e de citações de página medida por script, não estimada.
  Auditoria: Teco, rodadas R1–R3B. Curadoria: Fabio Takwara.
</footer>
</div>
<script>
document.querySelectorAll('.aba').forEach(function(b){{
  b.addEventListener('click',function(){{
    var grupo=b.closest('.ficha');
    grupo.querySelectorAll('.aba').forEach(function(x){{x.classList.remove('ativa')}});
    b.classList.add('ativa');
    var atual=grupo.querySelector('#atual-'+b.dataset.alvo.split('-')[1]);
    var antes=grupo.querySelector('#antes-'+b.dataset.alvo.split('-')[1]);
    if(atual&&antes){{atual.classList.toggle('oculto',b.dataset.alvo.indexOf('antes')===0);
                      antes.classList.toggle('oculto',b.dataset.alvo.indexOf('atual')===0);}}
  }});
}});
</script>
</body></html>"""

out = DOCS / "conferencia/fichas-revisao.html"
out.write_text(H, encoding="utf-8")
print("HTML:", out, len(H.encode()), "bytes")
print("fichas:", len(fichas), "| reescritas:", n_reesc)
