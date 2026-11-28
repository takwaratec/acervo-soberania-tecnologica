#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build ANOT/<obra>.jsonl — re-decisão das unidades com '%' para as três obras do lote.

Critério (brief): o tipo segue o número principal da unidade (o que a `variavel` declara).
Contagem confirmada só quando o valor da contagem está no trecho e o `%` é acessório.
Percentual só entra ACEITA com universo literal no trecho; sem universo -> EXCLUIDA.
"""
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras/revisao_pct")
OUT = BASE / "ANOT"
SEM_UNIV = "percentual sem universo declarado no texto — não sustenta afirmação proporcional"
URL_MOT = "percentual em URL codificada — não mede grandeza no texto"

# slug: [(uid, pagina, tipo, variavel, unidade, denominador, decisao, motivo, confianca)]
D = {
    "chaves-2019-reassentamento-belo-monte": [
        # 7,7 milhões de pessoas deslocadas é o número principal; 18% e 70% são proporções acessórias
        ("u0008", 6, "CONTAGEM", "pessoas deslocadas no país", "pessoas", None, "ACEITA", ""),
        # 2.500 famílias alvo da negociação é a contagem; 90% e 30% são proporções acessórias
        ("u0014", 11, "CONTAGEM", "famílias alvo do projeto de negociação das terras", "famílias", None, "ACEITA", ""),
        # 62 famílias com processo judicializado entre 1.798; '50%' de desvalorização é acessório
        ("u0026", 17, "CONTAGEM", "famílias com processo judicializado", "famílias", None, "ACEITA", ""),
        # '75% foram indenizadas' — sem 'das famílias' escrito; universo só por anáfora
        ("u0032", 20, "PERCENTUAL", "famílias indenizadas em dinheiro", "%", None, "EXCLUIDA", SEM_UNIV),
        ("u0054", 23, "NAO_MEDIDA", None, None, None, "EXCLUIDA", URL_MOT),
        ("u0055", 24, "NAO_MEDIDA", None, None, None, "EXCLUIDA", URL_MOT),
    ],
    "costa-2026-assistencia-tecnica": [
        # 6 milhões de domicílios é o número principal; 20,77% e 24% são recortes acessórios
        ("u0011", 13, "CONTAGEM", "déficit habitacional brasileiro", "domicílios", None, "ACEITA", ""),
        # 18 instituições analisadas é a contagem; '10% da carga horária' é regra citada
        ("u0098", 42, "CONTAGEM", "instituições analisadas", "instituições", None, "ACEITA", ""),
        ("u0120", 51, "NAO_MEDIDA", None, None, None, "EXCLUIDA", URL_MOT),
    ],
    "falcao-2020-assistencia-tecnica": [
        # 150.000 arquitetos é a contagem; '10% dos profissionais do mundo' é acessório
        ("u0072", 35, "CONTAGEM", "arquitetos de língua portuguesa", "arquitetos", None, "ACEITA", ""),
        # 12 milhões de assinaturas é a contagem; '200%' de inflação está na nota
        ("u0111", 49, "CONTAGEM", "assinaturas em emendas populares", "assinaturas", None, "ACEITA", ""),
        # 6.057.853 casos confirmados no mundo é a contagem principal; 80% é acessório da nota 40
        ("u0191", 68, "CONTAGEM", "casos confirmados de COVID-19 no mundo", "casos", None, "ACEITA", ""),
        ("u0320", 111, "NAO_MEDIDA", None, None, None, "EXCLUIDA", URL_MOT),
        ("u0321", 111, "NAO_MEDIDA", None, None, None, "EXCLUIDA", URL_MOT),
        ("u0331", 114, "NAO_MEDIDA", None, None, None, "EXCLUIDA", URL_MOT),
    ],
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rel = {}
    for slug, rows in D.items():
        md = (BASE / f"{slug}.md").read_text(encoding="utf-8")
        pag_md = dict(re.findall(rf"## {re.escape(slug)}:(u\d{{4}}) · p\.(\d+)", md))
        ids_md = re.findall(rf"## {re.escape(slug)}:(u\d{{4}}) · p\.(\d+)", md)
        ids_md = [u for u, _ in ids_md]

        linhas = []
        for uid, pag, tipo, var, uni, den, dec, mot in rows:
            assert str(pag) == pag_md[uid], (slug, uid, pag, pag_md.get(uid))
            linhas.append(json.dumps({
                "unidade_id": f"{slug}:{uid}",
                "pagina": pag,
                "tipo": tipo,
                "variavel": var,
                "unidade_de_medida": uni,
                "denominador": den,
                "decisao": dec,
                "motivo": mot,
            }, ensure_ascii=False))

        assert [r[0] for r in rows] == ids_md, (slug, "ordem/conjunto divergente", ids_md)
        assert len(linhas) == len(ids_md), slug

        p = OUT / f"{slug}.jsonl"
        p.write_text("\n".join(linhas) + "\n", encoding="utf-8")

        back = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines()]
        assert len(back) == len(ids_md)
        assert len({r["unidade_id"] for r in back}) == len(back)
        for r in back:
            assert r["tipo"] in ("PERCENTUAL", "CONTAGEM", "NAO_MEDIDA"), r
            assert r["decisao"] in ("ACEITA", "EXCLUIDA", "UNKNOWN"), r
            if r["decisao"] == "ACEITA":
                assert r["variavel"] and r["unidade_de_medida"], r
            if r["decisao"] == "EXCLUIDA":
                assert r["motivo"], r
            if r["tipo"] == "CONTAGEM":
                assert r["denominador"] is None, r
        rel[slug] = (len(back), p.stat().st_size)

    print(json.dumps(rel, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
