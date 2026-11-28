import json, re, pathlib

base = pathlib.Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras/revisao_pct")
src = base / "sousa-2023-sol-nascente.md"
out = base / "ANOT" / "sousa-2023-sol-nascente.jsonl"

# ids e páginas esperados, extraídos do arquivo de entrada (não digitados à mão)
text = src.read_text(encoding="utf-8")
entradas = re.findall(r"## (sousa-2023-sol-nascente:u\d+) · p\.(\d+) · hoje: ", text)

MOT_PCT = "percentual sem universo declarado no texto — não sustenta afirmação proporcional"
MOT_URL = "sinal % apenas em URL-encoding de link nas referências/notas — não mede nada"

dec = {
    "sousa-2023-sol-nascente:u0142": dict(tipo="NAO_MEDIDA", variavel=None, unidade_de_medida=None,
        denominador=None, decisao="EXCLUIDA",
        motivo="sinal % apenas em URL-encoding das notas de rodapé (links do SINJ) — não mede nada"),
    "sousa-2023-sol-nascente:u0195": dict(tipo="CONTAGEM", variavel="mensalidade da faculdade do filho",
        unidade_de_medida="R$", denominador=None, decisao="ACEITA",
        motivo="número principal é a contagem (R$ 500,00 mensal); 70% qualifica a bolsa e não é a variável medida"),
    "sousa-2023-sol-nascente:u0218": dict(tipo="CONTAGEM", variavel="parcelamentos urbanos informais de baixa renda",
        unidade_de_medida="parcelamentos", denominador=None, decisao="ACEITA",
        motivo="número principal é a contagem (191); os percentuais entre parênteses dão a participação da faixa, não a variável medida"),
    "sousa-2023-sol-nascente:u0451": dict(tipo="CONTAGEM", variavel="regiões administrativas criadas em 1964",
        unidade_de_medida="regiões administrativas", denominador=None, decisao="ACEITA",
        motivo="número principal é a contagem (oito regiões administrativas criadas em 1964); % só aparece em URL de nota"),
    "sousa-2023-sol-nascente:u0462": dict(tipo="NAO_MEDIDA", variavel=None, unidade_de_medida=None,
        denominador=None, decisao="EXCLUIDA",
        motivo="sinal % apenas em URL-encoding da nota de rodapé (link do SINJ) — não mede nada"),
    "sousa-2023-sol-nascente:u0472": dict(tipo="NAO_MEDIDA", variavel=None, unidade_de_medida=None,
        denominador=None, decisao="EXCLUIDA",
        motivo="sinal % apenas em URL-encoding do link do DODF no rodapé — não mede nada"),
    "sousa-2023-sol-nascente:u0550": dict(tipo="PERCENTUAL", variavel="intenções de voto",
        unidade_de_medida="%", denominador=None, decisao="EXCLUIDA", motivo=MOT_PCT),
}
for u in ["u0580", "u0581", "u0583", "u0584", "u0585", "u0587"]:
    dec[f"sousa-2023-sol-nascente:{u}"] = dict(tipo="NAO_MEDIDA", variavel=None, unidade_de_medida=None,
        denominador=None, decisao="EXCLUIDA", motivo=MOT_URL)

linhas = []
for uid, pag in entradas:
    d = dec[uid]
    linhas.append({"unidade_id": uid, "pagina": int(pag), "tipo": d["tipo"], "variavel": d["variavel"],
                   "unidade_de_medida": d["unidade_de_medida"], "denominador": d["denominador"],
                   "decisao": d["decisao"], "motivo": d["motivo"]})

out.write_text("\n".join(json.dumps(l, ensure_ascii=False, separators=(",", ":")) for l in linhas) + "\n",
               encoding="utf-8")

# verificação
back = [json.loads(l) for l in out.read_text(encoding="utf-8").splitlines()]
assert len(back) == len(entradas) == 13, (len(back), len(entradas))
assert [r["unidade_id"] for r in back] == [u for u, _ in entradas]
for r in back:
    assert r["tipo"] in {"PERCENTUAL", "CONTAGEM", "NAO_MEDIDA"}
    assert r["decisao"] in {"ACEITA", "EXCLUIDA", "UNKNOWN"}
    if r["decisao"] == "EXCLUIDA":
        assert r["motivo"]
    if r["tipo"] == "PERCENTUAL":
        assert r["unidade_de_medida"] == "%"
print("linhas:", len(back), "bytes:", out.stat().st_size)
print("sem % no md:", [r["unidade_id"] for r in back])
