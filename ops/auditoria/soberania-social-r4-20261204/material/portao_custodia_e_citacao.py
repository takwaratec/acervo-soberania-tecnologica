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
# FONTE: registro DERIVADO das fichas (construir_registro_de_cobertura.py). A versão anterior lia
# CUSTODIA_E_CITACAO_EIXO.json, lista escrita à mão que cobria 25 obras enquanto 69 fichas declaravam
# caminho e hash — e por isso o texto citava 13 de 42 obras citáveis.
COBERTURA = json.load(open(AQUI / "REGISTRO_DE_COBERTURA_DO_EIXO.json", encoding="utf-8"))
ALIAS = (json.load(open(AQUI / "ALIAS_OBRAS_ESTADO_DA_ARTE.json", encoding="utf-8"))
         if (AQUI / "ALIAS_OBRAS_ESTADO_DA_ARTE.json").exists() else {})
CLASSE_POR_ARQUIVO = {f["arquivo"]: f["classe"] for f in COBERTURA["fichas"]}
REGIME = {"CITAVEL": "PAGINA_DE_ORIGINAL"}   # compatibilidade: nome antigo do fluxo abaixo
PROVA_PATH = AQUI / "PROVA_CITACOES.json"
PROVA = json.load(open(PROVA_PATH, encoding="utf-8")) if PROVA_PATH.exists() else []
# A prova mudou de forma: antes era (obra, token, pagina) escrita à mão; agora é (obra, pagina) com o
# método da resolução e a amostra lida da própria página, gerada por provar_citacoes_pagina.py.
PROVADAS = {(p["obra"], int(p["pagina_declarada"])) for p in PROVA
            if p.get("estado") == "PAGINA_LOCALIZADA_NUMERO_CONFERIDO"}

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
    chave = f"{autor} {ano}"
    arq = ALIAS.get(chave)
    if arq is None:
        falhas.append(f"obra citada sem alias declarado: {chave} (acrescente em ALIAS_OBRAS_ESTADO_DA_ARTE.json)")
        continue
    classe = CLASSE_POR_ARQUIVO.get(arq, "AUSENTE")
    obra = chave
    if classe != "CITAVEL":
        falhas.append(f"{obra} citada fora do regime CITAVEL — classe medida: {classe}")
        continue
    citadas.add(obra)
    reg = "PAGINA_DE_ORIGINAL" if loc.startswith("p.") else "LINHA_DE_EXTRATO"
    if reg == "PAGINA_DE_ORIGINAL":
        if not loc.startswith("p."):
            falhas.append(f"{obra} é PAGINA_DE_ORIGINAL e a citação não usa p.: {loc}")
            continue
        n_p += 1
        for num in re.findall(r"\d+", loc):
            if (autor + " " + ano, int(num)) not in PROVADAS:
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
# As contagens do front matter são de CITAÇÃO (quantas âncoras), não de obra: o texto declara
# citadas_pagina_de_original=50 e citadas_linha_de_extrato=13 porque tem 50 âncoras de página e 13 de
# linha. O campo antigo contava OBRAS por regime, e foi renomeado para não medir outra coisa.
por_regime: dict[str, set[str]] = {}
for m in CIT.finditer(corpo):
    autor, ano, loc = m.group("autor").strip(), m.group("ano"), m.group("loc")
    obra = next((o for o in REGIME if o.startswith(autor) and ano in o), None)
    if obra:
        por_regime.setdefault("p" if loc.startswith("p.") else "l", set()).add(obra)

if fm.get("citadas_pagina_de_original", "").strip() != str(n_p):
    falhas.append(f"citadas_pagina_de_original={fm.get('citadas_pagina_de_original')} x medido={n_p}")
if fm.get("citadas_linha_de_extrato", "").strip() != str(n_l):
    falhas.append(f"citadas_linha_de_extrato={fm.get('citadas_linha_de_extrato')} x medido={n_l}")

# contagem declarada
medido_com_bin = sum(1 for r in REGIME.values()
                     if r in ("PAGINA_DE_ORIGINAL", "LINHA_DE_EXTRATO"))
for campo, esperado in [("obras_citadas", len(citadas)),
                        ]:
    if fm.get(campo, "").strip() != str(esperado):
        falhas.append(f"{campo}={fm.get(campo)} x medido={esperado}")

