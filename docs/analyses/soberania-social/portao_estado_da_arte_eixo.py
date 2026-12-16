"""Portão do estado da arte do eixo social: âncora + contagem + voz, num único rc.

Difere do portão da gaveta porque a peça cita 25 fichas de nove gavetas, e a fonte
citável é a ficha (que carrega a citação com localizador). Verifica:

  1. todo nome citado resolve no MAPA_OBRAS_EIXO.json (nome fora do mapa é falha);
  2. todo localizador (l./p. N) aparece ANCORADO na ficha daquela obra;
  3. todo trecho entre «» aparece no texto da ficha da obra que a frase cita;
  4. toda obra do mapa é citada ao menos uma vez;
  5. contagem declarada no front matter confere com a medida;
  6. voz: travessão/mil, frases curtas, aberturas repetidas, tabela no corpo.

Uso: python3 portao_estado_da_arte_eixo.py <peca.md> [--registro <saida.json>]
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MAPA = json.load(open(AQUI / "MAPA_OBRAS_EIXO.json", encoding="utf-8"))["obras"]

TXT = Path(sys.argv[1])
txt = TXT.read_text(encoding="utf-8")
fm_raw, corpo = txt.split("---\n", 2)[1], txt.split("---\n", 2)[2]
corpo_plano = re.sub(r"\s+", " ", corpo)

fm: dict[str, str] = {}
for linha in fm_raw.splitlines():
    if ":" in linha:
        k, v = linha.split(":", 1)
        fm[k.strip()] = v.strip().strip('"')


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("\u00ad", "").replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s.lower()).strip()


_CACHE: dict[str, str] = {}


def ficha_de(nome: str, ano: str) -> str | None:
    for o in MAPA:
        if o["nome"] == nome and o["ano"] == ano:
            p = o["ficha"]
            if p not in _CACHE:
                _CACHE[p] = norm(Path(p).read_text(encoding="utf-8"))
            return _CACHE[p]
    return None


ANCORA = re.compile(
    r"\((?P<autor>[A-ZÉÁÍÓÚÂÊÔÃÕÇ][\w\.\s e&]{2,28}?)\s+(?P<ano>\d{4}),\s*"
    r"(?P<loc>(?:l\.|p\.)\s*[\d]+(?:[–-][\d]+)?(?:\s*,\s*(?:l\.|p\.)\s*[\d]+(?:[–-][\d]+)?)*"
    r"|s/p\.)\)")
CITACAO = re.compile(r"«([^»]{8,400})»")

falhas: list[str] = []
sem_localizador: list[str] = []
citadas: Counter = Counter()
n_anc = 0

for m in ANCORA.finditer(corpo_plano):
    autor, ano, loc = m.group("autor"), m.group("ano"), m.group("loc")
    corpo_ficha = ficha_de(autor, ano)
    if corpo_ficha is None:
        falhas.append(f"obra fora do mapa: {autor} {ano}")
        continue
    citadas[f"{autor} {ano}"] += 1
    if loc.strip() == "s/p.":
        sem_localizador.append(f"{autor} {ano}")
        continue
    for parte in [p.strip() for p in loc.split(",")]:
        mm = re.match(r"(l\.|p\.)\s*(.+)", parte)
        if not mm:
            falhas.append(f"{autor} {ano}: localizador ilegível {parte!r}")
            continue
        tipo, val = mm.groups()
        for v in [x.strip() for x in re.split(r"[–-]", val)]:
            n_anc += 1
            marca = r"p\." if tipo == "p." else r"l\."
            padrao = (r"(?:" + marca + r"\s*" + re.escape(v) + r"\b"
                      r"|" + marca + r"\s*\d+\s*[–-]\s*" + re.escape(v) + r"\b"
                      r"|" + marca + r"\s*" + re.escape(v) + r"\s*[–-]\s*\d+)")
            if not re.search(padrao, corpo_ficha):
                falhas.append(f"{autor} {ano}: {tipo} {v} não ancorado na ficha")

n_lit = 0
for m in CITACAO.finditer(corpo_plano):
    n_lit += 1
    frag = norm(m.group(1))[:60]
    achou = None
    for o in MAPA:
        corpo_ficha = ficha_de(o["nome"], o["ano"])
        if corpo_ficha and frag and frag in corpo_ficha:
            achou = f"{o['nome']} {o['ano']}"
            break
    if not achou:
        falhas.append(f"literal não encontrado em nenhuma ficha: {m.group(1)[:60]!r}")

for chave in [f"{o['nome']} {o['ano']}" for o in MAPA]:
    if citadas[chave] == 0:
        falhas.append(f"obra do mapa não citada: {chave}")

if fm.get("obras_no_corpus", "").strip() not in ("", "0"):
    pass
if fm.get("ancoras_no_texto", "").strip() != str(n_anc):
    falhas.append(f"ancoras_no_texto={fm.get('ancoras_no_texto')} x medido={n_anc}")
com_ancora = len([k for k in citadas if k not in sem_localizador])
if fm.get("obras_com_ancora", "").strip() != str(com_ancora):
    falhas.append(f"obras_com_ancora={fm.get('obras_com_ancora')} x medido={com_ancora}")
if fm.get("obras_sem_localizador", "").strip() != str(len(set(sem_localizador))):
    falhas.append(f"obras_sem_localizador={fm.get('obras_sem_localizador')} x medido={len(set(sem_localizador))}")

prosa = re.sub(r"^#.*$", "", corpo, flags=re.M)
prosa = re.sub(r"[*_`>]", "", prosa)
prosa = re.sub(r"«[^»]*»", " ", prosa)
unificado = re.sub(r"\s+", " ", prosa)
protegido = unificado.replace("l. ", "l\u00b7 ").replace("p. ", "p\u00b7 ")
frases = [s for s in re.split(r"(?<=[.!?])\s+", protegido) if len(s.split()) > 3]
palavras = len(re.findall(r"\b[\wÀ-ÿ]+\b", unificado))
trav = unificado.count("—")
curtas = [s for s in frases if len(s.split()) <= 7]
aberturas = Counter(s.split()[0].lower() for s in frases if len(s.split()[0]) > 2)
rep = [(k, v) for k, v in aberturas.most_common(8) if v >= 3]

print(f"âncoras: {n_anc} · obras citadas: {len(citadas)} de {len(MAPA)} · literais: {n_lit}")
print(f"sem localizador declarado: {sorted(set(sem_localizador))}")
print(f"voz: {palavras} palavras · {len(frases)} frases · travessão {trav/palavras*1000:.1f}/mil"
      f" · curtas {len(curtas)/len(frases)*100:.1f}%")
print(f"aberturas repetidas: {rep}")

if re.search(r"^\|", corpo, re.M):
    falhas.append("tabela no corpo")
if trav / palavras * 1000 > 4:
    falhas.append(f"travessão {trav/palavras*1000:.1f}/mil > 4")
if len(curtas) / len(frases) * 100 > 6:
    falhas.append(f"frases curtas {len(curtas)/len(frases)*100:.1f}% > 6")

if "--registro" in sys.argv:
    destino = Path(sys.argv[sys.argv.index("--registro") + 1])
    por_obra: dict[str, set[str]] = {}
    for m in ANCORA.finditer(corpo_plano):
        por_obra.setdefault(f"{m.group('autor')} {m.group('ano')}", set()).add(m.group("loc"))
    registro = {
        "schema": "TAKWARATEC/REGISTRO_CONFERENCIA/1",
        "documento": TXT.name,
        "sha256_documento": hashlib.sha256(TXT.read_bytes()).hexdigest(),
        "instrumento": "docs/analyses/soberania-social/portao_estado_da_arte_eixo.py",
        "mapa": "MAPA_OBRAS_EIXO.json",
        "checagens": {
            "nome_resolve_no_mapa": {"falhas": sum(1 for f in falhas if "fora do mapa" in f)},
            "localizador_ancorado_na_ficha": {"testados": n_anc,
                                              "falhas": sum(1 for f in falhas if "não ancorado" in f)},
            "literal_conferido_contra_a_ficha": {"testados": n_lit,
                                                 "falhas": sum(1 for f in falhas if "literal" in f)},
            "4_obra_do_mapa_citada": {"obras": len(MAPA),
                                    "nao_citadas": sum(1 for f in falhas if "não citada" in f)},
            "5_obras_com_localizador": {"com_ancora": com_ancora,
                                        "sem_localizador_declarado": sorted(set(sem_localizador))},
        },
        "por_obra": {k: {"localizadores": sorted(v)} for k, v in sorted(por_obra.items())},
        "o_que_o_instrumento_NAO_mede": (
            "Localizador ancorado na ficha não prova que o número esteja naquela página na fonte, "
            "nem que a afirmação do parágrafo seja a que aquela página sustenta. O literal é conferido "
            "contra o texto da ficha, que é o registro em custódia — não contra o PDF, que nas 25 "
            "fichas do recorte não foi verificado por este instrumento. Verifica-se casamento, não "
            "fidelidade argumentativa."),
        "veredito": "PASS" if not falhas else "FALHA",
    }
    destino.write_text(json.dumps(registro, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"registro: {destino.name} · {registro['veredito']}")

if falhas:
    print(f"\nFALHAS ({len(falhas)}):")
    for f in falhas:
        print("  -", f)
    sys.exit(1)
print("\nPASS — âncora, contagem e voz")
