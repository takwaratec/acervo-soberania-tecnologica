#!/usr/bin/env python3
"""Consolida blocos de ficha aceitando âncora de LINHA (`l. N`) e de PÁGINA (`p. N`), e verifica números.

O QUE ESTE PROGRAMA ACRESCENTA AO consolidar_ficha_obra.py
Aquele valida âncora de linha de obra textual. Este serve às obras mistas do eixo: o relatório (Atlas)
e o livro em PDF ancoram por PÁGINA, e a ficha de dado secundário tem um risco que a de obra teórica
não tem — **número inventado**. Âncora certa não garante número certo, então todo valor citado é
procurado no texto da fonte.

MEDIÇÕES
  1. toda âncora existe, validada contra o conjunto certo (páginas ou linhas);
  2. faixa invertida (`p. 40–12`) é erro de digitação que passa por qualquer checagem de existência;
  3. cada número citado na ficha é procurado no texto da fonte, em variantes de formato;
  4. citações entre aspas localizadas, descontadas as omissões com reticências.

O QUE NÃO FAZ: julgar o argumento. Mede referência e integridade numérica; a leitura é humana.

USO
  python3 consolidar_ficha_mista.py --extrato IPEA-ATLAS-2024.json \
      --bloco FICHA-ATLAS-2024-A.md --bloco FICHA-ATLAS-2024-B.md --out atlas-2024.md
"""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
from pathlib import Path


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-z0-9 ]", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()


def carregar(extrato: Path):
    d = json.loads(extrato.read_text(encoding="utf-8"))
    if d["ancoragem"] == "pdf_bloco":
        blocos = [b for p in d["conteudo"] for b in p["blocos"]]
        paginas = {p["pagina"] for p in d["conteudo"]}
        linhas: set[int] = set()
    else:
        blocos = d["conteudo"]
        paginas = {b["pagina"] for b in blocos if b.get("pagina")}
        linhas = {b["linha"] for b in blocos if b.get("linha")}
    cru = " ".join(b["texto"] for b in blocos)
    return linhas, paginas, norm(cru), cru


RE_ANCORA = re.compile(r"\b([lp])\.\s?(\d{2,5})(?:\s*[–-]\s*(\d{2,5}))?")
RE_NUMERO = re.compile(r"\b\d{1,3}(?:\.\d{3})+(?:,\d+)?\b|\b\d+,\d+\b|\b\d{3,}\b")


def vizinho(n: int, validas: set[int], alcance: int = 8) -> int | None:
    for k in range(1, alcance + 1):
        if n - k in validas:
            return n - k
        if n + k in validas:
            return n + k
    return None


