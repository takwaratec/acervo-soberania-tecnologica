"""Verificador do pacote de auditoria.

Existe por um defeito medido: na rodada de conferencia o auditor recebeu uma copia do portao
ANTERIOR ao endurecimento, concluiu FURO_8=NAO_RESOLVIDO (fail-open) e estava certo — a copia
em material/ divergia do original em docs/analyses/soberania-social/.

Este script falha quando:
  1. uma copia em material/ diverge, byte a byte, do original no repositorio;
  2. um objeto publicado (PUBLICADO_<slug>.md) diverge do arquivo do repositorio;
  3. um arquivo citado no FOCO/BRIEF/ACATAMENTO nao existe no pacote.

Uso: python3 conferir_pacote.py
Saida: rc=0 tudo confere; rc=1 com a lista do que nao confere.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MAT = AQUI / "material"
RAIZ = AQUI.parent.parent.parent          # raiz do worktree da PR
REPO = RAIZ / "docs" / "analyses" / "soberania-social"

# copia em material/ -> original no repositorio
ESPELHOS = {
    "portao_custodia_e_citacao.py": REPO / "portao_custodia_e_citacao.py",
    "gerar_html_estado_da_arte_soberania.py": REPO / "gerar_html_estado_da_arte_soberania.py",
    "rastrear_eixo_social.py": REPO / "rastrear_eixo_social.py",
    "casar_ficha_binario.py": REPO / "casar_ficha_binario.py",
    "ESTADO_DA_ARTE_SOBERANIA_SOCIAL.md": REPO / "ESTADO_DA_ARTE_SOBERANIA_SOCIAL.md",
    "ESCOPO_DA_PR.md": REPO / "ESCOPO_DA_PR.md",
    "CUSTODIA_64.json": REPO / "CUSTODIA_64.json",
    "RASTREIO_EIXO_SOCIAL.json": REPO / "RASTREIO_EIXO_SOCIAL.json",
    "VINCULO_FICHA_BINARIO.json": REPO / "VINCULO_FICHA_BINARIO.json",
}

falhas: list[str] = []


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


for copia, original in ESPELHOS.items():
    c = MAT / copia
    if not c.exists():
        falhas.append(f"AUSENTE no pacote: {copia}")
        continue
    if not original.exists():
        falhas.append(f"original nao existe no repositorio: {original.relative_to(RAIZ)}")
        continue
    if sha(c) != sha(original):
        falhas.append(
            f"DIVERGENTE: material/{copia} != {original.relative_to(RAIZ)} "
            f"({sha(c)[:12]} vs {sha(original)[:12]})")

# objeto publicado das fichas
for pub in MAT.glob("PUBLICADO_*.md"):
    slug = pub.name.removeprefix("PUBLICADO_")
    original = REPO / slug
    if not original.exists():
        falhas.append(f"PUBLICADO_{slug} sem original em docs/analyses/soberania-social/")
    elif sha(pub) != sha(original):
        falhas.append(f"DIVERGENTE: material/{pub.name} != {original.relative_to(RAIZ)}")

# o instrumento tem de conter a conferencia de linha (o defeito que o auditor achou)
portao = (MAT / "portao_custodia_e_citacao.py")
if portao.exists():
    txt = portao.read_text(encoding="utf-8")
    for marca in ("arquivo_extracao", "linhas_nao_custodiadas", "CIT_L"):
        if marca not in txt:
            falhas.append(
                f"portao em material/ nao implementa a conferencia de linha (falta '{marca}') — "
                "versao anterior empacotada por engano")

# arquivos citados nos documentos do pacote
for doc in ("BRIEF.md", "FOCO_CONFERENCIA.md", "ACATAMENTO.md", "EMENDA_BRIEF.md"):
    p = AQUI / doc
    if not p.exists():
        continue
    for alvo in re.findall(r"`(material/[^`\s]+|[A-Z][A-Z0-9_]+\.(?:md|json|txt|py|patch))`",
                           p.read_text(encoding="utf-8")):
        nome = alvo.split("/")[-1]
        if not alvo.startswith("material/") and not re.match(
                r"(PUBLICADO_|DIFF_|SAIDA_|CONTROLE_|HASHES|ARQUIVOS_)", nome):
            continue
        if not (MAT / nome).exists() and not (AQUI / nome).exists():
            falhas.append(f"{doc} cita '{alvo}' e o arquivo nao existe no pacote")

if falhas:
    print(f"PACOTE INCOMPLETO — {len(falhas)} problema(s):")
    for f in falhas:
        print("  -", f)
    sys.exit(1)

print(f"PACOTE CONFERE — {len(ESPELHOS)} copias identicas ao repositorio, "
      f"{len(list(MAT.glob('PUBLICADO_*.md')))} objetos publicados conferidos, "
      "instrumento com a conferencia de linha presente.")