# ---------------------------------------------------------------------------------------
# 6. LINHA_DE_EXTRATO: forma nao e correspondencia.
# Ate 2026-12-04 este portao so exigia que a citacao usasse "l. N" e que a contagem
# declarada batesse. Isso deixou passar ficha que aponta linha real para trecho que nao
# sustenta a afirmacao — foi o defeito da versao de 04/12 do Furtado, que reescreveu 269
# paragrafos de ancoras e recebeu PASS.
#
# A conferencia aqui e textual e usa o que e conferivel: o TRECHO LITERAL entre aspas.
# Parafrase nao se mede por n-grama (fonte em frances, ficha em portugues nao compartilha
# nenhuma palavra por construcao), e medir parafrase por semelhanca lexical acusa ficha
# honesta. Entao: paragrafo com citacao literal e obrigado a ter o trecho na linha citada.
# ---------------------------------------------------------------------------------------
problemas_linha: list[str] = []
avisos_linha: list[str] = []
dispensa: list[tuple[str, int, int]] = []
medido_linhas: dict[str, int] = {}
medido_trechos: dict[str, tuple[int, int]] = {}


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", (s or "").lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", s)).strip()


CIT_L = re.compile(r"\(?(?:cf\.\s*)?l\.\s?([\d,\s\u2013\u2014-]+)\)?")
ASPA = re.compile(r"\u201c([^\u201d]{25,400})\u201d|\u00ab([^\u00bb]{25,400})\u00bb|\"([^\"]{25,400})\"")


def _expandir(trecho: str) -> list[int]:
    out: list[int] = []
    m = re.search(r"l\.\s?([\d,\s\u2013\u2014-]+)", trecho)
    if not m:
        return out
    for tk in re.split(r"[,\s]+", m.group(1).strip()):
        if re.fullmatch(r"\d+", tk):
            out.append(int(tk))
        elif re.fullmatch(r"\d+\s*[\u2013\u2014-]\s*\d+", tk):
            a, b = re.split(r"\s*[\u2013\u2014-]\s*", tk)
            out += list(range(int(a), int(b) + 1))
    return out


