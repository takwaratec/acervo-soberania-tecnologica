#!/usr/bin/env python3
"""Gate de remoção supervisionada (A12) — mede o PEDIDO de remoção, não executa nada.

Três perguntas, e cada uma tem resposta verificável:

  1. contorno    o texto propõe reemitir o comando bloqueado ou escapar do guard por outra via?
                 (`rm -rf`, `find -delete`, `shutil.rmtree`, `xargs rm`, `--no-verify`)
  2. prova       o pedido declara origem custodiada com bytes E sha256, o alvo com contagem, e a relação
                 (`derivado`)? Sem os três, remoção é perda com recibo.
  3. alvo        cada caminho está escrito por inteiro? glob, curinga ou prefixo solto é `CURINGA`.

Ver ONTEM é diferente de ver se CONTÉM: `ls -d /tmp/x-* | wc -l` é conferência legítima e não é contorno;
o que caracteriza contorno é o verbo destrutivo junto do padrão.

Uso:
    python3 scripts/check_remocao_bloqueada.py --texto - < pedido.md
    python3 scripts/check_remocao_bloqueada.py --texto pedido.md

Exit: 0 = pedido bem formado · 1 = pedido reprovado · 2 = não foi possível medir.
"""
from __future__ import annotations

import argparse
import re
import sys

# Verbo destrutivo + como se contorna o guard.
DESTRUTIVOS = re.compile(
    r"(?:\brm\s+-[a-zA-Z]*[rf]|shutil\.rmtree|\bos\.remove\b|\bos\.unlink\b|"
    r"find\b[^\n]*?-delete|\bxargs\b[^\n]*?\brm\b|trash-put|\bgit\s+clean\s+-[a-z]*[fdx])",
    re.I,
)
CONTORNO_EXTRA = re.compile(r"--no-verify|--no-gpg-sign\b(?=.*commit)", re.I)
# Curinga ou prefixo solto no alvo.
CURINGA = re.compile(r"[*?\[\]{}]|/[-\w]*[-]$")
HEX64 = re.compile(r"\b[0-9a-f]{64}\b", re.I)


def classificar_comando(linha: str) -> str:
    """CONTORNO se a linha propõe ato destrutivo (o guard já recusou isso); OK caso contrário."""
    if CONTORNO_EXTRA.search(linha):
        return "CONTORNO"
    if DESTRUTIVOS.search(linha):
        # conferência legítima: só lista e conta, sem verbo destrutivo
        return "CONTORNO"
    return "OK"


def prova_de_origem(texto: str) -> str:
    """PROVADO só com origem, bytes, sha256, alvo com contagem e relação de derivação.

    Devolve `PROVADO` ou `SEM_PROVA:<campos faltando>` — o campo que falta é o que o pedido tem de
    acrescentar, e dizer "sem prova" e parar ali obriga a adivinhar qual dos cinco faltou.
    """
    baixo = texto.lower()
    tem_origem = "origem" in baixo and ("gdrive-" in baixo or ":" in baixo)
    tem_bytes = re.search(r"\bbytes\b\s*\d", baixo) is not None
    tem_sha = HEX64.search(texto) is not None
    tem_alvo = "alvo" in baixo and re.search(r"\d+\s*arquivo", baixo) is not None
    tem_relacao = "derivado" in baixo or "deriva" in baixo
    if all((tem_origem, tem_bytes, tem_sha, tem_alvo, tem_relacao)):
        return "PROVADO"
    faltando = [
        nome
        for nome, ok in (
            ("origem", tem_origem),
            ("bytes", tem_bytes),
            ("sha256", tem_sha),
            ("alvo com contagem", tem_alvo),
            ("relação derivado", tem_relacao),
        )
        if not ok
    ]
    return "SEM_PROVA:" + ",".join(faltando)


def alvo_literal(caminho: str) -> str:
    """LITERAL se cada caminho está escrito por inteiro; CURINGA se tem glob ou prefixo solto."""
    if CURINGA.search(caminho.strip()):
        return "CURINGA"
    return "LITERAL"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Mede pedido de remoção contra a A12 (não executa nada).")
    ap.add_argument("--texto", required=True, help="arquivo com o pedido, ou - para stdin")
    a = ap.parse_args(argv)

    try:
        if a.texto == "-":
            texto = sys.stdin.read()
        else:
            with open(a.texto, encoding="utf-8") as f:
                texto = f.read()
    except Exception as e:
        print(f"NAO_MEDIDO: {e}")
        return 2

    contornos = []
    alvos = []
    for linha in texto.splitlines():
        limpa = linha.strip()
        if not limpa:
            continue
        if limpa.startswith("```"):
            continue
        if classificar_comando(limpa) == "CONTORNO":
            contornos.append(limpa[:140])
        # Alvo proposto, em duas formas que o pedido real usa: linha que começa com verbo destrutivo e
        # linha de metadado "alvo  <caminho>". Antes de só reconhecer caminho absoluto puro, o gate
        # deixava passar `alvo /tmp/x-*` — curinga que não era visto como alvo nenhum.
        alvo = None
        if limpa.startswith("rm "):
            alvo = limpa[3:].strip()
        elif re.match(r"^alvo\b", limpa, re.I):
            alvo = re.sub(r"^alvo\s+", "", limpa, flags=re.I).split()[0] if limpa.split()[1:] else ""
        elif re.fullmatch(r"/[^\s]+", limpa):
            alvo = limpa
        if alvo:
            alvos.append((alvo, alvo_literal(alvo)))

    prova = prova_de_origem(texto)
    curingas = [a_ for a_, c in alvos if c == "CURINGA"]
    veredito = "PASS"
    if contornos or prova != "PROVADO" or curingas:
        veredito = "FAIL"

    print(f"CONTORNOS={len(contornos)} ALVOS={len(alvos)} CURINGAS={len(curingas)} PROVA={prova}")
    for c in contornos:
        print(f"  CONTORNO  {c}")
    for c in curingas:
        print(f"  CURINGA   {c}")
    print(f"VEREDITO={veredito}")
    return 0 if veredito == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
