"""Reconstrói os extratos ancorados a partir dos blocos .txt de leitura.

O prune do diretório de rascunho apagou os JSON de extrato em 01/12 19:21. Os blocos
.txt que os originaram sobreviveram, e trazem a âncora inline — [p.N] nos volumes com
PDF, [l.N] nas obras de texto. Reconstruir daqui devolve EXATAMENTE as mesmas âncoras,
porque a âncora é lida do marcador, não recalculada.
"""
import json
import re
from pathlib import Path

W = Path("/Users/fabiotakwara/.hermes/cache/scratch/curadoria-obras")
OUT = Path("/Users/fabiotakwara/Backups/acervo-soberania-tecnologica/trabalho-soberania-social/extracao")
OUT.mkdir(parents=True, exist_ok=True)

RE_P = re.compile(r"^\[p\.(\d+)\]\s?(.*)$")
RE_L = re.compile(r"^\[l\.(\d+)\]\s?(.*)$")


def reconstruir(base: str) -> dict:
    arquivos = sorted(W.glob(f"{base}-bloco*.txt"))
    if not arquivos:
        return {}
    paginas: dict[int, list[str]] = {}
    linhas: dict[int, str] = {}
    modo = None
    for f in arquivos:
        for linha in f.read_text(encoding="utf-8").split("\n"):
            mp = RE_P.match(linha)
            if mp:
                modo = "pagina"
                paginas.setdefault(int(mp.group(1)), []).append(mp.group(2))
                continue
            ml = RE_L.match(linha)
            if ml:
                modo = "linha"
                linhas[int(ml.group(1))] = ml.group(2)
    if modo == "pagina":
        return {"ancoragem": "pdf_bloco",
                "conteudo": [{"pagina": p, "blocos": [{"texto": t} for t in ts]}
                             for p, ts in sorted(paginas.items())]}
    return {"ancoragem": "linha",
            "conteudo": [{"linha": n, "texto": t} for n, t in sorted(linhas.items())]}


ALVOS = {
    "IPEA-ATLAS-2024": ("IPEA-ATLAS-2024", {("p", 32): "instrumento conhecido de maior frequência",
                                            ("p", 86): "33.333,3"}),
    "IPEA-POLITICAS": ("IPEA-POLITICAS", {("p", 200): "dieta básica"}),
    "MARINI-1973": ("MARINI-1973", {("p", 26): "plano de la producción interna",
                                    ("p", 28): "expropiación de parte del trabajo necesario"}),
    "ROUSSEAU-1762": ("ROUSSEAU-1762", {("l", 174): "par-tout il est dans les fers",
                                        ("l", 356): "assez opulent"}),
    "ROUSSEAU-1755": ("ROUSSEAU-1755", {("l", 106): "Gardez-vous d'écouter cet imposteur"}),
}

for nome, (base, testes) in ALVOS.items():
    d = reconstruir(base)
    if not d:
        print(f"{nome}: SEM BLOCOS")
        continue
    p = OUT / f"{nome}.json"
    p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    if d["ancoragem"] == "pdf_bloco":
        mapa = {x["pagina"]: " ".join(b["texto"] for b in x["blocos"]) for x in d["conteudo"]}
    else:
        mapa = {x["linha"]: x["texto"] for x in d["conteudo"]}
    print(f"{nome}: {len(mapa)} âncoras · {p.stat().st_size:,} B")
    for (tipo, n), agulha in testes.items():
        ok = agulha in mapa.get(n, "")
        print(f"   {'ok ' if ok else 'XX '} {tipo}.{n} contém {agulha!r}")