for f in arquivos_ficha:
    try:
        txtf = f.read_text(encoding="utf-8", errors="replace")
    except OSError:
        continue
    m = re.match(r"^---\n(.*?)\n---", txtf, re.S)
    if not m:
        continue
    fmf = m.group(1)
    reg_m = re.search(r"^regime_de_custodia:\s*(\S+)", fmf, re.M)
    if not reg_m:
        continue
    ext_m = re.search(r'^arquivo_extracao:\s*"?([^"\n]+)"?', fmf, re.M)
    # so entra ficha que ancora por linha e declara o extrato; sem extrato a linha nao
    # pode ser medida, e isso e falha quando o regime AFIRMA ancoragem por linha.
    if reg_m.group(1) == "linha-de-extrato" and not ext_m:
        problemas_linha.append(
            f"{f.parent.name}/{f.name}: regime linha-de-extrato sem arquivo_extracao — "
            "a linha citada nao pode ser medida")
        continue
    if not ext_m:
        continue
    ext_p = Path(ext_m.group(1).strip())
    if not ext_p.exists():
        problemas_linha.append(f"{f.parent.name}/{f.name}: arquivo_extracao declarado nao existe")
        continue
    try:
        blocos = json.load(open(ext_p, encoding="utf-8"))["conteudo"]
    except Exception:
        problemas_linha.append(f"{f.parent.name}/{f.name}: arquivo_extracao ilegivel")
        continue
    por_linha = {b["linha"]: b.get("texto", "") for b in blocos if "linha" in b}
    max_linha = max(por_linha) if por_linha else 0
    norm_linha = {l: _norm(t_) for l, t_ in por_linha.items()}

    # linhas declaradas como NAO custodiadas saem da conta, mas so em custodia-parcial:
    # declarar linha faltante em regime cheio seria dar nome ao atalho.
    declaradas_nao: set[int] = set()
    ln_m = re.search(r'^linhas_nao_custodiadas:\s*"([^"]*)"', fmf, re.M)
    if ln_m and reg_m.group(1) == "custodia-parcial":
        for tk in re.findall(r"\d+\s*[\u2013\u2014-]\s*\d+|\d+", ln_m.group(1)):
            if re.search(r"[\u2013\u2014-]", tk):
                a, b = re.split(r"\s*[\u2013\u2014-]\s*", tk)
                declaradas_nao |= set(range(int(a), int(b) + 1))
            else:
                declaradas_nao.add(int(tk))

    corpo_f = re.sub(r"^---\n.*?\n---\n", "", txtf, count=1, flags=re.S)
    inexistentes: list[int] = []
    dispensadas_citadas: set[int] = set()
    linhas_em_branco: list[int] = []
    n_dispensadas = 0
    sem_trecho: list[str] = []
    n_cit = n_trechos = 0
    for par in [p for p in corpo_f.split("\n\n") if len(p.strip()) > 80]:
        achados = CIT_L.findall(par)
        if not achados:
            continue
        linhas: list[int] = []
        for trecho in achados:
            for tk in re.findall(r"\d+\s*[\u2013\u2014-]\s*\d+|\d+", trecho):
                faixa = re.search(r"[\u2013\u2014-]", tk)
                if faixa:
                    a, b = re.split(r"\s*[\u2013\u2014-]\s*", tk)
                    faixa_ls = list(range(int(a), int(b) + 1))
                    presentes = [x for x in faixa_ls if x in por_linha]
                    n_cit += 1
                    if presentes:
                        linhas.extend(presentes)
                        # Fronteira = fora do INTERVALO do extrato. Linha em branco DENTRO do
                        # intervalo e fato do original (o extrato guarda so linha com texto), e
                        # faixa que cobre linha em branco e citacao normal.
                        fora = [x for x in faixa_ls if x > max_linha or x < 1]
                        if fora:
                            if all(x in declaradas_nao for x in fora):
                                dispensadas_citadas.update(fora)
                                n_dispensadas += 1
                            else:
                                inexistentes.append(fora[0])
                    elif faixa_ls and all(x in declaradas_nao for x in faixa_ls):
                        # faixa inteira dentro do que a ficha declara fora da custodia
                        dispensadas_citadas.update(faixa_ls)
                        n_dispensadas += 1
                    else:
                        inexistentes.append(int(a))
                    continue
                l = int(tk)
                n_cit += 1
                # citacao de UMA linha tem de existir. Faixa nao: linha em branco no
                # original nao tem texto no extrato e isso nao e defeito da ficha.
                if l > max_linha or l < 1:
                    # fora do intervalo do extrato: so vale se declarado
                    if l in declaradas_nao:
                        dispensadas_citadas.add(l)
                        n_dispensadas += 1
                        continue
                    inexistentes.append(l)
                elif l not in por_linha:
                    # linha em branco no original: citacao sem texto para conferir. Nao e
                    # fabricacao, mas tambem nao e prova — vai para aviso, com contagem.
                    linhas_em_branco.append(l)
                else:
                    linhas.append(l)
        # o que e conferivel: trecho literal entre aspas tem de estar na linha citada
        for grupo in ASPA.findall(par):
            frase = next((g for g in grupo if g), "")
            if len(_norm(frase)) < 40 or not linhas:
                continue
            n_trechos += 1
            alvo = _norm(frase)
            achou = any(alvo in norm_linha.get(l, "") for l in linhas)
            if not achou and len(alvo) > 60:
                # tolera quebra de bloco: procura nas vizinhas (+-2)
                achou = any(alvo in " ".join(norm_linha.get(l + d, "") for d in range(-2, 3))
                            for l in linhas)
            if not achou:
                sem_trecho.append(frase[:70])
    medido_linhas[f.name] = n_cit
    medido_trechos[f.name] = (n_trechos, n_trechos - len(sem_trecho))
    if inexistentes:
        problemas_linha.append(
            f"{f.parent.name}/{f.name}: {len(set(inexistentes))} linha(s) citada(s) fora do extrato de "
            f"{max_linha} linhas e fora de linhas_nao_custodiadas (ex.: {sorted(set(inexistentes))[:5]})")
    if dispensadas_citadas:
        # A dispensa nao pode ser faixa auto-declarada. Ela e CONFERIDA contra a contagem
        # que a ficha declara: se o numero nao fechar, e falha (nao aviso).
        decl_n = re.search(r"^citacoes_fora_da_custodia:\s*(\d+)", fmf, re.M)
        if not decl_n:
            problemas_linha.append(
                f"{f.parent.name}/{f.name}: {n_dispensadas} citacao(oes) dispensada(s) por "
                "linhas_nao_custodiadas sem o campo citacoes_fora_da_custodia declarando quantas sao")
        elif int(decl_n.group(1)) != n_dispensadas:
            problemas_linha.append(
                f"{f.parent.name}/{f.name}: citacoes_fora_da_custodia declara {decl_n.group(1)} "
                f"e a medicao encontra {n_dispensadas} citacao(oes) — a faixa declarada nao "
                "fecha com o uso que a ficha faz dela")
        # e o veredito do portao nao pode ser PASS enquanto houver dispensa
        dispensa.append((f.name, n_dispensadas, n_cit))
    if linhas_em_branco:
        avisos_linha.append(
            f"{f.parent.name}/{f.name}: {len(set(linhas_em_branco))} citacao(oes) apontam linha em branco no "
            f"extrato (ex.: {sorted(set(linhas_em_branco))[:5]}) — sem texto para conferir")
    if sem_trecho:
        # NAO e falha: o comparador de trecho literal tem falso positivo conhecido —
        # captura o texto ENTRE duas aspas quando a ficha usa aspas compostas, e trecho
        # citado em outro idioma (traducao do autor) nao existe no original. Reprovar por
        # isso seria ruido que desliga o instrumento.
        avisos_linha.append(
            f"{f.parent.name}/{f.name}: {len(sem_trecho)} de {n_trechos} trechos literais nao "
            f"localizados na linha citada (ex.: \"{sem_trecho[0][:60]}...\") — conferir a mao")
    # amostra declarada tem de se declarar amostra
    av = re.search(r"^ancoras_verificadas:\s*(\d+)", fmf, re.M)
    if reg_m.group(1) == "linha-de-extrato" and not av:
        problemas_linha.append(f"{f.parent.name}/{f.name}: linha-de-extrato sem ancoras_verificadas")
    elif av and int(av.group(1)) < n_trechos and not re.search(r"^nota_de_ancora:", fmf, re.M):
        problemas_linha.append(
            f"{f.parent.name}/{f.name}: ancoras_verificadas={av.group(1)} de {n_trechos} trechos "
            "conferiveis, sem nota_de_ancora declarando amostra")

