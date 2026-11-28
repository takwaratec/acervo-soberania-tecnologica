import json, re, unicodedata
from pathlib import Path
import fitz

B = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
PDF = B / "custodia" / "pdf"


def norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def capa(slug):
    p = PDF / f"{slug}.pdf"
    if not p.exists():
        return None
    d = fitz.open(p)
    txt = "\n".join(d[i].get_text("text") for i in range(min(2, d.page_count)))
    d.close()
    return re.sub(r"\s+", " ", txt)[:600]


saida = []
for f in sorted((B / "fichas").glob("*.json")):
    if f.name.startswith(("CONFERENCIA", "MANIFESTO", "_")):
        continue
    d = json.loads(f.read_text(encoding="utf-8"))
    slug = f.stem
    c = capa(slug)
    aut = str(d.get("autoria") or "")
    sobrenome = norm(slug.split("-")[0])
    achou = bool(c and sobrenome in norm(c))
    saida.append({"obra": slug, "autoria_ficha": aut[:120], "sobrenome_no_capa": achou,
                  "capa": (c or "")[:300]})
    print(f"{slug[:44]:46} capa_contem_sobrenome={achou}  ficha={aut[:60]}")

(B / "fichas" / "AUTORIA_CAPA.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
print("suspeitas:", sum(1 for x in saida if not x["sobrenome_no_capa"]))