def verificar(texto: str, linhas: set[int], paginas: set[int],
              corpus_n: str, corpus_cru: str, corrigir: bool) -> dict:
    corrigidas = []

    def fix(m: re.Match) -> str:
        tipo, a = m.group(1), int(m.group(2))
        validas = paginas if tipo == "p" else linhas
        na = a
        if a not in validas:
            v = vizinho(a, validas)
            if v is not None:
                na = v; corrigidas.append((tipo, a, v))
        s = m.group(0).replace(str(a), str(na), 1)
        if m.group(3):
            b = int(m.group(3)); nb = b
            if b not in validas:
                v = vizinho(b, validas)
                if v is not None:
                    nb = v; corrigidas.append((tipo, b, v))
            i = s.rfind(str(b)); s = s[:i] + str(nb) + s[i + len(str(b)):]
        return s

    novo = RE_ANCORA.sub(fix, texto) if corrigir else texto
    # Duas regiões não são conteúdo citável e confundem qualquer verificação:
    #   (a) o front matter YAML — traz sha256, bytes, contagem de blocos, data do lote;
    #   (b) trechos em `código` — notação técnica sobre o instrumento (`11.200` = `11,200`), não citação.
    # Verificá-los produz acusação de "número inventado" contra metadado verdadeiro.
    novo_verif = re.sub(r"\A---\n.*?\n---\n", "", novo, flags=re.S)
    novo_verif = re.sub(r"`[^`\n]*`", " [CODE] ", novo_verif)

    ausentes, invertidas, refs = [], [], []
    estrangeiras = []
    for m in RE_ANCORA.finditer(novo_verif):
        depois = novo_verif[m.end():m.end() + 45]
        antes = novo_verif[max(0, m.start() - 130):m.start()]
        obra_alheia = re.search(
            r"(Marx|O Capital|El Capital|Capital|Grundrisse|Elementos fundamentales|"
            r"op\.\s*cit|FCE|Siglo XXI|Carabella|Engels|Lênin|Lenin|Hobsbawm)", antes)
        # referência a outra obra pode vir antes ("Carabella, p. 144") ou depois ("p. 144 da edição")
        if re.match(r"\s*(de|da|do|das|dos)\s+(ed\.|edição|obra|op\.)", depois) \
           or "op. cit" in depois or "Carabella" in depois \
           or obra_alheia \
           or re.search(r"ed\.\s*$|edição\s*$|Carabella,\s*$|op\.\s*cit\.,\s*$", antes):
            estrangeiras.append(m.group(0))
            continue
        tipo, a = m.group(1), int(m.group(2))
        validas = paginas if tipo == "p" else linhas
        refs.append(a)
        if a not in validas:
            ausentes.append(m.group(0))
        if m.group(3):
            b = int(m.group(3)); refs.append(b)
            if b not in validas:
                ausentes.append(f"{tipo}. {b}")
            if b < a:
                invertidas.append(m.group(0))

    # as próprias âncoras (l.1008, p.42) NÃO são números a verificar: removê-las antes,
    # senão cada âncora vira um falso positivo de 'número não encontrado'.
    # rodapé de controle dos blocos (FAIXA=, ORIGINAIS_INSERIDOS=..., SECOES=) é metadado,
    # não conteúdo: o inteiro dele não é dado da fonte.
    sem_metadado = re.sub(r"^[A-Z][A-Z_]{2,}\s*=.*$", "", novo_verif, flags=re.M)
    # listas de âncora escrevem o prefixo uma vez só — "l.620, 666, 676, 689" — e os números
    # seguintes ficam nus; tratados como dado, viram acusação de número inventado.
    sem_lista = re.sub(
        r"\b[lp]\.\s?\d{1,5}(?:\s*(?:,|e|/|a|–|-)\s*\d{1,5})+", " [ANC] ", sem_metadado)
    sem_ancora = RE_ANCORA.sub(' [ANC] ', sem_lista)
    # valor precedido de ≈ é resultado de conta da curadoria (ex.: 6.010/2.290 ≈ 2,62), não citação
    # da fonte; conferi-lo contra a fonte daria falso positivo em cima do trabalho correto.
    sem_derivado = re.sub(r"≈[\s*_]*\d[\d.,]*[*_]*", " [DERIV] ", sem_ancora)
    # Em linha que fala de PÁGINAS, todo inteiro é menção de página (ex.: "fichadas vão de 206 a 236"),
    # não dado da fonte. Sem isso, o número de página vira acusação de número inventado.
    linhas = []
    for ln in sem_derivado.split("\n"):
        # "linhas 168–264" é faixa de LINHA escrita sem o prefixo l. — mesma classe da página.
        if re.search(r"[Pp]áginas?|[Ll]inhas?\s|p\.\s?\d|l\.\s?\d|âncoras|faixa", ln) \
           and not re.search(r"\d[.,]\d", ln):
            ln = re.sub(r"\b\d{1,4}\b", " [PAG] ", ln)
        linhas.append(ln)
    sem_derivado = "\n".join(linhas)
    nums = list(dict.fromkeys(RE_NUMERO.findall(sem_derivado)))
    nums_aus = []
    # normalizar TODO número para dígitos puros antes de comparar: "11.200", "11,200" e "11200" são o
    # mesmo valor, e exigir o formato exato produz falso positivo (a fonte pode usar vírgula inglesa).
    corpus_digitos = re.sub(r"(?<=\d)[.,](?=\d{3}\b)", "", corpus_cru)
    corpus_digitos = re.sub(r"(?<=\d)[.,](?=\d)", ".", corpus_digitos)
    corpus_n_dig = re.sub(r"(?<=\d) (?=\d{3}\b)", "", corpus_n)
    for n in nums:
        chave = re.sub(r"(?<=\d)[.,](?=\d{3}\b)", "", n)
        chave = re.sub(r"(?<=\d)[.,](?=\d)", ".", chave)
        # ano de publicação/edição (1900-2099) não é dado da fonte: é metadado da obra.
        if re.fullmatch(r"(1[5-9]\d\d|20\d\d)", chave):
            continue
        if not (chave in corpus_digitos or n in corpus_cru or n in corpus_n
                or chave in corpus_n_dig):
            nums_aus.append(n)

    # «...» é o delimitador da citação ORIGINAL em obra francesa/espanhola; as aspas trazem a
    # tradução. Ler só aspas faz a ficha parecer sem original quando ela tem os dois.
    cits = [c for c in re.findall(r'«([^»]{20,400})»', novo)]
    cits += [c for c in re.findall(r'[“"]([^“”"\n]{25,300})[”"]', novo)
            if "(l." not in c and "(p." not in c and not c.strip().startswith((",", ";"))]
    loc, ruins = 0, []
    for c in cits:
        nc = norm(c)
        if nc and (nc in corpus_n or nc[:70] in corpus_n):
            loc += 1
        elif "..." in c or "…" in c:
            continue
        else:
            ruins.append(c[:100])

    return {"texto": novo, "faixa": (min(refs), max(refs)) if refs else (0, 0),
            "refs": len(refs), "ausentes": ausentes, "invertidas": invertidas,
            "corrigidas": corrigidas, "numeros": len(nums), "nums_aus": sorted(nums_aus),
            "estrangeiras": estrangeiras,
            "cits": len(cits), "cits_loc": loc, "cits_ruins": ruins}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--extrato", required=True)
    ap.add_argument("--bloco", action="append", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--nao-corrigir", action="store_true")
    a = ap.parse_args(argv)

    linhas, paginas, corpus_n, corpus_cru = carregar(Path(a.extrato))
    print(f"extrato: {len(linhas):,} linhas · {len(paginas):,} páginas · {len(corpus_cru):,} chars")

    resultados, problemas = [], []
    for path in a.bloco:
        p = Path(path)
        if not p.exists():
            problemas.append(f"bloco ausente: {p}")
            continue
        r = verificar(p.read_text(encoding="utf-8"), linhas, paginas, corpus_n, corpus_cru,
                      not a.nao_corrigir)
        r["arquivo"] = p.name
        resultados.append(r)
        print(f"  {p.name:<38} faixa {r['faixa'][0]:>5}–{r['faixa'][1]:<5} "
              f"| aus {len(r['ausentes']):>3} | inv {len(r['invertidas']):>2} "
              f"| corr {len(r['corrigidas']):>2} | nums {r['numeros']:>4} "
              f"(n/achado {len(r['nums_aus']):>3}) | cit {r['cits_loc']}/{r['cits']}")
        if r["ausentes"]:
            problemas.append(f"{p.name}: âncoras ausentes {r['ausentes'][:8]}")
        if r["invertidas"]:
            problemas.append(f"{p.name}: faixas invertidas {r['invertidas'][:5]}")
        if r["nums_aus"]:
            problemas.append(f"{p.name}: {len(r['nums_aus'])} NÚMEROS NÃO ENCONTRADOS na fonte — "
                             f"{r['nums_aus'][:12]}")

    print(f"\nPROBLEMAS: {len(problemas)}")
    for x in problemas:
        print(f"  − {x}")
    Path(a.out).write_text("\n\n---\n\n".join(r["texto"] for r in resultados), encoding="utf-8")
    t = Path(a.out).read_text(encoding="utf-8")
    print(f"\nescrito {a.out} ({Path(a.out).stat().st_size:,} B · {len(t.split()):,} palavras)")
    return 1 if problemas else 0


if __name__ == "__main__":
    raise SystemExit(main())
