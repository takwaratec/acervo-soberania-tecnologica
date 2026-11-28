#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Re-decisão das unidades com '%' em martins-2024-athis, mendonca-2014-assessoria-tecnica
e monteiro-2018-habitacao-interesse-social.

Critério do brief: o tipo segue o número principal da unidade. Todo `x%` que mede algo é
PERCENTUAL — ACEITA só quando o próprio trecho declara o universo (denominador copiado do
texto), EXCLUIDA quando não declara. Contagem permanece CONTAGEM quando o número principal é
uma contagem e o `%` é acessório. `%` de URL-encoding não mede nada → NAO_MEDIDA/EXCLUIDA.
"""
import json
import re
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras/revisao_pct")
SEM_UNIV = "percentual sem universo declarado no texto — não sustenta afirmação proporcional"

# slug -> {uid: (tipo, variavel, unidade, denominador, decisao, motivo)}
DEC = {
    "martins-2024-athis": {
        # número principal: "5,876 milhões de domicílios"; "(8% do estoque total)" é aposto
        "u0011": ("CONTAGEM", "déficit habitacional", "domicílios", None, "ACEITA", ""),
        # número principal: "cerca de 120 mil pessoas"; os 60% das terras públicas são outro fato
        "u0092": ("CONTAGEM", "pessoas expulsas do Plano Piloto", "pessoas", None, "ACEITA", ""),
        # número principal: "100.701 domicílios"; "cerca de 10% do estoque" é a participação
        "u0097": ("CONTAGEM", "déficit habitacional do DF", "domicílios", None, "ACEITA", ""),
        "u0196": ("NAO_MEDIDA", None, None, None, "EXCLUIDA",
                  "sinal % apenas em URL-encoding da referência bibliográfica (%C3%A7, YouTube) — não mede nada"),
        "u0205": ("NAO_MEDIDA", None, None, None, "EXCLUIDA",
                  "sinal % apenas em URL-encoding da referência bibliográfica (%C3%A7, %C3%A3) — não mede nada"),
    },
    "mendonca-2014-assessoria-tecnica": {
        # número principal: "dois milhões de unidades habitacionais"; "60% voltadas para a faixa" qualifica
        "u0019": ("CONTAGEM", "unidades habitacionais previstas", "unidades", None, "ACEITA", ""),
    },
    "monteiro-2018-habitacao-interesse-social": {
        # rótulo de gráfico: "(59%)" / "Intenção de permanência (%)" sem dizer de quem é o total
        "u0044": ("PERCENTUAL", "intenção de permanência", "%", None, "EXCLUIDA", SEM_UNIV),
        # "índices ... nos estudos 2 e 3, 67% e 72%": o trecho diz de quem (atual família, estudos 2 e 3)
        "u0048": ("PERCENTUAL", "intenção de permanência da atual família", "%",
                  "atual família nos empreendimentos avaliados (estudos 2 e 3)", "ACEITA", ""),
    },
}


def main():
    total = 0
    saidas = []
    for slug, dec in DEC.items():
        md = (BASE / f"{slug}.md").read_text(encoding="utf-8")
        entradas = re.findall(rf"## {slug}:(u\d{{4}}) · p\.(\d+)", md)
        assert entradas, f"nenhuma unidade lida em {slug}"
        ids_md = [u for u, _ in entradas]
        assert ids_md == list(dec), (slug, ids_md, list(dec))

        linhas = []
        for uid, pag in entradas:
            tipo, var, uni, den, decisao, motivo = dec[uid]
            linhas.append({
                "unidade_id": f"{slug}:{uid}",
                "pagina": int(pag),
                "tipo": tipo,
                "variavel": var,
                "unidade_de_medida": uni,
                "denominador": den,
                "decisao": decisao,
                "motivo": motivo,
            })

        out = BASE / "ANOT" / f"{slug}.jsonl"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("\n".join(json.dumps(l, ensure_ascii=False, separators=(",", ":"))
                                 for l in linhas) + "\n", encoding="utf-8")

        # verificação sobre o que foi gravado
        back = [json.loads(l) for l in out.read_text(encoding="utf-8").splitlines()]
        assert [r["unidade_id"] for r in back] == [f"{slug}:{u}" for u in ids_md]
        assert len(back) == len(entradas)
        for r in back:
            assert r["tipo"] in ({"PERCENTUAL", "CONTAGEM", "NAO_MEDIDA"}), r
            assert r["decisao"] in ({"ACEITA", "EXCLUIDA", "UNKNOWN"}), r
            if r["decisao"] == "EXCLUIDA":
                assert r["motivo"], r
            if r["decisao"] == "ACEITA":
                assert r["variavel"], r
                assert r["motivo"] == "", r
            if r["tipo"] == "PERCENTUAL":
                assert r["unidade_de_medida"] == "%", r
                if r["decisao"] == "ACEITA":
                    assert r["denominador"], r
            if r["tipo"] == "CONTAGEM":
                assert r["denominador"] is None, r
            # denominador copiado do texto, nunca inventado
            if r["denominador"]:
                for token in ("família", "estudos 2 e 3"):
                    assert token.split()[0] in r["denominador"]
        total += len(back)
        saidas.append(str(out))
        print(slug, len(back), "linhas")

    print(json.dumps({"linhas_total": total, "saidas": saidas}, ensure_ascii=False))


if __name__ == "__main__":
    main()
