#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build ANOT/freitas-2022-assistencia-tecnica.jsonl — re-decisão das 24 unidades com '%'.

Critério: o tipo segue o número principal da unidade (o que a `variavel` declara).
Contagem confirmada só quando o valor da contagem está no trecho e o `%` é acessório.
"""
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras/revisao_pct")
SLUG = "freitas-2022-assistencia-tecnica"
MD = BASE / f"{SLUG}.md"
OUT = BASE / "ANOT" / f"{SLUG}.jsonl"
SEM_UNIV = "percentual sem universo declarado no texto — não sustenta afirmação proporcional"

# (id, pagina, tipo, variavel, unidade, denominador, decisao, motivo)
D = [
    # p.24 — principal é 14.906 famílias; 10,42%, 67%, 78% são acessórios
    ("u0036", 24, "CONTAGEM", "famílias agricultoras beneficiadas pelo PNHR", "famílias", None, "ACEITA", ""),
    # p.62 — principal é 5,8 milhões de moradias; 87,6% e 42,4% são recortes
    ("u0138", 62, "CONTAGEM", "déficit habitacional no Brasil", "moradias", None, "ACEITA", ""),
    # p.63 — principal é 823.377 habitações; 76,39% é recorte interno
    ("u0140", 63, "CONTAGEM", "déficit habitacional rural", "habitações", None, "ACEITA", ""),
    # p.63 — principal é 203.365 unidades; (24,43%) é apositivo
    ("u0141", 63, "CONTAGEM", "déficit por coabitação familiar", "unidades", None, "ACEITA", ""),
    # p.63 — principal é 11.247 unidades habitacionais; 70,49%/29,51%/59,6% são recortes
    ("u0142", 63, "CONTAGEM", "déficit habitacional rural em Santa Catarina", "unidades habitacionais", None, "ACEITA", ""),
    # p.64 — principal é 699.969 habitações; 32,10% é recorte do total urbano
    ("u0144", 64, "CONTAGEM", "habitações inadequadas em Santa Catarina", "habitações", None, "ACEITA", ""),
    # p.69 — principal é 19,1 milhões de pessoas; 20,5% e 9% são recortes da população
    ("u0155", 69, "CONTAGEM", "pessoas em insegurança alimentar grave", "pessoas", None, "ACEITA", ""),
    # p.87 — principal é 17 mil contratos; 63% não tem universo no trecho
    ("u0213", 87, "CONTAGEM", "contratos assinados", "contratos", None, "ACEITA", ""),
    # p.88 — principal é 1 milhão / 400 mil / 200 mil unidades; 60% e 40% são cotas de faixa
    ("u0216", 88, "CONTAGEM", "meta de casas do PMCMV", "unidades habitacionais", None, "ACEITA", ""),
    # p.95 — principal é 215,7 mil unidades contratadas; 28% é cota do déficit
    ("u0232", 95, "CONTAGEM", "unidades habitacionais contratadas", "unidades habitacionais", None, "ACEITA", ""),
    # p.112 — principal é 23 cidades; 0,4% e 10,8% são acessórios
    ("u0297", 112, "CONTAGEM", "cidades com lei municipal de ATHIS", "cidades", None, "ACEITA", ""),
    # p.137 — principal é 353 estabelecimentos; 75% é recorte
    ("u0365", 137, "CONTAGEM", "estabelecimentos rurais levantados", "estabelecimentos", None, "ACEITA", ""),
    # p.145 — principal é 106 alunos; 6,2% é variação sem total anterior declarado
    ("u0385", 145, "CONTAGEM", "matrículas no ensino médio", "alunos", None, "ACEITA", ""),
    # p.158 — principal é 95 estabelecimentos (de 353); 30% é acessório
    ("u0415", 158, "CONTAGEM", "estabelecimentos agropecuários atendidos pelo PNHR", "estabelecimentos", None, "ACEITA", ""),
    # p.158 — principal é 19 famílias; 33% é recorte etário
    ("u0416", 158, "CONTAGEM", "famílias entrevistadas", "famílias", None, "ACEITA", ""),
    # p.161 — principal é a renda em R$ (4.371,50 a 13.065,00); 31,25% e 72% são acessórios
    ("u0423", 161, "CONTAGEM", "renda familiar anual", "R$", None, "ACEITA", ""),
    # p.163 — principal É o percentual: 36% estudaram até o fundamental, sem universo no trecho
    ("u0428", 163, "PERCENTUAL", "pessoas com escolaridade até o ensino fundamental", "%", None, "EXCLUIDA", SEM_UNIV),
    # p.164 — principal é 11 pessoas/famílias; 54% e 45% são acessórios
    ("u0429", 164, "CONTAGEM", "famílias cadastradas no grupo 2", "famílias", None, "ACEITA", ""),
    # p.164 — principal é 04 famílias; 36%, 27% e 45% são recortes
    ("u0430", 164, "CONTAGEM", "famílias com residência própria em más condições", "famílias", None, "ACEITA", ""),
    # p.170 — principal é R$28.500; 96%/4% são a divisão do subsídio
    ("u0447", 170, "CONTAGEM", "valor do financiamento por unidade", "R$", None, "ACEITA", ""),
    # p.193 — principal é R$7.500 por unidade; 35% é o limite do programa
    ("u0504", 193, "CONTAGEM", "valor da mão de obra por unidade", "R$", None, "ACEITA", ""),
    # p.230 — principal é 6 salários mínimos; 25% é acréscimo da hora extra
    ("u0605", 230, "CONTAGEM", "piso salarial do arquiteto", "salários mínimos", None, "ACEITA", ""),
    # p.237 — principal é R$31,25 por visita; 30 obras e 8 visitas são contexto
    ("u0622", 237, "CONTAGEM", "valor por visita técnica", "R$", None, "ACEITA", ""),
    # p.277 — principal é 1,20 m² de vão; 5% é tolerância admissível
    ("u0737", 277, "CONTAGEM", "área mínima de vão das janelas", "m²", None, "ACEITA", ""),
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

    assert [x[0] for x in D] == ids_md, ("ordem/conjunto divergente", ids_md)
    assert len(linhas) == len(ids_md) == 24

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(linhas) + "\n", encoding="utf-8")

    raw = OUT.read_bytes()
    back = [json.loads(l) for l in raw.decode("utf-8").splitlines()]
    assert len(back) == 24
    assert len({r["unidade_id"] for r in back}) == 24
    for r in back:
        assert r["tipo"] in ("PERCENTUAL", "CONTAGEM", "NAO_MEDIDA"), r
        assert r["decisao"] in ("ACEITA", "EXCLUIDA", "UNKNOWN"), r
        if r["decisao"] == "ACEITA":
            assert r["variavel"], r
        if r["decisao"] == "EXCLUIDA":
            assert r["motivo"], r
        if r["tipo"] == "PERCENTUAL" and r["decisao"] == "ACEITA":
            assert r["denominador"], r

    print(json.dumps({"unidades_entrada": len(ids_md), "linhas": len(back), "bytes": len(raw)}))


if __name__ == "__main__":
    main()
