"""Portão de custódia e citação: sem binário provado e sem página de original, não se cita.

Mede a peça contra CUSTODIA_E_CITACAO_EIXO.json e reprova quando:

  1. a peça cita obra em regime SEM_BINARIO, SCAN_SEM_TEXTO ou PAGINACAO_DIVERGENTE;
  2. a citação de obra em PAGINA_DE_ORIGINAL não usa p. N (a regra é página de original);
  3. a citação de obra em LINHA_DE_EXTRATO não usa l. N (a exceção tem forma própria);
  4. o localizador declarado não foi provado na página impressa — compara contra
     PROVA_CITACOES.json, que é a evidência por token;
  5. contagem declarada no front matter diverge do medido.

Uso: python3 portao_custodia_e_citacao.py <peca.md> [--registro <saida.json>]
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CUST = json.load(open(AQUI / "CUSTODIA_E_CITACAO_EIXO.json", encoding="utf-8"))
REGIME = {o["obra"]: o["regime"] for o in CUST["obras"]}
PROVA_PATH = AQUI / "PROVA_CITACOES.json"
PROVA = json.load(open(PROVA_PATH, encoding="utf-8")) if PROVA_PATH.exists() else []
PROVADAS = {(p["obra"], str(p["token"]), p["pagina_declarada"]) for p in PROVA
            if p.get("estado") == "PROVADO"}

TXT = Path(sys.argv[1])
txt = TXT.read_text(encoding="utf-8")
fm_raw, corpo = txt.split("---\n", 2)[1], txt.split("---\n", 2)[2]
fm: dict[str, str] = {}
for linha in fm_raw.splitlines():
    if ":" in linha and not linha.startswith(" "):
        k, v = linha.split(":", 1)
        fm[k.strip()] = v.strip().strip('"')

CIT = re.compile(
    r"\((?P<autor>[A-ZÉÁÍÓÚÂÊÔÃÕÇ][\w\.\s e&]{2,28}?)\s+(?P<ano>\d{4}),\s*"
    r"(?P<loc>(?:p\.|l\.)\s*\d+(?:\s*[–-]\s*\d+)?(?:\s*,\s*(?:p\.|l\.)\s*\d+)?)\)")

falhas: list[str] = []
citadas: set[str] = set()
n_p = n_l = 0

for m in CIT.finditer(corpo):
    autor, ano, loc = m.group("autor").strip(), m.group("ano"), m.group("loc")
    obra = next((o for o in REGIME if o.startswith(autor) and ano in o), None)
    if obra is None:
        falhas.append(f"citação de obra fora do registro: {autor} {ano}")
        continue
    citadas.add(obra)
    reg = REGIME[obra]
    if reg in ("SEM_BINARIO", "SCAN_SEM_TEXTO", "PAGINACAO_DIVERGENTE"):
        falhas.append(f"{obra} citada, mas o regime é {reg}")
        continue
    if reg == "PAGINA_DE_ORIGINAL":
        if not loc.startswith("p."):
            falhas.append(f"{obra} é PAGINA_DE_ORIGINAL e a citação não usa p.: {loc}")
            continue
        n_p += 1
        for num in re.findall(r"\d+", loc):
            if str(autor) and (obra, str(int(num)), int(num)) in PROVADAS:
                continue
            if not any(p[0] == obra and p[2] == int(num) for p in PROVADAS):
                falhas.append(f"{obra} p. {num}: página não provada em PROVA_CITACOES.json")
    else:  # LINHA_DE_EXTRATO
        if not loc.startswith("l."):
            falhas.append(f"{obra} é LINHA_DE_EXTRATO e a citação não usa l.: {loc}")
            continue
        n_l += 1

# total de citações no corpo: medir e exigir (derivar, não repetir)
if fm.get("ancoras_no_texto", "").strip() != str(n_p + n_l):
    falhas.append(f"ancoras_no_texto={fm.get('ancoras_no_texto')} x medido={n_p + n_l}")

# divisão das citadas por regime: medir e exigir
por_regime: dict[str, set[str]] = {}
for m in CIT.finditer(corpo):
    autor, ano, loc = m.group("autor").strip(), m.group("ano"), m.group("loc")
    obra = next((o for o in REGIME if o.startswith(autor) and ano in o), None)
    if obra:
        por_regime.setdefault(REGIME[obra], set()).add(obra)

if fm.get("citadas_pagina_de_original", "").strip() != str(len(por_regime.get("PAGINA_DE_ORIGINAL", set()))):
    falhas.append(f"citadas_pagina_de_original={fm.get('citadas_pagina_de_original')} x medido="
                  f"{len(por_regime.get('PAGINA_DE_ORIGINAL', set()))}")
if fm.get("citadas_linha_de_extrato", "").strip() != str(len(por_regime.get("LINHA_DE_EXTRATO", set()))):
    falhas.append(f"citadas_linha_de_extrato={fm.get('citadas_linha_de_extrato')} x medido="
                  f"{len(por_regime.get('LINHA_DE_EXTRATO', set()))}")

# contagem declarada
medido_com_bin = sum(1 for r in REGIME.values()
                     if r in ("PAGINA_DE_ORIGINAL", "LINHA_DE_EXTRATO"))
for campo, esperado in [("obras_citadas", len(citadas)),
                        ("obras_sem_binario", sum(1 for r in REGIME.values() if r == "SEM_BINARIO")),
                        ("obras_scan_sem_texto", sum(1 for r in REGIME.values() if r == "SCAN_SEM_TEXTO"))]:
    if fm.get(campo, "").strip() != str(esperado):
        falhas.append(f"{campo}={fm.get(campo)} x medido={esperado}")

if "--registro" in sys.argv:
    destino = Path(sys.argv[sys.argv.index("--registro") + 1])
    destino.write_text(json.dumps({
        "schema": "TAKWARATEC/REGISTRO_CONFERENCIA/1",
        "documento": TXT.name,
        "sha256_documento": hashlib.sha256(TXT.read_bytes()).hexdigest(),
        "instrumento": "docs/analyses/soberania-social/portao_custodia_e_citacao.py",
        "fonte_de_custodia": "CUSTODIA_E_CITACAO_EIXO.json",
        "evidencia": "PROVA_CITACOES.json",
        "checagens": {
            "citacao_so_de_obra_citavel": {"falhas": sum(1 for f in falhas if "o regime é" in f)},
            "pagina_de_original_conferida": {"citacoes_p": n_p,
                                             "falhas": sum(1 for f in falhas if "não provada" in f)},
            "linha_de_extrato_declarada": {"citacoes_l": n_l},
            "obras_citadas": sorted(citadas),
        "citadas_por_regime": {k: sorted(v) for k, v in por_regime.items()},
        },
        "veredito": "PASS" if not falhas else "FALHA",
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"registro: {destino.name}")

print(f"obras citadas: {len(citadas)} · p.: {n_p} · l.: {n_l}")
if falhas:
    print(f"\nFALHAS ({len(falhas)}):")
    for f in falhas:
        print("  -", f)
    sys.exit(1)
print("\nPASS — toda obra citada é citável e toda página foi provada")
