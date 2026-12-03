#!/usr/bin/env python3
"""Gate único da governança — mede as quatro cópias e diz onde elas divergem.

O problema que este instrumento existe para resolver não é "falta de gate": é que a verdade da governança
mora em quatro lugares e nenhum deles sabe dos outros.

  1. registro de frentes   r4-claims:frentes_abertas/            (repo privado, branch)
  2. contratos / ledger    <lab>:ops/command-center/regency-r4/active-contracts/ACTIVE_CONTRACTS_R4.json
  3. espelho de frentes    acervo:governanca/frentes/            (cópia derivada de 1, com MANIFESTO.json)
  4. ponteiro de runtime   ~/.hermes/delivery-loop-v2/.../r4-active-regency.json  (fora do git)

Cada comparação é independente e o veredito é o pior deles. Divergir não é falha de ninguém: é o estado de
sincronia, medido. O que não se admite é declarar em dia o que não foi medido — daí `NAO_SEI`.

Uso:
    python3 scripts/gate_governanca_unico.py --lab ~/.hermes/cache/scratch/cron-main \
        --acervo . [--json]

Exit: 0 = tudo em dia · 1 = divergência medida · 2 = não foi possível medir (ausência de dado não é PASS).
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os
import subprocess
import sys

LEDGER = "ops/command-center/regency-r4/active-contracts/ACTIVE_CONTRACTS_R4.json"
REGISTRO_REF = "origin/r4-claims"
REGISTRO_DIR = "frentes_abertas"


def _git(repo: str, *args: str) -> bytes:
    p = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.decode()[:200])
    return p.stdout


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _json(b: bytes):
    return json.loads(b.decode("utf-8"))


def medir_registro(lab: str) -> dict:
    """Cópia 1: o registro vivo. É a autoridade de escopo."""
    try:
        nomes = _git(lab, "ls-tree", "--name-only", f"{REGISTRO_REF}:{REGISTRO_DIR}").decode().split()
        frentes = {}
        for n in nomes:
            if not n.endswith(".json"):
                continue
            b = _git(lab, "show", f"{REGISTRO_REF}:{REGISTRO_DIR}/{n}")
            d = _json(b)
            frentes[n[:-5]] = {
                "estado": d.get("estado"),
                "write_scope": d.get("write_scope") or [],
                "sha256": _sha(b),
            }
        tip = _git(lab, "rev-parse", REGISTRO_REF).decode().strip()
        return {"ok": True, "tip": tip, "frentes": frentes}
    except Exception as e:
        return {"ok": False, "erro": str(e)[:200]}


def medir_ledger(lab: str) -> dict:
    """Cópia 2: o ledger de contratos."""
    try:
        b = _git(lab, "show", f"origin/main:{LEDGER}")
        d = _json(b)
        contratos = d.get("CONTRACTS") or []
        sem_commit = [
            (c.get("contract_id") or c.get("id") or "?")
            for c in contratos
            if not c.get("contract_commit")
        ]
        return {
            "ok": True,
            "sha256": _sha(b),
            "bytes": len(b),
            "total": len(contratos),
            "counts": d.get("COUNTS", {}),
            "ids": [(c.get("contract_id") or c.get("id") or "") for c in contratos],
            "sem_contract_commit": sem_commit,
        }
    except Exception as e:
        return {"ok": False, "erro": str(e)[:200]}


def medir_espelho(acervo: str) -> dict:
    """Cópia 3: o espelho derivado, conferido contra o próprio manifesto."""
    try:
        d = os.path.join(acervo, "governanca", "frentes")
        man_path = os.path.join(d, "MANIFESTO.json")
        with open(man_path, encoding="utf-8") as f:
            man = json.load(f)
        divergentes = []
        for nome, meta in (man.get("arquivos") or {}).items():
            p = os.path.join(d, nome)
            if not os.path.isfile(p):
                divergentes.append({"arquivo": nome, "motivo": "ausente"})
                continue
            with open(p, "rb") as f:
                h = _sha(f.read())
            if h != meta.get("sha256"):
                divergentes.append({"arquivo": nome, "motivo": "sha256 divergente"})
        frentes = {}
        for p in glob.glob(os.path.join(d, "*.json")):
            if os.path.basename(p) == "MANIFESTO.json":
                continue
            with open(p, "rb") as f:
                b = f.read()
            try:
                doc = json.loads(b)
            except Exception as e:
                return {"ok": False, "erro": f"{os.path.basename(p)} ilegivel: {e}"}
            frentes[os.path.basename(p)[:-5]] = {"write_scope": doc.get("write_scope") or [], "sha256": _sha(b)}
        return {
            "ok": True,
            "origem_commit": man.get("origem_commit"),
            "divergentes_do_manifesto": divergentes,
            "frentes": frentes,
        }
    except Exception as e:
        return {"ok": False, "erro": str(e)[:200]}


def medir_ponteiro() -> dict:
    """Cópia 4: o ponteiro de runtime e a cópia de ledger que ele sela."""
    try:
        p = os.path.expanduser("~/.hermes/delivery-loop-v2/r3-runtime-r1/r4-active-regency.json")
        with open(p, "rb") as f:
            b = f.read()
        d = json.loads(b)
        led_path = d.get("ledger_registry") or ""
        copia_sha = None
        copia_total = None
        if led_path and os.path.isfile(led_path):
            with open(led_path, "rb") as f:
                lb = f.read()
            copia_sha = _sha(lb)
            copia_total = len(json.loads(lb).get("CONTRACTS") or [])
        return {
            "ok": True,
            "sha256": _sha(b),
            "governance_commit": d.get("governance_commit"),
            "ledger_registry_sha256": d.get("ledger_registry_sha256"),
            "ledger_registry": led_path,
            "copia_sha256": copia_sha,
            "copia_contratos": copia_total,
            "ledger_origem_path": d.get("ledger_origem_path"),
        }
    except Exception as e:
        return {"ok": False, "erro": str(e)[:200]}


def comparar(reg, led, esp, pon) -> list[dict]:
    """Cada divergência é um achado nomeado; ausência de dado é NAO_MEDIDO, nunca 'ok'."""
    achados = []
    for nome, parte in (("registro", reg), ("ledger", led), ("espelho", esp), ("ponteiro", pon)):
        if not parte.get("ok"):
            achados.append({
                "tipo": "NAO_MEDIDO", "copia": nome,
                "detalhe": parte.get("erro", "sem dado"),
            })

    # O espelho contra o PRÓPRIO manifesto não depende do registro vivo: ele se prova sozinho, e é a
    # única cópia que o CI alcança. Antes esta checagem morava dentro do `if reg.ok and esp.ok`, e como
    # `reg` nunca abre no CI (o repo de governança é privado), a divergência do espelho era calculada e
    # NUNCA reportada — o gate das cópias deixava passar a cópia que ele mesmo sabe medir.
    if esp.get("ok"):
        for d in esp.get("divergentes_do_manifesto", []):
            achados.append({"tipo": "MANIFESTO_DIVERGENTE", "copia": "espelho",
                            "detalhe": f"{d['arquivo']}: {d['motivo']}"})

    # 2 x 3: o espelho declara a origem do registro?
    if reg.get("ok") and esp.get("ok"):
        if esp.get("origem_commit") != reg.get("tip"):
            achados.append({
                "tipo": "ESPELHO_DEFASADO", "copia": "espelho",
                "detalhe": f"espelho declara {str(esp.get('origem_commit'))[:8]}, registro vivo em {reg['tip'][:8]}",
            })
        for frente, dado in esp.get("frentes", {}).items():
            vivo = reg.get("frentes", {}).get(frente)
            if vivo is None:
                achados.append({"tipo": "ESPELHO_FANTASMA", "copia": "espelho",
                                "detalhe": f"{frente} existe no espelho e não no registro"})
                continue
            if sorted(dado["write_scope"]) != sorted(vivo["write_scope"]):
                extra = [e for e in dado["write_scope"] if e not in vivo["write_scope"]]
                falta = [e for e in vivo["write_scope"] if e not in dado["write_scope"]]
                achados.append({
                    "tipo": "ESCOPO_DIVERGENTE", "copia": "espelho", "frente": frente,
                    "detalhe": f"espelho concede {len(extra)} caminho(s) que o registro não concede, "
                               f"e omite {len(falta)}; exemplo extra: {(extra or ['-'])[0]}",
                })
    # 4 x 2: o ponteiro sela o ledger publicado?
    if pon.get("ok") and led.get("ok"):
        if pon.get("copia_sha256") != led.get("sha256"):
            achados.append({
                "tipo": "PONTEIRO_DEFASADO", "copia": "ponteiro",
                "detalhe": f"ponteiro sela {str(pon.get('copia_sha256'))[:12]} "
                           f"({pon.get('copia_contratos')} contratos), ledger publicado {led['sha256'][:12]} "
                           f"({led['total']} contratos)",
            })

    # 2 interno: contrato sem contract_commit não se prova
    if led.get("ok") and led.get("sem_contract_commit"):
        achados.append({
            "tipo": "CONTRATO_SEM_COMMIT", "copia": "ledger",
            "detalhe": f"{len(led['sem_contract_commit'])} contrato(s) sem contract_commit: "
                       + ", ".join(led["sem_contract_commit"][:4]),
        })

    # 1 interno: frente sem estado declarado
    if reg.get("ok"):
        sem_estado = [f for f, d in reg["frentes"].items() if not d.get("estado")]
        if sem_estado:
            achados.append({"tipo": "FRENTE_SEM_ESTADO", "copia": "registro",
                            "detalhe": ", ".join(sem_estado)})
    return achados


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Mede as quatro cópias da governança e onde elas divergem.")
    ap.add_argument("--lab", required=True, help="clone do laboratório (tem origin/r4-claims)")
    ap.add_argument("--acervo", default=".", help="clone do acervo (tem governanca/frentes/)")
    ap.add_argument("--fora-do-alcance", action="append", default=[],
                    metavar="COPIA:MOTIVO",
                    help=("cópia que este ambiente NÃO consegue medir, com o motivo (repetível). "
                          "Cópia fora do alcance é nomeada no log; cópia que falhou sem declaração "
                          "continua NAO_SEI. As duas não são a mesma coisa."))
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    try:
        reg = medir_registro(os.path.expanduser(a.lab))
        led = medir_ledger(os.path.expanduser(a.lab))
        esp = medir_espelho(os.path.expanduser(a.acervo))
        pon = medir_ponteiro()
    except Exception as e:
        print(f"NAO_MEDIDO {e}")
        return 2

    achados = comparar(reg, led, esp, pon)
    medidos = sum(1 for p in (reg, led, esp, pon) if p.get("ok"))
    nao_medidos = len(achados) and sum(1 for x in achados if x["tipo"] == "NAO_MEDIDO")
    divergencias = [x for x in achados if x["tipo"] not in ("NAO_MEDIDO",)]

    # `NAO_MEDIDO` por INSTRUMENTO QUEBRADO e `NAO_MEDIDO` por AMBIENTE QUE NÃO ALCANÇA não são a
    # mesma coisa, e tratá-las igual produziu o defeito de 2026-12-02: o CI nunca alcança `gov-lab`,
    # o veredito era NAO_SEI e o passo saía VERDE por aviso. Agora a segunda exige declaração
    # explícita — nome da cópia e motivo — e o veredito diz o que foi medido e o que não foi.
    declarado = {}
    for item in a.fora_do_alcance:
        nome, _, motivo = item.partition(":")
        if not nome.strip() or not motivo.strip():
            print(f"NAO_MEDIDO --fora-do-alcance mal formado: {item!r} (esperado COPIA:MOTIVO)")
            return 2
        declarado[nome.strip()] = motivo.strip()

    sem_medida = [x for x in achados if x["tipo"] == "NAO_MEDIDO"]
    nao_declarado = [x for x in sem_medida if x["copia"] not in declarado]

    if not divergencias and not sem_medida:
        veredito = "EM_DIA"
    elif divergencias:
        veredito = "DIVERGENTE"
    elif nao_declarado:
        # Cópia que não foi medida e ninguém declarou por quê: é falha de instrumento, não de ambiente.
        veredito = "NAO_SEI"
    else:
        veredito = "MEDIDO_PARCIAL"

    r = {
        "veredito": veredito,
        "copias_medidas": medidos,
        "registro_tip": (reg.get("tip") or "")[:12],
        "ledger_total": led.get("total"),
        "ponteiro_contratos": pon.get("copia_contratos"),
        "achados": achados,
    }
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        print(f"COPIAS_MEDIDAS={medidos}/4 · registro={(reg.get('tip') or 'NAO_MEDIDO')[:8]} "
              f"· ledger={led.get('total')} contratos · ponteiro={pon.get('copia_contratos')} contratos")
        for x in achados:
            print(f"  {x['tipo']:22s} [{x['copia']:9s}] {x['detalhe']}")
        for nome, motivo in sorted(declarado.items()):
            marca = "não mediu" if any(x["copia"] == nome for x in sem_medida) else "medida"
            print(f"  FORA_DO_ALCANCE        [{nome:9s}] {motivo} ({marca} neste ambiente)")
        if veredito == "MEDIDO_PARCIAL":
            print(f"  AVISO: {len(sem_medida)} de 4 copias nao foram medidas por este ambiente "
                  f"({', '.join(sorted(x['copia'] for x in sem_medida))}). O veredito e PARCIAL, "
                  f"nao EM_DIA: elas continuam sem prova nesta execucao.")
        print(f"VEREDITO={veredito}")
    return 0 if veredito in ("EM_DIA", "MEDIDO_PARCIAL") else (2 if veredito == "NAO_SEI" else 1)


if __name__ == "__main__":
    sys.exit(main())
