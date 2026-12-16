#!/usr/bin/env python3
"""Constrói o REGISTRO_DE_COBERTURA_DO_EIXO.json lendo as FICHAS, não uma lista à mão.

Por que este programa existe
----------------------------
O registro de custódia da peça era escrito à mão e cobria 25 obras, enquanto 69 fichas do eixo declaram
`arquivo_caminho` + `arquivo_sha256`. A consequência foi um estado da arte que citava 13 de 41 obras
citáveis e punha na lista de lacunas obras que estavam em custódia — o inverso do que o registro existe
para fazer. Lista mantida à mão sempre fica para trás; a régua é: **o registro se deriva das fichas**.

Regra de citação (a que o soberano fixou)
-----------------------------------------
Só se cita obra em regime CITAVEL: binário presente no caminho declarado, sha256 conferido contra o
arquivo e ao menos uma âncora conferível no corpo. Fora disso a obra não entra no argumento em nenhuma
forma — nem como ressalva, nem como `apud`.

Classes
-------
CITAVEL                  arquivo existe + sha confere + tem âncora
CUSTODIADO_SEM_ANCORA     arquivo existe + sha confere + ficha sem âncora  -> não citável até ancorar
SHA_DIVERGENTE           arquivo existe, sha declarado != sha real          -> defeito de registro
CAMINHO_MORTO            declara caminho, arquivo não está lá              -> custódia a restaurar
SEM_CUSTODIA_DECLARADA    nem caminho nem sha                              -> registro de leitura

Uso: python3 construir_registro_de_cobertura.py [--json]
Sai com rc=1 se houver SHA_DIVERGENTE ou CAMINHO_MORTO (defeito, não classe de repouso).
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EIXO = AQUI.parent
SAIDA = AQUI / "REGISTRO_DE_COBERTURA_DO_EIXO.json"

GAVETAS = [
    "soberania-social", "habitacao-social", "grandes-obras-amazonia", "reforma-agraria-agrofloresta",
    "fundamentos", "cooperacao-brasil-china", "politica-habitacional", "percecao-social",
    "respaldo-academico", "arquitetura-vernacular", "avaliacao-pos-ocupacao", "bioeconomia-amazonica",
]
ANCORA = re.compile(r"\((?:cf\.\s*)?(?:p\.|l\.)\s*\d+")


def campos(fm: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for linha in fm.splitlines():
        if ":" in linha and not linha.startswith((" ", "\t")):
            k, v = linha.split(":", 1)
            out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def main() -> int:
    fichas: list[dict] = []
    for g in GAVETAS:
        pasta = EIXO / g
        if not pasta.exists():
            continue
        for p in sorted(pasta.glob("*.md")):
            t = p.read_text(encoding="utf-8", errors="replace")
            m = re.match(r"^---\n(.*?)\n---", t, re.S)
            # O objeto do eixo é FONTE, não "ficha": documento institucional de fonte primária (relatório de CPI,
            # acórdão) tem binário, hash e âncora como qualquer ficha e sustenta citação. Filtrar só por
            # "ficha" escondia a CPI das ONGs do registro e o portão a leria como obra inexistente.
            if not m or not re.search(r"^tipo_documental:\s*(ficha|documento-institucional|documento-historico|"
                                      r"norma-ou-regulamento|fonte-primaria-privada|documento-de-patente|"
                                      r"laudo-ou-certificado-de-ensaio)", m.group(1), re.M):
                continue
            fm = campos(m.group(1))
            corpo = t[m.end():]
            caminho, sha = fm.get("arquivo_caminho", ""), fm.get("arquivo_sha256", "")
            ancoras = len(ANCORA.findall(corpo))
            existe = bool(caminho) and Path(caminho).exists()
            sha_ok = False
            if existe and sha:
                try:
                    sha_ok = hashlib.sha256(Path(caminho).read_bytes()).hexdigest() == sha
                except OSError:
                    sha_ok = False

            # Resenha não é a obra: o binário em custódia é o texto de terceiro sobre o livro, e a
            # paginação dele não é a do autor resenhado. Citar por página aqui seria apud disfarçado.
            natureza = fm.get("natureza_da_evidencia", "") or fm.get("fonte_primaria", "")
            if "resenha" in natureza.lower():
                classe = "RESENHA_NAO_CITAVEL"
            elif existe and sha_ok and ancoras > 0:
                classe = "CITAVEL"
            elif existe and sha_ok:
                classe = "CUSTODIADO_SEM_ANCORA"
            elif bool(sha) and existe and not sha_ok:
                classe = "SHA_DIVERGENTE"
            elif caminho and not existe:
                classe = "CAMINHO_MORTO"
            else:
                classe = "SEM_CUSTODIA_DECLARADA"

            fichas.append({
                "gaveta": g, "arquivo": p.name, "titulo": fm.get("titulo", ""),
                "ano": fm.get("ano", ""), "classe": classe,
                "ancoras": ancoras, "caminho": caminho, "sha256": sha,
                "sha_confere": sha_ok, "arquivo_paginas": fm.get("arquivo_paginas", ""),
            })

    contagem: dict[str, int] = {}
    for f in fichas:
        contagem[f["classe"]] = contagem.get(f["classe"], 0) + 1

    reg = {
        "schema": "TAKWARATEC/COBERTURA_EIXO/2",
        "gerado_em": "2026-12-05",
        "gerado_por": "construir_registro_de_cobertura.py (deriva das fichas, não de lista à mão)",
        "regra_de_citacao": (
            "Só se cita obra em regime CITAVEL: binário no caminho declarado, sha256 conferido contra o "
            "arquivo e ao menos uma âncora conferível no corpo. Obra fora disso não entra no argumento em "
            "nenhuma forma — nem como ressalva, nem como apud."),
        "classes": {
            "CITAVEL": "arquivo existe + sha confere + âncora",
            "CUSTODIADO_SEM_ANCORA": "arquivo existe + sha confere, ficha sem âncora — não citável até ancorar",
            "SHA_DIVERGENTE": "sha declarado não corresponde ao arquivo — defeito de registro",
            "CAMINHO_MORTO": "declara caminho, arquivo ausente — custódia a restaurar",
            "SEM_CUSTODIA_DECLARADA": "nem caminho nem sha — registro de leitura",
            "RESENHA_NAO_CITAVEL": "binário é resenha da obra, não a obra — não citável por página",
        },
        "totais": {"fichas": len(fichas), **contagem},
        "fichas": fichas,
    }
    SAIDA.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"fichas medidas: {len(fichas)}")
    for k, v in sorted(contagem.items(), key=lambda kv: -kv[1]):
        print(f"  {k:24} {v}")
    print(f"\nescrito {SAIDA} ({SAIDA.stat().st_size} B)")

    defeito = contagem.get("SHA_DIVERGENTE", 0) + contagem.get("CAMINHO_MORTO", 0)
    if defeito:
        print(f"\nFALHA — {defeito} ficha(s) com defeito de registro (sha divergente ou caminho morto).")
        return 1
    print("\nOK — nenhuma ficha com defeito de registro.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
