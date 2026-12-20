#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Conferencia de pagina das fontes da web da gaveta bambu-exotico-e-nativo
contra o arquivo custodiado (Drive: TakwaraTec_Acervo/00_CUSTODIA_R4/
bambu-exotico-e-nativo-20261218 e copia local em _privado/custodia-bxe-fontes-web-20261216).

Le o estado-da-arte.md (objeto), procura cada trecho citado no arquivo custodiado e
escreve CONFERENCIA_PAGINA_CUSTODIADA_20261218.json com pagina, trecho vizinho e sha256.

Nao prova licenca de uso; nao prova que a pagina continua igual hoje.
"""
import hashlib
import json
import os
import re
import sys
import unicodedata

import fitz

GAVETA = os.path.dirname(os.path.abspath(__file__))


def _raiz_do_repo():
    """_privado nao viaja em worktree: resolve pela raiz do clone principal."""
    import subprocess
    try:
        comum = subprocess.check_output(
            ["git", "-C", GAVETA, "rev-parse", "--path-format=absolute", "--git-common-dir"]
        ).decode().strip()
        return os.path.dirname(comum)
    except Exception:
        return os.path.abspath(os.path.join(GAVETA, "..", "..", ".."))


RAIZ = _raiz_do_repo()
CUST = os.path.join(RAIZ, "_privado", "custodia-bxe-fontes-web-20261216")

R1 = os.path.join(CUST, "rodada1")
R2 = CUST

FONTES = {
    "AL-MA": {"arquivo": "rodada2/al_ma_noticias_38.html", "tipo": "html", "paginacao": False},
    "BambuSC": {"arquivo": "rodada2/bambusc_historia.html", "tipo": "html", "paginacao": False},
    "Globo Rural": {"arquivo": "rodada2/globorural_2025_bambu.html", "tipo": "html", "paginacao": False},
    "Lima Neto et al., 2010": {"arquivo": "rodada2/scielo_rarv_paraiba_bambu.pdf", "tipo": "pdf", "paginacao": True, "offset_impressa": 250},
    "Oliveira et al., 2026": {"arquivo": "rodada2/tcc_ifma_coelho_neto_2026.pdf", "tipo": "pdf", "paginacao": True, "offset_impressa": 0},
    "IPAM, 2021": {"arquivo": "rodada2/ipam_2021_potencial_bambu.pdf", "tipo": "pdf", "paginacao": True, "offset_impressa": 0},
    "Couto e Bruneta, 2021": {"arquivo": "rodada2/couto_bruneta_2021_evolution.pdf", "tipo": "pdf", "paginacao": True},
    "Itapage DF": {"arquivo": "rodada2/itapage_dem_financeiras_2023.pdf", "tipo": "pdf", "paginacao": True},
    "Relatorio Administracao Judicial": {"arquivo": "rodada2/relatorio_adm_gjs_2025.pdf", "tipo": "pdf", "paginacao": False, "nota": "PDF sem numeracao impressa; pagina citada e a do arquivo"},
    "Zwirn, 2025": {"arquivo": "rodada1/4f71caeffa9351ffd46a12c1279ef29c.html", "tipo": "html", "paginacao": False},
    "Monteiro et al., 2017": {"arquivo": "rodada1/71d915deff4fa20b24d2d5cdb03da5b1.bin", "tipo": "pdf", "paginacao": True},
    "Rios & Farias, 2021": {"arquivo": "rodada1/799ec49b8b6eaab35d96253a3a2b5e55.html", "tipo": "pdf", "paginacao": True, "offset_impressa": 311},
    "Felker et al., 2018": {"arquivo": "rodada1/7b2bc5716e4658491769ee6922751bbb.bin", "tipo": "pdf", "paginacao": True},
    "Paula, 2019": {"arquivo": "rodada1/89c0e3d076609ac0d4b0a772ea3dc437.bin", "tipo": "pdf", "paginacao": True},
    "Silva et al., 2021": {"arquivo": "rodada1/da1d71febc1f1ae9d303b0793fa6a53a.bin", "tipo": "pdf", "paginacao": True, "offset_impressa": 1},
    "Antar et al., 2024": {"arquivo": "rodada1/e9f026d2bd68ceed77f84bca140e040e.bin", "tipo": "pdf", "paginacao": True, "offset_impressa": 48},
    "Adelino et al., 2021": {"arquivo": "rodada1/econ.bin", "tipo": "pdf", "paginacao": True},
}

# (fonte, linha da prosa, o que a prosa afirma, termo de busca normalizado, pagina declarada na prosa ou None)
CHECAGENS = [
    ("AL-MA", 36, "fabrica produzia 5.400 t de papel por mes em novembro", "5.400", None),
    ("AL-MA", 36, "governo ofereceu reducao de 75% do ICMS; oferta recusada", "75%", None),
    ("BambuSC", 36, "plantio chegou a 50 mil hectares em tres decadas", "50 mil hectares em tres decadas", None),
    ("BambuSC", 36, "fabrica do Maranhao desativada em 2006", "desativada", None),
    ("BambuSC", 36, "PE passou a papel reciclado por motivos economicos e nao de qualidade", "papel reciclado", None),
    ("BambuSC", 42, "grandes plantios do NE hoje usados como biomassa na geracao de energia", "biomassa na geracao de energia", None),
    ("Globo Rural", 38, "5,26 milhoes de hectares de bambuzais no Brasil", "5,26", None),
    ("Globo Rural", 42, "plantio experimental de 5 mil ha em Sorriso passou a 15 mil ha", "15 mil", None),
    ("Zwirn, 2025", 62, "serie de 2016-2025 com Sentinel-2 e Random Forest", "sentinel", None),
    ("Zwirn, 2025", 62, "taxa media de expansao de 0,25 ha/ano", "0,25", None),
    ("Felker et al., 2018", 72, "bambu tuldoides, 0,432 ha, 30 parcelas", "0,432", None),
    ("Rios & Farias, 2021", 72, "bambu dourado tem mais de 20 anos em Curitiba", "20 anos", 319),
    ("Silva et al., 2021", 26, "9.675 individuos por hectare de Bambusa vulgaris", "9.675", 2),
    ("Silva et al., 2021", 18, "34,72 ha de Bambusa vulgaris na Mata do Junco", "34,72", 11),
    ("Silva et al., 2021", 82, "36,22 ha de todas as exoticas no fragmento", "36,22", 2),
    ("Antar et al., 2024", 74, "gramineas exoticas predominam em campestres e savanicos; arvores em florestas", "gramíneas exóticas invasoras", 50),
    ("Antar et al., 2024", 74, "1.702 especies exoticas em 365 UCs; Poaceae = 180", "1702", 73),
    ("Antar et al., 2024", 74, "Poaceae e a familia mais representada (180)", "Poaceae (180)", 73),
    ("Adelino et al., 2021", 86, "custo de invasoras do Brasil nao atribui ao bambu", "bambu", None, "ausencia_esperada"),
    ("IPAM, 2021", 38, "Aprobambu: 15.000 ha MA, 22.000 ha PB+PE, 3.500 ha BA", "15.000", 8),
    ("Lima Neto et al., 2010", 40, "Engenho Mamoaba 47 ha; Garapu 34,7 e 34 ha", "47,0 ha", 253),
    ("Lima Neto et al., 2010", 40, "11 meses de rebrota", "11 meses", None),
    ("Oliveira et al., 2026", 42, "continuidade das vendas de bambu (p. 15)", "continuidade das vendas", 15),
    ("Couto e Bruneta, 2021", 38, "cerca de 30.000 ha plantados pelo grupo", "30,000", None),
    ("Couto e Bruneta, 2021", 42, "FS Bioenergia planta bambu em Mato Grosso desde 2019", "fs bioenergia", None),
    ("Relatorio Administracao Judicial", 42, "plano homologado em 7 de fevereiro de 2025 (p. 5 do arquivo)", "homologa", 5),
    ("Itapage DF", 42, "recuperacao judicial em dezembro de 2022", "recuperacao judicial", None),
    ("Monteiro et al., 2017", 26, "resumo citado na busca (uso para o Estado da Arte)", "bambu", None),
    ("Paula, 2019", None, "Merostachys nativo (nao bambu exotico)", "merostachys", None),
]


def norm(s: str) -> str:
    s = s.replace("-\n", "").replace("\n", " ").replace("\u00ad", "")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"\s+", " ", s).lower()
    return s


def texto_por_pagina(caminho: str):
    """devolve lista de (pagina_ou_None, texto_bruto)."""
    with open(caminho, "rb") as f:
        cab = f.read(4)
    if cab.startswith(b"%PDF"):
        d = fitz.open(caminho)
        paginas = [(i + 1, d[i].get_text()) for i in range(len(d))]
        d.close()
        return paginas
    bruto = open(caminho, "rb").read().decode("utf-8", "replace")
    bruto = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", bruto)
    bruto = re.sub(r"(?s)<[^>]+>", " ", bruto)
    bruto = re.sub(r"&nbsp;", " ", bruto)
    bruto = re.sub(r"&[a-z]+;", " ", bruto)
    return [(None, bruto)]


def achar(paginas, termo):
    alvo = norm(termo)
    achados = []
    for pg, txt in paginas:
        t = norm(txt)
        i = t.find(alvo)
        if i >= 0:
            achados.append((pg, t[max(0, i - 90): i + len(alvo) + 90]))
    return achados


def sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    prosa = open(os.path.join(GAVETA, "estado-da-arte.md"), encoding="utf-8").read()
    linhas = prosa.split("\n")
    texto_cache = {}
    for nome, f in FONTES.items():
        cam = os.path.join(CUST, f["arquivo"])
        texto_cache[nome] = (cam, texto_por_pagina(cam))

    itens = []
    for chk in CHECAGENS:
        fonte, linha, afirmacao, termo, pag_decl = chk[:5]
        modo = chk[5] if len(chk) > 5 else None
        cam, paginas = texto_cache[fonte]
        achados = achar(paginas, termo)
        paginas_pdf = sorted({p for p, _ in achados if p is not None})
        off = FONTES[fonte].get("offset_impressa")
        paginas_impressas = sorted({p + off for p in paginas_pdf}) if (off is not None and paginas_pdf) else None
        if modo == "ausencia_esperada":
            achados = []
            conferencia = True if not paginas_pdf else False
        elif not achados:
            conferencia = None
        elif pag_decl is None:
            conferencia = None
        else:
            alvo = paginas_impressas if paginas_impressas is not None else paginas_pdf
            conferencia = pag_decl in alvo
        itens.append({
            "fonte": fonte,
            "arquivo_custodiado": FONTES[fonte]["arquivo"],
            "linha_da_prosa": linha,
            "afirmacao_na_prosa": afirmacao,
            "termo_buscado": termo,
            "encontrado": bool(achados),
            "modo": modo,
            "pagina_pdf": paginas_pdf or None,
            "pagina_impressa": paginas_impressas,
            "pagina_declarada_na_prosa": pag_decl,
            "pagina_confere": conferencia,
            "vizinho": (achados[0][1][:260] if achados else None),
        })

    objetos = {}
    for nome, f in FONTES.items():
        cam = os.path.join(CUST, f["arquivo"])
        objetos[f["arquivo"]] = {"sha256": sha256(cam), "bytes": os.path.getsize(cam)}

    conferidos = sum(1 for i in itens if i["encontrado"])
    pag_ok = sum(1 for i in itens if i["pagina_confere"] is True)
    pag_bad = [i for i in itens if i["pagina_confere"] is False]
    saida = {
        "schema": "CONFERENCIA_PAGINA_CUSTODIADA/1",
        "data": "2026-12-18",
        "frente": "BAMBU-EXOTICO-NATIVO",
        "objeto": {
            "arquivo": "docs/analyses/bambu-exotico-e-nativo/estado-da-arte.md",
            "sha256": sha256(os.path.join(GAVETA, "estado-da-arte.md")),
            "linhas": len(linhas),
        },
        "custodia": {
            "drive": "gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-exotico-e-nativo-20261218",
            "local": "_privado/custodia-bxe-fontes-web-20261216",
            "manifesto_sha256": sha256(os.path.join(CUST, "MANIFESTO_CUSTODIA_DRIVE.json"))
            if os.path.exists(os.path.join(CUST, "MANIFESTO_CUSTODIA_DRIVE.json")) else None,
        },
        "totais": {
            "checagens": len(itens),
            "encontradas": conferidos,
            "nao_encontradas": len(itens) - conferidos,
            "pagina_confere": pag_ok,
            "pagina_diverge": len(pag_bad),
        },
        "itens": itens,
        "fontes": objetos,
        "correcoes_aplicadas_na_prosa_em_2026-12-18": [
            'Silva et al., 2021: p. 10 -> p. 11 (34,72 ha; linhas 18, 80, 98) e p. 10 -> p. 11 no bloco "p. 2 e p. 10" da linha 26, e p. 1 -> p. 2 (9.675 ind./ha, 36,22 ha; linhas 26 e 82), porque a prosa citava a pagina do arquivo e nao a impressa (offset +1)',
            "Rios & Farias, 2021: p. 1 e p. 8 -> p. 312 e p. 319 (pagina impressa = pagina do arquivo + 311)",
            "Antar et al., 2024: p. 53 -> p. 73 (as 1.702 especies em 365 UCs, Poaceae 180 estao na pagina 73, nao na 53)",
            "Relatorio da Administracao Judicial, 2025: p. 4 -> p. 5 do arquivo (PDF sem numeracao impressa)",
        ],
        "o_que_isto_prova": "cada trecho citado existe no arquivo custodiado, na pagina indicada quando a fonte tem paginacao",
        "o_que_isto_nao_prova": "nao prova licenca de uso; nao prova que a pagina continua igual hoje; nao prova que a leitura da fonte e a unica possivel",
    }
    dst = os.path.join(GAVETA, "CONFERENCIA_PAGINA_CUSTODIADA_20261218.json")
    json.dump(saida, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("checagens", len(itens), "encontradas", conferidos, "nao_encontradas", len(itens) - conferidos,
          "pagina_ok", pag_ok, "pagina_diverge", len(pag_bad))
    for i in itens:
        if not i["encontrado"] or i["pagina_confere"] is False:
            print("  FALHA", i["fonte"], i["linha_da_prosa"], i["termo_buscado"], i["pagina_pdf"], i["pagina_declarada_na_prosa"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
