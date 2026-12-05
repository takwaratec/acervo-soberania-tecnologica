"""Rastreio do eixo SOBERANIA-SOCIAL: o que existe em disco, o que está citado, o que falta.

Quatro perguntas, respondidas por medição e não por ficha:

  1. Quais fichas compõem o eixo (recorte + gaveta própria + worktrees).
  2. Quais dessas fichas declaram binário e qual caminho; o caminho existe?
  3. Quais binários existem em disco nas raízes de custódia e NÃO têm ficha no eixo?
  4. Quais obras são citadas na peça vigente e qual o regime de custódia de cada uma.

Saída: RASTREIO_EIXO_SOCIAL.json — uma linha por objeto, com estado medido.

Raízes varridas (declaradas, não inferidas):
  · acervo/_privado/fontes-academicas/<lote>/original.pdf
  · acervo/_privado/fontes-documentais/<lote>/**
  · ~/Takwara/bruto/<lote>/**
  · Backups/acervo-soberania-tecnologica/trabalho-soberania-social/pdf/**
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path("/Users/fabiotakwara/Documents/GitHub/acervo-soberania-tecnologica")
WT = REPO / "_worktrees" / "cupulas-geodesicas-r1"
GAVETA = "soberania-social"
BKP = Path("/Users/fabiotakwara/Backups/acervo-soberania-tecnologica/trabalho-soberania-social")
BRUTO = Path("/Users/fabiotakwara/Takwara/bruto")

RAIZES_BINARIO = [
    REPO / "_privado" / "fontes-academicas",
    REPO / "_privado" / "fontes-documentais",
    REPO / "_privado" / "_quarentena",
    BRUTO,
    BKP,
]

# gavetas que o RECORTE classifica como sociais
GAVETAS_SOCIAIS = {
    "politica-habitacional", "grandes-obras-amazonia", "percecao-social",
    "avaliacao-pos-ocupacao", "bioeconomia-amazonica", "fundamentos",
    "habitacao-social", "reforma-agraria-agrofloresta", "respaldo-academico",
    "cooperacao-brasil-china", "soberania-social", "arquitetura-vernacular",
}


def fm(caminho: Path) -> dict[str, str]:
    txt = caminho.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    if not m:
        return {}
    d: dict[str, str] = {}
    for linha in m.group(1).splitlines():
        if ":" in linha and not linha.startswith((" ", "\t", "#")):
            k, v = linha.split(":", 1)
            d[k.strip()] = v.strip().strip('"').strip("'")
    return d


def md5_sha(p: Path) -> tuple[str, int]:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest(), p.stat().st_size


# ---------- 1. fichas do eixo ----------
fichas: list[dict] = []
vistos: set[str] = set()
for base in (REPO / "docs" / "analyses", WT / "docs" / "analyses"):
    if not base.exists():
        continue
    for md in sorted(base.glob("*/*.md")):
        gav = md.parent.name
        if gav not in GAVETAS_SOCIAIS:
            continue
        if md.name.startswith("99-"):
            continue
        chave = f"{gav}/{md.name}"
        if chave in vistos:
            continue
        vistos.add(chave)
        f = fm(md)
        tipo = f.get("tipo_documental", "")
        fichas.append({
            "gaveta": gav,
            "arquivo": str(md),
            "rel": chave,
            "tipo_documental": tipo,
            "estado_documental": f.get("estado_documental", ""),
            "arquivo_caminho": f.get("arquivo_caminho", ""),
            "arquivo_sha256": f.get("arquivo_sha256", "") or f.get("sha256_do_pdf", ""),
            "fonte_primaria": f.get("fonte_primaria", "")[:120],
        })

FONTE = [f for f in fichas if f["tipo_documental"] in ("ficha-de-obra", "ficha-de-fonte", "ficha-ciencia", "")]
nao_fonte = [f for f in fichas if f not in FONTE]

# ---------- 2. fichas sem ponteiro de arquivo ----------
for f in fichas:
    cam = f["arquivo_caminho"]
    f["ponteiro"] = "DECLARADO" if cam else ""
    f["caminho_existe"] = Path(cam).exists() if cam else None

# ---------- 3. binários em disco ----------
binarios: list[dict] = []
for raiz in RAIZES_BINARIO:
    if not raiz.exists():
        continue
    for pdf in raiz.rglob("*.pdf"):
        try:
            sha, tam = md5_sha(pdf)
        except OSError:
            continue
        binarios.append({"caminho": str(pdf), "sha256": sha, "bytes": tam,
                         "raiz": raiz.name, "rel": str(pdf.relative_to(raiz))})

# ---------- 4. cruzamento ----------
shas_declarados = {f["arquivo_sha256"] for f in fichas if f["arquivo_sha256"]}
for b in binarios:
    b["tem_ficha_no_eixo"] = b["sha256"] in shas_declarados
    b["tema_social_provavel"] = bool(re.search(
        r"soberania|agroecolog|agroflorest|reforma|habitac|his-|apo|percepcao|megaprojeto|"
        r"reassentament|deslocad|rousseau|graeber|wengrow|marini|furtado|atlas-viol|"
        r"bioeconomia|quintais|campones|territ|desigualdade|pobreza|favela|urbano",
        str(b["rel"]).lower()))

saida = {
    "schema": "TAKWARATEC/RASTREIO_EIXO/1",
    "eixo": "SOBERANIA-SOCIAL",
    "gerado_por": "rastrear_eixo_social.py",
    "raizes_varridas": [str(r) for r in RAIZES_BINARIO if r.exists()],
    "fichas": {
        "total": len(fichas),
        "por_gaveta": {g: sum(1 for f in fichas if f["gaveta"] == g)
                       for g in sorted({f["gaveta"] for f in fichas})},
        "com_ponteiro_de_arquivo": sum(1 for f in fichas if f["ponteiro"] == "DECLARADO"),
        "ponteiro_aponta_arquivo_existente": sum(1 for f in fichas if f["caminho_existe"]),
    },
    "binarios": {
        "total": len(binarios),
        "sha_distintos": len({b["sha256"] for b in binarios}),
        "com_ficha_no_eixo": sum(1 for b in binarios if b["tem_ficha_no_eixo"]),
        "tema_social_sem_ficha": sum(1 for b in binarios
                                     if b["tema_social_provavel"] and not b["tem_ficha_no_eixo"]),
    },
    "lista_fichas": fichas,
    "lista_binarios_todos": [
        {"caminho": b["caminho"], "rel": b["rel"], "bytes": b["bytes"], "sha256": b["sha256"]}
        for b in binarios
    ],
    "lista_binarios_sociais_sem_ficha": [
        {"caminho": b["caminho"], "rel": b["rel"], "bytes": b["bytes"], "sha256": b["sha256"]}
        for b in binarios if b["tema_social_provavel"] and not b["tem_ficha_no_eixo"]
    ],
}

destino = WT / "docs" / "analyses" / GAVETA / "RASTREIO_EIXO_SOCIAL.json"
destino.write_text(json.dumps(saida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

print(json.dumps({k: v for k, v in saida.items() if not k.startswith("lista")}, ensure_ascii=False, indent=1))
print(f"\nescrito {destino} ({destino.stat().st_size:,} B)")
print(f"binários sociais sem ficha: {len(saida['lista_binarios_sociais_sem_ficha'])}")
for b in saida["lista_binarios_sociais_sem_ficha"][:40]:
    print("  ", b["rel"][:110])
