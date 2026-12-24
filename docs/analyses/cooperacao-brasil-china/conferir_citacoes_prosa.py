#!/usr/bin/env python3
"""Conferência das citações autor-ano-página do estado da arte em prosa contra as fichas R4.

Uso:
    python3 docs/analyses/cooperacao-brasil-china/conferir_citacoes_prosa.py [SRC] [SAIDA]

SRC padrão: docs/analyses/cooperacao-brasil-china/estado-da-arte-em-prosa.md
SAIDA padrão: docs/analyses/cooperacao-brasil-china/REGISTRO_CONFERENCIA_ESTADO_DA_ARTE_EM_PROSA.json

O que mede: cada citação (Autor, ano, p. N) do texto — e cada página nomeada dentro dela — tem
de aparecer na ficha R4 correspondente (a ficha transcreve a passagem com a página). O que NÃO
mede: se a fonte sustenta a afirmação; isso é leitura humana e é a pergunta da auditoria externa.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys

GAVETA = pathlib.Path(__file__).resolve().parent
SRC_PADRAO = GAVETA / "estado-da-arte-em-prosa.md"
SAIDA_PADRAO = GAVETA / "REGISTRO_CONFERENCIA_ESTADO_DA_ARTE_EM_PROSA.json"

# autor-ano do texto -> ficha R4 (por arquivo)
MAPA = {
    ("Abramovay", "1985"): "ficha-abramovay-1985.md",
    ("Becard", "2008"): "ficha-becard-2008.md",
    ("CBCIN", "2020"): "ficha-cbcin-2020.md",
    ("Cabral", "2021"): "ficha-cabral-2021.md",
    ("Chamada", "2013"): "ficha-chamada-cnpq-66-2013.md",
    ("Embrapa", "1999"): "ficha-embrapa-relatorio-1999.md",
    ("Gaona", "2025"): "ficha-gaona-2025.md",
    ("INPE", "2021"): "ficha-inpe-historia.md",
    ("PPA", "2013"): "ficha-ppa-2013.md",
    ("Ribeiro", "2016"): "ficha-ribeiro-2016.md",
    ("SRI/Embrapa", "1992"): "ficha-sri-embrapa-1992.md",
    ("Sá", "2016"): "ficha-sa-2016.md",
    ("Drumond", "2017"): "ficha-bambus-no-brasil-2017.md",
    ("Wiedman", "2017"): "ficha-bambus-no-brasil-2017.md",
    ("Resultado", "2013"): "ficha-resultado-chamada-66-2013.md",
}

CITACAO = re.compile(r"([A-ZÁÉÍÓÚ][A-Za-zÀ-ÿ/& ]+), (\d{4}), ((?:p\.\s*\d+(?:\s*[–-]\s*\d+)?(?:\s*,\s*)?)+)")


def normaliza_paginas(bloco: str) -> list[str]:
    """Aceita 'p. 12', 'p. 12, p. 14', 'p. 12–14' (só o primeiro da faixa é exigido)."""
    out = []
    for m in re.finditer(r"p\.\s*(\d+)", bloco):
        out.append(m.group(1))
    return out


def main(argv: list[str]) -> int:
    src = pathlib.Path(argv[1]) if len(argv) > 1 else SRC_PADRAO
    saida = pathlib.Path(argv[2]) if len(argv) > 2 else SAIDA_PADRAO

    texto = src.read_text(encoding="utf-8")
    texto_norm = re.sub(r"\s+", " ", texto)
    fichas = {f.name: f.read_text(encoding="utf-8") for f in GAVETA.glob("ficha-*.md")}

    registros = []
    alvo_nao_mapeado = []
    for n, m in enumerate(CITACAO.finditer(texto_norm), 1):
        autor, ano, bloco = m.group(1), m.group(2), m.group(3)
        _pos = texto.find(m.group(0))
        linha = texto.count("\n", 0, _pos) + 1 if _pos >= 0 else 0
        paginas = normaliza_paginas(bloco)
        ficha = MAPA.get((autor, ano))
        if not ficha:
            alvo_nao_mapeado.append(m.group(0))
            registros.append({
                "n": n, "linha": linha, "citacao": m.group(0),
                "veredito": "FICHA_NAO_MAPEADA", "paginas": paginas,
            })
            continue
        corpo = fichas.get(ficha)
        if corpo is None:
            registros.append({
                "n": n, "linha": linha, "citacao": m.group(0), "ficha": ficha,
                "veredito": "FICHA_AUSENTE", "paginas": paginas,
            })
            continue
        faltando = [p for p in paginas if not re.search(rf"p\.\s*{p}\b", corpo)]
        registros.append({
            "n": n, "linha": linha, "citacao": m.group(0), "ficha": ficha,
            "paginas": paginas,
            "veredito": "OK" if not faltando else "PAGINA_NAO_ENCONTRADA_NA_FICHA",
            "paginas_faltando": faltando,
        })

    total = len(registros)
    ok = sum(1 for r in registros if r["veredito"] == "OK")
    paginas_testadas = sum(len(r["paginas"]) for r in registros)
    paginas_faltando = sum(len(r.get("paginas_faltando", [])) for r in registros)

    doc = {
        "schema": "ACERVO_REGISTRO_CONFERENCIA_CITACOES_R1",
        "artefato": str(src.relative_to(GAVETA.parent.parent.parent)),
        "sha256_artefato": hashlib.sha256(src.read_bytes()).hexdigest(),
        "regra_do_denominador": (
            "unidade = cada parêntese (Autor, ano, p. N…) do texto, com página; página nomeada em "
            "faixa conta pelo primeiro número; denominador contado antes da medição"
        ),
        "instrumento": "docs/analyses/cooperacao-brasil-china/conferir_citacoes_prosa.py",
        "o_que_mede": (
            "se cada página nomeada na citação aparece na ficha R4 correspondente (a ficha transcreve "
            "a passagem com a página); NÃO mede se a fonte sustenta a afirmação"
        ),
        "denominador": total,
        "conferidas": ok,
        "paginas_testadas": paginas_testadas,
        "paginas_faltando": paginas_faltando,
        "cobertura": f"{ok}/{total}",
        "registros": registros,
    }
    saida.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"DENOMINADOR={total} OK={ok} PAGINAS_TESTADAS={paginas_testadas} FALTANDO={paginas_faltando}")
    print(f"OUT={saida}")
    if alvo_nao_mapeado:
        print("NAO_MAPEADO:", alvo_nao_mapeado[:10])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
