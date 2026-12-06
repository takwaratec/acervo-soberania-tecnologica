"""Conferencia do controle negativo: cada alegacao de CONTROLE_NEGATIVO.json traz
linha_citada e deve_achar=False. Este script mostra o texto real da linha e das 2 vizinhas."""
import json, re, unicodedata, sys
def n(s):
    s=unicodedata.normalize("NFKD",(s or "").lower()); s="".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+"," ",re.sub(r"[^a-z0-9 ]"," ",s)).strip()
ext=json.load(open("material/FURTADO-1959.json",encoding="utf-8"))["conteudo"]
d={b["linha"]:b for b in ext}
for cn in json.load(open("material/CONTROLE_NEGATIVO.json",encoding="utf-8")):
    L=cn["linha_citada"]
    print(f'[{cn["id"]}] alegacao: {cn["alegacao"]}')
    print(f'  deve_achar={cn["deve_achar"]} -> conferir que NAO esta em l.{L}')
    for l in range(L-1,L+3):
        b=d.get(l)
        if b: print(f'  l.{l} p.{b["pagina"]}: {b["texto"][:160]}')
    print()
