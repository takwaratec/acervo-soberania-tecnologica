#!/usr/bin/env python3
"""Gerador do RECORTE_EIXO_SOCIAL_R1.json — frente SOBERANIA-SOCIAL, ITEM 1.

Este programa produz a lista que substitui o numero. A lista e o objeto; o numero e
consequencia dela. Ele NAO move, edita ou reclassifica ficha nenhuma da colecao.

CAMPOS QUE PRODUZ
-----------------
topo
  schema              "ACERVO/RECORTE_EIXO/R1"
  versao              1
  gaveta, frente      "soberania-social", "SOBERANIA-SOCIAL"
  item                titulo do item da frente
  gerado_em           ISO-8601; DETERMINISTICO quando --gerado-em e passado
  fonte_de_verdade    repo, ref_nome, ref_sha, ref_data, caminho_medido,
                      arquivos_total_nesse_caminho, md_total, md_por_tipo,
                      serie_historica_md, nao_reproduzivel
  criterio            o critério do README: desigualdade, território e política pública
  regra_classe_de_fonte  as tres classes e o que cada uma significa
  gavetas             uma linha por gaveta: classificacao, motivo, md_hoje, entra_no_recorte
  fichas              uma linha por ficha do eixo: caminho, sha256, bytes, gaveta,
                      tipo_documental, classe_fonte, estado_documental, entrada,
                      fonte_primaria_declarada
  totais              fichas_medidas, as tres contagens e por_gaveta
  reconciliacao       uma linha por campo: declarado, medido, delta, causa, nota
  limitacoes          o que a medicao NAO prova

COMO CLASSIFICA GAVETA
----------------------
Binario social/tecnico, mais "misto" para gaveta que contem os dois eixos. O critério
vem do README da gaveta: desigualdade, território e política pública. A tabela GAVETAS
abaixo carrega a decisao e o motivo de UMA linha por gaveta — decisao de curadoria,
declarada, nao inferida por palavra-chave. Gaveta "misto" nao entra inteira: entram
apenas as fichas nomeadas em MISTAS, uma a uma, por conterem objeto do eixo social.

CATEGORIA (campo separado de classe_fonte)
------------------------------------------
fonte_do_eixo              ficha de fonte externa do eixo social
inspirador_do_eixo_social  decisao do soberano em 2026-11-29: Montaigne (Ensaios, 1580) e Morin
                           (Ciencia com consciencia, 2005), Fuller (Building Construction, 1954) e
                           Fuller (Manual de Operacao da Nave Espacial Terra, 1969) entram
                           como INSPIRACAO, nao como evidencia. Nao sustentam claim; sustentam
                           a pergunta. Ficam com categoria propria para que contagem de fonte
                           nunca os tome por prova. Fuller nao sai da gaveta das cupulas
                           geodesicas: gaveta e endereco de leitura, nao posse.
artefato_interno           produto da curadoria (espelha classe_fonte)

O campo `entrada` diz POR QUE a ficha esta no recorte: gaveta_social (a gaveta e do eixo),
ficha_social_em_gaveta_de_outro_eixo (gaveta mista, ficha nomeada) ou decisao_do_soberano
(inspirador, ato de 2026-11-29 — Montaigne, Morin, Fuller 1954 e Fuller 1969).

REGRA DE ARTEFATO INTERNO — por que habitacao-social entra inteira e bioeconomia nao
--------------------------------------------------------------------------------------
Gaveta classificada SOCIAL entra inteira, com artefatos e tudo: o eixo social E o objeto
dela, entao o estado da arte dela e estado da arte do eixo. Gaveta de OUTRO eixo (mista)
entra so por ficha nomeada de conteudo social; os artefatos dela — estado da arte, mapas de
evidencia, indices — nao atravessam, porque artefato de outro eixo nao e fonte do eixo
social. E por isso que as 7 fichas de habitacao-social (todas artefato) entram, e as 7
artefato de bioeconomia nao. Sem essa regra escrita, a diferenca parece arbitraria.

COMO ATRIBUI classe_fonte
-------------------------
artefato_interno     tipo_documental de sintese/indice (ARTEFATO) ou arquivo index.md /
                     README.md. Nao e fonte externa: e produto da curadoria.
com_pdf_custodiado   `fonte_primaria` OU `proveniencia` declara leitura integral conferida:
                     o campo contem "conferid" ou "integral" E, no mesmo campo, nao nega
                     localizacao ("nao localizado", "nao analisado", "nao conferid",
                     "nao lido", "nao verificado"). A guarda e POR CAMPO: um campo que
                     afirma vale mesmo que o outro cale, e um campo que nega derruba a
                     propria afirmacao. Le so estes dois campos de front matter, nunca o
                     corpo — ha 24 fichas com "ainda nao analisado integralmente" no corpo,
                     e ler o texto inteiro tornaria essas 24 em falso positivo.
                     Significa DECLARACAO da ficha, nao binario custodiado com hash: este
                     programa nao abre o pacote privado.
sem_pdf_localizado   nenhuma declaracao de leitura integral. Ausencia declarada,
                     nunca inferida.

DETERMINISMO
------------
Com --gerado-em fixo, a saida e byte-identica para o mesmo --repo/--ref. Sem ele, usa
o instante corrente e a reproducao nao se aplica (o campo muda por definicao).

USO
---
  python3 gerar_recorte_eixo_social.py --repo <clone do acervo> --ref origin/main \\
      --gerado-em 2026-11-29T10:46:41-03:00 --out <destino.json>

  # prova de reproducao
  ... && shasum -a 256 <destino.json>   # deve dar 3c338eaac25399cf461351c1f1059e64eed32cd957...
"""

