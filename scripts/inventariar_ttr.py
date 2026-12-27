#!/usr/bin/env python3
"""Inventário diferencial de ocorrências de TTR e estruturas metodológicas legadas.

Este é um inventário, não um gate: ele classifica ocorrências para revisão humana
sem substituir, reescrever ou homologar documentos.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

PATTERN = re.compile(r"TTR|Conex[aã]o\s+TTR|Cavichiolli|BardinAI", re.I)
ANALYSIS = re.compile(r"^docs/analyses/")
HTML = {".html", ".htm"}
TEXT = {".md", ".markdown", ".txt", ".json", ".yaml", ".yml", ".py", ".html", ".htm", ".js", ".css"}


def tracked_files(root: Path) -> list[Path]:
    out = subprocess.check_output(["git", "-C", str(root), "ls-files"], text=True)
    return [root / p for p in out.splitlines() if (root / p).suffix.lower() in TEXT]


def front_status(text: str) -> str | None:
    head = text[:4000]
    m = re.search(r"^estado_documental:\s*([^\s#]+)", head, re.M)
    return m.group(1) if m else None


def classify(path: str, line: str, status: str | None) -> list[str]:
    kinds: list[str] = []
    low = path.lower()
    if low.endswith(tuple(HTML)):
        kinds.append("derivado_html")
    if low in {"agents_local.md", "docs/metodologia.md", "governanca_documental.md", "readme.md"}:
        kinds.append("instrucao_metodologica")
    if "conex" in line.lower() and "ttr" in line.lower():
        kinds.append("correlacao_metodologica_legada")
    if ANALYSIS.search(path) and "ttr" in line.lower():
        kinds.append("ficha_ou_sintese_a_revisar")
    if any(x in low for x in ("histor", "memoria", "anais", "roteiro", "plano", "auditoria", "task-results")):
        kinds.append("referencia_historica_ou_registro")
    if status == "homologado-documentalmente":
        kinds.append("homologado_documentalmente")
    else:
        kinds.append("nao_homologado_ou_status_nao_declarado")
    if not kinds:
        kinds.append("outra_ocorrencia")
    return sorted(set(kinds))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--json", required=True)
    ap.add_argument("--markdown", required=True)
    args = ap.parse_args()
    root = Path(args.root).resolve()
    records = []
    for path in tracked_files(root):
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        rel = path.relative_to(root).as_posix()
        status = front_status(text)
        for number, line in enumerate(text.splitlines(), 1):
            if PATTERN.search(line):
                records.append({
                    "path": rel,
                    "line": number,
                    "status": status or "nao_declarado",
                    "kinds": classify(rel, line, status),
                    "excerpt": line.strip()[:300],
                })
    counts: dict[str, int] = {}
    for rec in records:
        for kind in rec["kinds"]:
            counts[kind] = counts.get(kind, 0) + 1
    payload = {
        "schema": "R4_INVENTARIO_TTR_1",
        "purpose": "inventario diferencial; nenhuma ocorrência foi substituída",
        "root": str(root),
        "total_ocorrencias": len(records),
        "arquivos_com_ocorrencia": len({r["path"] for r in records}),
        "contagens_por_classificacao": dict(sorted(counts.items())),
        "ocorrencias": records,
    }
    Path(args.json).write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Inventário diferencial de TTR",
        "",
        "Gerado por `scripts/inventariar_ttr.py`. Inventário, não gate; nenhuma ocorrência foi substituída.",
        "",
        f"- Ocorrências: **{len(records)}**",
        f"- Arquivos: **{len({r['path'] for r in records})}**",
        "",
        "## Classificações",
        "",
    ]
    for key, value in sorted(counts.items()):
        lines.append(f"- `{key}`: {value}")
    lines += ["", "## Ocorrências", "", "| Arquivo | Linha | Estado | Classificação | Trecho |", "|---|---:|---|---|---|"]
    for rec in records:
        excerpt = rec["excerpt"].replace("|", "\\|")
        lines.append(f"| `{rec['path']}` | {rec['line']} | `{rec['status']}` | {', '.join(f'`{k}`' for k in rec['kinds'])} | {excerpt} |")
    Path(args.markdown).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
