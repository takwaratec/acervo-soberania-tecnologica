#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Valida as fichas contra o lote do motor — o pai confere, não acredita no relato do filho.

Por ficha, verifica:
  1. JSON válido e campos obrigatórios presentes;
  2. `obra` bate com o nome do arquivo;
  3. **todo `unidade_id` existe no lote daquela obra** — citação órfã reprova;
  4. **página da citação igual à página da unidade** — trocar de página reprova;
  5. achado quantitativo só de unidade `ACEITA`, e `valor` presente no texto da unidade;
  6. `claims_que_nao_podem_ser_feitos` não vazio (toda obra tem limite).

Saída: `fichas/CONFERENCIA_FICHAS.json` e resumo no terminal.
"""
from __future__ import annotations
import json
from pathlib import Path
import re

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
ENQ = BASE / "lote_motor_v2" / "enumeracao"
FICHAS = BASE / "fichas"
STOP = {"de","da","do","das","dos","em","no","na","nos","nas","ao","aos","à","às","por","para","com",
        "que","e","o","a","os","as","um","uma","total","sobre","entre","pelo","pela"}
OBRIG = ["obra", "titulo", "autoria", "ano", "tipo", "tese", "objetivo", "metodo",
         "achados_quantitativos", "achados_qualitativos", "claims_que_nao_podem_ser_feitos", "pertinencia"]


def unidades_de(slug):
    p = ENQ / f"{slug}.json"
    if not p.exists():
        return None
    d = json.loads(p.read_text(encoding="utf-8"))
    return {u["unidade_id"]: u for u in d["unidades"]}


def main():
    indice = {p.stem: unidades_de(p.stem) for p in ENQ.glob("*.json") if p.name != "INDICE.json"}
    rel, problemas, riscos = [], [], []
    for f in sorted(FICHAS.glob("*.json")):
        AUX = {"AUTORIA_CAPA", "REVISAR_DENOMINADOR", "MANIFESTO_PARTES", "INDICE_REVISAO"}
        if f.name.startswith(("CONFERENCIA", "MANIFESTO", "_")) or f.stem in AUX:
            continue
        slug = f.stem
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception as e:
            problemas.append(f"{f.name}: JSON inválido ({e})")
            continue
        if not isinstance(d, dict):
            problemas.append(f"{f.name}: raiz do JSON não é objeto")
            continue
        falta = [c for c in OBRIG if c not in d]
        if falta:
            problemas.append(f"{f.name}: campos ausentes {falta}")
        if d.get("obra") != slug:
            problemas.append(f"{f.name}: campo obra = {d.get('obra')!r} não bate com o arquivo")
        unis = indice.get(slug)
        quant = d.get("achados_quantitativos") or []
        qual = d.get("achados_qualitativos") or []
        if not unis:
            problemas.append(f"{f.name}: obra sem lote no motor")
            continue
        for tipo, lista in (("quantitativo", quant), ("qualitativo", qual)):
            for i, a in enumerate(lista):
                uid = a.get("unidade_id")
                u = unis.get(uid)
                if not u:
                    problemas.append(f"{f.name}: achado {tipo} {i} cita {uid} inexistente no lote")
                    continue
                if str(a.get("pagina")) != str(u.get("pagina")):
                    problemas.append(f"{f.name}: achado {tipo} {i} página {a.get('pagina')} ≠ unidade p.{u.get('pagina')}")
                # ano citado na afirmação tem de estar no trecho citado (ou ser o ano da própria obra).
                # A auditoria pegou "em 2021" onde a unidade dizia "Na época": ano de memória, não de fonte.
                anos_claim = set(re.findall(r"\b(?:19|20)\d{2}\b", str(a.get("claim") or "")))
                for y in anos_claim:
                    if y not in (u.get("texto_fonte") or "") and str(d.get("ano")) != y:
                        problemas.append(f"{f.name}: achado {tipo} {i} cita ano {y} ausente do texto de {uid}")
                if tipo == "quantitativo":
                    if u.get("decisao") != "ACEITA":
                        problemas.append(f"{f.name}: achado quantitativo {i} em unidade {u.get('decisao')}")
                    val = str(a.get("valor") or "").strip()
                    if not val:
                        problemas.append(f"{f.name}: achado quantitativo {i} sem valor")
                    elif (val.replace(".", "").replace(",", ".").replace(" ", "")
                          not in (u.get("texto_fonte") or "").replace(".", "").replace(",", ".").replace(" ", "")):
                        problemas.append(f"{f.name}: valor {val!r} não aparece no texto de {uid}")
                    # denominador tem de vir com a frase exata do texto que o ancora. Julgar se a
                    # frase realmente declara a base é leitura (a auditoria pegou um caso assim);
                    # exigir a frase literal é o que a máquina pode provar.
                    if a.get("denominador"):
                        lit = str(a.get("denominador_literal") or "").strip()
                        if not lit:
                            problemas.append(f"{f.name}: denominador sem denominador_literal em {uid}")
                        elif re.sub(r"\s+", "", lit) not in re.sub(r"\s+", "", (u.get("texto_fonte") or "")):
                            problemas.append(f"{f.name}: denominador_literal não é trecho do texto de {uid}")
                        else:
                            # âncora existe, mas pode não dizer a base: o validador mede e declara o risco
                            den = str(a.get("denominador") or "").lower()
                            palavras = [w for w in re.findall(r"[A-Za-zÀ-ÿ]{5,}", den) if w not in STOP]
                            base_no_trecho = [w for w in palavras if w[:6] in lit.lower()]
                            if palavras and not base_no_trecho:
                                riscos.append(f"{f.name}: denominador {a.get('denominador')[:50]!r} sem eco na âncora de {uid}")
        if not (d.get("claims_que_nao_podem_ser_feitos") or []):
            problemas.append(f"{f.name}: claims_que_nao_podem_ser_feitos vazio")
        rel.append({"obra": slug, "quantitativos": len(quant), "qualitativos": len(qual),
                    "citacoes": len(quant) + len(qual)})

    cobertas = {r["obra"] for r in rel}
    faltando = sorted(set(indice) - cobertas)
    print(f"fichas válidas: {len(rel)} | obras sem ficha: {len(faltando)} | problemas: {len(problemas)}")
    for p in problemas[:15]:
        print("  !", p)
    print(f"riscos declarados (não bloqueiam): {len(riscos)}")
    print("achados:", sum(r['quantitativos'] for r in rel), "quantitativos,",
          sum(r['qualitativos'] for r in rel), "qualitativos,",
          sum(r['citacoes'] for r in rel), "citações")
    (FICHAS / "CONFERENCIA_FICHAS.json").write_text(json.dumps(
        {"fichas": rel, "problemas": problemas, "riscos": riscos, "sem_ficha": faltando}, ensure_ascii=False, indent=1),
        encoding="utf-8")


if __name__ == "__main__":
    main()
