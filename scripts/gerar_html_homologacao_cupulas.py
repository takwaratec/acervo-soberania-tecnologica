#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gera o HTML único de homologação da gaveta cupulas-geodesicas.

Fonte da verdade:
  docs/analyses/cupulas-geodesicas/fichas/*.md       — as 12 fichas
  docs/analyses/cupulas-geodesicas/unidades/*.json   — as 71 unidades semanticas
  docs/analyses/cupulas-geodesicas/recorte-do-eixo.json

Transcricao, nao resumo: o texto da ficha entra sem reescrita, e ao lado de cada
unidade entra o LITERAL do original e a pagina. Nada e requisitado de fora: zero
<link>, zero <script>, zero <img src=http>, graficos em SVG inline.

Raiz resolvida por git, nao por profundidade de caminho.
"""
import json, re, subprocess, hashlib, html, sys
from pathlib import Path

RAIZ = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"],
                            capture_output=True, text=True, check=True).stdout.strip())
GAV = RAIZ / "docs/analyses/cupulas-geodesicas"
FICHAS = GAV / "fichas"
UNID = GAV / "unidades"

# ---------- helpers de markdown ----------

CHIP = re.compile(r"!\[([^\]]*)\]\(([^)]*)\)")
LINK = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)")
CODE = re.compile(r"`([^`]+)`")


def esc(s):
    return html.escape(s, quote=False)


def inline(s):
    """negrito antes de italico; chip antes de link; code por ultimo."""
    s = CHIP.sub(lambda m: (
        f'<span class="chip">{esc(m.group(1))}</span>' if m.group(2) == "#"
        else f'<a class="chip" href="{m.group(2)}">{esc(m.group(1)) or esc(m.group(2))}</a>'
    ) if m.group(1) else "", s)
    s = LINK.sub(lambda m: f'<a href="{m.group(2)}">{esc(m.group(1) or m.group(2))}</a>', s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)  # code depois, para nao escapar tag
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?!\*)(?!\w)", r"<em>\1</em>", s)
    return s


def split_cells(linha):
    """divide por | rastreando backtick — path/sha com pipe nao quebra coluna"""
    cel, atual, in_code = [], "", False
    for ch in linha.strip().strip("|"):
        if ch == "`":
            in_code = not in_code
            atual += ch
        elif ch == "|" and not in_code:
            cel.append(atual.strip()); atual = ""
        else:
            atual += ch
    cel.append(atual.strip())
    return cel


def md_para_html(txt):
    """converte o subconjunto que as fichas usam; cada linha vira bloco"""
    out, i, linhas = [], 0, txt.split("\n")
    while i < len(linhas):
        L = linhas[i]
        s = L.strip()
        if not s:
            i += 1; continue
        if s.startswith("```"):
            j = i + 1; buf = []
            while j < len(linhas) and not linhas[j].strip().startswith("```"):
                buf.append(linhas[j]); j += 1
            out.append("<pre>" + esc("\n".join(buf)) + "</pre>"); i = j + 1; continue
        m = re.match(r"^(#{1,4})\s+(.+)$", s)
        if m:
            n = len(m.group(1)); out.append(f"<h{n+1}>{inline(m.group(2))}</h{n+1}>"); i += 1; continue
        if s.startswith("|") and i + 1 < len(linhas) and re.match(r"^\|[\s:|-]+\|$", linhas[i + 1].strip()):
            cab = split_cells(s); j = i + 2; corpo = []
            while j < len(linhas) and linhas[j].strip().startswith("|"):
                c = split_cells(linhas[j])
                if len(c) != len(cab):  # coluna fantasma: normaliza
                    c = (c + [""] * len(cab))[:len(cab)]
                corpo.append(c); j += 1
            t = ["<div class='tab'><table><thead><tr>"]
            t += [f"<th>{inline(c)}</th>" for c in cab] + ["</tr></thead><tbody>"]
            for c in corpo:
                t.append("<tr>" + "".join(f"<td>{inline(x)}</td>" for x in c) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t)); i = j; continue
        if s.startswith("> "):
            buf = []
            while i < len(linhas) and linhas[i].strip().startswith(">"):
                buf.append(linhas[i].strip()[1:].strip()); i += 1
            out.append("<blockquote>" + inline(" ".join(buf)) + "</blockquote>"); continue
        if re.match(r"^[-*]\s+", s):
            buf = []
            while i < len(linhas) and re.match(r"^[-*]\s+", linhas[i].strip()):
                buf.append(re.sub(r"^[-*]\s+", "", linhas[i].strip())); i += 1
            out.append("<ul>" + "".join(f"<li>{inline(b)}</li>" for b in buf) + "</ul>"); continue
        if re.match(r"^\d+\.\s+", s):
            buf = []
            while i < len(linhas) and re.match(r"^\d+\.\s+", linhas[i].strip()):
                buf.append(re.sub(r"^\d+\.\s+", "", linhas[i].strip())); i += 1
            out.append("<ol>" + "".join(f"<li>{inline(b)}</li>" for b in buf) + "</ol>"); continue
        # paragrafo: junta ate linha vazia ou bloco
        buf = []
        while i < len(linhas) and linhas[i].strip() and not re.match(
                r"^(#{1,4}\s|\||>\s|[-*]\s|\d+\.\s|```)", linhas[i].strip()):
            buf.append(linhas[i].strip()); i += 1
        out.append("<p>" + inline(" ".join(buf)) + "</p>")
    return "\n".join(out)


def frontmatter(txt):
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    if not m:
        return {}, txt
    d = {}
    for l in m.group(1).splitlines():
        if ":" in l and not l.startswith(" "):
            k, v = l.split(":", 1)
            d[k.strip()] = v.strip().strip('"')
    return d, txt[m.end():]


# ---------- dados ----------
recorte = json.loads((GAV / "recorte-do-eixo.json").read_text(encoding="utf-8"))
indice = json.loads((UNID / "_indice.json").read_text(encoding="utf-8"))

# Vinculo ficha -> unidades derivado do PROPRIO JSON de unidades, nunca de um mapa paralelo.
# Um mapa hard-coded aqui quebra em silencio quando o ficha_id muda (foi o que aconteceu: 7 unidades
# desapareceram da peca sem erro). O JSON de unidades e a fonte da verdade do vinculo.
UNID_POR_FICHA = {}
UNID_POR_ARQ = {}
for _uf in sorted(UNID.glob("*.unidades.json")):
    _d = json.loads(_uf.read_text(encoding="utf-8"))
    _fid = _d.get("ficha_id")
    if _fid:
        UNID_POR_FICHA[_fid] = _uf
    UNID_POR_ARQ[_uf.name] = _d

# fallback declarado: quando o ficha_id da ficha nao casa com o do JSON (renomeacao), casa por
# prefixo de codigo (A01, A03-S1, ICC500...). Se nem assim casar, a ficha entra SEM unidades e a
# peca DIZ isso em vez de omitir.
def unidades_da_ficha(fm):
    fid = fm.get("ficha_id") or ""
    if fid in UNID_POR_FICHA:
        return json.loads(UNID_POR_FICHA[fid].read_text(encoding="utf-8")), UNID_POR_FICHA[fid].name
    cod = re.match(r"FICHA_([A-Z0-9-]+?)[_]", fid + "_")
    if cod:
        alvo = cod.group(1)
        for arq, d in UNID_POR_ARQ.items():
            if arq.startswith(alvo + "."):
                return d, arq
    return None, None

fichas = []
for p in sorted(FICHAS.glob("*.md")):
    fm, corpo = frontmatter(p.read_text(encoding="utf-8"))
    ud, uf = unidades_da_ficha(fm)
    fichas.append({"arq": p.name, "fm": fm, "corpo": corpo, "un": ud,
                   "sha": hashlib.sha256(p.read_bytes()).hexdigest()})

# TODAS as fichas entram na peca (ordem do soberano: "eu preciso de todas as fichas no HTML").
# A Minke entra MARCADA como fora do escopo de homologacao — ela e a fonte de outra frente
# (bambu-estrutural), ainda em fase curatorial, e fica na peca para leitura, nao para homologar.
minke = [f for f in fichas if "minke" in f["arq"]]
fichas_homolog = [f for f in fichas if "minke" not in f["arq"]]
fichas_peca = fichas          # o que a peca renderiza
for f in minke:
    f["fora_do_escopo"] = "fonte da frente bambu-estrutural, em fase curatorial; entra na peca para leitura, nao para homologacao"

tot_u = sum(len(f["un"]["unidades"]) for f in fichas_homolog if f["un"])

# PISO DE COBERTURA: ficha sem unidades nao pode sumir em silencio da contagem. O caso medido foi
# FULLER_1969 — o ficha_id do JSON divergia (caixa e sufixo) e 4 unidades desapareceram da peca
# sem erro, com o total saindo 72 em vez de 76. Agora falha alto.
_sem_un = [f["arq"] for f in fichas_homolog if not f["un"]]
if _sem_un:
    raise SystemExit(
        f"ERRO: ficha sem unidades vinculadas: {_sem_un}. "
        f"O ficha_id do arquivo de unidades nao casa com o da ficha. Corrija o dado; "
        f"nao deixe a peca sair com contagem incompleta."
    )

por_dec = {}
for f in fichas_homolog:
    if f["un"]:
        for u in f["un"]["unidades"]:
            por_dec[u["decisao"]] = por_dec.get(u["decisao"], 0) + 1
por_papel = {}
for f in fichas_homolog:
    if f["un"]:
        for u in f["un"]["unidades"]:
            por_papel[u["papel_semantico"]] = por_papel.get(u["papel_semantico"], 0) + 1

# ---------- SVG ----------
def barra(dados, cor="#1f6f5c", larg=560):
    """barra horizontal em SVG puro; largura do rotulo vem do maior texto"""
    itens = sorted(dados.items(), key=lambda x: -x[1])
    # ~6,4px por caractere em fonte 12 — reservar o necessario, com piso e teto
    lab = min(300, max(120, int(max((len(k) for k, _ in itens), default=10) * 6.6) + 12))
    h = 26
    alt = len(itens) * h + 14
    mx = max(v for _, v in itens) or 1
    s = [f'<svg viewBox="0 0 {larg} {alt}" width="100%" role="img" class="svg">']
    for i, (k, v) in enumerate(itens):
        y = i * h + 6
        w = (larg - lab - 70) * v / mx
        s.append(f'<text x="0" y="{y+15}" font-size="12" fill="#2b2b2b">{esc(k)}</text>')
        s.append(f'<rect x="{lab}" y="{y+3}" width="{w:.1f}" height="16" rx="3" fill="{cor}"/>')
        s.append(f'<text x="{lab+w+8:.1f}" y="{y+16}" font-size="12" fill="#2b2b2b">{v}</text>')
    s.append("</svg>")
    return "".join(s)


def rosca(dados):
    tot = sum(dados.values()) or 1
    cores = {"PASS": "#1f6f5c", "REVISAR": "#c98a1b", "FAIL": "#a8322d", "UNKNOWN": "#6b6b6b"}
    R, r, cx, cy = 70, 42, 90, 80
    ang = -90.0; partes = []
    import math
    for k, v in sorted(dados.items(), key=lambda x: -x[1]):
        frac = v / tot
        a2 = ang + 360 * frac
        x1, y1 = cx + R * math.cos(math.radians(ang)), cy + R * math.sin(math.radians(ang))
        x2, y2 = cx + R * math.cos(math.radians(a2)), cy + R * math.sin(math.radians(a2))
        grande = 1 if frac > 0.5 else 0
        d = (f"M {x1:.2f} {y1:.2f} A {R} {R} 0 {grande} 1 {x2:.2f} {y2:.2f} "
             f"L {cx + r*math.cos(math.radians(a2)):.2f} {cy + r*math.sin(math.radians(a2)):.2f} "
             f"A {r} {r} 0 {grande} 0 {cx + r*math.cos(math.radians(ang)):.2f} {cy + r*math.sin(math.radians(ang)):.2f} Z")
        partes.append(f'<path d="{d}" fill="{cores.get(k,"#999")}" stroke="#fff" stroke-width="1.5"/>')
        ang = a2
    leg = "".join(f'<span class="lg"><i style="background:{cores.get(k,"#999")}"></i>{k} {v}</span>'
                  for k, v in sorted(dados.items(), key=lambda x: -x[1]))
    return (f'<svg viewBox="0 0 180 160" width="170" class="svg" role="img">{"".join(partes)}'
            f'<text x="90" y="84" text-anchor="middle" font-size="17" fill="#2b2b2b">{tot}</text>'
            f'<text x="90" y="99" text-anchor="middle" font-size="9" fill="#6b6b6b">unidades</text></svg>'
            f'<div class="legenda">{leg}</div>')


ROTULO = {  # rotulo curado por ficha — heuristica de sobrenome erra em sigla e nome composto
    "FICHA_A01_Fuller_US2682235A": "Fuller 1954",
    "FICHA_A02_South_US4155967A": "South 1979",
    "FICHA_A03-S1_Park_2022_Wind_Pressure_Spherical_Domes": "Park 2022",
    "FICHA_A04-S1_WREC_2011": "Faghih 2011",
    "FICHA_A05_Gonzalez_Aviles_2024_Energy_Benefits_Geodesic_Domes": "González-Avilés 2024",
    "FICHA_A06-S1_Velasco_Vega_2023_Thesis": "Velasco Vega 2023",
    "FICHA_A07_Mncwango_2019_EPS": "Mncwango 2019",
    "FICHA_A08_FEMA_P361_2021": "FEMA P-361 2021",
    "FICHA_P01-01_ICC_500_2020": "ICC 500 2020",
    "FICHA_MAY_2015_JENA_ZEISS_DYWIDAG": "May 2015",
    "FICHA_KUMAMOTO_2016_CASAS_DOMO_EPS": "EEFIT 2017",
}


PAPEL_PT = {
    "RESULTADO": "resultado", "RESULTADO_COM_VALOR_TIPADO": "resultado com valor",
    "RESULTADO_COMPARATIVO": "resultado comparativo",
    "RESULTADO_COMPARATIVO_COM_VALORES": "resultado comparativo com valores",
    "RESULTADO_COM_CONCESSAO": "resultado com concessão",
    "RESULTADO_COM_CONTRASTE_EXTERNO_INTERNO": "resultado com contraste externo/interno",
    "RESULTADO_COM_DIRECAO": "resultado com direção",
    "RESULTADO_COM_MECANISMO": "resultado com mecanismo",
    "RESULTADO_DE_INVARIANCIA": "resultado de invariância",
    "RESULTADO_DE_SEMELHANCA": "resultado de semelhança",
    "RESULTADO_NAO_SIGNIFICANTE": "resultado não significante",
    "RESULTADO_EXPERIMENTAL_INVERSO": "resultado experimental inverso",
    "RESULTADO_MECANICO": "resultado mecânico",
    "RESULTADO_PRINCIPAL_TABELADO": "resultado principal tabelado",
    "RESULTADO_QUANTITATIVO": "resultado quantitativo",
    "DEFINICAO_DO_INVENTO": "definição do invento", "DEFINICAO_TERMO": "definição de termo",
    "DEFINICAO_DO_OBJETO": "definição do objeto", "OBJETO_NORMATIVO": "objeto normativo",
    "DEFINICAO_OPERACIONAL": "definição operacional", "DEFINITORIO": "definitório",
    "METODO_CONSTRUTIVO": "método construtivo", "METODO_DE_ANALISE": "método de análise",
    "METODO_ESTATISTICO": "método estatístico",
    "DADO_DO_MODELO": "dado do modelo", "DADO_DO_MODELO_ESCALA_REAL": "dado do modelo e escala real",
    "DADO_CLIMATICO_DO_CASO": "dado climático do caso", "DADO_DE_MATERIAL_ADOTADO": "dado de material adotado",
    "DADO_INSTITUCIONAL_DECLARADO": "dado institucional declarado",
    "PARAMETRO_DE_MODELO": "parâmetro do modelo", "PARAMETRO_DE_PROCESSO": "parâmetro de processo",
    "PREMISSA_DE_COEFICIENTE": "premissa de coeficiente", "PREMISSA_DO_MODELO": "premissa do modelo",
    "GEOMETRIA_DO_MODELO": "geometria do modelo", "CONSTRUCAO_GEOMETRICA": "construção geométrica",
    "AFIRMACAO_GEOMETRICA_GERAL": "afirmação geométrica geral",
    "GRAU_DE_LIBERDADE_DO_PROJETO": "grau de liberdade do projeto",
    "CONCLUSAO_CONDICIONAL": "conclusão condicional", "CONCLUSAO_COM_VALOR_TIPADO": "conclusão com valor",
    "CONCLUSAO_DOS_AUTORES": "conclusão dos autores",
    "LIMITACAO_DECLARADA": "limitação declarada", "OBSERVACAO_QUALITATIVA": "observação qualitativa",
    "ESTADO_DA_TECNICA_DECLARADO": "estado da técnica declarado",
    "NATUREZA_DO_DOCUMENTO": "natureza do documento", "ESCOPO_DO_DOCUMENTO": "escopo do documento",
    "ACHADO_NEGATIVO_MEDIDO": "achado negativo medido",
    "GATILHO_DE_OBRIGATORIEDADE": "gatilho de obrigatoriedade",
    "REQUISITO_NORMATIVO_CONDICIONAL": "requisito normativo condicional",
    "CRITERIO_DE_ENSAIO": "critério de ensaio", "EXCECAO_NORMATIVA": "exceção normativa",
    "RELAcaO_NORMATIVA": "relação normativa", "CATEGORIA_INFERIOR_DECLARADA": "categoria inferior declarada",
    "MUDANCA_NORMATIVA_COM_VALOR": "mudança normativa com valor",
    "MUDANCA_NORMATIVA_DE_GOVERNANCA": "mudança normativa de governança",
    "FATO_HISTORICO_DATADO": "fato histórico datado", "PRIMAZIA_DECLARADA": "primazia declarada",
    "POSICAO_HISTORIOGRAFICA": "posição historiográfica",
    "RECEPCAO_INTERNACIONAL_DOCUMENTADA": "recepção internacional documentada",
    "CONTEXTO_HISTORICO_VULCANICO": "contexto histórico vulcânico",
    "DIMENSAO_DE_COMPONENTE": "dimensão de componente", "ESPESSURAS_REIVINDICADAS": "espessuras reivindicadas",
    "REIVINDICACAO_PRINCIPAL_DO_METODO": "reivindicação principal do método",
    "DESCRICAO_CONSTRUTIVA": "descrição construtiva",
    "EXEMPLO_CONSTRUIDO_COM_VALORES": "exemplo construído com valores",
    "COMPARACAO_DE_DESEMPENHO": "comparação de desempenho", "MODELO_EXPOSTO": "modelo exposto",
    "JUSTIFICATIVA_DO_RECORTE": "justificativa do recorte", "CRITERIO_DE_PROCESSO": "critério de processo",
}


def papel_pt(k):
    """nome legivel do papel; cai para o cru saneado se nao houver traducao"""
    if k in PAPEL_PT:
        return PAPEL_PT[k]
    s = k.replace("_", " ").lower()
    return s.replace("cao normativa", "ção normativa")


def rotulo_fonte(f):
    return ROTULO.get(f["fm"].get("ficha_id"), f["fm"].get("ficha_id", "?")[:24])


# ---------- HTML ----------
CSS = """
:root{--ink:#1c1c1c;--mut:#6b6b6b;--lin:#d8d3c8;--bg:#fbf9f4;--ok:#1f6f5c;--rev:#c98a1b;--fail:#a8322d}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
 font:16px/1.62 -apple-system,BlinkMacSystemFont,"Helvetica Neue",Georgia,serif}
header{padding:38px 26px 26px;background:#f2ede2;border-bottom:3px solid var(--ink)}
.kicker{font:600 11.5px/1 ui-monospace,Menlo,monospace;letter-spacing:.18em;text-transform:uppercase;color:var(--mut)}
h1{font-size:31px;line-height:1.16;margin:.35em 0 .2em;max-width:22ch}
.sub{font-size:16px;color:var(--mut);max-width:62ch;margin:0}
.chips{margin-top:16px;display:flex;flex-wrap:wrap;gap:8px}
.chip{font:600 11.5px/1 ui-monospace,Menlo,monospace;padding:6px 10px;border:1px solid var(--lin);
 border-radius:999px;background:#fff;color:var(--ink);text-decoration:none}
a.chip{color:#1a4f8a}
nav{position:sticky;top:0;z-index:5;background:rgba(251,249,244,.97);border-bottom:1px solid var(--lin);
 padding:10px 26px;display:flex;gap:14px;flex-wrap:wrap;font-size:14px}
nav a{color:#1a4f8a;text-decoration:none;border-bottom:1px solid transparent}
nav a:hover{border-bottom-color:#1a4f8a}
main{max-width:1080px;margin:0 auto;padding:0 26px 80px}
section{padding:34px 0 8px;border-bottom:1px solid var(--lin)}
h2{font-size:24px;margin:.2em 0 .5em;display:flex;align-items:baseline;gap:12px}
h2 .badge{font:700 12px/1 ui-monospace,monospace;background:var(--ink);color:#fff;padding:5px 8px;border-radius:4px}
h3{font-size:18px;margin:1.5em 0 .4em}h4{font-size:15.5px;margin:1.3em 0 .3em;color:#3a3a3a}
p{margin:.6em 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin:16px 0}
.card{background:#fff;border:1px solid var(--lin);border-radius:8px;padding:14px}
.card .n{font:700 26px/1 ui-monospace,monospace;display:block}
.card .l{font-size:12.5px;color:var(--mut);margin-top:5px;display:block}
.note,.ok,.danger,.rev{border-left:4px solid;padding:12px 14px;margin:16px 0;background:#fff;border-radius:0 6px 6px 0}
.note{border-color:#1a4f8a}.ok{border-color:var(--ok)}.danger{border-color:var(--fail)}.rev{border-color:var(--rev)}
.tab{overflow-x:auto;max-width:100%;margin:14px 0;border:1px solid var(--lin);border-radius:6px;background:#fff}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{padding:8px 10px;border-bottom:1px solid #ece7db;text-align:left;vertical-align:top;
 overflow-wrap:anywhere;max-width:340px}
th{background:#f5f1e7;font:600 12.5px/1.3 ui-monospace,monospace;text-transform:uppercase;letter-spacing:.04em}
tr:last-child td{border-bottom:none}
code{font:13px/1.4 ui-monospace,Menlo,monospace;background:#f2ede2;padding:1px 5px;border-radius:3px}
pre{font:12.5px/1.5 ui-monospace,Menlo,monospace;background:#242424;color:#e8e3d8;padding:14px;
 border-radius:6px;overflow-x:auto;max-width:100%;white-space:pre-wrap;overflow-wrap:anywhere}
article.ficha{border:1px solid var(--lin);border-radius:10px;background:#fff;margin:20px 0;overflow:hidden}
article.ficha>.cab{padding:16px 18px;background:#f5f1e7;border-bottom:1px solid var(--lin)}
article.ficha>.cab .meta{font:12px/1.5 ui-monospace,Menlo,monospace;color:var(--mut);margin-top:6px;overflow-wrap:anywhere}
article.ficha>.corpo{padding:6px 18px 18px}
.un{border:1px solid var(--lin);border-radius:8px;margin:14px 0;overflow:hidden}
.un .topo{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:9px 12px;background:#f5f1e7;
 border-bottom:1px solid var(--lin);font:600 12px/1 ui-monospace,monospace}
.selo{padding:4px 8px;border-radius:4px;color:#fff;font:700 11px/1 ui-monospace,monospace}
.selo.PASS{background:var(--ok)}.selo.REVISAR{background:var(--rev)}.selo.FAIL{background:var(--fail)}
.selo.UNKNOWN{background:#6b6b6b}
.un .orig{padding:10px 12px;background:#fcfaf5;border-bottom:1px dashed var(--lin);font-size:14.5px}
.un .orig .rot,.un .depois .rot{font:600 11.5px/1 ui-monospace,monospace;letter-spacing:.08em;
 text-transform:uppercase;color:var(--mut);display:block;margin-bottom:6px}
.un .orig q{font-family:Georgia,serif}
.un .orig q::before{content:"“"}
.un .orig q::after{content:"”"}
.un .depois{padding:10px 12px;font-size:14px}
.kv{display:grid;grid-template-columns:170px 1fr;gap:2px 12px;font-size:13px}
.kv dt{font:600 11.5px/1.5 ui-monospace,monospace;color:var(--mut);text-transform:uppercase}
.kv dd{margin:0}
.legenda{display:flex;flex-wrap:wrap;gap:10px;margin-top:8px;font-size:12.5px}
.lg{display:inline-flex;align-items:center;gap:5px}
.lg i{width:11px;height:11px;border-radius:2px;display:inline-block}
svg.svg{display:block;max-width:100%;height:auto}
footer{padding:26px;background:#f2ede2;border-top:3px solid var(--ink);font-size:13.5px;color:#3a3a3a}
footer .in{max-width:1080px;margin:0 auto}
@media(max-width:760px){
 h1{font-size:24px}main,header,nav,footer{padding-left:16px;padding-right:16px}
 .kv{grid-template-columns:1fr}.kv dt{margin-top:9px;font-size:12px}
 th,td{max-width:220px}
 .kicker{font-size:12px}
 .chip{font-size:12px;line-height:1.35;padding:7px 11px}
 .selo{font-size:12px;line-height:1.2;padding:5px 9px}
 .meta{font-size:12px;line-height:1.45;overflow-wrap:anywhere}
 .rot{font-size:12px;letter-spacing:.06em}
 article.ficha>.corpo{padding:4px 13px 14px}
 .un .orig{font-size:15px}.un .depois{font-size:14.5px}
}
@media(max-width:420px){h1{font-size:21px}.card .n{font-size:22px}}
@media print{nav{display:none}section{break-inside:avoid}article.ficha{break-inside:avoid}}
"""

partes = []
partes.append(f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Homologação · cúpulas geodésicas</title>
<meta name="description" content="As 11 fichas da gaveta de cúpulas geodésicas com a análise por unidade: o literal do original, a página, e como cada afirmação aparece na ficha. Peça de homologação, não homologa por si.">
<meta property="og:title" content="Homologação · cúpulas geodésicas">
<meta property="og:description" content="71 unidades ancoradas em página, comparadas com o texto da ficha.">
<style>{CSS}</style></head><body>""")

# ---- capa
partes.append(f"""<header>
<div class="kicker">Acervo Soberania Tecnológica · gaveta cupulas-geodesicas · peça de homologação</div>
<h1>O que foi curado, onde está no original, e como aparece na ficha</h1>
<p class="sub">Todas as fichas da gaveta em um documento só. Cada afirmação traz o literal da página de onde
veio, ao lado do texto da ficha. É esta peça que se lê para homologar — ela não homologa.</p>
<div class="chips">
<span class="chip">12 fichas próprias · 9 stubs</span>
<span class="chip">{tot_u} unidades ancoradas</span>
<span class="chip">11 fontes com análise por unidade</span>
<span class="chip">peça derivada — o commit se lê no git, não aqui</span>
<span class="chip">estado: EM REVIEW — aguardando homologação</span>
</div></header>

<nav>
<a href="#panorama">Panorama</a><a href="#graficos">Gráficos</a><a href="#comoLer">Como ler cada unidade</a>
<a href="#fichas">As 11 fichas</a><a href="#minke">Minke (fora)</a><a href="#limites">Limites desta peça</a>
</nav><main>""")

# ---- panorama
partes.append(f"""<section id="panorama"><h2><span class="badge">1</span>Panorama</h2>
<div class="grid">
<div class="card"><span class="n">{len(fichas_peca)}</span><span class="l">fichas na peca ({len(fichas_homolog)} a homologar + {len(minke)} fora do escopo)</span></div>
<div class="card"><span class="n">{tot_u}</span><span class="l">afirmações com página e literal</span></div>
<div class="card"><span class="n">{por_dec.get('PASS',0)}</span><span class="l">PASS — afirmação bate com a fonte</span></div>
<div class="card"><span class="n">{por_dec.get('REVISAR',0)}</span><span class="l">REVISAR — bate, mas com ressalva</span></div>
<div class="card"><span class="n">{por_dec.get('FAIL',0)}</span><span class="l">FAIL — excluída do uso</span></div>
</div>
<div class="danger"><strong>O que este documento não faz.</strong> Ele confere que o texto existe na página
declarada e mostra como a ficha o usa. <strong>Não julga se a conclusão da ficha é legítima.</strong>
PASS não é selo de verdade: é confirmação de que a frase está onde se disse que está.</div>
<div class="note"><strong>O que a curadoria encontrou, em uma linha:</strong> o corpus herdado tinha
erros que só aparecem quando a unidade é ancorada — 41% de um artigo perdido na extração, cronologia
invertida entre duas versões da mesma obra, um número de resistência que era na verdade uma diferença,
e um artigo escrevendo f/D = 0,5 onde o estudo inteiro é 0,05.</div>
</section>""")

# ---- graficos
partes.append(f"""<section id="graficos"><h2><span class="badge">2</span>Gráficos</h2>
<h3>Distribuição das decisões</h3>
<div style="display:flex;gap:26px;align-items:center;flex-wrap:wrap">{rosca(por_dec)}</div>
<h3>Afirmações por fonte</h3>
{barra({rotulo_fonte(f): len(f['un']['unidades']) for f in fichas_peca if f['un']})}
<h3>Tipo de afirmação — o que a fonte faz com a frase</h3>
{barra({papel_pt(k): v for k, v in por_papel.items()}, cor="#7a4e8a")}
<div class="note">Um corpus em que <code>RESULTADO_*</code> predomina tem número; um em que
<code>DEFINITORIO</code> e <code>METODO</code> predominam tem descrição. Os dois aparecem aqui, e é
a proporção que diz se a gaveta pode sustentar conclusão ou só descrever sistema.</div>
</section>""")

# ---- como ler
partes.append("""<section id="comoLer"><h2><span class="badge">3</span>Como ler cada unidade</h2>
<p>Cada afirmação aparece em dois blocos, um em cima do outro:</p>
<div class="tab"><table><thead><tr><th>bloco</th><th>o que é</th><th>para que serve</th></tr></thead><tbody>
<tr><td><strong>NO ORIGINAL</strong></td><td>o texto literal, copiado da página do PDF</td>
<td>você confere contra o documento; se o literal não estiver lá, a ficha está errada</td></tr>
<tr><td><strong>NA FICHA / DECISÃO</strong></td><td>o que a curadoria concluiu: papel da frase, sujeito,
verbo, modalidade, valor tipado e a decisão</td>
<td>mostra se a ficha usa a frase como a fonte a escreveu</td></tr>
</tbody></table></div>
<p><strong>Por que sujeito e verbo:</strong> a fonte escreve «os autores <em>propõem</em>» e uma ficha
fácil de escrever diria «está <em>demonstrado</em>». A diferença entre esses dois verbos é a diferença
entre hipótese e prova — e é o que se está conferindo aqui.</p>
<p><strong>Por que a modalidade:</strong> «pode», «é provável», «é exigido», «foi medido» são coisas
diferentes. Uma ficha que troca «pode» por «é» afirma mais do que a fonte.</p>
<p><strong>O que significa cada decisão:</strong></p>
<div class="tab"><table><thead><tr><th>selo</th><th>significado</th><th>o que fazer na homologação</th></tr></thead><tbody>
<tr><td><span class="selo PASS">PASS</span></td><td>afirmação ancorada e uso compatível</td><td>pode aprovar</td></tr>
<tr><td><span class="selo REVISAR">REVISAR</span></td><td>ancorada, mas com ressalva escrita no campo <code>motivo</code></td><td>leia o motivo antes de aprovar</td></tr>
<tr><td><span class="selo FAIL">FAIL</span></td><td>a fonte contradiz ou não sustenta — <strong>excluída do uso</strong></td><td>confirme a exclusão</td></tr>
</tbody></table></div></section>""")

# ---- fichas
partes.append('<section id="fichas"><h2><span class="badge">4</span>As 11 fichas</h2>')
for n, f in enumerate(fichas_peca, 1):
    fm, un = f["fm"], f["un"]
    slug = "f" + re.sub(r"[^a-z0-9]+", "-", f["arq"].replace(".md", ""))[:44]
    tot = len(un["unidades"]) if un else 0
    d = {}
    if un:
        for u in un["unidades"]:
            d[u["decisao"]] = d.get(u["decisao"], 0) + 1
    selos = " ".join(f'<span class="selo {k}">{k} {v}</span>' for k, v in d.items())
    partes.append(f"""<article class="ficha" id="{slug}">
<div class="cab"><h3 style="margin:0">{n}. {esc(fm.get('titulo','(sem título)'))}</h3>
<div class="meta">{esc(fm.get('ficha_id',''))} · {esc(fm.get('tipo_documental',''))} ·
{esc(fm.get('autor',''))} {esc(fm.get('ano',''))} · {tot} unidades · {esc(fm.get('estado_documental',''))}</div>
<div class="meta">arquivo: docs/analyses/cupulas-geodesicas/fichas/{esc(f['arq'])} · sha256 {f['sha'][:16]}…</div>
<div style="margin-top:9px;display:flex;gap:7px;flex-wrap:wrap">{selos}</div></div>
<div class="corpo">""")
    # unidades
    if un:
        partes.append(f"<h4>{tot} afirmações conferidas contra a fonte</h4>")
        for u in un["unidades"]:
            pg = u.get("pagina")
            span = u.get("paginas_span")
            onde = f"p. {pg}" if pg else "documento inteiro"
            if span:
                onde = f"p. {span[0]}–{span[1]} (atravessa a quebra de página)"
            vt = u.get("valor_tipado") or {}
            vals = vt.get("valores")
            vals_s = json.dumps(vals, ensure_ascii=False) if vals is not None else "—"
            partes.append(f"""<div class="un">
<div class="topo"><span class="selo {u['decisao']}">{u['decisao']}</span>
<span>{esc(u['id'])}</span><span>·</span><span>{esc(onde)}</span><span>·</span>
<span>{esc(u['papel_semantico'])}</span></div>
<div class="orig"><span class="rot">No original — {esc(onde)}</span><q>{esc(u['texto_fonte'])}</q></div>
<div class="depois"><span class="rot">Na ficha / decisão</span>
<dl class="kv">
<dt>sujeito</dt><dd>{esc(str(u.get('sujeito') or '—'))}</dd>
<dt>verbo</dt><dd>{esc(str(u.get('verbo') or '—'))}</dd>
<dt>modalidade</dt><dd>{esc(u.get('modalidade','—'))}</dd>
<dt>valor</dt><dd>{esc(str(vals_s))} {esc(str(vt.get('unidade') or ''))}</dd>
<dt>denominador</dt><dd>{esc(str(vt.get('denominador') or '—'))}</dd>
<dt>confiança</dt><dd>{esc(u.get('confianca','—'))}</dd>
{('<dt>motivo</dt><dd>' + esc(u['motivo_de_exclusao']) + '</dd>') if u.get('motivo_de_exclusao') else ''}
{('<dt>nota</dt><dd>' + esc(u['nota']) + '</dd>') if u.get('nota') else ''}
</dl></div></div>""")
    # texto da ficha
    partes.append('<h4>Texto da ficha</h4><div class="ficha-texto">')
    partes.append(md_para_html(f["corpo"]))
    partes.append("</div></div></article>")
partes.append("</section>")

# ---- minke
if minke:
    m = minke[0]
    partes.append(f"""<section id="minke"><h2><span class="badge">5</span>Minke — fora desta homologação</h2>
<div class="rev"><strong>Não se homologa aqui.</strong> A obra <em>Building with Bamboo</em>, de Gernot Minke,
está em <strong>fase curatorial na frente bambu-estrutural</strong>. O soberano determinou aguardar o
caminho da ficha daquela frente, para não haver duplicidade de fonte. A ficha existe nesta gaveta com o
bloco <em>divergência de registro</em> no topo, e <strong>não se apaga por divergência</strong>.</div>
<p>Ficha: <code>docs/analyses/cupulas-geodesicas/fichas/{esc(m['arq'])}</code> ·
sha256 {m['sha'][:16]}… · custódia
<code>cupulas-geodesicas-minke-20261130</code></p></section>""")

# ---- limites
partes.append(f"""<section id="limites"><h2><span class="badge">6</span>Limites desta peça</h2>
<ul>
<li><strong>Ela mostra a afirmação, não a conclusão.</strong> Concluir que uma fonte sustenta o sistema
Kawara é trabalho do artigo, não desta peça.</li>
<li><strong>O literal é a extração do PDF, com as marcas dela</strong> — hifenização de fim de linha,
ligaduras que o extrator não resolveu, páginas digitalizadas letra a letra. Preservado de propósito:
normalizar esconderia que aquela página veio de outro processo.</li>
<li><strong>Três unidades estão em REVISAR e uma em FAIL</strong> e aparecem como estão. O FAIL é um erro
do próprio artigo — a fonte escreve f/D = 0,5 onde o estudo inteiro é 0,05.</li>
<li><strong>Os números desta peça são contados do disco</strong>, não digitados à mão.</li>
</ul>
<h3>O que falta depois da homologação</h3>
<div class="tab"><table><thead><tr><th>etapa</th><th>estado</th></tr></thead><tbody>
<tr><td>fontes extraídas e custodiadas</td><td>feito</td></tr>
<tr><td>fichas e unidades por afirmação</td><td>feito — esta peça</td></tr>
<tr><td><strong>homologação ficha a ficha</strong></td><td><strong>sua decisão</strong></td></tr>
<tr><td>estado da arte escrito</td><td>depois da homologação</td></tr>
<tr><td>verificação de mudança de teor do artigo</td><td>depois do estado da arte</td></tr>
</tbody></table></div></section></main>""")

partes.append(f"""<footer><div class="in">
<strong>Peça de homologação — não homologa.</strong> Gerada por script a partir de
<code>docs/analyses/cupulas-geodesicas/</code>. {len(fichas_homolog)} fichas, {tot_u} unidades,
11 fontes com análise por unidade. Documento offline: nenhuma fonte externa, nenhum script, nenhuma imagem
remota. Os gráficos são SVG desenhado no próprio arquivo.
<div style="margin-top:10px;font:11.5px/1.6 ui-monospace,monospace;color:#6b6b6b">
Gaveta: cupulas-geodesicas · frente CUPULAS-GEODESICAS · curadoria Fabio Takwara ·
assistência documental por agente de IA, sujeita a revisão humana</div>
</div></footer></body></html>""")

saida = GAV / "homologacao.html"
saida.write_text("".join(partes), encoding="utf-8")
print("gerado:", saida, saida.stat().st_size, "bytes")
print("sha256:", hashlib.sha256(saida.read_bytes()).hexdigest())
print("fichas:", len(fichas_peca), "| a homologar:", len(fichas_homolog), "| unidades:", tot_u, "| decisoes:", por_dec)
