#!/usr/bin/env python3
"""Prepara os arquivos de leitura de uma obra, preservando os MARCADORES de estrutura.

O DEFEITO QUE ESTE PROGRAMA EXISTE PARA NÃO REPETIR
Na ficha de Furtado, o arquivo de leitura foi montado filtrando só blocos `classe=='corpo'`. O
marcador "Capítulo XIV" tem 13 caracteres, foi classificado como `fragmento` pelo extrator e ficou
FORA do arquivo. O leitor, sem o marcador, deslocou a numeração em um a partir dali, e um capítulo
inteiro desapareceu da ficha.

Regra que fica: marcador de estrutura NUNCA é excluído do material de leitura. Este programa inclui
todo bloco cujo texto case com um padrão de marcador, qualquer que seja a classe atribuída.

Além disso, ele aceita um mapa explícito de seções (título → página/linha) para que a numeração não
seja adivinhada pelo leitor: quando a estrutura é conhecida, ela é declarada no arquivo.

USO
  python3 preparar_leitura.py --extrato OBRA.json --obra-id X --out-dir DIR --blocos 6
  python3 preparar_leitura.py --extrato OBRA.json --obra-id X --out-dir DIR --secoes secoes.json --blocos 6
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

# marcadores que nunca podem ser descartados do material de leitura
PADROES_MARCADOR = [
    re.compile(r"^Cap[ií]tulo\s+\S+", re.I),
    re.compile(r"^CAP[IÍ]TULO\s+\d+", re.I),
    re.compile(r"^CHAPITRE\s+\S+", re.I),
    re.compile(r"^LIVRE\s+\S+", re.I),
    re.compile(r"^LIVRO\s+\S+", re.I),
    re.compile(r"^PARTE\s+[IVX]+", re.I),
    re.compile(r"^PARTIE\s+", re.I),
    re.compile(r"^SECTION\s+", re.I),
    re.compile(r"^=====", re.I),
    re.compile(r"^\d+(\.\d+)*\.?\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ]", re.I),  # 1. / 4.2 / 12.3
    re.compile(r"^(PRIMEIRA|SEGUNDA|TERCEIRA|QUARTA|QUINTA)\s+PARTE", re.I),
    re.compile(r"^(AVERTISSEMENT|PREF[ÁA]CIO|PREFACE|INTRODU[CÇ][ÃA]O|CONCLUS[ÃA]O|AP[ÊE]NDICE|NOTAS?|SUM[ÁA]RIO|ÍNDICE)", re.I),
    re.compile(r"^\d+\.\s*[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]", re.I),  # 1. La integración
]


def eh_marcador(texto: str) -> bool:
    t = texto.strip()
    if not t or len(t) > 110:
        return False
    return any(p.search(t) for p in PADROES_MARCADOR)


def normalizar(d: dict) -> tuple[list[dict], str]:
    if d["ancoragem"] == "pdf_bloco":
        bl = []
        for p in d["conteudo"]:
            for b in p["blocos"]:
                b = dict(b)
                b["pagina"] = p["pagina"]
                bl.append(b)
        return bl, "pagina"
    # texto_plano: garante ordenação por linha
    bl = sorted(d["conteudo"], key=lambda b: b.get("linha", 0))
    return bl, "linha"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--extrato", required=True)
    ap.add_argument("--obra-id", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--blocos", type=int, default=6)
    ap.add_argument("--secoes", help="json com [{n, titulo, pagina|linha}] — estrutura conhecida")
    a = ap.parse_args(argv)

    d = json.loads(Path(a.extrato).read_text(encoding="utf-8"))
    bl, chave = normalizar(d)
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)

    # material de leitura: corpo + marcadores (marcador NUNCA é descartado)
    uteis = [b for b in bl if b.get("classe") == "corpo" or eh_marcador(b["texto"])]
    marcadores = [b for b in uteis if eh_marcador(b["texto"])]

    total = len(uteis)
    por_bloco = max(1, (total + a.blocos - 1) // a.blocos)
    resumo = []
    for i in range(a.blocos):
        fatia = uteis[i * por_bloco:(i + 1) * por_bloco]
        if not fatia:
            continue
        ini, fim = fatia[0][chave], fatia[-1][chave]
        linhas = [f"[{chave[0]}.{b[chave]}] {b['texto']}" for b in fatia]
        # cabeçalho: marcadores que caem nesta faixa, para o leitor não adivinhar a estrutura
        cab = [f"# BLOCO {chr(65+i)} — {a.obra_id}",
               f"# faixa: {chave} {ini} a {fim} ({len(fatia)} blocos, de {total} no total)",
               "# Marcação: cada linha traz [pagina.N] ou [linha.N] — o NNN é a ÂNCORA que você deve citar.",
               "# REGRA: leia SOMENTE este arquivo. NÃO abra o extrato nem outro arquivo da obra.",
               ""]
        # seções conhecidas dentro da faixa
        if a.secoes:
            secs = json.loads(Path(a.secoes).read_text(encoding="utf-8"))
            dentro = [s for s in secs if ini <= s.get(chave, s.get("pagina", s.get("linha", -1))) <= fim]
            if dentro:
                cab.append("# SEÇÕES NESTE BLOCO (numeração declarada — não invente outra):")
                for s in dentro:
                    cab.append(f"#   {s['n']} — {s['titulo']}  (a partir de {chave} {s[chave]})")
                cab.append("")
        cab.append("# MARCADORES DE ESTRUTURA ENCONTRADOS NESTE BLOCO:")
        for m in marcadores:
            if ini <= m[chave] <= fim:
                cab.append(f"#   {chave} {m[chave]}: {m['texto'].strip()[:90]}")
        cab.append("")
        p = out / f"{a.obra_id}-bloco{chr(65+i)}.txt"
        p.write_text("\n".join(cab + linhas), encoding="utf-8")
        resumo.append((p.name, ini, fim, len(fatia), p.stat().st_size))

    print(f"{a.obra_id}: {total} blocos úteis · {len(marcadores)} marcadores PRESERVADOS · "
          f"{chave} {uteis[0][chave]}–{uteis[-1][chave]}")
    for nome, ini, fim, n, tam in resumo:
        print(f"  {nome:<34} {chave} {ini:>5}–{fim:<5} {n:>5} blocos  {tam:>9,} B")
    if not marcadores:
        print("  ⚠ NENHUM marcador de estrutura reconhecido — a numeração terá de vir de --secoes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
