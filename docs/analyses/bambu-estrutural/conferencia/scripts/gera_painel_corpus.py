# -*- coding: utf-8 -*-
"""Gera o painel do corpus bambu-estrutural em HTML.

Lê as fichas de docs/analyses/bambu-estrutural/, extrai frontmatter, e emite um
HTML autônomo com: situação do corpus, fichas por origem/tipo/ano, e o estado
da auditoria TECO (lido de auditoria_teco.json quando existir).

Uso: python3.13 gera_painel_corpus.py [--saida caminho.html]
"""
import re, json, sys, pathlib, datetime, collections
import yaml

BASE = pathlib.Path("/tmp/wtcobre/docs/analyses/bambu-estrutural")
AUD = pathlib.Path("/tmp/auditoria_teco/auditoria_por_ficha.json")

FICHA_TIPOS = {
    "ficha-cientifica": "Ficha científica",
    "ficha-academica": "Ficha acadêmica",
    "manual-tecnico": "Manual técnico",
    "documento-de-patente": "Patente",
    "documento-institucional": "Documento institucional",
    "material-didatico-institucional": "Material didático",
    "periodico-institucional": "Periódico institucional",
    "norma-ou-regulamento": "Norma/regulamento",
}

LOTE2 = {
    "botero-2006-manual-industrializacao-bambu", "montoya-2006-secagem-guadua-tropical",
    "nec-2016-estruturas-guadua-equador", "inbar-2025-manual-projeto-iso-22156",
    "kaminski-2016-durabilidade-preservacao-bambu", "ghavami-2003-propriedades-mecanicas-colmos",
    "moreira-2018-resistencia-mecanica-bambus",
    "rincon-2025-caracterizacao-mecanica-guadua-villavicencio",
    "sanchez-vivas-2019-propriedades-mecanicas-bambu-sintese",
    "lao-2021-conexoes-estruturas-bambu", "bambus-2002-conexoes-bambu",
    "iso-22156-2022-capacidade-ligacoes", "inbar-2001-totem-preservacao-seiva",
    "longuinho-2006-estudo-propriedades-mecanicas-bambu", "br-102018015711-vigas-bambucreto",
}

GHAVAMI9 = {
    "sanchez-cruz-2002-phyllostachys-aurea-flambagem", "rusinque-2009-tenacidade-modo-i-ii",
    "krause-2009-elementos-bambu-trelicas-espaciais", "rosa-2005-propriedades-dinamicas-bambus",
    "kravtsova-2011-torcao-flexao-moso", "navarro-2011-bambu-reforco-concreto",
    "rodrigues-2004-cinza-casca-arroz-polpa-bambu", "azadeh-2018-calor-propriedades-dendrocalamus",
    "krause-2015-micromecanica-laminas-dendrocalamus",
}


ELIM = pathlib.Path("/tmp/wtcobre/docs/analyses/bambu-estrutural/conferencia/ELIMINACOES.json")


def eliminadas():
    if not ELIM.exists():
        return set()
    try:
        return {x["slug"] for x in json.loads(ELIM.read_text(encoding="utf-8"))}
    except Exception:
        return set()


def ler_fichas():
    out = []
    fora = eliminadas()
    for f in sorted(BASE.glob("*.md")):
        t = f.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
        fm = yaml.safe_load(m.group(1)) if m else {}
        if fm.get("tipo_documental") not in FICHA_TIPOS:
            continue
        if f.stem in fora:
            continue
        fonte = str(fm.get("fonte_lida", "")) + str(fm.get("fonte_primaria", ""))
        if "puc-rio-orientados" in fonte or f.stem in GHAVAMI9:
            origem = "Ghavami (9 obras orientadas)"
        elif f.stem in LOTE2:
            origem = "Lote 2 (2026-12-01)"
        else:
            origem = "Núcleo anterior"
        out.append({
            "slug": f.stem,
            "titulo": str(fm.get("titulo", "")).strip(),
            "tipo": FICHA_TIPOS[fm["tipo_documental"]],
            "ano": str(fm.get("ano", "—")),
            "origem": origem,
            "estado": str(fm.get("estado_documental", "—")),
            "hash": str(fm.get("hash_sha256", ""))[:16],
            "fonte": fonte[:160],
        })
    return out


def carregar_auditoria():
    if not AUD.exists():
        return None
    try:
        return json.loads(AUD.read_text(encoding="utf-8"))
    except Exception:
        return None


def barra(n, total, cor):
    pct = 0 if not total else round(100 * n / total)
    return f'<div class="bar"><span style="width:{pct}%;background:{cor}"></span></div>'


