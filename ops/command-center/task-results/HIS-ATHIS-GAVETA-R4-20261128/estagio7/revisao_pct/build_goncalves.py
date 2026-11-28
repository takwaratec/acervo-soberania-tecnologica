#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build ANOT/goncalves-2022-assistencia-tecnica.jsonl — re-decisão das 19 unidades com '%'."""
import json
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras/revisao_pct")
OUT = BASE / "ANOT" / "goncalves-2022-assistencia-tecnica.jsonl"
SLUG = "goncalves-2022-assistencia-tecnica"
MOTIVO_SEM_UNIVERSO = ("percentual sem universo declarado no texto — "
                       "não sustenta afirmação proporcional")

U = [
    # u0068 p.38 — número principal é a contagem 3,035 milhões de domicílios; o 30% é critério de passagem
    dict(u="u0068", p=38, tipo="CONTAGEM", var="domicílios com ônus excessivo de aluguel",
         un="domicílios", den=None, dec="ACEITA", mot=""),
    # u0069 p.38 — 18,3% "Destes" 72,4 milhões de domicílios particulares (universo declarado)
    dict(u="u0069", p=38, tipo="PERCENTUAL", var="domicílios alugados",
         un="%", den="72,4 milhões de domicílios particulares", dec="ACEITA", mot=""),
    # u0070 p.39 — 49,8% (36 milhões) sem universo no trecho
    dict(u="u0070", p=39, tipo="PERCENTUAL", var="domicílios com telha sem laje de concreto na cobertura",
         un="%", den=None, dec="EXCLUIDA", mot=MOTIVO_SEM_UNIVERSO),
    # u0084 p.42 — número principal é a contagem 4,8 milhões de habitações; 25% é apositivo de passagem
    dict(u="u0084", p=42, tipo="CONTAGEM", var="habitações financiadas pelo BNH",
         un="habitações", den=None, dec="ACEITA", mot=""),
    # u0085 p.42 — número principal é a contagem 4,4 milhões de unidades financiadas pelo SFN
    dict(u="u0085", p=42, tipo="CONTAGEM", var="unidades financiadas pelo SFN",
         un="unidades", den=None, dec="ACEITA", mot=""),
    # u0117 p.53 — 60% das edificações (universo declarado)
    dict(u="u0117", p=53, tipo="PERCENTUAL", var="informalidade das edificações",
         un="%", den="edificações", dec="ACEITA", mot=""),
    # u0119 p.54 — taxa de crescimento (% ao ano): mede variação da própria série, não cota de universo
    dict(u="u0119", p=54, tipo="PERCENTUAL", var="crescimento anual das habitações precárias",
         un="% ao ano", den=None, dec="ACEITA", mot=""),
    # u0159 p.71 — 30% da renda familiar (universo declarado)
    dict(u="u0159", p=71, tipo="PERCENTUAL", var="renda familiar comprometida com o pagamento de aluguel",
         un="%", den="renda familiar", dec="ACEITA", mot=""),
    # u0313 p.186 — fragmentos de lista do gráfico, sem universo
    dict(u="u0313", p=186, tipo="PERCENTUAL", var="casos com problemas na cobertura",
         un="%", den=None, dec="EXCLUIDA", mot=MOTIVO_SEM_UNIVERSO),
    # u0314 p.187 — fragmentos de lista do gráfico, sem universo
    dict(u="u0314", p=187, tipo="PERCENTUAL", var="casos com banheiro inadequado",
         un="%", den=None, dec="EXCLUIDA", mot=MOTIVO_SEM_UNIVERSO),
    # u0317 p.188 — 55% de itens (universo literal: itens da habitação)
    dict(u="u0317", p=188, tipo="PERCENTUAL", var="itens classificados como inseguros antes da intervenção",
         un="%", den="itens", dec="ACEITA", mot=""),
    # u0330 p.206
    dict(u="u0330", p=206, tipo="PERCENTUAL", var="itens classificados como inseguros antes da intervenção",
         un="%", den="itens", dec="ACEITA", mot=""),
    # u0331 p.207
    dict(u="u0331", p=207, tipo="PERCENTUAL", var="itens inseguros contemplados",
         un="%", den="itens diagnosticados como inseguros", dec="ACEITA", mot=""),
    # u0333 p.210
    dict(u="u0333", p=210, tipo="PERCENTUAL", var="itens classificados como inseguros antes da intervenção",
         un="%", den="itens", dec="ACEITA", mot=""),
    # u0335 p.212
    dict(u="u0335", p=212, tipo="PERCENTUAL", var="itens classificados como inseguros antes da intervenção",
         un="%", den="itens", dec="ACEITA", mot=""),
    # u0338 p.217
    dict(u="u0338", p=217, tipo="PERCENTUAL", var="itens classificados como inseguros antes da intervenção",
         un="%", den="itens", dec="ACEITA", mot=""),
    # u0340 p.220
    dict(u="u0340", p=220, tipo="PERCENTUAL", var="itens classificados como inseguros antes da intervenção",
         un="%", den="itens", dec="ACEITA", mot=""),
    # u0351 p.227 — %20/%C3%A7: codificação de URL em referência
    dict(u="u0351", p=227, tipo="NAO_MEDIDA", var=None,
         un=None, den=None, dec="EXCLUIDA",
         mot="percentual de codificação de URL (%20, %C3%A7) em referência bibliográfica; não mede nada"),
    # u0354 p.228 — idem
    dict(u="u0354", p=228, tipo="NAO_MEDIDA", var=None,
         un=None, den=None, dec="EXCLUIDA",
         mot="percentual de codificação de URL (%C3%B3, %20) em referência bibliográfica; não mede nada"),
]

# ids declarados no insumo, na ordem do arquivo
md = (BASE / f"{SLUG}.md").read_text(encoding="utf-8")
ids_md = [l.split("·")[0].strip().split(":")[1] for l in md.splitlines() if l.startswith("## ")]
ids_minha = [x["u"] for x in U]
assert ids_md == ids_minha, (ids_md, ids_minha)

OUT.parent.mkdir(parents=True, exist_ok=True)
linhas = []
for x in U:
    linhas.append(json.dumps({
        "unidade_id": f"{SLUG}:{x['u']}",
        "pagina": x["p"],
        "tipo": x["tipo"],
        "variavel": x["var"],
        "unidade_de_medida": x["un"],
        "denominador": x["den"],
        "decisao": x["dec"],
        "motivo": x["mot"],
    }, ensure_ascii=False))
OUT.write_text("\n".join(linhas) + "\n", encoding="utf-8")

# verificação
raw = OUT.read_bytes()
back = [json.loads(l) for l in raw.decode("utf-8").splitlines()]
assert len(back) == 19
for r in back:
    assert r["decisao"] in ("ACEITA", "EXCLUIDA", "UNKNOWN"), r
    assert r["tipo"] in ("PERCENTUAL", "CONTAGEM", "NAO_MEDIDA"), r
    if r["decisao"] == "EXCLUIDA":
        assert r["motivo"], r
    if r["decisao"] == "ACEITA":
        assert r["variavel"], r
print(json.dumps({"unidades_entrada": len(ids_md), "linhas": len(back), "bytes": len(raw)}))