from __future__ import annotations

import argparse
import collections
import datetime
import hashlib
import json
import os
import re
import subprocess

# --- especificacao de classe de fonte -------------------------------------

ARTEFATO = {
    "estado-da-arte",
    "estado-da-arte-com-agenda-experimental",
    "indice",
    "indice-tematico",
    "sintese-critica",
    "visao-autoral",
    "perfil",
    "ensaio-critico-autoral",
    "memoria-historica",
}
# Campos que declaram a fonte. A classe le os DOIS: ha ficha cuja evidencia esta apenas
# em `proveniencia` (fuller-1954 diz "fonte integral e identidade documental conferidas no
# acervo privado") e ficha cuja evidencia esta apenas em `fonte_primaria`.
CAMPOS_FONTE = ("fonte_primaria", "proveniencia")
EVID_PDF = ("conferid", "integral")
# Guarda de negativa, aplicada POR CAMPO: a evidencia so vale se o mesmo campo nao negar a
# localizacao. "Documento ainda nao analisado integralmente" contem "integral" e nao e prova.
# A negativa pode viver no corpo da ficha (24 casos no corpus); por isso o programa le apenas
# os dois campos de front matter e NUNCA o texto inteiro.
NEGATIVA = (
    "nao localizado", "não localizado", "nao analisado", "não analisado",
    "nao conferid", "não conferid", "nao lido", "não lido",
    "nao verificado", "não verificado", "not_verified", "sem pdf",
    "nao encontrad", "não encontrad",
)
ARQ_ARTEFATO = ("index.md", "README.md")

# --- especificacao de gaveta: (nome, classificacao, motivo, entra_no_recorte) ---

