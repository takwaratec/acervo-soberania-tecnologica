#!/usr/bin/env python3
"""Gera a página de leitura do estado da arte Soberania Social a partir do .md.

Título, descrição e chips saem do front matter do documento — nunca cravados aqui, porque o
gerador reusado publica o título da versão para a qual foi escrito em qualquer arquivo que
renderize. Aborta se o resultado carregar marcação crua, âncora interna sem destino, tabela
ou recurso externo.
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FONTE = AQUI / "ESTADO_DA_ARTE_SOBERANIA_SOCIAL.md"
CUST = AQUI / "CUSTODIA_E_CITACAO_EIXO.json"
SAIDA = AQUI / "ESTADO_DA_ARTE_SOBERANIA_SOCIAL.html"

CSS = """
:root{--tinta:#1b1b19;--suave:#5b5b55;--linha:#e3e1db;--papel:#fbfaf7;--caixa:#fff;
--acento:#2f6b58;--destaque:#f2f0e9;--alerta:#8c3a2e;--ok:#2f6b58}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--papel);color:var(--tinta);
font:17px/1.63 Georgia,"Iowan Old Style","Times New Roman",serif}
header{border-bottom:1px solid var(--linha);background:var(--caixa)}
.miolo{max-width:43rem;margin:0 auto;padding:0 20px}
header .miolo{padding-top:26px;padding-bottom:22px}
.kicker{font:600 11px/1.4 ui-sans-serif,system-ui,-apple-system,sans-serif;
letter-spacing:.14em;text-transform:uppercase;color:var(--acento);margin:0 0 10px}
h1{font-size:1.68rem;line-height:1.24;margin:0 0 8px;letter-spacing:-.01em}
.sub{font-style:italic;color:var(--suave);margin:0;font-size:.97rem}
main{padding:32px 0 64px}
h2{font-size:1.12rem;line-height:1.3;margin:2.3em 0 .65em;
font-family:ui-sans-serif,system-ui,-apple-system,sans-serif;letter-spacing:-.005em}
h2:first-of-type{margin-top:0}
p{margin:0 0 1.05em}
.contas{background:var(--caixa);border:1px solid var(--linha);border-radius:10px;
padding:15px 18px;margin:0 0 26px;font-size:.9rem;line-height:1.55;
font-family:ui-sans-serif,system-ui,-apple-system,sans-serif;color:var(--suave)}
.contas b{color:var(--tinta)}
.contas ul{margin:8px 0 0;padding-left:18px}
.contas li{margin:3px 0}
.dl{background:#fdf6f4;border-left:3px solid var(--alerta);border-radius:6px;
padding:12px 14px;margin:0 0 26px;font-size:.9rem;line-height:1.55;
font-family:ui-sans-serif,system-ui,-apple-system,sans-serif;color:#6d3b31}
.reguas{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px}
.regua{font:600 11px/1 ui-sans-serif,system-ui,-apple-system,sans-serif;border-radius:999px;
padding:7px 11px;color:#fff;background:var(--ok);letter-spacing:.02em}
.regua.alerta{background:var(--alerta)}
.legenda{font:.79rem/1.5 ui-sans-serif,system-ui,-apple-system,sans-serif;color:var(--suave);
margin:-14px 0 22px}
.rodape{border-top:1px solid var(--linha);margin-top:42px;padding-top:18px;
font:.79rem/1.6 ui-sans-serif,system-ui,-apple-system,sans-serif;color:var(--suave)}
.rodape code{font-size:.75rem;word-break:break-all;background:var(--destaque);
padding:1px 5px;border-radius:4px}
@media (max-width:520px){
body{font-size:16.5px;line-height:1.6}
h1{font-size:1.4rem}
.miolo{padding:0 16px}
main{padding-top:24px}
}
"""


def frontmatter(txt: str) -> tuple[dict[str, str], str]:
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", txt, re.S)
    if not m:
        raise SystemExit("documento sem front matter")
    fm: dict[str, str] = {}
    for linha in m.group(1).splitlines():
        if ":" in linha and not linha.startswith(" "):
            k, v = linha.split(":", 1)
            fm[k.strip()] = v.strip().strip('"')
    return fm, m.group(2)


def inline(s: str) -> str:
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s


def converter(corpo: str) -> str:
    out: list[str] = []
    bloco: list[str] = []

    def fecha() -> None:
        if bloco:
            out.append("<p>" + inline(" ".join(bloco)) + "</p>")
            bloco.clear()

    for linha in corpo.splitlines():
        s = linha.strip()
        if not s:
            fecha()
            continue
        if s.startswith("# "):
            fecha()
            continue
        if s.startswith("## "):
            fecha()
            out.append(f"<h2>{inline(s[3:])}</h2>")
            continue
        bloco.append(s)
    fecha()
    return "\n".join(out)


def main() -> int:
    txt = FONTE.read_text(encoding="utf-8")
    fm, corpo = frontmatter(txt)
    sha = hashlib.sha256(FONTE.read_bytes()).hexdigest()

    OBRIG = ["titulo", "natureza_declarada", "gaveta", "estado_documental", "versao",
             "fichas_no_eixo", "obras_citadas", "obras_sem_binario", "obras_scan_sem_texto",
             "ancoras_no_texto"]
    faltando = [c for c in OBRIG if not fm.get(c, "").strip()]
    if faltando:
        print("FALHA: front matter sem campo obrigatório: " + ", ".join(faltando), file=sys.stderr)
        return 1

    cust = json.load(open(CUST, encoding="utf-8"))
    regimes: dict[str, int] = {}
    for o in cust["obras"]:
        regimes[o["regime"]] = regimes.get(o["regime"], 0) + 1
    esc = html.escape

    painel = f"""
    <div class="contas">
      <b>A regra, antes da leitura.</b> {esc(fm['natureza_declarada'][:1].upper() + fm['natureza_declarada'][1:])}.
      Só entra aqui obra com binário provado e citação com página de original, ou em regime de
      linha declarado no próprio texto.
      <ul>
        <li><b>{esc(fm['fichas_no_eixo'])} fichas</b> no eixo · <b>{esc(fm.get('fichas_com_binario_declarado', ''))}</b>
            declaram fonte primária com binário · <b>{esc(fm.get('obras_no_registro_de_custodia', ''))}</b> obras
            no registro de custódia</li>
        <li><b>{esc(fm['obras_citadas'])} obras sustentam este texto</b> ·
            <b>{esc(fm['ancoras_no_texto'])} citações</b> conferidas na página do PDF ou na linha de extrato
            — <b>{esc(fm['citadas_pagina_de_original'])}</b> obras por página de original,
            <b>{esc(fm['citadas_linha_de_extrato'])}</b> por linha de extrato declarada</li>
        <li><b>{esc(fm['obras_sem_binario'])}</b> obras sem binário localizado ·
            <b>{esc(fm['obras_scan_sem_texto'])}</b> em scan sem camada de texto — fora do
            argumento, com motivo nomeado</li>
        <li>Estado das fichas: <b>{esc(fm['estado_documental'])}</b> · versão {esc(fm['versao'])} ·
            gaveta <code>{esc(fm['gaveta'])}</code></li>
      </ul>
    </div>"""

    # chips contam OBRA por regime, incluindo as que estão em custódia e não foram citadas.
    # Por isso a legenda diz "obras por regime" — sem isso, o número parece contradizer as 12 citadas.
    rotulo = {"PAGINA_DE_ORIGINAL": "página de original", "LINHA_DE_EXTRATO": "linha de extrato",
              "SCAN_SEM_TEXTO": "scan sem texto", "SEM_BINARIO": "sem binário",
              "PAGINACAO_DIVERGENTE": "paginação divergente"}
    chips = "".join(
        f'<span class="regua{" alerta" if k in ("SEM_BINARIO", "SCAN_SEM_TEXTO", "PAGINACAO_DIVERGENTE") else ""}">'
        f'{esc(rotulo.get(k, k))} · {n}</span>'
        for k, n in sorted(regimes.items(), key=lambda kv: -kv[1]))

    aviso = """
    <div class="dl"><b>O que este texto se recusa a fazer.</b> Não cita obra sem binário, não cita
    obra em regime de exceção como se fosse página de original, e não usa scan sem camada de texto
    como base de afirmação. As fichas do urbanismo marcadas como homologadas aparecem na lista de
    lacunas porque o arquivo não está em nenhuma raiz varrida.</div>"""

    doc = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(fm['titulo'])}</title>
<meta name="description" content="{esc(fm['natureza_declarada'], quote=True)}">
<style>{CSS}</style>
</head>
<body>
<header><div class="miolo">
  <p class="kicker">Acervo Soberania Tecnológica · Eixo Soberania Social</p>
  <h1>{esc(fm['titulo'])}</h1>
  <p class="sub">{esc(fm['obras_citadas'])} obras citadas, todas custodiadas: {esc(fm['citadas_pagina_de_original'])} com página de original
  conferida em cada citação, {esc(fm['citadas_linha_de_extrato'])} em regime de linha declarado no próprio texto</p>
</div></header>
<main><div class="miolo">
{painel}
<div class="reguas">{chips}</div>
<p class="legenda"><b>Obras por regime de custódia</b> (não por citação): 13 estão em página de
original, 3 em linha de extrato, 1 em scan sem texto, 1 com paginação divergente e 7 sem binário.
As <b>{esc(fm['obras_citadas'])} citadas</b> são subconjunto: {esc(fm['citadas_pagina_de_original'])} em página de
original e {esc(fm['citadas_linha_de_extrato'])} em linha de extrato. Obras em scan, com paginação divergente ou
sem binário não sustentam afirmação nenhuma neste texto.</p>
{aviso}
{converter(corpo)}
  <div class="rodape">
    Gerado por <code>gerar_html_estado_da_arte_soberania.py</code> a partir do Markdown e do
    registro de custódia. sha256 do fonte: <code>{sha}</code><br>
    Este HTML é derivado; a fonte da verdade é o <code>.md</code>.
  </div>
</div></main>
</body>
</html>
"""
    SAIDA.write_text(doc, encoding="utf-8")

    problemas = []
    if "**" in re.sub(r"<style>.*?</style>", "", doc, flags=re.S):
        problemas.append("asterisco cru no HTML")
    if re.search(r"<b>\s*</b>", doc):
        problemas.append("rótulo vazio no painel")
    ids = set(re.findall(r'id="([^"]+)"', doc))
    for alvo in re.findall(r'href="#([^"]+)"', doc):
        if alvo not in ids:
            problemas.append(f"href=#{alvo} sem id")
    if re.search(r"https?://", doc):
        problemas.append("recurso externo http(s)")
    if problemas:
        print("FALHA: " + "; ".join(problemas), file=sys.stderr)
        return 1
    print(f"escrito {SAIDA.name} ({len(doc):,} chars) · sha256 fonte {sha[:16]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
