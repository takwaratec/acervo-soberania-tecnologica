#!/usr/bin/env python3
"""Gera a peca de leitura (HTML) do estado da arte em prosa da gaveta
povos-indigenas, a partir do .md versionado.

Molde: a peca-irma publicada `docs/analyses/bambu-botanica/estado-da-arte-em-prosa.html`
— o <style> e extraido dela byte a byte (nao se reescreve o CSS). Estrutura:
indice lateral fixo, coluna de leitura unica, zero <header>, zero <script>,
zero requisicao externa.

Uso:
    python3 docs/analyses/povos-indigenas/gerar_html_estado_da_arte.py [SRC] [OUT]
Padrao:
    SRC = docs/analyses/povos-indigenas/estado-da-arte-em-prosa.md
    OUT = docs/analyses/povos-indigenas/estado-da-arte-em-prosa.html
"""
from __future__ import annotations

import hashlib
import html as _html
import os
import pathlib
import re
import subprocess
import sys
import unicodedata

SRC_PADRAO = "docs/analyses/povos-indigenas/estado-da-arte-em-prosa.md"
OUT_PADRAO = "docs/analyses/povos-indigenas/estado-da-arte-em-prosa.html"
MOLDE = "docs/analyses/bambu-botanica/estado-da-arte-em-prosa.html"

# Chaves editoriais usadas entre colchetes no texto autoral e suas fichas
# publicadas na mesma gaveta. O link aponta para a rota MkDocs da ficha, não
# para o PDF custodiado.
CITACAO_FICHA = {
    "CIMI 2025": "ficha-06-cimi-2025/",
    "CIMI 2022": "ficha-09-cimi-2022/",
    "CIMI 2019": "ficha-12-cimi-2019/",
    "IBGE, Censo 2022": "ficha-01-ibge-censo2022-indigenas-liv102018/",
    "IBGE, 2025": "ficha-02-ibge-etnias-linguas-2025-liv102252/",
    "IBGE, situação urbana/rural": "ficha-ibge-indigenas-domicilios-urbano-rural-2022/",
    "FUNAI, 18 nov. 2025": "ficha-funai-20-terras-homologadas-2025/",
    "FUNAI, retrospectiva 2024": "ficha-funai-retrospectiva-2024/",
    "FUNAI, 4 dez. 2024": "ficha-funai-149-estudos-em-andamento-2024/",
    "MPI/Secom, 2026": "ficha-mpi-balanco-4-anos-cnpi-2026/",
    "ISA, 2024": "ficha-isa-ti-mapa-2024/",
    "Ponte, 2009": "ficha-scielo-populacao-indigena-belem/",
    "Aqui não é igual aldeia, 2023": "ficha-scielo-aqui-nao-e-igual-aldeia-xingu/",
    "Teixeira et al., 2009": "ficha-scielo-migracao-satere-mawe/",
    "Oliveira et al., 2022": "ficha-scielo-apropriacao-expropriacao-terras-indigenas-sp/",
    "Motta; Lima, 2016": "ficha-scielo-sonhos-infancia-guarani-jaragua/",
    "Oliveira et al., 2021": "ficha-jaragua-cotidiano-cultura-resistencia/",
    "Queiroz, 2021": "ficha-codeplan-td78-santuario-dos-pajes-2021/",
    "Verissimo, 2025": "ficha-unb-tcc-santuario-sagrado-dos-pajes-2025/",
    "Silva et al., 2026": "ficha-scielo-indigenas-urbanos-brasil-desafios/",
    "Lei 14.701/2023": "ficha-lei-14701-2023/",
    "Lei n. 14.701/2023": "ficha-lei-14701-2023/",
    "STF, Tema 1.031": "ficha-stf-re-1017365-tema-1031/",
    "PDAD 2013": "ficha-codeplan-pdad-ceilandia-2013/",
    "PDAD 2015": "ficha-codeplan-pdad-ceilandia-2015/",
    "PDAD 2021": "ficha-codeplan-pdad-ceilandia-2021/",
}