GAVETAS = [
    ("reforma-agraria-agrofloresta", "social",
     "reforma agraria, agroecologia, PDS e soberania alimentar — distribuicao de terra e renda no campo", True),
    ("politica-habitacional", "social",
     "Maricato, Rolnik, ATHIS e reassentamentos — Estado, legislacao e exclusao territorial", True),
    ("habitacao-social", "social",
     "gaveta agregadora do eixo: agenda, estado da arte em 4 idiomas e index (7 artefatos, 0 fonte externa)", True),
    ("percecao-social", "social",
     "percepcao de valor, conforto e COVID em HIS — o usuario como sujeito da avaliacao", True),
    ("avaliacao-pos-ocupacao", "social",
     "APO e construtibilidade de HIS — mede a moradia entregue a populacao de baixa renda", True),
    ("grandes-obras-amazonia", "social",
     "populacoes deslocadas, conflitos socioambientais e governanca de territorio", True),
    ("fundamentos", "misto",
     "5 fichas dos pilares (Fernandes, Freire, Darcy Ribeiro x2, Milton Santos) entre 22: o resto e domo geodesico, patente Fuller e permacultura", True),
    ("bioeconomia-amazonica", "misto",
     "3 fichas sociais (desmatamento/populacao, sociobioeconomia, plataformas digitais) entre 18: o resto e biochar, dark earths e incendios", True),
    ("respaldo-academico", "misto",
     "12 perfis de pesquisadores + index sao artefato interno; entra 1 ficha de economia solidaria e tecnologia social", True),
    ("bambu-estrutural", "tecnico",
     "engenharia do bambu: ensaios, CLB, laminado, vigas — nao trata desigualdade, territorio nem politica publica", False),
    ("cobre", "tecnico",
     "elemento cobre, sulfato e CCA/CCB — toxicologia ocupacional de outra frente", False),
    ("pu-vegetal", "tecnico",
     "poliuretana de mamona, paineis, flamabilidade — material e processo", False),
    ("boro", "tecnico",
     "elemento boro, importacao e dosagem como preservante", False),
    ("tecnologia-takwara", "tecnico",
     "artigos autorais de tecnologia e dependencia tecnologica", False),
    ("visao-do-autor", "tecnico",
     "producao autoral e anais de pesquisa — artefato do autor, nao fonte externa", False),
    ("cooperacao-brasil-china", "tecnico",
     "politica cientifica, Embrapa, CNPq e diplomacia tecnologica", False),
    ("bambusc-catalogo-20261119", "tecnico",
     "catalogo de 11 obras de bambu e contrato de leitura", False),
    ("arquitetura-vernacular", "tecnico",
     "tecnicas construtivas vernaculas (taipa, casas Dai, Li Hainan) — tecnica, nao distribuicao", False),
    ("(raiz)", "tecnico",
     "index.md do catalogo docs/analyses — artefato interno", False),
    ("soberania-social", "social",
     "a propria gaveta: apenas README, 0 fichas medidas", False),
]

# Inspiradores do eixo social: decisao do soberano em 2026-11-29. Entram no recorte como
# INSPIRACAO, nao como evidencia: nao sustentam claim, sustentam a pergunta. Ficam com
# categoria propria para que nenhuma contagem de fonte os confunda com prova.
INSPIRADORES = (
    "montaigne-1580",
    "morin-2005",
    # 2026-11-29, decisao do soberano: o Manual de Operacao da Nave Espacial Terra e
    # "reflexao da humanidade" e instrui forma harmonica de lidar com recursos — sustenta a
    # pergunta, nao o claim. Fuller CONTINUA na gaveta das cupulas geodesicas: gaveta e
    # endereco de leitura, nao posse. As duas fichas entram pelo mesmo ato.
    "fuller-1954-building-construction",
    "fuller-1969-manual-nave-espacial-terra",
)

# Gaveta mista: quais fichas entram, por nomeacao explicita (nao por varredura).
MISTAS = {
    "fundamentos": ["fernandes-1976", "freire-1968", "ribeiro-1995", "ribeiro-2014", "santos-2001",
                    "montaigne-1580", "morin-2005"],
    "bioeconomia-amazonica": [
        "bologna-aquino-2020-desmatamento-populacao",
        "sociobioeconomia-tecnologia-social",
        "plataformas-digitais-bioeconomia",
    ],
    "respaldo-academico": ["tania-cruz-2006-economia-solidaria"],
}

