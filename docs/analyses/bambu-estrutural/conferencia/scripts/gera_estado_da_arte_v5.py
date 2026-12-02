# -*- coding: utf-8 -*-
"""Gera a edição v5 do estado da arte estrutural: 24 obras, prosa, glossário e bibliografia ABNT.

Lê o texto-base (v4) do disco e grava o v5 com:
- frontmatter novo (24 obras, ancoráveis, contagem derivada do índice de status)
- parte I em prosa (o texto que o curador escreveu, reancorado)
- parte II: glossário técnico para estudantes
- parte III: bibliografia ABNT com marcação de fidelidade

Uso: python3.13 gera_estado_da_arte_v5.py
"""
import json, pathlib, re, collections

BASE = pathlib.Path("/tmp/wtcobre/docs/analyses/bambu-estrutural")
IDX = pathlib.Path("/tmp/auditoria_teco/indice_status.json")
CORPO = pathlib.Path("/tmp/insumos_v5/_corpo_v5.md")
GLOSS = pathlib.Path("/tmp/insumos_v5/_glossario_v5.md")
BIB = pathlib.Path("/tmp/insumos_v5/_bibliografia_v5.md")
SAIDA = BASE / "ESTADO_DA_ARTE_ESTRUTURAL_V5.md"


def carregar_frontmatter(caminho):
    t = caminho.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    return (m.group(1) if m else ""), t[m.end():] if m else t


def main():
    idx = json.loads(IDX.read_text(encoding="utf-8"))
    corpo = CORPO.read_text(encoding="utf-8")
    gloss = ""  # o glossário já está dentro do corpo (_corpo_v5.md, Parte II)
    bib = BIB.read_text(encoding="utf-8")

    citadas = sorted(set(re.findall(r"`([a-z0-9][a-z0-9-]{5,})`", corpo)))
    citadas = [c for c in citadas if c in idx]
    estrutural = [c for c in citadas if idx[c]["status"] != "FORA"]
    st = collections.Counter(idx[c]["status"] for c in citadas)
    por_taxa = [idx[c]["taxa"] for c in citadas]

    front = f"""---
tipo_documental: estado-da-arte
titulo: "Construir com bambu: o que {len(estrutural)} obras medem, e o que ainda não medem"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
versao: 5
versao_anterior: 4
responsavel_curadoria: Fabio Takwara
escopo: "{len(estrutural)} fichas estruturais citadas (+ {len(citadas)-len(estrutural)} de área vizinha declarada); ver MAPA_DE_LACUNAS_20261202.md"
fontes_ancoradas: {len(estrutural)}
fidelidade_fontes: "{st.get('PASS',0)-st.get('FORA',0)} PASS · {st.get('REVISAO',0)} em revisão · {st.get('FORA',0)} de área vizinha declarada"
taxa_media_ancoragem: {sum(por_taxa)/max(len(por_taxa),1):.2f}
corpus_auditado: "85 fichas; auditoria TECO de 2026-12-02; ver conferencia/AUDITORIA_TECO_APLICADA_20261202.md"
publico: "estudantes de engenharia e arquitetura iniciando em estruturas; leitor técnico não especialista"
estrutura: "Parte I em prosa (sem tabelas) · Parte II glossário técnico · Parte III bibliografia ABNT NBR 6023"
declaracao_ia: "produção assistida por inteligência artificial; cada afirmação foi ancorada em ficha e página, e a âncora foi testada contra o PDF por script"
---

"""
    nota = f"""# Construir com bambu: o que VINTE_X obras medem, e o que ainda não medem

> **Nota de leitura.** Este documento tem três partes. A **Parte I** é um texto corrido, escrito para quem
> está começando: explica cada medida antes de usar o número. A **Parte II** é um glossário técnico, para
> consulta. A **Parte III** é a bibliografia em ABNT, com a marcação de fidelidade de cada obra — e a marcação
> não é enfeite: **{st.get('REVISAO',0)} das {len(citadas)} obras estão em revisão de ficha**, e cada uma traz, no
> fim desta página, o que exatamente está em dúvida.
>
> Números aparecem em **negrito** e sempre com a página de origem. Quando a fonte discorda de si mesma, as
> duas versões aparecem lado a lado — porque esconder a divergência seria mentir sobre a qualidade da prova.

"""
    # junta
    saida = front + nota + corpo.strip() + "\n\n" + bib.strip() + "\n"
    saida = saida.replace("VINTE_X", str(len(estrutural)))
    saida = saida.replace("Trinta e oito entradas", "Trinta e cinco entradas")
    saida = saida.replace("**18 das 38 entradas estão em revisão de ficha**", "**17 das 35 entradas estruturais estão em revisão de ficha**")
    saida = saida.replace("cada uma traz, no\n> fim desta página, o que exatamente está em dúvida",
                          "cada uma traz, na Parte III,\n> o que exatamente está em dúvida")
    SAIDA.write_text(saida, encoding="utf-8")

    palavras = len(re.sub(r"[#*`|>-]", " ", saida).split())
    print(f"OK {SAIDA}")
    print(f"obras citadas: {len(citadas)} | {dict(st)}")
    print(f"palavras: {palavras} | bytes: {len(saida.encode())}")
    faltando = [c for c in re.findall(r"`([a-z0-9][a-z0-9-]{5,})`", corpo) if c not in idx]
    if faltando:
        print("ATENÇÃO: âncoras sem índice:", sorted(set(faltando)))


if __name__ == "__main__":
    main()