# marcadores do molde: molde truncado na extracao aborta
MARCADORES = [
    ".wrap { display:grid; grid-template-columns:270px minmax(0,1fr)",
    "nav { position:sticky; top:0; align-self:start; max-height:100vh; overflow:auto",
    "@media (max-width:900px) { .wrap { grid-template-columns:minmax(0,1fr); } nav { display:none; }",
]


def raiz() -> pathlib.Path:
    aqui = os.path.dirname(os.path.abspath(__file__))
    try:
        return pathlib.Path(subprocess.check_output(
            ["git", "-C", aqui, "rev-parse", "--show-toplevel"], text=True).strip())
    except Exception:
        atual = pathlib.Path(aqui)
        while atual != atual.parent:
            if (atual / "docs" / "analyses").is_dir():
                return atual
            atual = atual.parent
        raise SystemExit(f"ABORTADO: raiz do repositorio nao encontrada a partir de {aqui}")


def esc(s: str) -> str:
    return _html.escape(s, quote=False)


def slug(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^\w\s-]", "", s.lower())
    return re.sub(r"-+", "-", re.sub(r"[\s_]+", "-", s.strip())).strip("-")[:60]


def inline(s: str) -> str:
    """Converte enfase markdown com pilha: ***, **, * — aceita aninhamento."""
    # A bibliografia da fonte de trabalho pode registrar custódia; a edição
    # pública não deve expor esse expediente interno ao leitor.
    s = re.sub(r"\s*Cópia custodiada,?\s*SHA-256 registrado na ficha\.?", "", s)
    s = esc(s)
    # crases: guarda o conteudo antes de qualquer tag
    guardados: list[str] = []

    def _guarda(m):
        guardados.append(m.group(1))
        return f"\x01{len(guardados) - 1}\x02"

    s = re.sub(r"`([^`]+)`", _guarda, s)

    out: list[str] = []
    pilha: list[str] = []
    i = 0
    n = len(s)
    tam = {"em": 4, "strong": 6}

    def abre(tag):
        out.append(f"<{tag}>")
        pilha.append(tag)

    def fecha(tag):
        out.append(f"</{tag}>")
        pilha.pop()

    while i < n:
        if s[i] == "*":
            j = i
            while j < n and s[j] == "*":
                j += 1
            k = j - i  # tamanho da corrida de asteriscos
            i = j
            if k >= 3:
                if pilha and pilha[-1] == "em" and len(pilha) > 1 and pilha[-2] == "strong":
                    fecha("em")
                    fecha("strong")
                else:
                    abre("strong")
                    abre("em")
            elif k == 2:
                if pilha and pilha[-1] == "strong":
                    fecha("strong")
                else:
                    abre("strong")
            else:  # k == 1
                if pilha and pilha[-1] == "em":
                    fecha("em")
                else:
                    abre("em")
            continue
        out.append(s[i])
        i += 1

    # fecha o que ficou aberto (nao esperado: o gate reprova sobra de '*')
    while pilha:
        out.append(f"</{pilha.pop()}>")

    res = "".join(out)
    res = re.sub(r"\x01(\d+)\x02",
                 lambda m: "<code>" + esc(guardados[int(m.group(1))]) + "</code>", res)
    # Cada citação editorial é ligada à ficha correspondente. Citações sem
    # chave permanecem texto: o gerador não inventa destino bibliográfico.
    padrao = re.compile(r"\[([^\[\]]+?(?:p\.\s*\d+|arts?\.|Tema\s+\d+)[^\[\]]*)\]")

    def liga(m):
        conteudo = m.group(1)
        # Não dividir por ';': a forma ABNT "Motta; Lima" contém esse
        # separador dentro de uma única referência.
        for chave in sorted(CITACAO_FICHA, key=len, reverse=True):
            pad = re.compile(re.escape(chave) + r"(?=,|$|\])")
            conteudo = pad.sub(
                lambda x, k=chave: f'<a class="citacao-ficha" href="{CITACAO_FICHA[k]}">{k}</a>',
                conteudo,
            )
        return "[" + conteudo + "]"

    res = padrao.sub(liga, res)
    return res