def main():
    saida = pathlib.Path(sys.argv[sys.argv.index("--saida") + 1]) if "--saida" in sys.argv else BASE / "conferencia" / "PAINEL_CORPUS.html"
    fichas = ler_fichas()
    aud = carregar_auditoria()
    total = len(fichas)
    por_origem = collections.Counter(f["origem"] for f in fichas)
    por_tipo = collections.Counter(f["tipo"] for f in fichas)
    por_estado = collections.Counter(f["estado"] for f in fichas)

    situacao = {f["slug"]: "sem-auditoria" for f in fichas}
    decisao = {f["slug"]: "—" for f in fichas}
    tema = {f["slug"]: "—" for f in fichas}
    assunto = {f["slug"]: "—" for f in fichas}
    if aud:
        for s in situacao:
            r = aud.get(s)
            if not r:
                continue
            situacao[s] = {"PASS": "pass", "REVISAO": "revisao", "FAIL": "fail",
                           "INCONCLUSIVO": "sem-original"}.get(r["fidelidade"], "sem-auditoria")
            decisao[s] = r["decisao"]
            if r["decisao"] == "registro-documental":
                decisao[s] = "registro (não conta como obra)"
            tema[s] = r["tema"]
    conta = collections.Counter(situacao.values())
    conta_dec = collections.Counter(decisao.values())

    CORES = {"pass": "#1a7f37", "revisao": "#9a6700", "fail": "#cf222e",
             "sem-original": "#6639ba", "fora-de-tema": "#57606a", "sem-auditoria": "#8c959f"}

    linhas = []
    for f in sorted(fichas, key=lambda x: (x["origem"], x["ano"], x["slug"])):
        st = situacao[f["slug"]]
        linhas.append(
            f'<tr class="st-{st}"><td><code>{f["slug"]}</code></td><td>{f["titulo"][:90]}</td>'
            f'<td>{f["ano"]}</td><td>{f["tipo"]}</td><td>{f["origem"]}</td>'
            f'<td><span class="tag" style="background:{CORES[st]}">{st}</span></td>'
            f'<td>{tema[f["slug"]]}</td><td>{decisao[f["slug"]]}</td></tr>'
        )

    opcoes = "".join(f"<option value='{k}'>{k} ({v})</option>" for k, v in por_origem.items())

    html = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Corpus bambu-estrutural — Acervo Soberania Tecnológica</title>
