# -*- coding: utf-8 -*-
"""Confere fichas de Ghavami: literais contra o PDF integral (não contra o .txt).

Abre o PDF com fitz, extrai página a página e testa cada citação entre aspas
contra todas as páginas da faixa citada. Critério: >=85% dos tokens em ordem.
"""
import re, sys, json, pathlib, unicodedata, subprocess

BASE = pathlib.Path("/tmp/wtcobre/docs/analyses/bambu-estrutural")
PRIV = pathlib.Path("/Users/fabiotakwara/Documents/GitHub/acervo-soberania-tecnologica/_privado/fontes-academicas/puc-rio-orientados-ghavami-20261202")

PDFS = {
    "sanchez-cruz-2002-phyllostachys-aurea-flambagem": PRIV/"integral/sanchez-cruz-2002-phyllostachys-aurea-flambagem.pdf",
    "krause-2009-elementos-bambu-trelicas-espaciais": PRIV/"integral/krause-2009-elementos-bambu-trelicas-espaciais.pdf",
    "rosa-2005-propriedades-dinamicas-bambus": PRIV/"integral/rosa-2005-propriedades-dinamicas-bambus.pdf",
    "nunes-2011-bamboo-high-tech-concrete-reinforcement": PRIV/"integral/nunes-2011-bamboo-high-tech-concrete-reinforcement.pdf",
    "rusinque-2009-tenacidade-modo-i-ii": PRIV/"integral/rusinque-2009-tenacidade-modo-i-ii.pdf",
    "kravtsova-2011-torcao-flexao-moso": PRIV/"integral/kravtsova-2011-torcao-flexao-moso.pdf",
    "rodrigues-2004-cinza-casca-arroz-polpa-bambu": PRIV/"integral/rodrigues-2004-cinza-casca-arroz-polpa-bambu.pdf",
    "azadeh-2018-calor-propriedades-dendrocalamus": PRIV/"original/azadeh-2018-calor-propriedades-dendrocalamus.pdf",
    "krause-2015-micromecanica-laminas-dendrocalamus": PRIV/"original/krause-2015-micromecanica-laminas-dendrocalamus.pdf",
    "navarro-2011-bambu-reforco-concreto": PRIV/"integral/nunes-2011-bamboo-high-tech-concrete-reinforcement.pdf",
}

ADENDOS = {
    "conferencia/ADENDO_TAIL_navarro-2011.md": PRIV/"integral/nunes-2011-bamboo-high-tech-concrete-reinforcement.pdf",
    "conferencia/ADENDO_TAIL_rodrigues-2004.md": PRIV/"integral/rodrigues-2004-cinza-casca-arroz-polpa-bambu.pdf",
    "conferencia/ADENDO_TAIL_krause-2009.md": PRIV/"integral/krause-2009-elementos-bambu-trelicas-espaciais.pdf",
    "conferencia/ADENDO_TAIL_kravtsova-2011.md": PRIV/"integral/kravtsova-2011-torcao-flexao-moso.pdf",
    "conferencia/ADENDO_TAIL_rusinque-2009.md": PRIV/"integral/rusinque-2009-tenacidade-modo-i-ii.pdf",
    "conferencia/ADENDO_TAIL_rosa-2005.md": PRIV/"integral/rosa-2005-propriedades-dinamicas-bambus.pdf",
}

CIT = re.compile(r'["“]([^"“”]{25,600}?)["”]\s*(?:literal:\s*)?\((?:PDF\s*)?pp?\.?\s*(\d+)(?:\s*[-–]\s*(\d+))?[^)]{0,30}\)')


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).lower().strip()


def paginas_pdf(path):
    code = (
        "import fitz,json,sys,re\n"
        f"d=fitz.open({str(path)!r})\n"
        "out=[re.sub(r'\\s+',' ',p.get_text()) for p in d]\n"
        "print(json.dumps(out))\n"
    )
    r = subprocess.run(["python3.13", "-c", code], capture_output=True, text=True)
    return json.loads(r.stdout)


def cobre(cita, alvo):
    toks = [w for w in norm(cita).split() if len(w) > 2]
    if not toks:
        return None
    pos = ach = 0
    for w in toks:
        k = alvo.find(w, pos)
        if k >= 0:
            ach += 1
            pos = k + len(w)
    return ach / len(toks)


def main():
    rel = []
    if PDFS:
        cache = {}
        for slug, pdf in PDFS.items():
            f = BASE / f"{slug}.md"
            if not f.exists():
                print(f"{slug:52s} FICHA AUSENTE")
                continue
            corpo = f.read_text(encoding="utf-8")
            if slug not in cache:
                cache[slug] = [norm(x) for x in paginas_pdf(pdf)]
            pgs = cache[slug]
            ok = fal = 0
            ex = []
            for cita, a, b in CIT.findall(corpo):
                a = int(a); b = int(b) if b else a
                if b < a: a, b = b, a
                faixa = [pgs[i-1] for i in range(a, min(b, len(pgs)) + 1) if 1 <= i <= len(pgs)]
                if not faixa:
                    fal += 1; ex.append((f"p.{a}", "página fora do PDF", cita[:70])); continue
                melhor = max([cobre(cita, " \u0001 ".join(faixa)) or 0] + [cobre(cita, t) or 0 for t in faixa])
                if melhor >= 0.85: ok += 1
                else:
                    fal += 1
                    if len(ex) < 3: ex.append((f"p.{a}", round(melhor, 2), cita[:70]))
            rel.append({"ficha": slug, "paginas_pdf": len(pgs), "ok": ok, "falha": fal, "exemplos": ex})
            print(f"{slug:52s} {len(pgs):3d}p  {ok:3d} ok / {fal:2d} falha")
            for e in ex: print("      ", e)
    for nome, pdf in ADENDOS.items():
        f = BASE.parent / nome if (BASE.parent / nome).exists() else BASE / nome
        if not f.exists():
            print(f"{nome:52s} ADENDO AUSENTE"); continue
        corpo = f.read_text(encoding="utf-8")
        pgs = [norm(x) for x in paginas_pdf(pdf)]
        ok = fal = 0
        for cita, a, b in CIT.findall(corpo):
            a = int(a); b = int(b) if b else a
            faixa = " \u0001 ".join(pgs[max(0, a-1):b])
            m = cobre(cita, faixa) or 0
            if m >= 0.85: ok += 1
            else: fal += 1
        rel.append({"ficha": nome, "paginas_pdf": len(pgs), "ok": ok, "falha": fal, "exemplos": []})
        print(f"{nome:52s} {len(pgs):3d}p  {ok:3d} ok / {fal:2d} falha")

    t_ok = sum(r["ok"] for r in rel); t_f = sum(r["falha"] for r in rel)
    print(f"\nTOTAL: {t_ok} conferem / {t_f} falham | taxa {100*t_ok/max(t_ok+t_f,1):.1f}%")
    json.dump(rel, open(BASE.parent/"bambu-estrutural/conferencia/CONFERENCIA_LITERAIS_GHAVAMI.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