def converte(md: str):
    """Converte o subconjunto de markdown do texto. Devolve (html, indice)."""
    linhas = md.split("\n")
    out: list[str] = []
    indice: list[tuple[int, str, str]] = []
    i = 0
    while i < len(linhas):
        ln = linhas[i]
        if not ln.strip():
            i += 1
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", ln)
        if m:
            nivel, txt = len(m.group(1)), m.group(2).strip()
            sid = slug(txt)
            if nivel == 1:
                out.append(f'<h1 id="{sid}">{inline(txt)}</h1>')
                indice.append((1, sid, txt))
            elif nivel == 2:
                out.append(f'<h2 id="{sid}">{inline(txt)}</h2>')
                indice.append((2, sid, txt))
            else:
                out.append(f"<h3>{inline(txt)}</h3>")
            i += 1
            continue
        if ln.startswith(">"):
            buf: list[str] = []
            while i < len(linhas) and linhas[i].startswith(">"):
                buf.append(re.sub(r"^>\s?", "", linhas[i]).strip())
                i += 1
            paras, atual = [], []
            for b in buf:
                if b:
                    atual.append(b)
                elif atual:
                    paras.append(" ".join(atual))
                    atual = []
            if atual:
                paras.append(" ".join(atual))
            out.append("<blockquote>" + "".join(f"<p>{inline(p)}</p>" for p in paras) + "</blockquote>")
            continue
        if re.match(r"^\s*\d+\.\s+", ln):
            buf = []
            while i < len(linhas) and re.match(r"^\s*\d+\.\s+", linhas[i]):
                item = re.sub(r"^\s*\d+\.\s+", "", linhas[i])
                i += 1
                while i < len(linhas) and linhas[i].strip() and not re.match(
                        r"^(#{1,3}\s|>|\s*[-*]\s|\s*\d+\.\s|---)", linhas[i]):
                    item += " " + linhas[i].strip()
                    i += 1
                buf.append(item)
            out.append("<ol>" + "".join(f"<li>{inline(b)}</li>" for b in buf) + "</ol>")
            continue
        if re.match(r"^\s*[-*]\s+", ln):
            buf = []
            while i < len(linhas) and re.match(r"^\s*[-*]\s+", linhas[i]):
                item = re.sub(r"^\s*[-*]\s+", "", linhas[i])
                i += 1
                while i < len(linhas) and linhas[i].strip() and not re.match(
                        r"^(#{1,3}\s|>|\s*[-*]\s|\s*\d+\.\s|---)", linhas[i]):
                    item += " " + linhas[i].strip()
                    i += 1
                buf.append(item)
            out.append("<ul>" + "".join(f"<li>{inline(b)}</li>" for b in buf) + "</ul>")
            continue
        if ln.startswith("|") and i + 1 < len(linhas) and re.match(r"^\|?\s*:?-{2,}:?\s*\|", linhas[i + 1]):
            cabec = [c.strip() for c in ln.strip().strip("|").split("|")]
            i += 2
            linhas_t = []
            while i < len(linhas) and linhas[i].startswith("|"):
                linhas_t.append([c.strip() for c in linhas[i].strip().strip("|").split("|")])
                i += 1
            t = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in cabec) + "</tr></thead><tbody>"
            for row in linhas_t:
                t += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>"
            out.append(t + "</tbody></table>")
            continue
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", ln.strip()):
            out.append("<hr>")
            i += 1
            continue
        buf = [ln.strip()]
        i += 1
        while i < len(linhas) and linhas[i].strip() and not re.match(
                r"^(#{1,3}\s|>|\s*[-*]\s|\s*\d+\.\s|---)", linhas[i]):
            buf.append(linhas[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(buf))}</p>")
    return "\n".join(out), indice


