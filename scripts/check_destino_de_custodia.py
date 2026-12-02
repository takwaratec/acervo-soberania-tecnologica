#!/usr/bin/env python3
"""Gate de custódia — recusa publicação de binário fora do destino canônico (A11).

A11.1 define o destino único. Este gate lê documentos do repositório e procura **referências de custódia**
(`remoto:caminho`) que não sejam o destino canônico.

Modo de uso principal (PR de frente):

    python3 scripts/check_destino_de_custodia.py --base origin/main

Ele mede só o que o diff ADICIONA: linha antiga que cita remoto aposentado é registro histórico e não se
reescreve (A11.6) — o que não pode é documento NOVO mandar executores publicarem no lugar errado.

Referência a remoto aposentado é classificada:

    FAIL         documento em fluxo operacional (pacote, relatório, script, brief) apontando para fora
    HISTORICO    texto que declara a mudança (contém "origem histórica", "superado", "migrado")
    NAO_MEDIDO   arquivo ilegível

Exit: 0 = nenhum FAIL · 1 = FAIL medido · 2 = não foi possível medir.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys

CANONICO = "gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4"
# Remotos que já foram destino e hoje são origem histórica (A11.1) ou fora do circuito (A11.2).
APOSENTADOS = (
    "gdrive-custodia:",
    "gdrive-pessoal-ro:",
)
FORA_DO_CIRCUITO = (
    # conta da PJ — A11.2
    "takwaratec@gmail.com",
)
# Fixture de teste do próprio gate cita o remoto aposentado de propósito. Isentar o arquivo do gate é
# aceitável porque ele não instrui executor algum; isentar o repo inteiro por causa dele não seria.
ARQUIVOS_ISENTOS = (
    "tests/test_check_destino_de_custodia.py",
    "tests/test_check_remocao_bloqueada.py",
    "scripts/check_destino_de_custodia.py",
)
# Marcadores que fazem a menção ser histórica, não instrução.
MARCADORES_HISTORICO = (
    "origem histórica",
    "origem historica",
    "superado",
    "migrado",
    "aposentado",
    "não é destino",
    "nao e destino",
    "deixa de receber",
)
REMOTO = re.compile(r"\b(gdrive-[a-z0-9-]+:[^\s`'\")\]|]*)")


def _diff_adicionado(base: str, repo: str) -> dict[str, list[str]]:
    """Linhas ADICIONADAS por arquivo entre a base e o worktree atual."""
    p = subprocess.run(
        ["git", "-C", repo, "diff", "--unified=0", base],
        capture_output=True, text=True,
    )
    if p.returncode != 0:
        raise RuntimeError(f"git diff falhou: {p.stderr.strip()[:200]}")
    arqs: dict[str, list[str]] = {}
    atual = None
    for linha in p.stdout.splitlines():
        if linha.startswith("+++ b/"):
            atual = linha[6:]
            arqs.setdefault(atual, [])
        elif linha.startswith("+") and not linha.startswith("+++") and atual:
            arqs[atual].append(linha[1:])
    return arqs


def classificar(arquivo: str, linha: str) -> str:
    baixa = linha.lower()
    if any(m in baixa for m in MARCADORES_HISTORICO):
        return "HISTORICO"
    for r in APOSENTADOS:
        if r in linha:
            return "FAIL"
    for conta in FORA_DO_CIRCUITO:
        if conta in baixa:
            return "FAIL"
    return "OK"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Recusa custódia publicada fora do destino canônico (A11).")
    ap.add_argument("--base", required=True, help="committish de base (ex.: origin/main)")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    try:
        arqs = _diff_adicionado(a.base, a.repo)
    except Exception as e:
        print(f"NAO_MEDIDO: {e}")
        return 2

    total = dentro = fora = historico = 0
    achados = []
    for arquivo, linhas in sorted(arqs.items()):
        if any(arquivo.endswith(a) for a in ARQUIVOS_ISENTOS):
            continue
        for linha in linhas:
            m = REMOTO.search(linha)
            ref = m.group(1) if m else ""
            if not ref and not any(c in linha.lower() for c in FORA_DO_CIRCUITO):
                continue
            total += 1
            cls = classificar(arquivo, linha)
            if cls == "OK" and ref.startswith(CANONICO):
                dentro += 1
            elif cls == "HISTORICO":
                historico += 1
            elif cls == "OK" and not ref:
                dentro += 1
            else:
                fora += 1
                achados.append({"arquivo": arquivo, "ref": ref, "linha": linha.strip()[:160]})

    r = {
        "veredito": "FAIL" if fora else "PASS",
        "canonico": CANONICO,
        "base": a.base,
        "referencias_de_custodia_no_diff": total,
        "dentro": dentro,
        "historico": historico,
        "fora": fora,
        "achados": achados,
        "regra": "A11.1 destino único · A11.6 histórico não se reescreve",
    }
    if a.json:
        import json as _j
        print(_j.dumps(r, ensure_ascii=False, indent=1))
    else:
        print(f"BASE={a.base} CANONICO={CANONICO}")
        print(f"REFERENCIAS_NO_DIFF={total} DENTRO={dentro} HISTORICO={historico} FORA={fora}")
        for x in achados:
            print(f"  FORA  {x['arquivo']}: {x['ref'] or '(conta da PJ)'} :: {x['linha'][:100]}")
        print(f"VEREDITO={r['veredito']}")
    return 0 if not fora else 1


if __name__ == "__main__":
    sys.exit(main())
