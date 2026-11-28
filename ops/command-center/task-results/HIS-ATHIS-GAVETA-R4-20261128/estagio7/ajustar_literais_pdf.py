import json, re
from pathlib import Path
import fitz

B = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
casos = [("campos-2023-assistencia-tecnica-rural", 53), ("santos-2014-assistencia-tecnica", 59),
         ("santos-2014-assistencia-tecnica", 18)]


def norm(s):
    return re.sub(r"\s+", "", s or "")


alterados = 0
for slug, _pag in casos:
    fp = B / f"fichas/{slug}.json"
    fd = json.loads(fp.read_text(encoding="utf-8"))
    lote = {u["unidade_id"]: u for u in
            json.loads((B / f"lote_motor_v2/enumeracao/{slug}.json").read_text(encoding="utf-8"))["unidades"]}
    doc = fitz.open(B / f"custodia/pdf/{slug}.pdf")
    mudou = False
    for campo in ("achados_quantitativos", "achados_qualitativos"):
        for a in fd.get(campo) or []:
            lit = a.get("denominador_literal")
            if not lit or not a.get("denominador"):
                continue
            pag = int(a.get("pagina") or 0)
            if pag < 1 or pag > doc.page_count:
                continue
            pdf = norm(doc[pag - 1].get_text("text"))
            if norm(lit) in pdf:
                continue
            txt = (lote.get(a["unidade_id"], {}).get("texto_fonte") or "")
            val = str(a.get("valor") or "")
            pos = norm(txt).find(norm(val))
            # janela de 160 caracteres em volta do valor, no texto do lote
            ini = max(0, txt.find(val) - 70)
            janela = txt[ini:ini + 160]
            melhor = ""
            for tam in range(len(janela), 25, -10):
                for desloc in range(0, max(1, len(janela) - tam), 10):
                    cand = janela[desloc:desloc + tam].strip()
                    if len(cand) > len(melhor) and norm(cand) in pdf and norm(cand) in norm(txt):
                        melhor = cand
                        break
                if melhor:
                    break
            if melhor:
                a["denominador_literal"] = melhor
                a["denominador_literal_ajustado"] = "recortado para existir literalmente também no PDF"
                alterados += 1
                mudou = True
                print(f"{slug} {a['unidade_id']}: literal ajustado -> {melhor[:70]!r}")
            else:
                print(f"{slug} {a['unidade_id']}: SEM recorte comum — literal removido, base fica declarada sem âncora")
                a.pop("denominador_literal", None)
                a["denominador_sem_ancora_no_pdf"] = True
                mudou = True
    doc.close()
    if mudou:
        fp.write_text(json.dumps(fd, ensure_ascii=False, indent=1), encoding="utf-8")
print("literais ajustados:", alterados)