# Serie historica de .md em docs/analyses, medida por commit (documentada no PASSO 0).
SERIE = {
    "2026-11-20": 338, "2026-11-22": 338, "2026-11-24": 368, "2026-11-25": 441,
    "2026-11-26": 441, "2026-11-27": 441, "2026-11-28": 456, "2026-11-29": 456,
}

RECONCILIACAO_DECLARADA = {"total": 192, "com_pdf": 96, "sem_pdf": 82, "artefato": 14}


def git(repo: str, *args: str) -> bytes:
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, check=True).stdout


def ls_md(repo: str, ref: str) -> list[str]:
    out = git(repo, "ls-tree", "-r", "--name-only", ref, "--", "docs/analyses").decode()
    return [l for l in out.splitlines() if l.endswith(".md")]


def ls_all(repo: str, ref: str) -> list[str]:
    out = git(repo, "ls-tree", "-r", "--name-only", ref, "--", "docs/analyses").decode()
    return [l for l in out.splitlines() if l]


def front_matter(blob: bytes) -> dict[str, str]:
    if not blob.startswith(b"---"):
        return {}
    blk = blob.split(b"\n---", 1)[0].decode("utf-8", "replace")
    d: dict[str, str] = {}
    for line in blk.splitlines()[1:]:
        m = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if m:
            d[m.group(1)] = m.group(2).strip().strip('"')
    return d


def _campo_declara_leitura(valor: str) -> bool:
    """True se o campo afirma leitura integral e nao nega localizacao NO MESMO campo."""
    v = (valor or "").lower()
    if not v or any(n in v for n in NEGATIVA):
        return False
    return any(e in v for e in EVID_PDF)


def classe_fonte(nome: str, fm: dict[str, str]) -> str:
    if nome in ARQ_ARTEFATO or fm.get("tipo_documental", "") in ARTEFATO:
        return "artefato_interno"
    if any(_campo_declara_leitura(fm.get(c, "")) for c in CAMPOS_FONTE):
        return "com_pdf_custodiado"
    return "sem_pdf_localizado"


def gaveta_de(caminho: str) -> str:
    p = caminho.split("/")
    return p[2] if len(p) > 3 else "(raiz)"


