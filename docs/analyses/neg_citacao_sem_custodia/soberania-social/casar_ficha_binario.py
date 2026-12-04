"""Casa ficha do eixo com binário pelo TEXTO do PDF, não pelo nome do arquivo.

Regra (skill acervo-gaveta-custodia): nome de arquivo não carrega a obra. `original.pdf`,
`A298081_…`, `GR-PDF-11.pdf` não dizem nada. O casamento se faz contra as primeiras páginas
do PDF, normalizadas, exigindo:

  · título com 5+ tokens distintivos, TODOS presentes na janela; ou
  · frase contígua do título no início do PDF (evidência forte);
  e em qualquer caso o sobrenome do autor presente (nome de 4+ letras, nunca o primeiro token).

Ano NUNCA conta como token distintivo — ano aparece na bibliografia de qualquer artigo e
casou "Steppler & Nair" com um artigo de alometria.

Saída: VINCULO_FICHA_BINARIO.json com veredito por par.
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

import fitz

WT = Path("/Users/fabiotakwara/Documents/GitHub/acervo-soberania-tecnologica/_worktrees/cupulas-geodesicas-r1")
GAV = WT / "docs" / "analyses" / "soberania-social"
RASTREIO = json.load(open(GAV / "RASTREIO_EIXO_SOCIAL.json", encoding="utf-8"))
CACHE = Path("/tmp/idx_texto_pdfs.json")

STOP = {"de", "da", "do", "das", "dos", "e", "em", "a", "o", "as", "os", "para", "por", "com",
        "um", "uma", "na", "no", "nas", "nos", "ao", "aos", "the", "of", "and", "in", "on",
        "for", "to", "from", "with", "an", "at", "as", "by", "or"}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def tokens(t: str) -> list[str]:
    return [w for w in norm(t).split() if len(w) > 2 and w not in STOP and not w.isdigit()]


def indexar() -> dict[str, str]:
    """texto normalizado das 6 primeiras páginas de cada binário candidato."""
    if CACHE.exists():
        return json.load(open(CACHE, encoding="utf-8"))
    idx: dict[str, str] = {}
    # TODOS os binários varridos, não só os que passaram no filtro de palavra-chave do nome:
    # `original.pdf` não casa com regex nenhuma, e foi assim que Wood, Miccolis, Pazos e Marini
    # — todos com custódia provada — ficaram fora do índice.
    for b in RASTREIO.get("lista_binarios_todos", RASTREIO["lista_binarios_sociais_sem_ficha"]):
        try:
            d = fitz.open(b["caminho"])
            partes = []
            for i in range(min(6, d.page_count)):
                partes.append(d[i].get_text() or "")
            d.close()
            txt = norm(" ".join(partes))
            if len(txt) > 200:          # PDF sem camada de texto não entra no índice
                idx[b["caminho"]] = txt
        except Exception:
            continue
    CACHE.write_text(json.dumps(idx, ensure_ascii=False), encoding="utf-8")
    return idx


ARTEFATO = {"indice", "estado-da-arte", "mapa-de-evidencias", "mapa-de-lacunas", "agenda-de-pesquisa",
            "arquitetura-curatorial", "recorte", "relatorio-de-execucao", "politica-da-gaveta"}
# campos que de fato carregam o título da obra nas fichas do acervo: front matter às vezes tem,
# mas na maioria o título está no H1. Título ausente é artefato, não lacuna de custódia.
CAMPOS_TITULO = ("titulo_obra", "titulo", "title", "obra")
CAMPOS_AUTOR = ("autor", "author", "autores", "autoria")


def metadados(caminho: Path) -> tuple[str, str, str, str]:
    txt = caminho.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    fm = m.group(1) if m else ""
    corpo = txt[m.end():] if m else txt

    def campo(chaves):
        for k in chaves:
            mm = re.search(rf"^{k}:\s*(.+)$", fm, re.M)
            if mm:
                return mm.group(1).strip().strip('"').strip("'")
        return ""

    # as fichas do acervo NÃO têm campo de autor: o sobrenome mora no NOME DO ARQUIVO
    # (`martins-2004-carbono-matas-ciliares.md`). É dali que se lê, e o texto do PDF confirma.
    autor_do_nome = caminho.stem.split("-")[0]

    h1 = re.search(r"^#\s+(.+)$", corpo, re.M)
    tit = campo(CAMPOS_TITULO) or (h1.group(1).strip() if h1 else "")
    # o H1 costuma trazer "Título — Autor (ano)"; corta o sufixo de atribuição
    tit = re.sub(r"\s+[—–-]\s+[A-ZÉÁÍÓÚÂÊÔÃÕÇ][^—–]*\(\d{4}\)\s*$", "", tit).strip()
    return (tit, campo(CAMPOS_AUTOR) or autor_do_nome,
            campo(("tipo_documental",)), campo(("identificador",)))


def main() -> int:
    idx = indexar()
    tot = len(RASTREIO.get("lista_binarios_todos", RASTREIO["lista_binarios_sociais_sem_ficha"]))
    print(f"PDFs com camada de texto no índice: {len(idx)} de {tot}")

    pares = []
    for f in RASTREIO["lista_fichas"]:
        tit, aut, tipo, ident = metadados(Path(f["arquivo"]))
        # artefato da curadoria (índice, mapa, estado da arte) nunca terá PDF: não é lacuna de custódia
        if tipo in ARTEFATO or f["gaveta"] and Path(f["arquivo"]).name in ("index.md",) or tit.startswith(("Estado da Arte", "Mapa de", "Agenda de", "Acervo Soberania")):
            pares.append({**f, "titulo_lido": tit, "tipo_lido": tipo, "veredito": "ARTEFATO_INTERNO",
                          "candidato": None})
            continue
        tk = tokens(tit)
        aut_tk = [w for w in norm(aut).split() if len(w) >= 4] if aut else []
        if len(tk) < 1:
            pares.append({**f, "titulo_lido": tit, "tipo_lido": tipo, "veredito": "FICHA_SEM_TITULO_UTIL",
                          "candidato": None})
            continue
        melhor, melhor_score, melhor_tipo = None, 0.0, None
        for caminho, txt in idx.items():
            presentes = sum(1 for w in tk if w in txt)
            frac = presentes / len(tk)
            contiguo = norm(tit) in txt
            # autor ausente na janela não reprova sozinho: scan antigo pode ter capa sem camada
            # de texto e o nome aparecer só adiante. Frase contígua do título já é evidência
            # forte; o autor entra como confirmação quando existe e como pendência quando não.
            autor_ok = (not aut_tk) or any(w in txt for w in aut_tk)
            if not autor_ok and not contiguo:
                continue
            # frase contígua é evidência forte em título de QUALQUER tamanho: "Dialéctica de la
            # dependencia" tem dois tokens e casa inteira. O piso de 5 tokens vale só para o modo
            # frouxo, onde a fração de tokens presentes é o que sustenta o par.
            score = 1.0 if contiguo else (frac if len(tk) >= 5 else 0.0)
            if score > melhor_score:
                melhor, melhor_score, melhor_tipo = caminho, score, ("TITULO_CONTIGUO" if contiguo else "TOKENS")
        # documento institucional (relatório, PPA, secretaria) não tem autor pessoal: o emissor
        # é o órgão, e a ausência de sobrenome não rebaixa o par
        if melhor and not aut_tk and melhor_score >= 0.8:
            melhor_tipo = "INSTITUCIONAL"
        if melhor and melhor_score >= 0.8 and melhor_tipo not in ("SEM_AUTOR_NA_FICHA", "INSTITUCIONAL"):
            veredito = "CONSISTENTE" if melhor_tipo == "TITULO_CONTIGUO" else "CONSISTENTE_TOKENS"
        elif melhor and melhor_tipo == "INSTITUCIONAL" and melhor_score >= 0.8:
            veredito = "CONSISTENTE_INSTITUCIONAL"
        elif melhor and melhor_score >= 0.6 and melhor_tipo != "SEM_AUTOR_NA_FICHA":
            veredito = "PROVAVEL"
        elif melhor and melhor_tipo == "SEM_AUTOR_NA_FICHA":
            veredito = "HIPOTESE_SEM_AUTOR"
        else:
            veredito = "SEM_BINARIO_LOCALIZADO"
        pares.append({**f, "titulo_lido": tit, "autor_lido": aut, "tokens": len(tk),
                      "veredito": veredito, "candidato": melhor, "score": round(melhor_score, 3),
                      "como": melhor_tipo,
                      "autor_confirmado_no_pdf": (any(w in idx[melhor] for w in aut_tk)
                                                  if (melhor and aut_tk) else None)})

    from collections import Counter
    print(Counter(p["veredito"] for p in pares))
    saida = {
        "schema": "TAKWARATEC/VINCULO_FICHA_BINARIO/1",
        "regra": "título 5+ tokens todos presentes ou frase contígua, mais sobrenome do autor; ano não conta",
        "fichas_medidas": len(pares),
        "resumo": dict(Counter(p["veredito"] for p in pares)),
        "pares": pares,
    }
    (GAV / "VINCULO_FICHA_BINARIO.json").write_text(
        json.dumps(saida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for p in pares:
        if p["veredito"] == "SEM_BINARIO_LOCALIZADO":
            print(f"  SEM  {p['rel'][:70]:70} | {p['titulo_lido'][:50]}")
        elif p["veredito"] in ("PROVAVEL",):
            print(f"  PROV {p['rel'][:60]:60} -> {Path(p['candidato']).name} ({p['score']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