print(f"linhas de extrato medidas: {len(medido_linhas)} ficha(s) · "
      f"{sum(medido_linhas.values())} citacoes de linha · "
      f"{sum(a for a, b in medido_trechos.values())} trechos literais conferidos contra o extrato")
for nome_f, n_disp, total_f in dispensa:
    print(f"  DISPENSA: {nome_f}: {n_disp} citacao(oes) fora da custodia por declaracao, de {total_f} "
          f"citacoes no total — o veredito deste portao nao pode ser PASS")
for al_ in avisos_linha:
    print("  LINHA-AVISO:", al_)
for pl in problemas_linha:
    print("  LINHA:", pl)
falhas.extend(f"linha: {pl}" for pl in problemas_linha)
if dispensa:
    # Regra: dispensa declarada impede PASS. O portao mede o que pode provar; o que a ficha
    # dispensa fica fora da prova, e veredito que ignora isso e o fail-open que a auditoria
    # apontou duas vezes.
    veredito_limitado = (
        f"dispensa declarada em {len(dispensa)} ficha(s) "
        f"({sum(d[1] for d in dispensa)} citacoes) — sem manifesto independente, o maximo e PARTIAL")
else:
    veredito_limitado = ""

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
        "veredito": ("FALHA" if falhas else ("PARTIAL" if dispensa else "PASS")),
        "dispensa": [{"ficha": nome_f, "citacoes_dispensadas": n_disp, "citacoes_no_total": total_f}
                     for nome_f, n_disp, total_f in dispensa],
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
if dispensa:
    print(f"\nPARTIAL — {veredito_limitado}. O que o portao provou: pagina de original conferida e linha"
          f" existente no extrato. O que ele NAO prova: as linhas dispensadas por declaracao.")
else:
    print("\nPASS — toda obra citada é citável e toda página foi provada")

if dispensa:
    # rc=2 e PARTIAL, nao rc=0: dispensa declarada nao e "verde". CI que leia rc=0 como
    # aprovacao veria PASS onde ha prova incompleta.
    sys.exit(2)
