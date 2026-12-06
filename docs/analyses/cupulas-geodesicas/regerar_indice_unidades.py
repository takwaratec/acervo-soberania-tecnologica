#!/usr/bin/env python3
"""Recalcula o _indice.json das unidades a partir das decisões dos arquivos individuais.

POR QUE EXISTE
  O parecer externo de 2026-12-04 (furo 25) mostrou o índice publicando 75 PASS / 3 REVISAR /
  1 FAIL enquanto os doze arquivos de unidade somavam 79 PASS. A divergência não era
  adulteração: o commit ed31b57a resolveu os 3 REVISAR e o FAIL com motivo escrito, e o
  agregado nunca foi regerado. Número digitado envelhece; número derivado não.

REGRA
  O índice NÃO declara contagem que não venha de leitura dos arquivos. `por_decisao`,
  `total_unidades` e o `por_decisao` por fonte são calculados aqui, a cada execução.
  O que é entrada (não derivável) fica preservado: schema, gaveta, gerado_em, metodo,
  fontes[].arquivo, fontes[].ficha_id, fontes[].slug, fontes[].sha256.

  `gerado_em` é atualizado. `metodo` é preservado porque descreve como as unidades foram
  extraídas, não o que elas decidiram.

USO
  python3 scripts/regerar_indice_unidades.py --indice <.../unidades/_indice.json>
  python3 scripts/regerar_indice_unidades.py --indice ... --check   # não escreve, só mede
  python3 scripts/regerar_indice_unidades.py --self-test
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import date
from pathlib import Path


def derivar(pasta: Path, indice: dict) -> dict:
    total = 0
    por_decisao: dict[str, int] = {}
    fontes_novas = []

    for f in indice.get("fontes", []):
        arq = pasta / Path(str(f.get("arquivo", ""))).name
        entrada = dict(f)  # preserva slug, ficha_id, sha256...
        if not arq.exists():
            entrada["erro_de_leitura"] = "arquivo ausente"
            entrada["unidades"] = 0
            entrada["por_decisao"] = {}
            fontes_novas.append(entrada)
            continue

        d = json.loads(arq.read_text(encoding="utf-8"))
        us = d.get("unidades") or []
        conta: dict[str, int] = {}
        for u in us:
            k = (u.get("decisao") or "SEM_DECISAO").upper()
            conta[k] = conta.get(k, 0) + 1
            por_decisao[k] = por_decisao.get(k, 0) + 1
        entrada["unidades"] = len(us)
        entrada["por_decisao"] = conta
        entrada["sha256"] = hashlib.sha256(arq.read_bytes()).hexdigest()
        total += len(us)
        fontes_novas.append(entrada)

    novo = dict(indice)  # preserva schema, gaveta, metodo
    novo["fontes"] = fontes_novas
    novo["total_unidades"] = total
    novo["por_decisao"] = por_decisao
    novo["gerado_em"] = date.today().isoformat()
    novo["derivado_por"] = "scripts/regerar_indice_unidades.py"
    novo["nota_de_derivacao"] = (
        "por_decisao e total_unidades sao derivados da leitura dos arquivos de unidade "
        "a cada execucao; nao sao digitados. Ver furo 25 do parecer externo de 2026-12-04."
    )
    return novo


def resumo_do_arquivo(d: dict) -> dict:
    """Recalcula o `resumo` de UM arquivo de unidade a partir das unidades dele.

    F05 do parecer externo R2: o indice agregado passou a fechar 83/83, mas os campos
    `resumo.por_decisao` de A01, A03-S1 e A07 ficaram com a contagem velha. Um placar
    agregado correto com resumos internos errados e o mesmo defeito em outra escala: o
    leitor que abre a fonte ve outro numero.
    """
    conta: dict[str, int] = {}
    for u in d.get("unidades") or []:
        k = (u.get("decisao") or "SEM_DECISAO").upper()
        conta[k] = conta.get(k, 0) + 1
    resumo = dict(d.get("resumo") or {})
    resumo["total"] = sum(conta.values())
    resumo["por_decisao"] = {k: conta.get(k, 0) for k in ("PASS", "REVISAR", "FAIL", "UNKNOWN")}
    for k, v in conta.items():
        resumo["por_decisao"].setdefault(k, v)
    return resumo


def regerar_resumos(pasta: Path) -> list[str]:
    mudados = []
    for arq in sorted(pasta.glob("*.unidades.json")):
        d = json.loads(arq.read_text(encoding="utf-8"))
        novo = resumo_do_arquivo(d)
        if novo != d.get("resumo"):
            d["resumo"] = novo
            arq.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            mudados.append(arq.name)
    return mudados


def self_test() -> int:
    import tempfile
    ok = 0
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        (p / "X.unidades.json").write_text(json.dumps({
            "ficha_id": "FICHA_X",
            "unidades": [
                {"id": "U1", "decisao": "PASS"},
                {"id": "U2", "decisao": "REVISAR"},
                {"id": "U3", "decisao": "PASS"},
            ],
        }), encoding="utf-8")
        ind = {"schema": "X/1", "gaveta": "g", "metodo": "m",
               "fontes": [{"arquivo": "X.unidades.json", "ficha_id": "FICHA_X",
                           "slug": "x", "por_decisao": {"PASS": 99}}],
               "por_decisao": {"PASS": 99}, "total_unidades": 99}
        novo = derivar(p, ind)
        # o valor digitado (99) é substituído pelo medido (3)
        assert novo["total_unidades"] == 3, novo
        assert novo["por_decisao"] == {"PASS": 2, "REVISAR": 1}, novo
        assert novo["fontes"][0]["por_decisao"] == {"PASS": 2, "REVISAR": 1}
        ok += 1

        # entradas não deriváveis são preservadas
        assert novo["schema"] == "X/1" and novo["gaveta"] == "g" and novo["metodo"] == "m"
        assert novo["fontes"][0]["slug"] == "x"
        ok += 1

        # o sha256 é recalculado do disco, não herdado
        assert novo["fontes"][0]["sha256"] == hashlib.sha256(
            (p / "X.unidades.json").read_bytes()).hexdigest()
        ok += 1

        # arquivo ausente não quebra: registra erro e não inventa unidade
        ind2 = {"fontes": [{"arquivo": "NAO_EXISTE.unidades.json"}]}
        n2 = derivar(p, ind2)
        assert n2["total_unidades"] == 0 and n2["fontes"][0]["erro_de_leitura"]
        ok += 1

        # ...e o --check tem de REPROVAR por isso, mesmo quando as contagens batem
        # (zero declarado == zero derivado). Arquivo ausente que passa é o pior caso.
        ind3 = {"fontes": [{"arquivo": "NAO_EXISTE.unidades.json"}],
                "total_unidades": 0, "por_decisao": {}}
        n3 = derivar(p, ind3)
        contagens_batem = (n3["por_decisao"] == ind3["por_decisao"]
                           and n3["total_unidades"] == ind3["total_unidades"])
        ilegiveis = [f.get("arquivo") for f in n3["fontes"] if f.get("erro_de_leitura")]
        assert contagens_batem and ilegiveis, (contagens_batem, ilegiveis)
        ok += 1

    print(f"SELF-TEST: PASS ({ok} asserções)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--indice")
    ap.add_argument("--check", action="store_true",
                    help="mede e compara, sem escrever")
    ap.add_argument("--regerar-resumos", action="store_true",
                    help="recalcula o resumo de cada *.unidades.json antes de tudo")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()

    if a.self_test:
        return self_test()
    if not a.indice:
        print("erro de uso: exige --indice", file=sys.stderr)
        return 2

    ip = Path(a.indice)
    pasta = ip.parent
    if a.regerar_resumos:
        mudados = regerar_resumos(pasta)
        print(f"RESUMOS_REGERADOS={mudados}")
    ind = json.loads(ip.read_text(encoding="utf-8"))
    novo = derivar(pasta, ind)

    if a.check:
        igual = (novo["por_decisao"] == ind.get("por_decisao")
                 and novo["total_unidades"] == ind.get("total_unidades"))
        for f_old, f_new in zip(ind.get("fontes", []), novo["fontes"]):
            if f_old.get("por_decisao") != f_new.get("por_decisao"):
                igual = False
        # Fonte ilegivel NAO e fonte vazia. Antes, arquivo ausente virava zero unidades
        # e o --check so olhava contagem: se o indice declarasse zero, ele aprovava com
        # o arquivo sumido. Indice que aprova sobre arquivo ausente e pior que indice
        # desatualizado — ele afirma que conferiu o que nao abriu.
        ilegiveis = [f.get("arquivo") for f in novo["fontes"] if f.get("erro_de_leitura")]
        if ilegiveis:
            igual = False
        # F05: o --check calculava o sha256 de cada arquivo mas nunca comparava com o
        # declarado. Hash recalculado e nao comparado da a impressao de conferencia.
        hash_divergente = [
            f.get("arquivo") for f_old, f in zip(ind.get("fontes", []), novo["fontes"])
            if f_old.get("sha256") and f_old.get("sha256") != f.get("sha256")
        ]
        if hash_divergente:
            igual = False
        # resumos internos de cada arquivo
        resumo_divergente = []
        for arq in sorted(pasta.glob("*.unidades.json")):
            d = json.loads(arq.read_text(encoding="utf-8"))
            if d.get("resumo") != resumo_do_arquivo(d):
                resumo_divergente.append(arq.name)
        if resumo_divergente:
            igual = False
        print(f"DECLARADO={ind.get('por_decisao')} DERIVADO={novo['por_decisao']} "
              f"TOTAL={novo['total_unidades']}")
        if ilegiveis:
            print(f"ILEGIVEIS={ilegiveis}")
        if hash_divergente:
            print(f"HASH_DIVERGENTE={hash_divergente}")
        if resumo_divergente:
            print(f"RESUMO_INTERNO_DIVERGENTE={resumo_divergente}")
        print("VEREDITO=" + ("PASS" if igual else "FAIL"))
        return 0 if igual else 1

    ip.write_text(json.dumps(novo, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"INDICE={ip}")
    print(f"TOTAL_UNIDADES={novo['total_unidades']}")
    print(f"POR_DECISAO={novo['por_decisao']}")
    print(f"FONTES={len(novo['fontes'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
