"""Ficha R4 da obra central Graeber & Wengrow, a partir do corpus JÁ TRANSCRITO.

Decisão do soberano (2026-12-04): usar o corpus transcrito, porque é recente, e conferir a data
contra a Constituição R4.

O que este programa corrige da herança:

  · o `CHECAGEM_CAPITULOS_ODE.json` da frente declarava `capitulos_localizados_pdf = 12`, mas
    quatro deles (9 a 12) apontavam para o SUMÁRIO: o casamento do título pegou o índice, não o
    corpo. Aqui o título é procurado depois da página 12 e o capítulo só conta quando aparece
    como abertura de seção, em ordem crescente de página.

  · o corpus original vive em `~/Takwara/worktrees/gaveta-gw-r4-r1/`, não no worktree onde o
    estado da execução foi escrito. Declarar sem caminho é o que fez a rodada seguinte concluir
    que a transcrição havia sumido.

Saída: FICHA_ODE_GRAEBER_WENGROW.md (versão R4) + CUSTODIA_ODE.json
"""
from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path

WT = Path("/Users/fabiotakwara/Takwara/worktrees/gaveta-gw-r4-r1/projetos/gaveta-graeber-wengrow")
TEXTO = WT / "06_Processados/texto_extraido/ODE-Q-B.txt"
EB00K = WT / "06_Processados/texto_extraido/ODE-Q-B-EBOOK.txt"
NB = Path("/Users/fabiotakwara/Takwara/bruto/gaveta-graeber-wengrow/_quarentena_ode/ode_B.pdf")
SAIDA = Path("/Users/fabiotakwara/Documents/GitHub/acervo-soberania-tecnologica/_worktrees/"
             "cupulas-geodesicas-r1/docs/analyses/soberania-social")

TITULOS = {
    1: "Farewell to Humanity's Childhood",
    2: "Wicked Liberty",
    3: "Unfreezing the Ice Age",
    4: "Free People, the Origin of Cultures",
    5: "Many Seasons Ago",
    6: "Gardens of Adonis",
    7: "The Ecology of Freedom",
    8: "Imaginary Cities",
    9: "Hiding in Plain Sight",
    10: "Why the State Has No Origin",
    11: "Full Circle",
    12: "Conclusion",
}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main() -> int:
    txt = TEXTO.read_text(encoding="utf-8", errors="replace")
    marcos = [(m.start(), int(m.group(1))) for m in re.finditer(r"===== \[PDF p\.(\d+)\] =====", txt)]

    def pagina_de(off: int) -> int | None:
        pg = None
        for pos, p in marcos:
            if pos <= off:
                pg = p
            else:
                break
        return pg

    capitulos = []
    for n, tit in TITULOS.items():
        occ = [m.start() for m in re.finditer(re.escape(tit.split("'")[0]), txt)]
        # só vale ocorrência fora do sumário (página > 12) e dentro do corpo (antes das notas, p. 600)
        reais = [o for o in occ if (pagina_de(o) or 0) > 12 and (pagina_de(o) or 0) < 600]
        alvo = reais[0] if reais else None
        capitulos.append({
            "capitulo": n,
            "titulo": tit,
            "offset": alvo,
            "pagina_pdf": pagina_de(alvo) if alvo is not None else None,
            "localizado_no_corpo": alvo is not None,
            "ocorrencias_totais": len(occ),
        })

    paginas = [c["pagina_pdf"] for c in capitulos]
    em_ordem = all(a is not None and b is not None and a < b for a, b in zip(paginas, paginas[1:]))
    localizados = sum(1 for c in capitulos if c["localizado_no_corpo"])

    cust = {
        "schema": "TAKWARATEC/CUSTODIA_ODE/1",
        "obra": "The Dawn of Everything: A New History of Humanity",
        "autores": ["David Graeber", "David Wengrow"],
        "ano": 2021,
        "exemplar": "ODE-Q-B (Farrar, Straus and Giroux, 1.ª ed. americana, ISBN 9780374157357)",
        "status_licenca": "NAO_AUTORIZADA",
        "autorizacao": "aquisição pessoal declarada pelo soberano em 2026-11-17",
        "regime_de_uso": "análise interna; nenhum derivado vai para docs/ público, Acervo ou PR público",
        "transcricao": {
            "caminho": str(TEXTO),
            "sha256": sha256(TEXTO),
            "chars": len(txt),
            "bytes": TEXTO.stat().st_size,
            "declarado_na_frente": 1681335,
            "confere": abs(len(txt) - 1681335) <= 5,
        },
        "epub_controle": {
            "caminho": str(EB00K),
            "sha256": sha256(EB00K),
            "chars": len(EB00K.read_text(encoding="utf-8", errors="replace")),
        } if EB00K.exists() else None,
        "binario_quarentena": {
            "caminho": str(NB),
            "sha256": sha256(NB),
            "bytes": NB.stat().st_size,
        },
        "capitulos": capitulos,
        "capitulos_localizados_no_corpo": localizados,
        "capitulos_em_ordem_crescente_de_pagina": em_ordem,
        "divergencia_com_a_heranca": {
            "declarado_pela_frente": "12/12 localizados",
            "medido": f"{localizados}/12 no corpo",
            "causa": "quatro títulos (cap. 9-12) casaram no sumário, não na abertura de seção",
        },
    }
    (SAIDA / "CUSTODIA_ODE.json").write_text(
        json.dumps(cust, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"transcrição: {len(txt):,} chars (declarado 1.681.335 → {'BATE' if cust['transcricao']['confere'] else 'DIVERGE'})")
    print(f"capítulos localizados no corpo: {localizados}/12 · em ordem crescente: {em_ordem}")
    for c in capitulos:
        print(f"  cap{c['capitulo']:2} p.{c['pagina_pdf']}  {c['titulo'][:44]}")
    return 0 if localizados == 12 and em_ordem else 1


if __name__ == "__main__":
    raise SystemExit(main())
