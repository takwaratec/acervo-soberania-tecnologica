#!/usr/bin/env python3
"""Gate de modalidade: a prosa não pode promover o que a unidade rebaixa.

POR QUE ELE EXISTE
  O parecer externo de 2026-12-04 pegou o defeito central desta frente: a unidade
  A06-U04 declara `modalidade: RESULTADO_DO_MODELO` (simulação 1D por diferenças
  finitas), e a prosa escreveu "medição ... em calota de concreto real". A etiqueta
  epistemológica existia no arquivo — foi descartada na síntese editorial.

  Ficha correta gerou afirmação falsa. Nenhum gate anterior via isso: os gates
  conferiam hash, contagem e fidelidade ficha↔fonte, mas ninguém comparava o VERBO
  da prosa com a MODALIDADE declarada na unidade.

O QUE ELE MEDE
  Para cada âncora no texto da prosa — `slug` (p. N) — encontra a unidade da mesma
  fonte e página. Classifica o verbo de atribuição usado na oração da âncora e
  compara com a modalidade da unidade:

    modalidade da unidade          | verbos que a prosa PODE usar
    -------------------------------|------------------------------------------
    RESULTADO_DO_MODELO            | simulou, calculou, modelou, estimou, previu
                                   | (NÃO: mediu, registrou, aferiu, ensaiou)
    ADOTADO_NO_MODELO              | adotou, assumiu, considerou, usou como entrada
    ASSERTIVO_DO_INVENTOR_SEM_ENSAIO| alegou, afirmou, declarou, sustentou
    RESSALVA_DA_AUTORA             | reconhece, admite, ressalva, limita
    DESCRICAO_CONSTRUTIVA          | descreve, relata, registra (fato do construído)
    ASSERTIVO_DA_AUTORA            | qualquer verbo (é a modalidade mais forte)
    MEDIDO / ENSAIO                | mediu, aferiu, ensaiou, registrou
    AMBIGUA / ausente              | qualquer verbo, mas o gate lista como não classificada

NÃO JULGA CIÊNCIA
  Ele não diz se o número está certo. Diz se a prosa atribuiu ao número a origem
  que a ficha declara. Falso positivo aqui é raro por construção — o gate só olha
  a oração que contém a âncora e as âncoras da mesma fonte.

USO
  python3 scripts/check_modalidade_prosa.py --prosa <arquivo.md> --unidades <pasta>
  python3 scripts/check_modalidade_prosa.py --prosa ... --unidades ... --json
  python3 scripts/check_modalidade_prosa.py --self-test

SAÍDA
  0 = PASS             toda âncora foi medida e nada foi promovido
  1 = FAIL             promoção de modalidade encontrada
  2 = erro de uso
  3 = SEM_MEDICAO      o elo ficha<->slug não fecha; gate cego não aprova
  4 = PASS_PARCIAL     mediu e não achou promoção, mas há âncora sem unidade:
                       cobertura parcial NÃO é aprovação do texto inteiro
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# verbos que afirmam medição física
VERBOS_MEDICAO = [
    "mediu", "mediu-se", "medida", "medido", "medição", "medicoes", "medições",
    "aferiu", "aferida", "aferido", "aferição",
    "ensaiou", "ensaiado", "ensaio", "ensaio de",
    "verificou experimentalmente", "comprovou experimentalmente",
]
# verbos que nomeiam simulação
VERBOS_SIMULACAO = [
    "simulou", "simulado", "simulação", "simulada",
    "calculou", "calculado", "cálculo",
    "modelou", "modelado", "modelagem",
    "estimou", "estimado", "estimativa",
    "previu", "previsto", "previsão",
]
# verbos de alegação de inventor
VERBOS_ALEGACAO = [
    "alegou", "alegado", "alegação",
    "afirmou", "afirmado", "afirmação",
    "declarou", "declarado", "declaração",
    "sustentou", "sustentado",
    "divulgou", "divulgado",
    "proclamou", "reivindicou",
]

# modalidade declarada na unidade -> verbos permitidos na prosa
PERMITE = {
    "RESULTADO_DO_MODELO": VERBOS_SIMULACAO,
    "ADOTADO_NO_MODELO": VERBOS_SIMULACAO + ["adotou", "assumiu", "considerou", "adotado"],
    "ASSERTIVO_DO_INVENTOR_SEM_ENSAIO": VERBOS_ALEGACAO,
    "RESSALVA_DA_AUTORA": ["reconhece", "admite", "ressalva", "limita", "declara como limite"],
    "DESCRICAO_CONSTRUTIVA": ["descreve", "relata", "registra", "construído", "construiu"],
    "MEDIDO": VERBOS_MEDICAO,
    "ENSAIO": VERBOS_MEDICAO,
    "ASSERTIVO_DA_AUTORA": None,  # aceita qualquer verbo
    "AMBIGUA": None,
}

# modalidades em que a promoção para "medição" é defeito
PROMOCAO_PROIBIDA = {
    "RESULTADO_DO_MODELO": VERBOS_MEDICAO,
    "ADOTADO_NO_MODELO": VERBOS_MEDICAO,
    "ASSERTIVO_DO_INVENTOR_SEM_ENSAIO": VERBOS_MEDICAO,
}

ANCORA = re.compile(r"`([a-z0-9][a-z0-9\-]{3,})`\s*\(\s*p+\.?\s*([0-9]{1,4}[^)]*)\)")

# A citacao convencional (AUTOR, ano, p. N) e a forma que o LEITOR ve; a chave interna da ficha
# nao deve aparecer no corpo do texto. O elo entre as duas vive em citacoes.json, ao lado do
# manuscrito. Sem esse mapa o gate nao adivinha: devolve SEM_MEDICAO pela mesma razao de sempre,
# porque regex que nao casa nada nao e manuscrito conforme, e sim gate cego.
ANCORA_ABNT = re.compile(
    r"\(\s*([A-ZÁÉÍÓÚÂÊÔÃÕÇ][^()]{1,60}?),\s*(\d{4})\s*,\s*"
    r"(?:[^()]{0,40}?,\s*)?p+\s*\.?\s*([0-9]{1,4}[^)]*)\)"
)


def carregar_citacoes(prosa: Path) -> dict:
    """rotulo ABNT normalizado -> slug da ficha (mapa explicito, nunca por semelhanca)"""
    f = prosa.parent / "citacoes.json"
    if not f.exists():
        return {}
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"AVISO: citacoes.json ilegivel: {e}", file=sys.stderr)
        return {}
    return {(k or "").strip().upper(): v for k, v in (d.get("mapa") or {}).items()}


def ancoras(texto: str, citacoes: dict):
    """(slug, pagina, posicao) de cada ancora, nas duas formas aceitas"""
    for m in ANCORA.finditer(texto):
        yield m.group(1), m.group(2).split("-")[0].split(",")[0].strip(), m.start()
    for m in ANCORA_ABNT.finditer(texto):
        rotulo = f"{m.group(1).strip()}, {m.group(2)}".upper()
        slug = citacoes.get(rotulo)
        if slug:
            yield slug, m.group(3).split("-")[0].split(",")[0].strip(), m.start()



def carregar_unidades(pasta: Path) -> dict:
    """índice (slug, pagina) -> modalidade

    O slug da ÂNCORA na prosa é o id da ficha (ex.: 'park-et-al-2022-wind-pressure-spherical-domes'),
    não o 'ficha_id' interno do JSON (ex.: 'FICHA_A03-S1_Park_2022_...'). O elo entre os dois é o
    arquivo: o _indice.json mapeia cada '*.unidades.json' ao seu ficha_id. Sem o _indice, o gate
    devolve 0 conferidas e PASS — que é o pior resultado possível: silêncio com cara de aprovação.
    """
    idx = {}
    # O elo ficha<->slug NAO e derivavel por semelhanca de texto: o unidades.json diz
    # 'FICHA_A06-S1_Velasco_Vega_2023_Thesis' e a prosa ancora por
    # 'velasco-vega-2023-thin-shell-concrete-dome'. O correto e ler o mapa EXPLICITO
    # do _indice.json (campo 'slug' por arquivo) e, quando ele nao existir, casar pelo
    # arquivo citado dentro de cada unidades.json. Sem elo explicito o gate nao adivinha:
    # ele diz SEM_MEDICAO.
    mapa_slug = {}
    meta = pasta / "_indice.json"
    if meta.exists():
        try:
            d = json.loads(meta.read_text(encoding="utf-8"))
            for f in d.get("fontes", []):
                arq = Path(str(f.get("arquivo", ""))).name
                if f.get("slug"):
                    mapa_slug[arq] = str(f["slug"]).lower()
        except Exception as e:
            print(f"AVISO: _indice.json ilegivel: {e}", file=sys.stderr)

    for p in sorted(pasta.glob("*.unidades.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"AVISO: {p.name} ilegivel: {e}", file=sys.stderr)
            continue
        if not isinstance(d, dict):
            continue
        slug = mapa_slug.get(p.name)
        if not slug:
            continue  # sem elo explicito: nao entra no indice (e o gate dira SEM_MEDICAO)
        for u in d.get("unidades") or []:
            pag = u.get("pagina")
            mod = (u.get("modalidade") or "").strip()
            if pag is None or not mod:
                continue
            idx.setdefault((slug, str(pag)), []).append((u.get("id"), mod))
    return idx


def oracao(texto: str, pos: int) -> str:
    """a oração que contém a posição — corta em ponto final, quebra ou início"""
    ini = max(texto.rfind(". ", 0, pos), texto.rfind("\n", 0, pos), 0)
    fim = texto.find(". ", pos)
    fim = len(texto) if fim < 0 else fim + 1
    return texto[ini:fim].strip()


# negacoes que INVERTEM a promocao: "sem ensaio", "nao foi medido", "nao mediu".
# Sem isto o gate le "sem ensaio" como se a prosa tivesse afirmado ensaio — falso positivo
# medido na L49 (Fuller: "as 0,78 sao afirmacao dele ... sem ensaio").
NEGACAO = re.compile(r"\b(sem|nao|nunca|tampouco|ausencia de)\s+(\w+\s+)?$")


def verbo_de(sentenca: str) -> list[str]:
    s = sentenca.lower()
    achados = []
    for grupo, verbos in (
        ("MEDICAO", VERBOS_MEDICAO),
        ("SIMULACAO", VERBOS_SIMULACAO),
        ("ALEGACAO", VERBOS_ALEGACAO),
    ):
        for v in verbos:
            for m in re.finditer(rf"\b{re.escape(v)}\b", s):
                # olha as ~25 letras anteriores: negacao ali inverte o sentido
                antes = s[max(0, m.start() - 25):m.start()]
                if re.search(r"\b(sem|nao|nunca|tampouco)\s+(\w+\s+){0,2}$", antes):
                    continue
                achados.append((grupo, v))
                break
    return achados


def medir(prosa: Path, unidades: Path) -> dict:
    texto = prosa.read_text(encoding="utf-8")
    idx = carregar_unidades(unidades)

    # mapa slug -> modalidades das unidades daquela fonte (todas as páginas)
    por_fonte: dict[str, set[str]] = {}
    for (ficha, _pag), lst in idx.items():
        for _uid, mod in lst:
            por_fonte.setdefault(ficha, set()).add(mod)

    citacoes = carregar_citacoes(prosa)
    lista_ancoras = list(ancoras(texto, citacoes))

    achados, nao_classificadas, conferidas, aproximadas = [], 0, 0, 0
    for slug, pag, pos in lista_ancoras:
        linha = texto.count("\n", 0, pos) + 1
        s = oracao(texto, pos)
        vb = verbo_de(s)

        mods = set()
        exato = True
        # a prosa cita faixas ('13-14', '186-187') e paginas sem unidade exata;
        # resolvemos a faixa e, quando a pagina nao tem unidade, usamos as unidades da
        # fonte marcando `exato=False` (a modalidade continua valendo para a fonte)
        pags = [x.strip() for x in str(pag).replace("\u2013", "-").split("-") if x.strip().isdigit()]
        for pg in pags:
            if (slug, pg) in idx:
                mods |= {m for _uid, m in idx[(slug, pg)]}
        if not mods and slug in por_fonte:
            mods = set(por_fonte[slug])
            exato = False
        if not mods:
            nao_classificadas += 1
            continue

        conferidas += 1
        if not exato:
            aproximadas += 1
        for mod in mods:
            proibidos = PROMOCAO_PROIBIDA.get(mod.upper())
            if not proibidos:
                continue
            usados = [(g, v) for g, v in vb if v in proibidos]
            if usados:
                achados.append({
                    "linha": linha,
                    "fonte": slug,
                    "pagina": pag,
                    "modalidade_da_unidade": mod,
                    "verbo_na_prosa": usados[0][1],
                    "classe": "PROMOCAO_DE_MODALIDADE",
                    "pagina_exata": exato,
                    "sentenca": s[:260],
                })

    total = len(lista_ancoras)
    # gate cego nao pode devolver PASS. Se menos da metade das ancoras encontra unidade,
    # o elo ficha<->slug esta quebrado e o silencio nao significa conformidade.
    if total == 0:
        # F02(a) do parecer externo R2: sem nenhuma ancora reconhecida o gate devolvia PASS.
        # Regex que nao casa nada nao e manuscrito conforme — e gate cego.
        veredito = "SEM_MEDICAO"
    elif total and conferidas < total / 2:
        veredito = "SEM_MEDICAO"
    elif achados:
        veredito = "FAIL"
    elif nao_classificadas or aproximadas:
        # PASS so existe quando TODA ancora casa com unidade NA PAGINA CITADA.
        # F01/F02(b) do parecer externo R2: o gate somava "unidade da mesma fonte em outra
        # pagina" na mesma coluna de "unidade na pagina" e anunciava 98 conferidas. Nao sao
        # a mesma coisa — a segunda nao prova que a pagina citada existe nem que ela diz
        # aquilo. Medido: 52 na pagina exata, 46 por fonte, 26 sem unidade.
        veredito = "PASS_PARCIAL"
    else:
        veredito = "PASS"

    return {
        "prosa": str(prosa),
        "ancoras_encontradas": total,
        "ancoras_conferidas": conferidas,
        "ancoras_sem_unidade": nao_classificadas,
        "ancoras_por_fonte": aproximadas,
        "achados": achados,
        "veredito": veredito,
    }


def self_test() -> int:
    import tempfile
    ok = 0
    with tempfile.TemporaryDirectory() as td:
        ud = Path(td) / "u"; ud.mkdir()
        # o elo ficha↔slug da âncora vem do arquivo .md da ficha: reproduzimos a
        # estrutura real (pasta fichas/ ao lado de unidades/)
        fd = Path(td) / "fichas"; fd.mkdir()
        (fd / "fonte-x.md").write_text("---\nidentificador: 10.0000/x\n---\n",
                                       encoding="utf-8")
        (ud / "X.unidades.json").write_text(json.dumps({
            "ficha_id": "FICHA_FONTE_X_teste",
            "unidades": [
                {"id": "U01", "pagina": 23, "modalidade": "RESULTADO_DO_MODELO"},
                {"id": "U02", "pagina": 30, "modalidade": "MEDIDO"},
            ],
        }), encoding="utf-8")
        (ud / "_indice.json").write_text(json.dumps({
            "fontes": [{"arquivo": "X.unidades.json", "slug": "fonte-x"}],
        }), encoding="utf-8")

        # caso 1: prosa diz "simulado" sobre resultado de modelo -> PASS
        p1 = Path(td) / "p1.md"
        p1.write_text("O atraso foi simulado `fonte-x` (p. 23) em calota fina.",
                      encoding="utf-8")
        r1 = medir(p1, ud)
        assert r1["veredito"] == "PASS" and r1["ancoras_conferidas"] == 1, r1
        ok += 1

        # caso 2: prosa diz "medido" sobre resultado de modelo -> FAIL
        p2 = Path(td) / "p2.md"
        p2.write_text("O atraso medido foi de 22,3 h `fonte-x` (p. 23).", encoding="utf-8")
        r2 = medir(p2, ud)
        assert r2["veredito"] == "FAIL", r2
        assert r2["achados"][0]["modalidade_da_unidade"] == "RESULTADO_DO_MODELO"
        ok += 1

        # caso 3: prosa diz "medida" sobre unidade MEDIDO -> PASS (não é promoção)
        p3 = Path(td) / "p3.md"
        p3.write_text("A pressão medida foi 0,9 kPa `fonte-x` (p. 30).", encoding="utf-8")
        r3 = medir(p3, ud)
        assert r3["veredito"] == "PASS" and r3["ancoras_conferidas"] == 1, r3
        ok += 1

        # caso 4 (CORRIGIDO no R2): âncora em página que não existe na fonte casava com
        # as unidades de OUTRAS páginas e o gate devolvia PASS. Isso codificava a leniência:
        # "fonte conhecida" não prova que a página 99 existe nem que ela diz aquilo.
        p4 = Path(td) / "p4.md"
        p4.write_text("O atraso foi simulado `fonte-x` (p. 99).", encoding="utf-8")
        r4 = medir(p4, ud)
        assert r4["veredito"] == "PASS_PARCIAL", r4
        assert r4["ancoras_por_fonte"] == 1 and r4["ancoras_conferidas"] == 1, r4
        ok += 1

        # caso 4c (novo no R2): manuscrito sem NENHUMA âncora reconhecida não é conforme,
        # é gate cego. Antes, total=0 dava PASS.
        p4c = Path(td) / "p4c.md"
        p4c.write_text("Texto sem âncora nenhuma, e portanto sem nada a conferir.", encoding="utf-8")
        r4c = medir(p4c, ud)
        assert r4c["veredito"] == "SEM_MEDICAO" and r4c["ancoras_encontradas"] == 0, r4c
        ok += 1

        # caso 4b: fonte desconhecida entra na contagem de não classificadas
        p4b = Path(td) / "p4b.md"
        p4b.write_text("Fonte estranha `nao-existe` (p. 9).", encoding="utf-8")
        r4b = medir(p4b, ud)
        assert r4b["ancoras_sem_unidade"] == 1 and r4b["veredito"] == "SEM_MEDICAO", r4b
        ok += 1

        # caso 5: muitas âncoras sem unidade = gate cego, não passa em silêncio
        p5 = Path(td) / "p5.md"
        p5.write_text("\n".join(f"Frase `inexistente-{i}` (p. {i})." for i in range(1, 21)),
                      encoding="utf-8")
        r5 = medir(p5, ud)
        assert r5["veredito"] == "SEM_MEDICAO", r5
        ok += 1

        # caso 7: ancora sem unidade -> PASS_PARCIAL, nunca PASS. Um gate que cobre
        # parte da prosa e diz PASS afirma cobertura que nao teve.
        import shutil
        ud7 = Path(td) / "u7"; shutil.copytree(ud, ud7)
        p7 = Path(td) / "p7.md"
        p7.write_text("A pressao medida foi 0,9 kPa `fonte-x` (p. 30). "
                      "Outra frase `fonte-sem-unidade` (p. 5).", encoding="utf-8")
        r7 = medir(p7, ud7)
        assert r7["veredito"] == "PASS_PARCIAL", r7
        assert r7["ancoras_conferidas"] == 1 and r7["ancoras_sem_unidade"] == 1, r7
        ok += 1

        # caso 6: negacao nao promove modalidade ("sem ensaio" sobre inventor -> PASS)
        p6 = Path(td) / "p6.md"
        p6.write_text("Os numeros sao afirmacao dele sobre o proprio sistema, sem ensaio "
                      "`fonte-x` (p. 23).", encoding="utf-8")
        # fonte-x p.23 e RESULTADO_DO_MODELO; "sem ensaio" nao pode virar FAIL
        r6 = medir(p6, ud)
        assert r6["veredito"] == "PASS", r6
        ok += 1

        # caso 8: citacao convencional (AUTOR, ano, p. N) medida pelo mapa citacoes.json.
        # A chave interna sai do corpo do texto; se o mapa nao existir, o gate NAO adivinha
        # e devolve SEM_MEDICAO — e isso que o caso 9 verifica.
        ud8 = Path(td) / "u8"; shutil.copytree(ud, ud8)
        (ud8.parent / "citacoes.json").write_text(json.dumps({
            "mapa": {"FONTE X, 2020": "fonte-x"}}), encoding="utf-8")
        p8 = Path(td) / "p8.md"
        p8.write_text("O atraso foi simulado (FONTE X, 2020, p. 23) em calota fina.",
                      encoding="utf-8")
        r8 = medir(p8, ud8)
        assert r8["veredito"] == "PASS" and r8["ancoras_conferidas"] == 1, r8
        assert r8["ancoras_encontradas"] == 1, r8
        ok += 1

        # caso 9: mesma prosa, sem citacoes.json -> gate cego, SEM_MEDICAO (nunca PASS)
        # pasta propria: o caso 8 escreveu citacoes.json na raiz do temp, e o caso 9 precisa
        # de um diretorio SEM mapa, senao mede o mapa do caso anterior e o teste mente.
        td9 = Path(td) / "n9"; td9.mkdir()
        ud9 = td9 / "u9"; shutil.copytree(ud, ud9)
        p9 = td9 / "p9.md"
        p9.write_text("O atraso foi simulado (FONTE X, 2020, p. 23) em calota fina.",
                      encoding="utf-8")
        r9 = medir(p9, ud9)
        assert r9["veredito"] == "SEM_MEDICAO" and r9["ancoras_encontradas"] == 0, r9
        ok += 1

    print(f"SELF-TEST: PASS ({ok} asserções)")
    return 0



def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prosa")
    ap.add_argument("--unidades")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()

    if a.self_test:
        return self_test()
    if not a.prosa or not a.unidades:
        print("erro de uso: exige --prosa e --unidades", file=sys.stderr)
        return 2

    r = medir(Path(a.prosa), Path(a.unidades))
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        print(f"PROSA={r['prosa']}")
        ex = r["ancoras_conferidas"] - r["ancoras_por_fonte"]
        print(f"ANCORAS={r['ancoras_encontradas']} PAGINA_EXATA={ex} "
              f"POR_FONTE={r['ancoras_por_fonte']} SEM_UNIDADE={r['ancoras_sem_unidade']}")
        for x in r["achados"]:
            print(f"  FAIL L{x['linha']} {x['fonte']} p.{x['pagina']} "
                  f"unidade={x['modalidade_da_unidade']} prosa='{x['verbo_na_prosa']}'")
            print(f"       {x['sentenca'][:200]}")
        print(f"VEREDITO={r['veredito']}")
    if r["veredito"] == "SEM_MEDICAO":
        print("  GATE CEGO: o elo ficha<->slug nao fecha. Isto NAO e aprovacao.")
        return 3
    if r["veredito"] == "PASS_PARCIAL":
        ex = r["ancoras_conferidas"] - r["ancoras_por_fonte"]
        t_ = r["ancoras_encontradas"]
        print(f"  PARCIAL: {ex}/{t_} ancoras com unidade NA PAGINA citada "
              f"({100*ex//t_ if t_ else 0}%); {r['ancoras_por_fonte']} casaram so a FONTE "
              f"(outra pagina); {r['ancoras_sem_unidade']} sem unidade. "
              f"Isto NAO e aprovacao do texto inteiro.")
        return 4
    return 0 if r["veredito"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