<style>
:root {{ --fg:#1f2328; --mut:#59636e; --line:#d1d9e0; --bg:#f6f8fa; }}
* {{ box-sizing:border-box }}
body {{ margin:0; font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif; color:var(--fg); background:#fff }}
header {{ background:#0d1117; color:#fff; padding:34px 28px 26px }}
header h1 {{ margin:0 0 6px; font-size:26px; letter-spacing:-.3px }}
header p {{ margin:0; color:#9aa4b2; font-size:14px }}
main {{ max-width:1180px; margin:0 auto; padding:26px 20px 60px }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(210px,1fr)); gap:14px; margin:22px 0 28px }}
.card {{ border:1px solid var(--line); border-radius:10px; padding:16px 18px; background:var(--bg) }}
.card .n {{ font-size:30px; font-weight:650; letter-spacing:-1px; line-height:1.1 }}
.card .l {{ font-size:12.5px; color:var(--mut); text-transform:uppercase; letter-spacing:.04em; margin-top:4px }}
h2 {{ font-size:17px; margin:34px 0 12px; padding-bottom:7px; border-bottom:1px solid var(--line) }}
table {{ width:100%; border-collapse:collapse; font-size:13.5px }}
th {{ text-align:left; font-size:11.5px; text-transform:uppercase; letter-spacing:.05em; color:var(--mut); padding:8px 10px; border-bottom:1px solid var(--line) }}
td {{ padding:8px 10px; border-bottom:1px solid #eef1f4; vertical-align:top }}
tr:hover td {{ background:#fafbfc }}
code {{ font-size:12px; background:#eef1f4; padding:2px 5px; border-radius:4px }}
.tag {{ color:#fff; font-size:11px; padding:2px 7px; border-radius:20px; white-space:nowrap }}
.bar {{ background:#eef1f4; border-radius:4px; height:7px; overflow:hidden; margin-top:6px }}
.bar span {{ display:block; height:100% }}
.aviso {{ border-left:3px solid #9a6700; background:#fff8e5; padding:12px 16px; border-radius:0 6px 6px 0; margin:16px 0; font-size:14px }}
footer {{ margin-top:40px; padding-top:16px; border-top:1px solid var(--line); color:var(--mut); font-size:12.5px }}
input {{ padding:8px 11px; border:1px solid var(--line); border-radius:7px; font-size:14px; width:300px; margin-bottom:10px }}
</style></head><body>
<header>
  <h1>Corpus bambu-estrutural</h1>
  <p>Acervo Soberania Tecnológica · posição em {datetime.date.today().isoformat()} · gaveta bambu-estrutural</p>
</header>
<main>

<div class="grid">
  <div class="card"><div class="n">{total}</div><div class="l">fichas no corpus</div></div>
  <div class="card"><div class="n" style="color:{CORES['fail']}">{len(eliminadas())}</div><div class="l">eliminadas (com rastro)</div></div>
  <div class="card"><div class="n">{por_origem.get("Ghavami (9 obras orientadas)", 0)}</div><div class="l">obras de Ghavami (2ª rodada)</div></div>
  <div class="card"><div class="n">{por_origem.get("Lote 2 (2026-12-01)", 0)}</div><div class="l">lote 2</div></div>
  <div class="card"><div class="n">{por_origem.get("Núcleo anterior", 0)}</div><div class="l">núcleo anterior</div></div>
</div>

<h2>Situação da auditoria</h2>
{"<div class='aviso'>A auditoria TECO ainda não rodou sobre este corpus.</div>" if not aud else "<div class='aviso'><b>Auditoria TECO aplicada em 2026-12-02.</b> Fidelidade mede ancoragem no original (PASS ≥ 0,80; revisão 0,40–0,80). Tema e decisão são medidas separadas: uma ficha pode passar em fidelidade e ainda estar fora da gaveta. <b>1 ficha eliminada</b> em 2026-12-02 (com sha256 em ELIMINACOES.json); as demais decisões de gaveta seguem pendentes de autorização.</div>"}
<div class="grid">
  <div class="card"><div class="n">{conta_dec.get("manter", 0)}</div><div class="l">mantidas</div></div>
  <div class="card"><div class="n">{conta_dec.get("mudar-gaveta (pendente)", 0)}</div><div class="l">mudar de gaveta (pendente)</div></div>
  <div class="card"><div class="n">{conta_dec.get("sai-da-contagem", 0)}</div><div class="l">saem da contagem</div></div>
  <div class="card"><div class="n">{conta_dec.get("eliminar", 0)}</div><div class="l">eliminar</div></div>
</div>
<div class="grid">
  <div class="card"><div class="n" style="color:{CORES['pass']}">{conta['pass']}</div><div class="l">PASS</div>{barra(conta['pass'], total, CORES['pass'])}</div>
  <div class="card"><div class="n" style="color:{CORES['revisao']}">{conta['revisao']}</div><div class="l">revisão</div>{barra(conta['revisao'], total, CORES['revisao'])}</div>
  <div class="card"><div class="n" style="color:{CORES['fail']}">{conta['fail']}</div><div class="l">fail</div>{barra(conta['fail'], total, CORES['fail'])}</div>
  <div class="card"><div class="n" style="color:{CORES['sem-original']}">{conta['sem-original']}</div><div class="l">sem original</div>{barra(conta['sem-original'], total, CORES['sem-original'])}</div>
  <div class="card"><div class="n" style="color:{CORES['fora-de-tema']}">{conta['fora-de-tema']}</div><div class="l">fora de tema</div>{barra(conta['fora-de-tema'], total, CORES['fora-de-tema'])}</div>
</div>

<h2>Composição</h2>
<table><thead><tr><th>Tipo documental</th><th>Fichas</th></tr></thead><tbody>
{"".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in por_tipo.most_common())}
</tbody></table>

<h2>As {total} fichas</h2>
<input id="filtro" placeholder="filtrar por slug, título ou origem…" oninput="filtrar()">
<table id="tab"><thead><tr><th>Slug</th><th>Título</th><th>Ano</th><th>Tipo</th><th>Origem</th><th>Fidelidade</th><th>Tema</th><th>Decisão</th></tr></thead>
<tbody>
{"".join(linhas)}
</tbody></table>

<footer>
Gerado por <code>conferencia/scripts/gera_painel_corpus.py</code> a partir do frontmatter das fichas.
Fichas são o que está escrito; <b>o painel não afirma conformidade</b> — só registra o estado da auditoria.
</footer>
</main>
<script>
function filtrar() {{
  const q = document.getElementById('filtro').value.toLowerCase();
  document.querySelectorAll('#tab tbody tr').forEach(tr => {{
    tr.style.display = tr.innerText.toLowerCase().includes(q) ? '' : 'none';
  }});
}}
</script>
</body></html>"""
    saida.parent.mkdir(parents=True, exist_ok=True)
    saida.write_text(html, encoding="utf-8")
    print(f"OK {saida} | {total} fichas | situacao={dict(conta)}")


if __name__ == "__main__":
    main()