def main() -> int:
    base = raiz()
    src = base / (sys.argv[1] if len(sys.argv) > 1 else SRC_PADRAO)
    out_path = base / (sys.argv[2] if len(sys.argv) > 2 else OUT_PADRAO)

    molde_html = (base / MOLDE).read_text(encoding="utf-8")
    mcss = re.search(r"<style>(.*?)</style>", molde_html, re.S)
    if not mcss:
        raise SystemExit(f"ABORTADO: molde sem <style>: {MOLDE}")
    css = mcss.group(1)
    for marca in MARCADORES:
        if marca not in css:
            raise SystemExit(f"ABORTADO: molde truncado, falta marcador: {marca[:60]}")

    texto = src.read_text(encoding="utf-8")
    fm_txt = texto.split("---")[1] if texto.startswith("---") else ""
    fm: dict[str, str] = {}
    for k, v in re.findall(r"^(\w+):\s*(.+)$", fm_txt, re.M):
        v = v.strip()
        if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'":
            v = v[1:-1]
        fm[k] = v

    corpo_md = re.sub(r"\A---\n.*?\n---\n", "", texto, count=1, flags=re.S).strip()

    titulo = fm.get("titulo") or re.sub(r"^#\s+", "", corpo_md.split("\n")[0]).strip()
    # o primeiro h1 do corpo e o titulo; a capa o renderiza, sai do corpo
    corpo_md = re.sub(r"^#\s+.*?\n", "", corpo_md, count=1).lstrip()
    # A edição de leitura não expõe nomes de arquivos privados nem linguagem de custódia.
    corpo_md = re.sub(r"\s*Cópia custodiada:\s*`[^`]+`\.?", "", corpo_md)
    corpo_md = re.sub(r"\s*Ficha:\s*`[^`]+`\.?", "", corpo_md)

    corpo, indice = converte(corpo_md)

    # o indice: titulo (lvl1) + secoes h2 (lvl2) — o h1 tem id proprio (slug do titulo)
    h1_id = slug(titulo)
    nav_itens = [f'<a class="lvl1" href="#{h1_id}">{esc(titulo)}</a>']
    for nivel, sid, txt in indice:
        if nivel == 2:
            nav_itens.append(f'<a class="lvl2" href="#{sid}">{esc(txt)}</a>')
    nav = "\n".join(nav_itens)

    sha = hashlib.sha256(texto.encode()).hexdigest()
    palavras = len(re.sub(r"`[^`]+`", "", corpo_md).split())
    n_secoes = sum(1 for n, _, _ in indice if n == 2)
    # entradas da bibliografia: paragrafos iniciados em negrito dentro de ## Referências
    # (ou ## Bibliografia, nome usado nas peças irmãs)
    bib = corpo_md.split("## Referências", 1)[-1] if "## Referências" in corpo_md else corpo_md.split("## Bibliografia", 1)[-1]
    nm = re.search(r"(?m)^## (Bibliografia|Referências)\s*$", corpo_md)
    if nm:
        tit_bib = nm.group(1)
    else:
        tit_bib = "Bibliografia"
    n_refs = len(re.findall(r"(?m)^- ", bib))
    gaveta = fm.get("gaveta", "")
    estado = fm.get("estado_documental", "")
    data_rev = fm.get("data_revisao", "")
    fonte_primaria = fm.get("fonte_primaria", "")

    html = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="author" content="Fabio Takwara">
