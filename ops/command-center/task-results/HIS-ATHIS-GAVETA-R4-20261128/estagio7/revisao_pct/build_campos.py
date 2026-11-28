#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build ANOT/campos-2023-assistencia-tecnica-rural.jsonl — re-decisão das 12 unidades com '%'.

Critério (igual ao build_freitas.py): o tipo segue o número principal da unidade — o que a
`variavel` declara. Contagem confirmada só quando o valor da contagem está no trecho e o `%`
é acessório. Percentual só é ACEITA quando o próprio trecho declara o universo, e o
`denominador` copia as palavras do texto. Nada é deduzido.
"""
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras/revisao_pct")
SLUG = "campos-2023-assistencia-tecnica-rural"
MD = BASE / f"{SLUG}.md"
OUT = BASE / "ANOT" / f"{SLUG}.jsonl"
SEM_UNIV = "percentual sem universo declarado no texto — não sustenta afirmação proporcional"

# (id, pagina, tipo, variavel, unidade, denominador, decisao, motivo)
D = [
    # p.31 — 19,3% de domicílios com desempregados: o trecho não diz sobre qual total
    ("u0064", 31, "PERCENTUAL", "domicílios com desempregados", "%", None, "EXCLUIDA", SEM_UNIV),
    # p.36 — principal é a contagem 3.484 famílias; "61% das famílias do Cadastro Único" é derivado
    ("u0074", 36, "CONTAGEM", "famílias em situação de pobreza e extrema pobreza", "famílias", None, "ACEITA", ""),
    # p.48 — "46,94% das famílias" (universo literal: famílias)
    ("u0108", 48, "PERCENTUAL", "famílias com algum grau de insegurança alimentar", "%", "famílias", "ACEITA", ""),
    # p.48 — "53,06% encontra-se nessa condição" na pesquisa com o público do PSA
    ("u0109", 48, "PERCENTUAL", "famílias do PSA em segurança alimentar e nutricional", "%", "público do PSA", "ACEITA", ""),
    # p.49 — 21,7% de casos de IA moderada e grave na região/Estado, sem total declarado
    ("u0111", 49, "PERCENTUAL", "casos de insegurança alimentar moderada e grave", "%", None, "EXCLUIDA", SEM_UNIV),
    # p.51 — "dos lares chefiados por homens, 63,30%" (universo literal)
    ("u0114", 51, "PERCENTUAL", "lares chefiados por homens em segurança alimentar", "%",
     "lares chefiados por homens", "ACEITA", ""),
    # p.55 — "53,06% de famílias que estão em condição de segurança" (universo literal)
    ("u0126", 55, "PERCENTUAL", "famílias em segurança alimentar", "%", "famílias", "ACEITA", ""),
    # p.56 — "predominância é de SA (69,70% dos casos)" (universo literal: casos)
    ("u0129", 56, "PERCENTUAL", "propriedades com produção e comercialização em segurança alimentar",
     "%", "casos", "ACEITA", ""),
    # p.72 — principal é a contagem 157 crianças e adolescentes; "57,9% das famílias" é resultado citado
    ("u0170", 72, "CONTAGEM", "crianças e adolescentes pesquisados", "crianças e adolescentes", None, "ACEITA", ""),
    # p.82 — incidência de INSAN leve (26,53%) sem universo no trecho
    ("u0193", 82, "PERCENTUAL", "famílias em insegurança alimentar leve", "%", None, "EXCLUIDA", SEM_UNIV),
    # p.95 — %20/%C3%A7: codificação de URL em referência
    ("u0248", 95, "NAO_MEDIDA", None, None, None, "EXCLUIDA",
     "percentual de codificação de URL (%20, %C3%A7) em referência bibliográfica; não mede nada"),
    # p.97 — idem
    ("u0254", 97, "NAO_MEDIDA", None, None, None, "EXCLUIDA",
     "percentual de codificação de URL (%20, %C3%BA) em referência bibliográfica; não mede nada"),
]


def main():
    md = MD.read_text(encoding="utf-8")
    exigidas = re.findall(rf"## {SLUG}:(u\d{{4}}) · p\.(\d+)", md)
    pag_md = dict(exigidas)
    ids_md = [u for u, _ in exigidas]

    linhas = []
    for uid, pag, tipo, var, uni, den, dec, mot in D:
        assert str(pag) == pag_md[uid], (uid, pag, pag_md[uid])
        linhas.append(json.dumps({
            "unidade_id": f"{SLUG}:{uid}",
            "pagina": pag,
            "tipo": tipo,
            "variavel": var,
            "unidade_de_medida": uni,
            "denominador": den,
            "decisao": dec,
            "motivo": mot,
        }, ensure_ascii=False))

    assert [x[0] for x in D] == ids_md, ("ordem/conjunto divergente", ids_md, [x[0] for x in D])
    assert len(linhas) == len(ids_md) == 12

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(linhas) + "\n", encoding="utf-8")

    # verificação sobre o arquivo escrito
    raw = OUT.read_bytes()
    back = [json.loads(l) for l in raw.decode("utf-8").splitlines()]
    assert len(back) == 12
    assert len({r["unidade_id"] for r in back}) == 12
    for r in back:
        assert r["tipo"] in ("PERCENTUAL", "CONTAGEM", "NAO_MEDIDA"), r
        assert r["decisao"] in ("ACEITA", "EXCLUIDA", "UNKNOWN"), r
        assert r["motivo"] == "" or r["decisao"] == "EXCLUIDA", r
        if r["decisao"] == "EXCLUIDA":
            assert r["motivo"], r
        if r["decisao"] == "ACEITA":
            assert r["variavel"], r
        if r["tipo"] == "PERCENTUAL" and r["decisao"] == "ACEITA":
            assert r["denominador"], r
        if r["tipo"] == "CONTAGEM":
            assert r["denominador"] is None, r

    print(json.dumps({"unidades_entrada": len(ids_md), "linhas": len(back), "bytes": len(raw)}))


if __name__ == "__main__":
    main()
