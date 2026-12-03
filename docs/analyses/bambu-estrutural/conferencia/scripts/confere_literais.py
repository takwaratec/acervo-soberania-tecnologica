# -*- coding: utf-8 -*-
"""Confere fichas do lote 2: literalidade contra o texto extraído, respeitando faixas de página.

Testa cada citação entre aspas contra TODAS as páginas da faixa citada
(aceita 'p. 31', 'p. 31-32', 'p. 31–32', 'PDF p. 27; fólio 14').
Critério: >=85% dos tokens da citação aparecem EM ORDEM na página (ou no conjunto da faixa).

Uso: python3.13 confere_literais.py [slug ...]
"""
import re, sys, json, pathlib, unicodedata

BASE = pathlib.Path("/tmp/teco-bambu-estrutural-r1/LOTE2")
FICHAS = BASE / "FICHAS"

FONTE = {
    "hidalgo-lopez-1981-construccion-bambu": "1981-colombia-construccion-con-bambu-hidalgo-lopez",
    "botero-2006-manual-industrializacao-bambu": "2004-botero-manual-bambu-indus",
    "montoya-2006-secagem-guadua-tropical": "t02-e07-montoya-2006-secagem-guadua",
    "nec-2016-estruturas-guadua-equador": "equador-nec-se-guadua-2017",
    "inbar-2025-manual-projeto-iso-22156": "manual-for-the-design-of-bamboo-structures-to-iso22156",
    "kaminski-2016-durabilidade-preservacao-bambu": "kaminski-2016-structural-use-of-bamboo-part2-durability",
    "ghavami-2003-propriedades-mecanicas-colmos": "2003-propriedades-bambu-khosrow-ghavami",
    "moreira-2018-resistencia-mecanica-bambus": "2017-resistencia-mecanica-dos-bambus-com-suma-rio",
    "rincon-2025-caracterizacao-mecanica-guadua-villavicencio": "comparative-mechanical-characterization-of-guadua-angusti-2025-advance",
    "sanchez-vivas-2019-propriedades-mecanicas-bambu-sintese": "sanchez-vivas-mechanical-properties-of-bamboo",
    "lao-2021-conexoes-estruturas-bambu": "2021-connections-for-bamboo-structures",
    "bambus-2002-conexoes-bambu": "2002-bamboo-connections",
    "iso-22156-2022-capacidade-ligacoes": "bamboo-joint-capacity-determined-by-iso-22156-comple-2022-advances-in-",
    "inbar-2001-totem-preservacao-seiva": "inbar-bamboo-treatment",
    "longuinho-2006-estudo-propriedades-mecanicas-bambu": "2020-estudo-das-propriedades-meca-nicas-do-bambu1",
    "br-102018015711-vigas-bambucreto": "2020-vigas-bambucreto",
}

# citação + localizador: aceita "..." (p. N), (p. N-M), (PDF p. N; fólio M)
CIT = re.compile(
    r'["“]([^"“”]{30,600}?)["”]\s*'
    r'\((?:(?:PDF|p\.)\s*)*p?\.?\s*(\d+)(?:\s*[-–]\s*(\d+))?[^)]*\)'
)


def paginas(arq):
    partes = re.split(r"=== p\. (\d+) ===", arq)
    return {int(partes[i]): partes[i + 1] for i in range(1, len(partes) - 1, 2)}


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("-\n", "").replace("\n", " ")
    return re.sub(r"\s+", " ", s).lower().strip()


def cobre(cita, alvo):
    toks = [w for w in norm(cita).split() if len(w) > 2]
    if not toks:
        return None
    pos = achou = 0
    for w in toks:
        k = alvo.find(w, pos)
        if k >= 0:
            achou += 1
            pos = k + len(w)
    return achou / len(toks)


def main():
    alvos = sys.argv[1:] or [s for s in FONTE if (FICHAS / f"{s}.md").exists()]
    rel = []
    for slug in alvos:
        f = FICHAS / f"{slug}.md"
        if not f.exists():
            continue
        corpo = f.read_text(encoding="utf-8")
        pg = paginas((BASE / f"{FONTE[slug]}.txt").read_text(encoding="utf-8", errors="ignore"))
        ok, falha, exemplos = 0, 0, []
        for cita, a, b in CIT.findall(corpo):
            a = int(a)
            b = int(b) if b else a
            if b < a:
                a, b = b, a
            faixa = list(range(a, min(b, a + 8) + 1))
            textos = [norm(pg[p]) for p in faixa if p in pg]
            if not textos:
                falha += 1
                exemplos.append((f"p.{a}-{b}", "página fora do documento", cita[:80]))
                continue
            # testa a união da faixa e cada página isolada
            melhor = max([cobre(cita, "\u0001".join(textos)) or 0] +
                         [cobre(cita, t) or 0 for t in textos])
            if melhor >= 0.85:
                ok += 1
            else:
                falha += 1
                if len(exemplos) < 3:
                    exemplos.append((f"p.{a}-{b}", round(melhor, 2), cita[:80]))
        rel.append({"ficha": slug, "ok": ok, "falha": falha, "exemplos": exemplos})
        print(f"{slug:54s} {ok:3d} ok / {falha:2d} falha")
        for e in exemplos:
            print("     ", e)

    t_ok = sum(r["ok"] for r in rel)
    t_f = sum(r["falha"] for r in rel)
    print(f"\nTOTAL: {t_ok} conferem / {t_f} falham | taxa {100*t_ok/max(t_ok+t_f,1):.1f}%")
    json.dump(rel, open(BASE / "_conferencia_literais.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
