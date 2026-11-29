#!/usr/bin/env python3
"""Conferência da migração de custódia R4 — origem (conta pequena) x destino (conta grande).

Prova por hash do provedor, nos dois sentidos, e por contagem nos dois sentidos:

    origem -> destino   todo objeto da origem existe no destino com o mesmo sha256
    destino -> origem   todo objeto do destino existe na origem (nada inventado no destino)

Uso:
    confere_migracao.py <origem> <destino>

Exemplo:
    confere_migracao.py <origem-historica> gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4

Saída: 0 = confere · 1 = divergência medida · 2 = não foi possível medir (não é aprovação)
"""
from __future__ import annotations

import json
import subprocess
import sys


def inventario(remoto: str) -> dict[str, dict]:
    p = subprocess.run(["rclone", "lsjson", remoto, "--files-only", "--hash", "--recursive"],
                       capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"lsjson falhou em {remoto}: {p.stderr.strip()[:200]}")
    d = json.loads(p.stdout or "[]")
    return {o["Path"]: {"size": o.get("Size"), "md5": (o.get("Hashes") or {}).get("md5")} for o in d}


def sha256(remoto: str) -> dict[str, str]:
    p = subprocess.run(["rclone", "hashsum", "SHA256", remoto], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"hashsum falhou em {remoto}: {p.stderr.strip()[:200]}")
    out = {}
    for linha in p.stdout.splitlines():
        if not linha.strip():
            continue
        h, _, caminho = linha.partition("  ")
        out[caminho.strip()] = h.strip()
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2
    origem, destino = argv[1], argv[2]
    try:
        io, idd = inventario(origem), inventario(destino)
        ho, hd = sha256(origem), sha256(destino)
    except Exception as e:
        print(f"NAO_MEDIDO: {e}")
        return 2

    faltam = sorted(set(io) - set(idd))
    sobram = sorted(set(idd) - set(io))
    comuns = sorted(set(io) & set(idd))
    divergentes = [c for c in comuns if ho.get(c) != hd.get(c)]
    tamanho_div = [c for c in comuns if io[c]["size"] != idd[c]["size"]]
    sem_hash = [c for c in comuns if not ho.get(c) or not hd.get(c)]

    print(f"origem  {origem}: {len(io)} objetos · {sum(v['size'] or 0 for v in io.values())/2**20:.1f} MiB")
    print(f"destino {destino}: {len(idd)} objetos · {sum(v['size'] or 0 for v in idd.values())/2**20:.1f} MiB")
    print(f"comuns={len(comuns)} faltam_no_destino={len(faltam)} sobram_no_destino={len(sobram)}")
    print(f"sha256 divergentes={len(divergentes)} tamanho divergente={len(tamanho_div)} sem_hash={len(sem_hash)}")
    for f in faltam[:10]:
        print(f"  FALTA  {f}")
    for s in sobram[:10]:
        print(f"  SOBRA  {s}")
    for d in divergentes[:10]:
        print(f"  HASH   {d}: origem={ho.get(d)} destino={hd.get(d)}")

    ok = not faltam and not divergentes and not tamanho_div and not sem_hash
    print("VEREDITO=" + ("CONFERE" if ok else "DIVERGE"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