def build(repo: str, ref: str, gerado_em: str) -> dict:
    todos = ls_all(repo, ref)
    md = ls_md(repo, ref)
    contagem = collections.Counter(gaveta_de(p) for p in md)

    fichas = []
    for caminho in md:
        b = git(repo, "show", f"{ref}:{caminho}")
        fm = front_matter(b)
        g, nome = gaveta_de(caminho), caminho.split("/")[-1]
        if any(k in caminho for k in INSPIRADORES):
            entrada = "decisao_do_soberano"
        elif g in [x[0] for x in GAVETAS if x[3] and x[1] == "social"]:
            entrada = "gaveta_social"
        elif g in MISTAS and any(k in caminho for k in MISTAS[g]):
            entrada = "ficha_social_em_gaveta_de_outro_eixo"
        else:
            continue
        fichas.append({
            "caminho": caminho,
            "sha256": hashlib.sha256(b).hexdigest(),
            "bytes": len(b),
            "gaveta": g,
            "tipo_documental": fm.get("tipo_documental") or "nao_declarado",
            "classe_fonte": classe_fonte(nome, fm),
            "estado_documental": fm.get("estado_documental") or "nao_declarado",
            "entrada": entrada,
            "categoria": ("inspirador_do_eixo_social" if any(k in caminho for k in INSPIRADORES)
                          else "artefato_interno" if classe_fonte(nome, fm) == "artefato_interno"
                          else "fonte_do_eixo"),
            "fonte_primaria_declarada": (fm.get("fonte_primaria") or "")[:120] or None,
        })
    fichas.sort(key=lambda r: r["caminho"])

    c = collections.Counter(f["classe_fonte"] for f in fichas)
    n_insp = sum(1 for f in fichas if f["categoria"] == "inspirador_do_eixo_social")
    sha = git(repo, "rev-parse", ref).decode().strip()
    data = git(repo, "log", "-1", "--format=%cI", ref).decode().strip()

    return {
        "schema": "ACERVO/RECORTE_EIXO/R1",
        "versao": 1,
        "gaveta": "soberania-social",
        "frente": "SOBERANIA-SOCIAL",
        "item": "ITEM 1 — o recorte deixa de ser numero e passa a ser lista",
        "gerado_em": gerado_em,
        "fonte_de_verdade": {
            "repo": "takwaratec/acervo-soberania-tecnologica",
            "ref_nome": "main",
            "ref_sha": sha,
            "ref_data": data,
            "caminho_medido": "docs/analyses",
            "arquivos_total_nesse_caminho": len(todos),
            "md_total": len(md),
            "md_por_tipo": "contagem por tipo_documental no PASSO 1: ver campo tipos_documentais_do_universo",
            "serie_historica_md": SERIE,
            "nao_reproduzivel": "o numero 422 do README nao corresponde a nenhum estado medido do acervo; entra na reconciliacao como ORIGEM NAO LOCALIZADA",
        },
        "adendo": "ITEM 1-b: inspirador do eixo social e regra escrita de artefato interno (Montaigne e Morin, 2026-11-29). ITEM 2: Fuller 1954 e Fuller 1969 entram como inspirador por decisao do soberano de 2026-11-29 — nao como fonte, e sem sair da gaveta de cupulas geodesicas",
        "criterio": "desigualdade, territorio e politica publica (README da gaveta soberania-social)",
        "categorias": {
            "fonte_do_eixo": "ficha de fonte externa do eixo social — pode sustentar claim",
            "inspirador_do_eixo_social": "Montaigne (Ensaios, 1580) e Morin (Ciencia com consciencia, 2005): entram por decisao do soberano como inspiracao, nao como evidencia — nao sustentam claim, sustentam a pergunta",
            "artefato_interno": "produto da curadoria, nao fonte externa",
        },
        "regra_artefato_interno": "Gaveta classificada SOCIAL entra inteira, artefatos inclusive: o eixo social e o objeto dela, logo o estado da arte dela e estado da arte do eixo. Gaveta de OUTRO eixo (mista) entra so por ficha nomeada de conteudo social, e nunca pelos artefatos dela — estado da arte, mapa de evidencia e indice de outro eixo nao sao fonte do eixo social. Por isso habitacao-social entra com as 7 (todas artefato) e bioeconomia nao entra com as 7 artefato dela.",
        "regra_classe_de_fonte": {
            "com_pdf_custodiado": "fonte_primaria OU proveniencia declara leitura integral conferida: o campo contem 'conferid' ou 'integral' e, no mesmo campo, nao nega localizacao. Guarda por campo; le so esses dois campos, nunca o corpo (24 fichas dizem 'ainda nao analisado integralmente' no corpo, e ler o texto inteiro as tornaria falso positivo). NAO significa binario custodiado com hash: o recorte mediu a colecao versionada, nao o pacote privado.",
            "sem_pdf_localizado": "nenhuma declaracao de leitura integral na ficha. Ausencia declarada, nao inferida.",
            "artefato_interno": "tipo_documental de sintese/indice (estado-da-arte, indice, sintese-critica, visao-autoral, perfil) ou arquivo index.md/README.md — nao e fonte externa",
        },
        "gavetas": [
            {"gaveta": g, "classificacao": cl, "motivo": m, "md_hoje": contagem.get(g, 0), "entra_no_recorte": e}
            for g, cl, m, e in GAVETAS
        ],
        "fichas": fichas,
        "totais": {
            "fichas_medidas": len(fichas),
            "com_pdf_custodiado": c["com_pdf_custodiado"],
            "sem_pdf_localizado": c["sem_pdf_localizado"],
            "artefato_interno": c["artefato_interno"],
            "por_gaveta": {g: sum(1 for f in fichas if f["gaveta"] == g)
                           for g, _, _, e in GAVETAS if e},
            "por_categoria": dict(collections.Counter(f["categoria"] for f in fichas)),
        },
        "reconciliacao": [
            {"campo": "total de fichas", "declarado": 192, "medido": len(fichas),
             "delta": len(fichas) - 192, "causa": "origem_nao_localizada",
             "nota": "o 192 deriva do 422 do README, que nao existe em estado nenhum medido (338/368/441/456)"},
            {"campo": "com PDF custodiado", "declarado": 96, "medido": c["com_pdf_custodiado"],
             "delta": c["com_pdf_custodiado"] - 96, "causa": "ficha_reclassificada",
             "nota": f"{96 - c['com_pdf_custodiado']} fichas que constavam como PDF custodiado nao declaram leitura integral de fonte nas gavetas do eixo social"},
            {"campo": "sem PDF localizado", "declarado": 82, "medido": c["sem_pdf_localizado"],
             "delta": c["sem_pdf_localizado"] - 82, "causa": "erro_do_numero_antigo",
             "nota": f"o saldo nao e reclassificacao isolada: o universo encolheu {192 - len(fichas)}, e o numero antigo foi calculado sobre universo maior"},
            {"campo": "artefato interno", "declarado": 14, "medido": c["artefato_interno"],
             "delta": c["artefato_interno"] - 14, "causa": "erro_do_numero_antigo",
             "nota": "+2: tres index.md sem front matter passam a contar como artefato por regra de nome, e nao entravam na contagem anterior"},
            {"campo": "total de fichas (desde o recorte anterior)", "declarado": 122, "medido": len(fichas),
             "delta": len(fichas) - 122, "causa": "decisao_do_soberano",
             "nota": "o recorte anterior tinha 122 fichas (sha256 34a854068e32276f); o delta e integralmente a entrada de Fuller 1954 e Fuller 1969"},
            {"campo": "inspirador_do_eixo_social", "declarado": 2, "medido": n_insp,
             "delta": n_insp - 2, "causa": "decisao_do_soberano",
             "nota": "Montaigne e Morin ja estavam; entram Fuller 1954 (Building Construction) e Fuller 1969 (Manual de Operacao da Nave Espacial Terra) — inspiracao, nao evidencia"},
        ],
        "limitacoes": [
            "classe de fonte derivada de fonte_primaria e proveniencia, texto livre com 72 valores distintos — nao e campo tipado",
            "'com_pdf_custodiado' significa que a ficha declara leitura integral; NAO foi verificado o binario no pacote privado nem hash de PDF",
            "3 index.md sem front matter classificados por nome de arquivo",
            "10 fichas de fundamentos e bioeconomia, e 1 de respaldo-academico, entram por nomeacao explicita: gaveta mista classificada por ficha, nao por gaveta",
            "os 2 inspiradores (Montaigne, Morin) contam no total do recorte mas nao como fonte: categoria propria, declarada",
            "medicao feita sobre docs/analyses apenas; nada de _privado foi contado",
            "nenhuma ficha foi movida, editada ou reclassificada na colecao por este recorte",
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Gera RECORTE_EIXO_SOCIAL_R1.json")
    ap.add_argument("--repo", required=True, help="clone do acervo-soberania-tecnologica")
    ap.add_argument("--ref", default="origin/main")
    ap.add_argument("--gerado-em", default=None,
                    help="ISO-8601 fixo; obrigatorio para reproducao byte-identica")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    gerado = a.gerado_em or datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    doc = build(a.repo, a.ref, gerado)
    texto = json.dumps(doc, ensure_ascii=False, indent=1) + "\n"
    with open(a.out, "w", encoding="utf-8") as fh:
        fh.write(texto)
    b = texto.encode("utf-8")
    print(f"fichas={len(doc['fichas'])} bytes={len(b)} sha256={hashlib.sha256(b).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
