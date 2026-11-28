#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recompõe o lote do motor com a leitura anotada (estágio 7).

Entrada:  `lote_motor/enumeracao/*.json` (unidades do emissor) + `leitura/ANOT/*.jsonl` (leitura).
Saída:    `lote_motor_v2/` — mesmo formato, com `valor_tipado` preenchido pela leitura.

Regras de composição, declaradas:
  ACEITA   → `valor_tipado` recebe tipo (PERCENTUAL/CONTAGEM/OUTRO), `variavel`, `unidade_de_medida`
             e `denominador` lidos; `decisao` = ACEITA; papel semântico da leitura.
  EXCLUIDA → `valor_tipado.tipo` = `NAO_MEDIDA`, com `motivo` gravado. Não é "sem número": é número
             que não mede (lei, ano, página, código). O motor só trata `SEM_NUMERO` como ausência de
             número — declarar `NAO_MEDIDA` é dizer a verdade em vez de apagar o trecho.
  UNKNOWN  → fica como está no emissor, com `decisao` = REVISAR (não vira afirmação).

Toda unidade anotada registra `origem_anotacao` = caminho do JSONL, para a auditoria poder voltar ao
arquivo que produziu o valor. Unidade sem anotação continua REVISAR — nunca herda valor por vizinhança.
"""
from __future__ import annotations
import collections
import json
import re
import shutil
import sys
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
sys.path.insert(0, "/Users/fabiotakwara/Takwara/worktrees/TakwaraTec-Laboratorio-Editorial/his-athis-r4-r1/ops/command-center/metodo")
from motor_r38 import valores_do_texto  # noqa: E402
ORIG = BASE / "lote_motor"
DEST = BASE / "lote_motor_v2"
ANOT = BASE / "leitura" / "ANOT"


def tipo_de(eh_medida, unidade_medida, denominador):
    u = (unidade_medida or "").strip().lower()
    if not eh_medida:
        return "NAO_MEDIDA"
    if u in {"%", "por cento", "percentual"} or (denominador and "%" in u):
        return "PERCENTUAL"
    return "CONTAGEM"


def carregar_anotacoes():
    por_unidade, origem = {}, {}
    invalidas = 0
    for f in sorted(ANOT.glob("*.jsonl")):
        for linha in f.read_text(encoding="utf-8").splitlines():
            if not linha.strip():
                continue
            try:
                d = json.loads(linha)
            except Exception:
                invalidas += 1
                continue
            uid = str(d.get("unidade_id", ""))
            if not uid:
                invalidas += 1
                continue
            # o id do JSONL vem curto (u0123) e se repete em toda obra: a chave tem de ser
            # <slug-do-arquivo>:<id>, senão a anotação de uma obra cai na unidade de outra.
            slug = f.name.split(".p")[0]
            chave = uid if ":" in uid else f"{slug}:{uid}"
            por_unidade[chave] = d
            origem[chave] = f.name
    return por_unidade, origem, invalidas


def main():
    anot, origem, invalidas = carregar_anotacoes()
    if DEST.exists():
        shutil.rmtree(DEST)
    (DEST / "enumeracao").mkdir(parents=True)

    tot = collections.Counter()
    nao_medida = []
    for arq in sorted((ORIG / "enumeracao").glob("*.json")):
        if arq.name == "INDICE.json":
            continue
        d = json.loads(arq.read_text(encoding="utf-8"))
        for u in d["unidades"]:
            uid = u["unidade_id"]
            a = anot.get(uid)
            if not a:
                tot["sem_anotacao"] += 1
                continue
            dec = str(a.get("decisao", "UNKNOWN"))
            # ACEITA só vale com variável e unidade de medida: sem as duas, a unidade não é
            # afirmação tipada e volta a REVISAR, em vez de entrar no corpus como se estivesse lida.
            completo = bool(a.get("variavel")) and bool(a.get("unidade_de_medida"))
            # Percentual sem universo declarado não vira afirmação: 73% de quê? sem base não
            # sustenta fato. Volta a REVISAR com o motivo, em vez de entrar no corpus.
            pct_sem_base = (str(a.get("unidade_de_medida") or "").strip() == "%"
                            and not a.get("denominador"))
            if pct_sem_base:
                completo = False  # tratado abaixo como EXCLUIDA, não como pendência
            if dec == "ACEITA" and a.get("eh_medida") and completo:
                u["valor_tipado"] = {"tipo": tipo_de(True, a.get("unidade_de_medida"), a.get("denominador")),
                                     "variavel": a.get("variavel"),
                                     "unidade_de_medida": a.get("unidade_de_medida"),
                                     "denominador": a.get("denominador")}
                u["decisao"] = "ACEITA"
                tot["aceita"] += 1
            elif pct_sem_base:
                vals, _ = valores_do_texto(u.get("texto_fonte") or "", u.get("locale"))
                vals = [v for v in vals if not re.fullmatch(r"(19|20)\d{2}", v)]
                u["valor_tipado"] = {"tipo": "NAO_MEDIDA", "variavel": a.get("variavel"),
                                     "valores_nao_medidos": sorted(vals),
                                     "motivo": "percentual sem universo declarado no texto — não sustenta afirmação proporcional"}
                u["motivo_de_exclusao"] = ("percentual sem universo declarado: o texto dá a fração e não "
                                           "dá o total de que ela é fração")
                u["decisao"] = "EXCLUIDA"
                tot["excluida"] += 1
                nao_medida.append({"unidade_id": uid, "pagina": u.get("pagina"),
                                   "motivo": u["motivo_de_exclusao"],
                                   "texto": (u.get("texto_fonte") or "")[:220]})
            elif dec == "EXCLUIDA" or a.get("eh_medida") is False:
                # classificação exaustiva: todo número do texto entra na lista de não-medidos
                vals, _ = valores_do_texto(u.get("texto_fonte") or "", u.get("locale"))
                vals = [v for v in vals if not re.fullmatch(r"(19|20)\d{2}", v)]
                u["valor_tipado"] = {"tipo": "NAO_MEDIDA", "motivo": a.get("motivo") or "sem motivo declarado",
                                     "valores_nao_medidos": sorted(vals),
                                     "variavel": None, "unidade_de_medida": None, "denominador": None}
                u["motivo_de_exclusao"] = a.get("motivo") or "sem motivo declarado"
                u["decisao"] = "EXCLUIDA"
                tot["excluida"] += 1
                nao_medida.append({"unidade_id": uid, "pagina": u.get("pagina"),
                                   "motivo": a.get("motivo"),
                                   "texto": (u.get("texto_fonte") or "")[:220]})
            else:
                u["decisao"] = "REVISAR"
                u["motivo_revisao"] = ("percentual sem universo declarado no texto" if pct_sem_base
                                       else ("leitura marcou ACEITA sem variável ou unidade"
                                             if dec == "ACEITA" else "texto não permitiu decidir"))
                tot["revisar"] += 1
            if a.get("papel_semantico"):
                u["papel_semantico"] = a["papel_semantico"]
            u["origem_anotacao"] = origem.get(uid)
        (DEST / "enumeracao" / arq.name).write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")

    shutil.copy2(ORIG / "ANCORAS.json", DEST / "ANCORAS.json")
    shutil.copy2(ORIG / "CRIVO.json", DEST / "CRIVO.json")
    indice = json.loads((ORIG / "enumeracao" / "INDICE.json").read_text(encoding="utf-8"))
    (DEST / "enumeracao" / "INDICE.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1),
                                                     encoding="utf-8")
    (BASE / "leitura" / "NAO_MEDIDA.json").write_text(json.dumps(nao_medida, ensure_ascii=False, indent=1),
                                                      encoding="utf-8")
    print("anotações carregadas:", len(anot), "| linhas inválidas:", invalidas)
    print(dict(tot))
    print("NAO_MEDIDA declaradas:", len(nao_medida))


if __name__ == "__main__":
    main()
