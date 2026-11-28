#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Constrói o registro das rodadas de auditoria a partir dos transcripts, com a descrição do que cada uma derrubou.

O veredito e a contagem de achados saem do transcript (leitura por programa). A descrição do defeito é editorial,
mas o veredito não é: se o transcript não tiver veredito, o registro falha em vez de inventar.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

PIPE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/pipeline")
SAIDA = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras/REGISTRO_AUDITORIAS.json")

DERRUBOU = {
    1: ("cinco achados: medida física declarada como não-medida; percentual tipado como contagem; base inventada "
        "numa ficha; duas autorias sem nome próprio; relatório em caminho inexistente"),
    2: ("cinco achados: a correção de percentual não chegou ao lote; percentual com base escrita excluído; hectares "
        "e reais rotulados como contagem; ano citado que a página não tem; totais de relatório errados por uma unidade"),
    3: ("três achados: expressão de classificação sem fronteira de palavra (moradias continha dia) inflou 55 "
        "contagens; campos de topo congelados contradiziam a tipagem; segunda medida da unidade desaparecia"),
    4: ("três achados: unidades aceitas sem dizer qual número era a medida; cobertura incompleta de unidades com "
        "várias medidas; literais de base que não eram eco do PDF"),
    5: ("seis achados na peça: 4.222 contava unidades e não medidas; amostra com percentual que o lote excluía; "
        "aba de auditoria suavizada; estado do gate apresentado como 'em revisão declarada'; 47 obras não "
        "identificadas; promessa de proveniência ampla demais e número fixado no gerador"),
    6: ("três achados na peça: medida secundária perdida ao retipar a unidade; cópia do lote no pacote divergindo "
        "do lote ativo; número publicado sem registro que o recontasse"),
    7: ("dois achados de verificação: o auditor não alcançou a peça, a medição e a cópia do lote; e a contagem de "
        "campos sincronizados não tinha registro por campo"),
    8: ("três achados: histórico de auditoria desatualizado (peça falava em quatro rodadas com oito ocorridas); "
        "diferença de um entre anotações com valor e unidades aceitas; métricas de extração e quarentena sem "
        "registro no pacote"),
}


def veredito(texto):
    achados = re.findall(r"VEREDITO:\s*\**\s*(PASS_WITH_FINDINGS|PASS|FAIL)", texto)
    novos = re.findall(r"NOVOS:\s*\**\s*(\d+)", texto)
    if not achados:
        raise SystemExit("transcript sem veredito: não se inventa veredito")
    return achados[-1], (int(novos[-1]) if novos else None)


def main():
    rodadas = []
    for i in range(1, 5):
        f = PIPE / f"TRANSCRIPT_TECO_FICHAS_R{i}.log"
        v, n = veredito(f.read_text(encoding="utf-8", errors="ignore"))
        rodadas.append({"rodada": i, "objeto": "corpus", "veredito": v, "achados_numerados": n,
                        "transcript": f.name, "derrubou": DERRUBOU[i]})
    for i in range(1, 5):
        f = PIPE / f"TRANSCRIPT_TECO_PECA_R{i}.log"
        v, n = veredito(f.read_text(encoding="utf-8", errors="ignore"))
        rodadas.append({"rodada": i + 4, "objeto": "peça publicada", "veredito": v, "achados_numerados": n,
                        "transcript": f.name, "derrubou": DERRUBOU[i + 4]})
    reg = {"rodadas": rodadas, "total": len(rodadas),
           "falhas": sum(1 for r in rodadas if r["veredito"] == "FAIL"),
           "fonte": "transcripts de auditoria; veredito e contagem lidos por programa"}
    SAIDA.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"rodadas: {reg['total']} | FAIL: {reg['falhas']} | objetos: corpus 4, peça 4")


if __name__ == "__main__":
    main()
