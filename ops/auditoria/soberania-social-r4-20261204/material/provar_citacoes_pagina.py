#!/usr/bin/env python3
"""Prova cada par (obra, página) citado no estado da arte contra o PDF em custódia.

Por que existe
--------------
O portão de citação reprova página não provada em PROVA_CITACOES.json — e a prova, antes, era escrita à
mão. Prova escrita à mão não prova: prova é abrir o PDF e ler.

O que este programa faz, por par
--------------------------------
1. localiza o PDF pelo `arquivo_caminho` da ficha (o mesmo caminho que o registro de cobertura conferiu);
2. resolve a página IMPRESSA para o índice do PDF por três degraus, nesta ordem:
   a. número impresso lido do rodapé/cabeçalho da própria página (o degrau forte);
   b. `offset_paginacao` declarado na ficha;
   c. aritmética da primeira página só quando o PDF começa na página 1 da numeração impressa.
3. grava o que achou: página existe, primeiro trecho da página, e o estado da prova.

O que ele NÃO faz, e o portão deve continuar reprovando: conferir se o NÚMERO afirmado está naquela
página. Isso é `conferir_numeros.py` para obra de linha e conferência humana para obra de página — a
prova aqui é de que a página existe e é a página impressa declarada.

Uso: python3 provar_citacoes_pagina.py [peca.md]
Saída: PROVA_CITACOES.json (reescrito) e resumo no stdout. rc=1 se algum par não provar.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MAPA_PATH = AQUI / "ALIAS_OBRAS_ESTADO_DA_ARTE.json"
SAIDA = AQUI / "PROVA_CITACOES.json"
NUM = re.compile(r"\d[\d.,]*\d|\d")
# Número POR EXTENSO: o extrator só via algarismo, e "cem mil", "dois milhões" e "vinte mil" escapavam —
# a prova tem de conferir o que o texto afirma, não só o que está em dígito.
EXTENSO = re.compile(
    r"\b(?:um|uma|dois|duas|tr[êe]s|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|treze|catorze|quatorze|"
    r"quinze|dezesseis|dezessete|dezoito|dezenove|vinte|trinta|quarenta|cinquenta|sessenta|setenta|oitenta|"
    r"noventa|cem|cento|duzentos|trezentos|quatrocentos|quinhentos|seiscentos|setecentos|oitocentos|"
    r"novecentos|mil|milh[ãa]o|milh[õo]es|bilh[ãa]o|bilh[õo]es)"
    r"(?:\s+(?:e\s+)?(?:um|uma|dois|duas|tr[êe]s|quatro|cinco|seis|sete|oito|nove|dez|vinte|trinta|quarenta|"
    r"cinquenta|sessenta|setenta|oitenta|noventa|cem|cento|mil|milh[ãa]o|milh[õo]es|bilh[ãa]o|bilh[õo]es))*\b",
    re.I)
CIT_P = re.compile(r"\((?P<autor>[A-ZÉÁÍÓÚÂÊÔÃÕÇ][\w\.\s e&]{2,28}?)\s+(?P<ano>\d{4}),\s*p\.\s*(?P<pg>\d+)")


def mapa_das_obras() -> dict[str, dict]:
    """obra -> caminho do PDF e offset declarado, lidos das FICHAS (não de lista à mão)."""
    alias = json.load(open(MAPA_PATH, encoding="utf-8"))
    reg = json.load(open(AQUI / "REGISTRO_DE_COBERTURA_DO_EIXO.json", encoding="utf-8"))
    regi = {f["arquivo"]: f for f in reg["fichas"]}
    out: dict[str, dict] = {}
    for chave, arq in alias.items():
        f = regi.get(arq)
        if not f:
            continue
        ficha = AQUI.parent / f["gaveta"] / arq
        off = None
        if ficha.exists():
            m = re.search(r"^offset_paginacao:\s*(-?\d+)", ficha.read_text(encoding="utf-8").split("---")[1], re.M)
            off = int(m.group(1)) if m else None
        out[chave] = {"arquivo": arq, "caminho": f["caminho"], "offset": off}
    return out


def main() -> int:
    try:
        import fitz
    except ImportError:
        print("FALHA — pymupdf ausente; a prova exige abrir o PDF.")
        return 1

    peca = Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI / "ESTADO_DA_ARTE_SOBERANIA_SOCIAL.md"
    corpo = peca.read_text(encoding="utf-8").split("---", 2)[2]
    mapa = mapa_das_obras()

    # Cada citação leva junto a CLÁUSULA que a antecede: é dela que saem os números afirmados.
    # Sem isso a prova só diz "a página existe" — e foi assim que p. 99 (REFERÊNCIAS) passou como
    # resultado de Joyce e Santos na rodada 13.
    # CLÁUSULA = trecho entre a citação ANTERIOR e esta. Segmentação determinística, não heurística de
    # frase: tentar achar "fim de frase" quebrava em "E. alba" (abreviação de gênero) e em "Em 2022"
    # (palavra de duas letras), e os números de OUTRA obra vazavam para a página errada.
    pares: list[tuple[str, int, str]] = []
    anterior_fim = 0
    for m in CIT_P.finditer(corpo):
        chave = f"{m.group('autor').strip()} {m.group('ano')}"
        clausula = corpo[anterior_fim:m.start()]
        # limita a 900 caracteres: se a citação anterior está longe, fica só o último parágrafo
        if len(clausula) > 900:
            quebra = clausula.rfind("\n\n")
            clausula = clausula[quebra + 2:] if quebra > 0 else clausula[-900:]
        anterior_fim = m.end()
        # A cláusula NÃO atravessa fim de parágrafo: número de outro parágrafo pertence a outra
        # afirmação. Sem esse corte, um valor da citação seguinte entrava na conta e reprovava a
        # página por número que nunca esteve na frase (medido: 2,8 do Atlas em cláusula da Maricato).
        corte = max(clausula.rfind("\n\n"), clausula.rfind(". "))
        if corte > 0:
            clausula = clausula[corte:]
        pares.append((chave, int(m.group("pg")), " ".join(clausula.split())))
    # dedupe por (obra, página) preservando a cláusula mais longa
    # TODAS as cláusulas da mesma página entram: guardar só a mais longa deixava números de fora
    # (o Atlas tinha três citações em p. 15 e só uma cláusula sobrevivia).
    melhor: dict[tuple[str, int], list[str]] = {}
    for chave, pg, cl in pares:
        if cl not in melhor.setdefault((chave, pg), []):
            melhor[(chave, pg)].append(cl)
    pares = sorted((k[0], k[1], " … ".join(v)) for k, v in melhor.items())

    provas: list[dict] = []
    falhas = 0
    cache: dict[str, object] = {}

    for chave, pagina, clausula in pares:
        info = mapa.get(chave)
        if not info or not info["caminho"] or not Path(info["caminho"]).exists():
            provas.append({"obra": chave, "pagina_declarada": pagina, "estado": "SEM_ARQUIVO"})
            falhas += 1
            continue
        doc = cache.get(info["caminho"])
        if doc is None:
            doc = fitz.open(info["caminho"])
            cache[info["caminho"]] = doc

        # degrau 1: número impresso lido da própria página
        idx = None
        for i, pg in enumerate(doc):
            linhas = [l.strip() for l in pg.get_text().split("\n") if l.strip()]
            # Cabeçalho de revista brasileira põe o folio na 3a linha, depois do nome do autor e do
            # expediente (medido no Sapere aude). Olhar so as duas primeiras reprovava pagina certa.
            candidatas = list(linhas[:3]) + list(linhas[-2:])
            # "Page 4 of 12" (rodapé de periódico) e "…profissional     10" (número no fim do cabeçalho)
            candidatas += [m.group(1) for l in linhas[:2] for m in [re.search(r"\bPage\s+(\d+)\s+of\s+\d+", l)] if m]
            candidatas += [m.group(1) for l in linhas[:2] for m in [re.search(r"\s(\d{1,4})\s*$", l)] if m]
            if any(re.fullmatch(str(pagina), c) for c in candidatas):
                idx = i
            if idx is not None:
                break
        metodo = "numero-impresso-na-pagina" if idx is not None else ""

        # degrau 2: offset declarado na ficha
        if idx is None and info["offset"] is not None:
            cand = pagina - info["offset"] - 1
            if 0 <= cand < len(doc):
                idx, metodo = cand, "offset-declarado-na-ficha"

        # degrau 3: o PDF começa na página 1
        if idx is None and 1 <= pagina <= len(doc):
            idx, metodo = pagina - 1, "pdf-comeca-na-pagina-1"

        if idx is None:
            provas.append({"obra": chave, "pagina_declarada": pagina, "estado": "PAGINA_NAO_RESOLVIDA",
                           "paginas_no_pdf": len(doc)})
            falhas += 1
            continue

        texto = doc[idx].get_text().strip().replace("\n", " ")
        # GUARDA: página de referências não sustenta afirmação de resultado. A rodada 13 provou p. 99 e
        # p. 100 de Joyce e Santos como se fossem resultado, e eram REFERÊNCIAS — a prova conferia que a
        # página existia, não que ela sustentava. Página que abre em bibliografia reprova.
        inicio = texto[:120].upper()
        if any(m in inicio for m in ("REFERÊNCIA", "REFERENCIAS", "REFERENCES", "BIBLIOGRAFIA")):
            provas.append({"obra": chave, "pagina_declarada": pagina,
                           "estado": "PAGINA_DE_REFERENCIAS", "indice_no_pdf": idx,
                           "amostra_da_pagina": texto[:160]})
            falhas += 1
            continue
        # NÚMERO NA PÁGINA: a cláusula afirma números; eles têm de estar no texto desta página.
        # Aceita as variantes reais de digitalização (vírgula/ponto decimal, milhar) e as formas
        # por extenso e percentual. Número não achado NÃO é falha automática — vira NAO_ENCONTRADO,
        # porque a cláusula pode citar dado de outra página ou referência bibliográfica.
        # Só número DISTINTIVO: com %, com casa decimal, com separador de milhar ou com 3+ dígitos.
        # Ano solto, número de capítulo e locator da citação anterior são ruído — comparar tudo
        # produzia 25 avisos para 8 defeitos, e aviso que sempre aparece não é aviso.
        # A cláusula carrega locators de outras citações — "(p. 125)", "(p. 215)". Eles não são número
        # afirmado: são endereço. Removidos antes de medir.
        clausula_limpa = re.sub(r"\((?:cf\.\s*)?(?:p\.|l\.)\s*\d+[^)]*\)", " ", clausula)
        clausula_limpa = re.sub(r"\([^()]*?\d{4},\s*(?:p\.|l\.)\s*\d+[^)]*\)", " ", clausula_limpa)
        clausula_limpa = re.sub(r"\((?:cf\.\s*)?(?:p\.|l\.)\s*\d+", " ", clausula_limpa)
        clausula_limpa = re.sub(r"^\s*\d+\s*\)\s*", "", clausula_limpa)
        def eh_distintivo(n: str) -> bool:
            pos = clausula_limpa.find(n)
            janela = clausula_limpa[max(0, pos): pos + len(n) + 18]
            jl = janela.lower()
            if "%" in janela or "por cento" in jl:
                return True
            if re.fullmatch(r"\d+[.,]\d+", n) or re.fullmatch(r"\d{1,3}(\.\d{3})+", n):
                return True
            if re.search(r"\s(mg/ha|kg|g|t|ha|m2|m²|m3|m³|mil|milh|bilh|r\$|litros?|mm|cm|km)\b", jl):
                return True
            return n.isdigit() and len(n) >= 3 and not re.fullmatch(r"(19|20)\d\d", n)

        # TODOS os números da cláusula entram no registro (o auditor quer ver 53 conferido); só os
        # FORTES derrubam a prova quando não estão na página.
        # por extenso entra como termo literal: confere-se a EXPRESSÃO na página, não uma conversão
        extensos = [e.group(0).strip() for e in EXTENSO.finditer(clausula_limpa)
                    if re.search(r"\b(mil|milh|bilh)\b", e.group(0), re.I)
                    and len(e.group(0).split()) >= 2]
        # TODOS os números entram na lista — inclusive os por extenso. Sem isso o registro não fecha:
        # havia 140 entradas entre achados e não achados com 139 em numeros_na_clausula (parecer 18).
        numeros = [n for n in NUM.findall(clausula_limpa)]
        for e in extensos:
            if e not in numeros:
                numeros.append(e)
        achados, faltando = [], []
        # "cem mil" no texto corresponde a "100 mil" na página: compara também a forma em dígito,
        # senão a paráfrase correta reprova por diferença de grafia.
        CARD = {"um":1,"uma":1,"dois":2,"duas":2,"três":3,"tres":3,"quatro":4,"cinco":5,"seis":6,"sete":7,
                "oito":8,"nove":9,"dez":10,"onze":11,"doze":12,"treze":13,"catorze":14,"quatorze":14,
                "quinze":15,"dezesseis":16,"dezessete":17,"dezoito":18,"dezenove":19,"vinte":20,"trinta":30,
                "quarenta":40,"cinquenta":50,"sessenta":60,"setenta":70,"oitenta":80,"noventa":90,"cem":100,
                "cento":100,"duzentos":200,"trezentos":300,"quatrocentos":400,"quinhentos":500,
                "seiscentos":600,"setecentos":700,"oitocentos":800,"novecentos":900}
        def em_digitos(expr: str) -> str:
            # Troca só o CARDINAL por dígito e mantém a palavra de escala: "cem mil" -> "100 mil",
            # "dois milhões" -> "2 milhões". É a forma como a fonte costuma escrever.
            saida = []
            for w in expr.lower().split():
                saida.append(str(CARD[w]) if w in CARD else w)
            return " ".join(saida)

        for e in extensos:
            ok = re.search(re.escape(e), texto, re.I) is not None
            if not ok:
                forma = em_digitos(e)
                ok = forma and re.search(re.escape(forma), texto) is not None
            (achados if ok else faltando).append(e)
        for n in [x for x in numeros if x not in extensos]:
            alvo_txt = texto.replace("–", "-").replace("—", "-")
            if (n in alvo_txt or n.replace(".", ",") in alvo_txt
                    or n.replace(",", ".") in alvo_txt or n.replace(".", " ") in alvo_txt):
                achados.append(n)
            else:
                faltando.append(n)
        # Número FORTE — com %, casa decimal ou milhar — é afirmação. Se não está na página, é falha.
        # Inteiro solto pode ser endereço de página ("páginas 10 a 231"), ano ou contagem de capítulo:
        # fica registrado como aviso e não derruba a prova. Sem essa separação o aviso vira ruído e o
        # ruído esconde o defeito — que foi o que aconteceu com p. 99 de Joyce e Santos.
        def eh_forte(n: str) -> bool:
            if re.fullmatch(r"\d+[.,]\d+", n) or re.fullmatch(r"\d{1,3}(\.\d{3})+", n):
                return True
            pos = clausula_limpa.find(n)
            janela = clausula_limpa[max(0, pos): pos + len(n) + 18]
            jl = janela.lower()
            if "%" in janela or "por cento" in jl:
                return True
            # unidade dá sentido ao inteiro: dose, massa, área, volume, valor
            return bool(re.search(r"\s(mg/ha|kg|g|t|ha|m2|m²|m3|m³|mil|milh|bilh|r\$|litros?|mm|cm|km)\b", jl))

        fortes = [n for n in faltando if eh_forte(n)]
        # GUARDA DE FECHAMENTO: todo número extraído tem de aparecer como achado ou como não achado.
        # Sem isso o registro não fecha e o auditor tem de descobrir a conta por conta (parecer 18).
        if len(achados) + len(faltando) != len(numeros):
            raise SystemExit(
                f"registro inconsistente em {chave} p.{pagina}: {len(numeros)} extraídos, "
                f"{len(achados)} achados, {len(faltando)} não achados")
        estado = ("PAGINA_LOCALIZADA_NUMERO_FORTE_NAO_ACHADO" if fortes
                  else "PAGINA_LOCALIZADA_NUMERO_CONFERIDO")
        if fortes:
            falhas += 1
        provas.append({
            "obra": chave, "pagina_declarada": pagina, "estado": estado,
            "metodo": metodo, "indice_no_pdf": idx, "paginas_no_pdf": len(doc),
            "numeros_na_clausula": numeros[:8], "numeros_achados": achados[:8],
            "numeros_nao_achados": faltando[:8], "numeros_fortes_nao_achados": fortes[:8],
            "clausula": clausula[-200:],
            "texto_da_pagina": texto[:6000],
        })

    SAIDA.write_text(json.dumps(provas, ensure_ascii=False, indent=1), encoding="utf-8")
    prov = sum(1 for p in provas if p["estado"] == "PAGINA_LOCALIZADA_NUMERO_CONFERIDO")
    print(f"pares obra/página: {len(provas)} · página localizada e número conferido: {prov} · falhas: {len(provas) - prov}")
    for p in provas:
        if p["estado"] != "PAGINA_LOCALIZADA_NUMERO_CONFERIDO":
            print(f"  FALHA {p['obra']} p. {p['pagina_declarada']}: {p['estado']}")
    print(f"escrito {SAIDA}")
    return 0 if falhas == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
