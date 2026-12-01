# -*- coding: utf-8 -*-
"""Converte markdown de ficha para HTML (subconjunto seguro, sem libs)."""
import re, html


def _inline(s):
    s = html.escape(s)
    guardados = []

    def guarda(m):
        guardados.append(m.group(1))
        return f"\x01{len(guardados)-1}\x02"

    s = re.sub(r"`([^`]+)`", guarda, s)
    # negrito primeiro, aceitando itálico aninhado (**texto *espécie* texto**)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s, flags=re.S)
    s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\x01(\d+)\x02", lambda m: f"<code>{guardados[int(m.group(1))]}</code>", s)
    return s


def md_para_html(md):
    linhas = md.splitlines()
    out = []
    i = 0
    n = len(linhas)
    while i < n:
        l = linhas[i]
        s = l.strip()
        if not s:
            i += 1
            continue
        if s.startswith("#"):
            nivel = len(s) - len(s.lstrip("#"))
            txto = _inline(s[nivel:].strip())
            tag = f"h{min(nivel + 1, 6)}"
            out.append(f"<{tag}>{txto}</{tag}>")
            i += 1
            continue
        if s.startswith("|"):
            bloco = []
            while i < n and linhas[i].strip().startswith("|"):
                bloco.append(linhas[i].strip())
                i += 1
            linhas_tab = [b for b in bloco if not re.fullmatch(r"\|[\s\-:|]+\|?", b)]
            out.append('<div class="tab-wrap"><table>')
            for k, row in enumerate(linhas_tab):
                cells = [c.strip() for c in row.strip("|").split("|")]
                tag = "th" if k == 0 else "td"
                out.append("<tr>" + "".join(f"<{tag}>{_inline(c)}</{tag}>" for c in cells) + "</tr>")
            out.append("</table></div>")
            continue
        if s.startswith(">"):
            bloco = []
            while i < n and linhas[i].strip().startswith(">"):
                bloco.append(_inline(linhas[i].strip().lstrip(">").strip()))
                i += 1
            out.append('<blockquote>' + "<br>".join(bloco) + "</blockquote>")
            continue
        m = re.match(r"^[-*]\s+", s)
        num = re.match(r"^\d+[.)]\s+", s)
        if m or num:
            tag = "ul" if m else "ol"
            itens = []
            while i < n and re.match(r"^([-*]|\d+[.)])\s+", linhas[i].strip()):
                itens.append(re.sub(r"^([-*]|\d+[.)])\s+", "", linhas[i].strip()))
                i += 1
                # continuação indentada do mesmo item (quebra de linha no markdown)
                while i < n and linhas[i].startswith("  ") and linhas[i].strip() \
                        and not re.match(r"^([-*]|\d+[.)])\s+", linhas[i].strip()):
                    itens[-1] += " " + linhas[i].strip()
                    i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{_inline(x)}</li>" for x in itens) + f"</{tag}>")
            continue
        bloco = []
        while i < n and linhas[i].strip() and not re.match(r"^(#|\||>|[-*]\s|\d+[.)]\s)", linhas[i].strip()):
            bloco.append(linhas[i].strip())
            i += 1
        if bloco:
            out.append("<p>" + _inline(" ".join(bloco)) + "</p>")
        else:
            i += 1
    return "\n".join(out)
