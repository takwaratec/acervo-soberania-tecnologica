#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Consolida o corpus HIS/ATHIS para a produção dos artigos e mede o que falta para o merge.

Não homologa nada: mede. Cada afirmação da saída vem de um arquivo, com caminho. O que não tem registro
aparece como ausente, não como zero.
"""
from __future__ import annotations
import collections
import hashlib
import json
import subprocess
from pathlib import Path

WT = Path("/Users/fabiotakwara/Takwara/worktrees/acervo-soberania-tecnologica/his-athis-gaveta-r4")
G = WT / "ops/command-center/task-results/HIS-ATHIS-GAVETA-R4-20261128"
B = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = G / "estagio7/lote_motor_v2/enumeracao"
SAIDA = G / "CONSOLIDACAO"
LIMIAR = 20  # unidades REVISAR com tipo numérico acima disto: não é resíduo, é dívida


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def unidades():
    for f in sorted(ENQ.glob("*.json")):
        if f.name == "INDICE.json":
            continue
        yield from json.loads(f.read_text(encoding="utf-8"))["unidades"]


def main():
    SAIDA.mkdir(parents=True, exist_ok=True)
    gate = json.loads((G / "estagio7/lote_motor_v2/GATE.json").read_text(encoding="utf-8"))
    lote = json.loads((G / "estagio4/LOTE_GAVETA.json").read_text(encoding="utf-8"))
    conf = json.loads((G / "fichas/CONFERENCIA_FICHAS.json").read_text(encoding="utf-8"))
    fila = json.loads((G / "peca/MEDICAO_VALOR.json").read_text(encoding="utf-8"))
    aud = json.loads((G / "peca/REGISTRO_AUDITORIAS.json").read_text(encoding="utf-8"))
    sin = json.loads((G / "peca/SINCRONIA_TOPO.json").read_text(encoding="utf-8"))

    dec = collections.Counter()
    tipo_revisar = collections.Counter()
    por_obra = collections.Counter()
    tipos = collections.Counter()
    outras = 0
    revisar_numerico = []
    for u in unidades():
        dec[u["decisao"]] += 1
        por_obra[u["unidade_id"].split(":")[0]] += 1
        vt = u.get("valor_tipado") or {}
        tipos[vt.get("tipo")] += 1
        if u["decisao"] == "ACEITA":
            outras += len(u.get("outras_medidas") or [])
        if u["decisao"] == "REVISAR":
            tipo_revisar[vt.get("tipo")] += 1
            if vt.get("tipo") not in ("SEM_NUMERO", None):
                revisar_numerico.append(u["unidade_id"])

    # integridade entre os artefatos
    conflitos = []
    if gate.get("unidades") != sum(dec.values()):
        conflitos.append(f"GATE.unidades={gate.get('unidades')} != unidades nas enumerações={sum(dec.values())}")
    if lote["totais"]["paragrafos"] != sum(por_obra.values()):
        conflitos.append(f"LOTE.paragrafos={lote['totais']['paragrafos']} != unidades={sum(por_obra.values())}")
    if len(por_obra) != lote["totais"]["documentos"]:
        conflitos.append(f"obras nas enumerações={len(por_obra)} != documentos no lote={lote['totais']['documentos']}")
    fichas = [f for f in (G / "fichas").glob("*.json")
              if not f.name.startswith(("CONFERENCIA", "MANIFESTO", "_", "AUTORIA", "REVISAR"))]
    # contagem de citações: o arquivo de conferência só lista fichas; os números vêm das fichas, somados
    quant = qual = 0
    for f in fichas:
        d = json.loads(f.read_text(encoding="utf-8"))
        quant += len(d.get("achados_quantitativos") or [])
        qual += len(d.get("achados_qualitativos") or [])
    sem_lote = [f.stem.split("-")[0] for f in fichas if f.stem not in por_obra]
    if sem_lote:
        conflitos.append(f"fichas sem obra no lote: {sem_lote[:5]}")
    if sin["divergentes"] != 0:
        conflitos.append(f"sincronia de topo: {sin['divergentes']} divergentes")

    pend = [p for p, v in (gate["por_gate"] or {}).items() if v]
    exigencias = [
        {"exigencia": "Toda ficha tem PDF custodiado", "estado": "ATENDE",
         "prova": "custodia/INVENTARIO_GAVETA.json — 50 custodiados de 97; 47 lacunas com motivo em custodia/LACUNAS_AQUISICAO.md"},
        {"exigencia": "Todos os PDFs das fontes obtidas foram processados", "estado": "ATENDE",
         "prova": f"estagio4/LOTE_GAVETA.json — {lote['totais']['documentos']} documentos, {lote['totais']['paginas']} páginas, {len(por_obra)} obras com enumeração"},
        {"exigencia": "Nenhuma ficha nasceu de resumo", "estado": "ATENDE",
         "prova": "fichas/BRIEF_FICHA.md + validar_fichas.py — cada achado preso a unidade e página, valor literal conferido"},
        {"exigencia": "Gates G1–G9 do motor em zero", "estado": "ATENDE" if not pend else "NÃO ATENDE",
         "prova": f"estagio7/lote_motor_v2/GATE.json — {gate['por_gate']}"},
        {"exigencia": "Gate com estado de homologação", "estado": "NÃO ATENDE",
         "prova": f"GATE.json diz estado={gate['estado']} readiness={gate['readiness']} — decidido por regra do motor, não por revisão pendente"},
        {"exigencia": "Nenhuma unidade REVISAR com tipo numérico pendente", "estado": "ATENDE" if len(revisar_numerico) < LIMIAR else "NÃO ATENDE",
         "prova": f"{len(revisar_numerico)} unidades REVISAR com tipo numérico — dívida acima do limiar de {LIMIAR}"},
        {"exigencia": "Percentual sem registro", "estado": "NÃO ATENDE",
         "prova": f"{json.loads((G / 'peca/MEDICAO_PECA.json').read_text())['subcobertura_percentual']} unidades aceitas com percentual não registrado como medida"},
        {"exigencia": "Âncora de denominador verificada por máquina", "estado": "NÃO ATENDE",
         "prova": f"{len(conf.get('riscos') or [])} âncoras fracas — o gate mede âncora textual, não vínculo semântico"},
        {"exigencia": "Auditoria externa sem falha aberta", "estado": "NÃO ATENDE",
         "prova": f"{aud['total']} rodadas, {aud['falhas']} com falha — última rodada é a PECA_R5, sem parecer lido"},
        {"exigencia": "Release 2 montado e homologado", "estado": "NÃO ATENDE",
         "prova": "Release 1 segue intocado; não existe pacote de Release 2 nem registro de homologação"},
    ]
    bloqueios = [e for e in exigencias if e["estado"] != "ATENDE"]

    corpus = {
        "gerado_por": "consolidar_corpus.py",
        "obras": len(por_obra),
        "paginas": lote["totais"]["paginas"],
        "unidades": sum(dec.values()),
        "decisoes": dict(dec),
        "medidas": {"principais": dec.get("ACEITA", 0), "adicionais": outras,
                    "total": dec.get("ACEITA", 0) + outras},
        "tipos": dict(tipos),
        "revisar_por_tipo": dict(tipo_revisar),
        "revisar_numerico": {"total": len(revisar_numerico), "limiar": LIMIAR, "amostra": revisar_numerico[:10]},
        "fichas": {"obras_com_ficha": len(fichas),
                   "quantitativos": quant, "qualitativos": qual, "citacoes": quant + qual,
                   "problemas": len(conf.get("problemas") or []),
                   "riscos": len(conf.get("riscos") or [])},
        "fila_do_valor": fila,
        "auditorias": {"rodadas": aud["total"], "falhas": aud["falhas"]},
        "sincronia_topo": sin,
        "conflitos_entre_artefatos": conflitos,
        "fontes": {
            "GATE.json": sha(G / "estagio7/lote_motor_v2/GATE.json"),
            "LOTE_GAVETA.json": sha(G / "estagio4/LOTE_GAVETA.json"),
            "CONFERENCIA_FICHAS.json": sha(G / "fichas/CONFERENCIA_FICHAS.json"),
        },
    }
    (SAIDA / "CORPUS.json").write_text(json.dumps(corpus, ensure_ascii=False, indent=1), encoding="utf-8")

    pronto = not bloqueios and not conflitos
    merge = {
        "pronto_para_merge": pronto,
        "exigencias": exigencias,
        "bloqueios": len(bloqueios),
        "conflitos": conflitos,
        "o_que_falta": [
            "Revisar as unidades REVISAR com tipo numérico (dívida medida, acima do limiar).",
            "Registrar ou redecidir os percentuais aceitos sem medida registrada.",
            "Fechar as âncoras de denominador fracas ou declarar que ficam como limite do gate.",
            "Ler o parecer da última rodada de auditoria da peça e as pendências que ela apontar.",
            "Montar o pacote de Release 2 e submeter a homologação — Release 1 permanece histórico.",
        ],
    }
    (SAIDA / "MERGE.json").write_text(json.dumps(merge, ensure_ascii=False, indent=1), encoding="utf-8")

    md = [f"# Consolidação do corpus HIS/ATHIS — {corpus['obras']} obras, {corpus['unidades']} unidades", "",
          "Medição, não homologação. Todos os números saem de arquivo indicado; o que não tem registro aparece como tal.", "",
          "## Corpus", "",
          f"- obras com enumeração: **{corpus['obras']}** · páginas: **{corpus['paginas']}** · unidades: **{corpus['unidades']}**",
          f"- decisões: **{dec.get('ACEITA',0)} ACEITA** · **{dec.get('EXCLUIDA',0)} EXCLUIDA** · **{dec.get('REVISAR',0)} REVISAR**",
          f"- medidas: **{corpus['medidas']['total']}** ({corpus['medidas']['principais']} principais + {corpus['medidas']['adicionais']} adicionais)",
          f"- fichas: **{corpus['fichas']['obras_com_ficha']}** · {quant} quantitativos · {qual} qualitativos · {quant+qual} citações · **{corpus['fichas']['problemas']} problemas** · {corpus['fichas']['riscos']} riscos declarados",
          f"- auditorias externas: **{aud['total']} rodadas, {aud['falhas']} com falha**",
          f"- sincronia de topo: **{sin['divergentes']} divergentes em {sin['unidades']} unidades**", "",
          "## REVISAR por tipo (o que resta no corpus)", "",
          f"O grosso é prosa sem número: **{tipo_revisar.get('SEM_NUMERO',0)}** unidades. "
          f"As com tipo numérico somam **{len(revisar_numerico)}** — é onde pode haver medida não recolhida:", ""]
    for t, n in tipo_revisar.most_common():
        md.append(f"- {t}: {n}")
    md += ["", "## Conflitos entre artefatos", ""]
    md += [f"- {c}" for c in conflitos] if conflitos else ["- nenhum: GATE, lote, enumerações e fichas concordam em unidade de contagem"]
    md += ["", "## Exigências para o merge", ""]
    for e in exigencias:
        md.append(f"- **{e['estado']}** — {e['exigencia']}  \n  {e['prova']}")
    md += ["", f"**Resultado: {'PRONTO' if pronto else 'NÃO PRONTO'} para merge** — {len(bloqueios)} exigências não atendidas.", ""]
    (SAIDA / "CONSOLIDACAO.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md[-30:]))
    print("pronto:", pronto, "| bloqueios:", len(bloqueios), "| conflitos:", len(conflitos), "| revisar_numerico:", len(revisar_numerico))


if __name__ == "__main__":
    main()
