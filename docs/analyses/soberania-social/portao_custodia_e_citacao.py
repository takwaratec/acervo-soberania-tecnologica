"""Portão de custódia e citação: sem binário provado e sem página de original, não se cita.

Mede a peça contra CUSTODIA_E_CITACAO_EIXO.json e reprova quando:

  1. a peça cita obra em regime SEM_BINARIO, SCAN_SEM_TEXTO ou PAGINACAO_DIVERGENTE;
  2. a citação de obra em PAGINA_DE_ORIGINAL não usa p. N (a regra é página de original);
  3. a citação de obra em LINHA_DE_EXTRATO não usa l. N (a exceção tem forma própria);
  4. o localizador declarado não foi provado na página impressa — compara contra
     PROVA_CITACOES.json, que é a evidência por token;
  5. contagem declarada no front matter diverge do medido.

Uso: python3 portao_custodia_e_citacao.py <peca.md> [--registro <saida.json>]
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CUST = json.load(open(AQUI / "CUSTODIA_E_CITACAO_EIXO.json", encoding="utf-8"))
REGIME = {o["obra"]: o["regime"] for o in CUST["obras"]}
PROVA_PATH = AQUI / "PROVA_CITACOES.json"
PROVA = json.load(open(PROVA_PATH, encoding="utf-8")) if PROVA_PATH.exists() else []
PROVADAS = {(p["obra"], str(p["token"]), p["pagina_declarada"]) for p in PROVA
            if p.get("estado") == "PROVADO"}

TXT = Path(sys.argv[1])
txt = TXT.read_text(encoding="utf-8")
fm_raw, corpo = txt.split("---\n", 2)[1], txt.split("---\n", 2)[2]
fm: dict[str, str] = {}
for linha in fm_raw.splitlines():
    if ":" in linha and not linha.startswith(" "):
        k, v = linha.split(":", 1)
        fm[k.strip()] = v.strip().strip('"')

CIT = re.compile(
    r"\((?P<autor>[A-ZÉÁÍÓÚÂÊÔÃÕÇ][\w\.\s e&]{2,28}?)\s+(?P<ano>\d{4}),\s*"
    r"(?P<loc>(?:p\.|l\.)\s*\d+(?:\s*[–-]\s*\d+)?(?:\s*,\s*(?:p\.|l\.)\s*\d+)?)\)")

falhas: list[str] = []
citadas: set[str] = set()
n_p = n_l = 0

for m in CIT.finditer(corpo):
    autor, ano, loc = m.group("autor").strip(), m.group("ano"), m.group("loc")
    obra = next((o for o in REGIME if o.startswith(autor) and ano in o), None)
    if obra is None:
        falhas.append(f"citação de obra fora do registro: {autor} {ano}")
        continue
    citadas.add(obra)
    reg = REGIME[obra]
    if reg in ("SEM_BINARIO", "SCAN_SEM_TEXTO", "PAGINACAO_DIVERGENTE"):
        falhas.append(f"{obra} citada, mas o regime é {reg}")
        continue
    if reg == "PAGINA_DE_ORIGINAL":
        if not loc.startswith("p."):
            falhas.append(f"{obra} é PAGINA_DE_ORIGINAL e a citação não usa p.: {loc}")
            continue
        n_p += 1
        for num in re.findall(r"\d+", loc):
            if str(autor) and (obra, str(int(num)), int(num)) in PROVADAS:
                continue
            if not any(p[0] == obra and p[2] == int(num) for p in PROVADAS):
                falhas.append(f"{obra} p. {num}: página não provada em PROVA_CITACOES.json")
    else:  # LINHA_DE_EXTRATO
        if not loc.startswith("l."):
            falhas.append(f"{obra} é LINHA_DE_EXTRATO e a citação não usa l.: {loc}")
            continue
        n_l += 1

# regime de custódia declarado: frase de conferência sem arquivo é o defeito que a auditoria derruba
PAGINAS = re.compile(r"\bp{1,2}\.\s*(\d{1,3})(?:\s*[-–]\s*(\d{1,3}))?")
REGIMES_LICITOS = {"pagina-de-original", "linha-de-extrato", "custodia-sem-ocr",
                   "citacao-por-secao-xml", "sintese-sem-ancora", "custodia-parcial",
                   "referencia-bibliografica", "citacao-encadeada-apud",
                   "leitura-humana-exemplar-fisico", "fonte-secundaria-oficial"}
LINGUAGEM_DE_LEITURA = ("integral conferido", "conferido integralmente", "conferi",
                        "lido integralmente", "leitura integral")
# o portão mede as gavetas DESTE eixo. As demais gavetas do repositório têm as fichas
# que ainda não passaram por esta rodada; contá-las aqui produz 111 falhas de outro eixo,
# que nem este portão tem base para julgar (o casamento ficha-binário cobriu só o eixo social).
GAVETAS_DO_EIXO = {
    "politica-habitacional", "grandes-obras-amazonia", "percecao-social",
    "avaliacao-pos-ocupacao", "bioeconomia-amazonica", "fundamentos",
    "habitacao-social", "reforma-agraria-agrofloresta", "respaldo-academico",
    "cooperacao-brasil-china", "soberania-social", "arquitetura-vernacular",
}
arquivos_ficha = sorted(f for f in (AQUI.parent).glob("*/**.md") if f.parent.name in GAVETAS_DO_EIXO)
problemas_regime = []
for f in arquivos_ficha:
    try:
        txtf = f.read_text(encoding="utf-8", errors="replace")
    except OSError:
        continue
    m = re.match(r"^---\n(.*?)\n---", txtf, re.S)
    if not m:
        continue
    fmf = m.group(1)
    reg = re.search(r"^regime_de_custodia:\s*(\S+)", fmf, re.M)
    fp = re.search(r"^fonte_primaria:\s*(.+)$", fmf, re.M)
    # estado da arte, mapa, agenda e instrumento DESCREVEM a conferência das obras que citam;
    # não afirmam ter lido a obra. Exigir regime deles confunde documento com ficha.
    tipo = re.search(r"^tipo_documental:\s*(\S+)", fmf, re.M)
    tipo_v = tipo.group(1).strip().strip('"') if tipo else ""
    if tipo_v.startswith(("estado-da-arte", "instrumento-de-pesquisa", "indice")):
        continue
    if not fp:
        continue
    valor = fp.group(1).lower()
    declara_leitura = any(l in valor for l in LINGUAGEM_DE_LEITURA)
    if not declara_leitura:
        continue
    regime = reg.group(1).strip().strip('"') if reg else None
    if regime is None:
        problemas_regime.append(f"{f.parent.name}/{f.name}: afirma conferência integral sem regime_de_custodia")
    elif regime in ("referencia-bibliografica", "citacao-encadeada-apud",
                    "leitura-humana-exemplar-fisico", "fonte-secundaria-oficial",
                    "sintese-sem-ancora", "custodia-parcial"):
        problemas_regime.append(f"{f.parent.name}/{f.name}: regime {regime} não autoriza afirmar leitura integral")
    elif regime not in REGIMES_LICITOS:
        problemas_regime.append(f"{f.parent.name}/{f.name}: regime desconhecido ({regime})")

# pagina citada acima do total do PDF exige offset de paginacao declarado.
# Um recorte com paginacao propria e legitimo; citar p.180 num PDF de 6 paginas sem declarar
# o deslocamento e o mesmo defeito que citar pagina inexistente.
problemas_faixa = []
for f in arquivos_ficha:
    try:
        txtf = f.read_text(encoding="utf-8", errors="replace")
    except OSError:
        continue
    m = re.match(r"^---\n(.*?)\n---", txtf, re.S)
    if not m:
        continue
    fmf = m.group(1)
    cam = re.search(r'^arquivo_caminho:\s*"?([^"\n]+)"?', fmf, re.M)
    reg_f = re.search(r"^regime_de_custodia:\s*(\S+)", fmf, re.M)
    if not cam:
        # regime que afirma custodia com pagina de original tem de apontar o arquivo.
        if reg_f and reg_f.group(1) in ("pagina-de-original", "linha-de-extrato", "custodia-sem-ocr"):
            problemas_faixa.append(
                f"{f.parent.name}/{f.name}: regime {reg_f.group(1)} sem arquivo_caminho declarado")
        continue
    arq = Path(cam.group(1).strip())
    if not arq.exists():
        problemas_faixa.append(f"{f.parent.name}/{f.name}: arquivo_caminho declarado nao existe")
        continue
    pg = re.search(r"^arquivo_paginas:\s*(\d+)", fmf, re.M)
    if pg:
        total = int(pg.group(1))
    else:
        # sem arquivo_paginas declarado, medir o PDF: deixar passar faria a checagem
        # depender de a ficha declarar o campo que se quer verificar.
        try:
            import pymupdf as _fitz
            _d = _fitz.open(arq)
            total = _d.page_count
            _d.close()
        except Exception:
            problemas_faixa.append(f"{f.parent.name}/{f.name}: binario ilegivel para medir paginas")
            continue
    # medir so o CORPO: no front matter, "p. 589-610" e a faixa do periodico e
    # "p. 194" pode ser a pagina da licenca — metadado, nao citacao de conteudo.
    corpo_f = re.sub(r"^---\n.*?\n---\n", "", txtf, count=1, flags=re.S)
    citadas_faixa = sorted({int(a) for a, b in PAGINAS.findall(corpo_f)} |
                           {int(b) for a, b in PAGINAS.findall(corpo_f) if b})
    # páginas de OUTRAS obras citadas dentro da ficha não pertencem a este binário e
    # devem estar declaradas, não simplesmente ignoradas.
    terc = re.search(r'^paginas_de_terceiros:\s*"([^"]*)"', fmf, re.M)
    if terc:
        for n_t in re.findall(r"\d+", terc.group(1)):
            if int(n_t) in citadas_faixa:
                citadas_faixa.remove(int(n_t))
    # páginas declaradas como NÃO custodiadas (†) também saem da conta, mas só se o
    # regime for custodia-parcial — declarar página faltante em regime de página de
    # original seria dar nome ao atalho.
    if reg_f and reg_f.group(1) == "custodia-parcial":
        nc = re.search(r'^paginas_nao_custodiadas:\s*"([^"]*)"', fmf, re.M)
        if nc:
            for n_t in re.findall(r"\d+", nc.group(1)):
                if int(n_t) in citadas_faixa:
                    citadas_faixa.remove(int(n_t))
    if citadas_faixa and max(citadas_faixa) > total:
        off_m = re.search(r"^offset_paginacao:\s*(-?\d+)", fmf, re.M)
        if not off_m:
            problemas_faixa.append(
                f"{f.parent.name}/{f.name}: cita p.{max(citadas_faixa)} num PDF de {total} paginas sem offset_paginacao declarado")
        else:
            # o offset tem de fechar a aritmetica: a pagina impressa existe se
            # offset < impressa <= offset + total. Offset declarado que nao cobre
            # a maior pagina citada e atalho para produzir PASS.
            off = int(off_m.group(1))
            if not (total + off >= max(citadas_faixa) >= off + 1):
                problemas_faixa.append(
                    f"{f.parent.name}/{f.name}: offset {off} nao fecha com a maior pagina citada "
                    "(" + str(max(citadas_faixa)) + " num PDF de " + str(total)
                    + " paginas; faixa valida com esse offset: " + str(off + 1) + "-" + str(off + total) + ")")

# total de citações no corpo: medir e exigir (derivar, não repetir)
if fm.get("ancoras_no_texto", "").strip() != str(n_p + n_l):
    falhas.append(f"ancoras_no_texto={fm.get('ancoras_no_texto')} x medido={n_p + n_l}")

# divisão das citadas por regime: medir e exigir
por_regime: dict[str, set[str]] = {}
for m in CIT.finditer(corpo):
    autor, ano, loc = m.group("autor").strip(), m.group("ano"), m.group("loc")
    obra = next((o for o in REGIME if o.startswith(autor) and ano in o), None)
    if obra:
        por_regime.setdefault(REGIME[obra], set()).add(obra)

if fm.get("citadas_pagina_de_original", "").strip() != str(len(por_regime.get("PAGINA_DE_ORIGINAL", set()))):
    falhas.append(f"citadas_pagina_de_original={fm.get('citadas_pagina_de_original')} x medido="
                  f"{len(por_regime.get('PAGINA_DE_ORIGINAL', set()))}")
if fm.get("citadas_linha_de_extrato", "").strip() != str(len(por_regime.get("LINHA_DE_EXTRATO", set()))):
    falhas.append(f"citadas_linha_de_extrato={fm.get('citadas_linha_de_extrato')} x medido="
                  f"{len(por_regime.get('LINHA_DE_EXTRATO', set()))}")

# contagem declarada
medido_com_bin = sum(1 for r in REGIME.values()
                     if r in ("PAGINA_DE_ORIGINAL", "LINHA_DE_EXTRATO"))
for campo, esperado in [("obras_citadas", len(citadas)),
                        ("obras_sem_binario", sum(1 for r in REGIME.values() if r == "SEM_BINARIO")),
                        ("obras_scan_sem_texto", sum(1 for r in REGIME.values() if r == "SCAN_SEM_TEXTO"))]:
    if fm.get(campo, "").strip() != str(esperado):
        falhas.append(f"{campo}={fm.get(campo)} x medido={esperado}")

if "--registro" in sys.argv:
    destino = Path(sys.argv[sys.argv.index("--registro") + 1])
    destino.write_text(json.dumps({
        "schema": "TAKWARATEC/REGISTRO_CONFERENCIA/1",
        "documento": TXT.name,
        "sha256_documento": hashlib.sha256(TXT.read_bytes()).hexdigest(),
        "instrumento": "docs/analyses/soberania-social/portao_custodia_e_citacao.py",
        "fonte_de_custodia": "CUSTODIA_E_CITACAO_EIXO.json",
        "evidencia": "PROVA_CITACOES.json",
        "checagens": {
            "citacao_so_de_obra_citavel": {"falhas": sum(1 for f in falhas if "o regime é" in f)},
            "pagina_de_original_conferida": {"citacoes_p": n_p,
                                             "falhas": sum(1 for f in falhas if "não provada" in f)},
            "linha_de_extrato_declarada": {"citacoes_l": n_l},
            "obras_citadas": sorted(citadas),
        "citadas_por_regime": {k: sorted(v) for k, v in por_regime.items()},
        },
        "veredito": "PASS" if not falhas else "FALHA",
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"registro: {destino.name}")

print(f"obras citadas: {len(citadas)} · p.: {n_p} · l.: {n_l}")
print(f"fichas do eixo medidas: {len(arquivos_ficha)} · sem regime declarado apesar de afirmar leitura: {len(problemas_regime)}")
for pr in problemas_regime:
    print("  REGIME:", pr)
if problemas_regime:
    falhas.extend(f"regime: {pr}" for pr in problemas_regime)
print(f"faixa de paginacao: {len(problemas_faixa)} ficha(s) citando alem do PDF sem offset declarado")
for pf in problemas_faixa:
    print("  FAIXA:", pf)
if problemas_faixa:
    falhas.extend(f"faixa: {pf}" for pf in problemas_faixa)
if falhas:
    print(f"\nFALHAS ({len(falhas)}):")
    for f in falhas:
        print("  -", f)
    sys.exit(1)
print("\nPASS — toda obra citada é citável e toda página foi provada")