<meta name="description" content="{esc(titulo)} · gaveta {esc(gaveta)} · {palavras} palavras em prosa, {n_refs} referências na bibliografia.">
<style>{css}</style>
</head>
<body>
<div class="wrap">
<nav><h4>Neste documento</h4>
{nav}
</nav>
<main>
<h1 id="{h1_id}">{inline(titulo)}</h1>
<p style="font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;font-size:12.5px;color:var(--suave);margin:-.2rem 0 1.6rem">Acervo Soberania Tecnológica · gaveta <strong>{esc(gaveta)}</strong> · edição de {esc(data_rev)}</p>
{corpo}
<footer>
<p><strong>Fabio Takwara</strong> · Acervo Soberania Tecnológica · gaveta {esc(gaveta)} · {esc(data_rev)}</p>
<p>{palavras} palavras · {n_secoes} seções · {n_refs} entradas de bibliografia. As referências indicam autoria, ano e página ou outro localizador verificável.</p>
</footer>
</main>
</div>
</body>
</html>
"""

    # --- checks de conversao (falham alto) ---
    erros: list[str] = []
    # texto visivel: fora do <style> (o CSS tem `* { box-sizing }` e nao e prosa)
    visivel = re.sub(r"<style>.*?</style>", "", html, flags=re.S)
    sem_tag = re.sub(r"<[^>]+>", "", visivel)
    if html.count("<h1") != 1:
        erros.append(f"h1={html.count('<h1')}")
    if html.count("<h2") != n_secoes:
        erros.append(f"h2={html.count('<h2')} != {n_secoes}")
    if "<h5" in html or "<h6" in html:
        erros.append("h5/h6 presentes")
    if "**" in visivel:
        erros.append("markdown cru: **")
    if re.search(r"<p>\s*#", visivel):
        erros.append("paragrafo com cerquilha")
    if "`" in sem_tag:
        erros.append("crase crua")
    if "*" in sem_tag:
        erros.append("asterisco cru")
    if re.search(r"^[a-z_]+: ", sem_tag, re.M):
        erros.append("frontmatter publicado como prosa")
    if "---" in sem_tag:
        erros.append("separador --- publicado")
    if "<header" in html:
        erros.append("header presente (molde de leitura nao tem header)")
    if "<script" in html:
        erros.append("script presente")
    if "http://" in html or "https://" in html:
        erros.append("requisicao externa")
    # pilha do HTMLParser
    from html.parser import HTMLParser

    class P(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.pilha: list[str] = []
            self.erros: list[str] = []
            self.vazias = {"meta", "br", "hr", "img", "link", "input"}

        def handle_starttag(self, tag, attrs):
            if tag not in self.vazias:
                self.pilha.append(tag)

        def handle_endtag(self, tag):
            if tag in self.vazias:
                return
            if not self.pilha or self.pilha[-1] != tag:
                self.erros.append(f"mismatch: esperava {self.pilha[-1] if self.pilha else '-'}, veio {tag}")
                if tag in self.pilha:
                    while self.pilha and self.pilha[-1] != tag:
                        self.pilha.pop()
                    if self.pilha:
                        self.pilha.pop()
            else:
                self.pilha.pop()

    p = P()
    p.feed(html)
    if p.pilha:
        erros.append(f"pilha nao fecha: {p.pilha}")
    erros.extend(p.erros)
    # ancoras do indice resolvem
    ids_html = set(re.findall(r'id="([^"]+)"', html))
    for href in re.findall(r'href="#([^"]+)"', nav):
        if href not in ids_html:
            erros.append(f"ancora sem destino: {href}")
    if erros:
        raise SystemExit("RECUSADO:\n  " + "\n  ".join(erros))

    out_path.write_text(html, encoding="utf-8")
    print(f"OUT={out_path}")
    print(f"BYTES={len(html.encode())}")
    print(f"SHA_FONTE={sha}")
    print(f"SHA_HTML={hashlib.sha256(html.encode()).hexdigest()}")
    print(f"PALAVRAS={palavras} SECOES={n_secoes} REFS={n_refs} NAV={len(nav_itens)}")
    print(f"H1={html.count('<h1')} H2={html.count('<h2')} H3={html.count('<h3')} "
          f"STRONG={html.count('<strong>')} EM={html.count('<em>')} CODE={html.count('<code>')} "
          f"LI={html.count('<li>')} BQ={html.count('<blockquote>')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
