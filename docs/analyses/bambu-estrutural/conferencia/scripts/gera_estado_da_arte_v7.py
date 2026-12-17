# -*- coding: utf-8 -*-
"""Gera ESTADO_DA_ARTE_ESTRUTURAL_V7.md — documento único, escrito como se fosse a primeira vez.

Sem referência a versões, lotes, auditorias ou ao que mudou: a v7 é a peça inteira reescrita e regerada
a partir dos módulos de prosa v7_parte1a..d e v7_parte2i, do glossário A–H (v7_glossario.py) e da
bibliografia de 102 entradas e lacunas declaradas (v7_bibliografia.py).

Uso: python3 conferencia/scripts/gera_estado_da_arte_v7.py
"""
import pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent.parent
SAIDA = BASE / "ESTADO_DA_ARTE_ESTRUTURAL_V7.md"


def mod(n):
    ns = {}
    exec((HERE / (n + ".py")).read_text(encoding="utf-8"), ns)
    return ns


V7BIB = mod("v7_bibliografia")


p1a, p1b, p1c, p1d, p2i = (mod(n) for n in ("v7_parte1a", "v7_parte1b", "v7_parte1c", "v7_parte1d", "v7_parte2i"))
GLOSS = mod("v7_glossario")["GLOSS"]

bib_corpo = V7BIB["BIB"].strip()
lacunas = V7BIB["LACUNAS"].strip()

FM = """---
tipo_documental: estado-da-arte
titulo: "Construir com bambu: o que este corpus mede, e o que ainda não mede"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-17
responsavel_curadoria: Fabio Takwara
escopo: "100 fichas custodiadas citadas na bibliografia mais 2 obras externas não custodiadas"
fichas_no_eixo: 128
fontes_ancoradas: 100
referencias: 102
publico: "estudantes de engenharia e arquitetura iniciando em estruturas; leitor técnico não especialista"
estrutura: "Parte I em prosa (sem tabelas) · Parte II glossário técnico · Parte III bibliografia ABNT NBR 6023"
declaracao_ia: "produção assistida por inteligência artificial; conferência na fonte e responsabilidade de homologação são humanas"
---

# Construir com bambu: o que este corpus mede, e o que ainda não mede

> **Nota de leitura.** Este documento tem três partes. A **Parte I** é um texto corrido, escrito para quem
> está começando: explica cada medida antes de usar o número. A **Parte II** é um glossário técnico, para
> consulta. A **Parte III** é a bibliografia em ABNT, em ordem alfabética, com uma marca que diz o que foi
> conferido em cada obra — a marca de conferência, explicação no início da Parte III.
>
> Números aparecem em **negrito** e sempre com a página de origem. Quando a fonte discorda de si mesma, as
> duas versões aparecem lado a lado, porque esconder a divergência seria mentir sobre a qualidade da prova.

"""

PARTE3 = """# PARTE III. Bibliografia (ABNT NBR 6023:2018)

> **Como ler esta lista.** 102 entradas, em ordem alfabética pelo primeiro elemento (autor pessoal quando há;
> entidade quando a obra é institucional). Ao fim de cada uma vem a **marca de conferência**:
> `PASS`: a ficha se comprovou no original; `REVISAO`: a fonte confere, mas uma afirmação específica precisa de
> ajuste; `ÁREA VIZINHA`: a obra é de área próxima e só sustenta o que este texto declara expressamente. As
> 48 entradas de *Advances in Bamboo Science* trazem `[PASS · auditoria Teco r1–r4]` (sem ressalva) ou
> `[PASS · auditoria Teco r1–r4, com ressalva]` (com ressalva anotada na ficha) e seguem a ABNT para
> artigo periódico: autor, título, **v.** (volume do fascículo), **n.** (número do artigo — a coleção não
> numera fascículos nem páginas por fascículo, numera cada artigo), ano, nome da revista, **ISSN 2773-1391**
> e **DOI**. Não há ISBN: é periódico, não livro.
> Nenhuma entrada está em `FAIL`. Duas delas,
> Zhu & Lv (2012) e Vengala & Rao (2020), são **externas**: achadas por busca, resumo lido, fonte **não
> custodiada**, e por isso entram sem marca de conferência.
>
> **Sobre as lacunas.** Há cinco entradas com campos incompletos, marcados por `[S.l.]`, `[s.n.]` ou a ausência de
> volume e página. Não são falhas de estilo: são lacunas reais de conferência: o exemplar custodiado não traz, na
> primeira página, o dado que falta. Estão listadas ao fim e precisam ser fechadas antes de qualquer publicação
> fora do acervo.

"""

P1 = p1a["P1A"].strip() + "\n\n" + p1b["P1B"].strip() + "\n\n" + p1c["P1C"].strip() + "\n\n" + p1d["P1D"].strip()
P1 = re.sub(r"\nsed e sim em [^\n]*", "", P1)
P1 = P1.replace("`SASAHARA` (PDF pp. 53-54)", "`sasahara-2025-aderencia-bambu-concreto` (PDF pp. 53-54)")
P1 = P1.replace("(SASAHARA, 2025, p. 21)", "(Sasahara, 2025, p. 21)")

t = FM + P1 + "\n\n"
t += GLOSS.strip() + "\n\n" + p2i["GLOSS_I"].strip() + "\n\n"
t += PARTE3 + bib_corpo + "\n\n" + lacunas + "\n"

SAIDA.write_text(t, encoding="utf-8")
print("OK", SAIDA, len(t), "bytes", len(t.split()), "palavras")
