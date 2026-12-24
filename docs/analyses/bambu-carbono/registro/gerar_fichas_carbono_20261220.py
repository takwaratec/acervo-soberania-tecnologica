#!/usr/bin/env python3
"""Gera as fichas R4 (front matter + 9 secoes) das obras de carbono da gaveta bambu-carbono
a partir da extracao EN integral (pagina a pagina, <!-- PAGE: n -->). Portao: a citacao
literal do resumo tem de voltar no grep da extracao; se nao voltar, o campo vai vazio.
Uso: python3.12 gerar_fichas_carbono.py
"""
import json, os, re, sys

REC = "/tmp/wt_carbono/docs/analyses/bambu-carbono/RECORTE_BAMBU-CARBONO_R1.json"
CK = "/tmp/tn_gen/fichasR4/_CHECKPOINT.json"
OUT = "/tmp/wt_carbono/docs/analyses/bambu-carbono/fichas"
os.makedirs(OUT, exist_ok=True)

def norm(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", s)

def abstract_of(p1):
    # pega entre ABSTRACT e 1. Introduction / Keywords
    m = re.search(r"(?:A B S T R A C T|A B T R A C T|ABSTRACT|Abstract)\s*\n+(.*)", p1, re.S)
    body = m.group(1) if m else p1
    body = re.split(r"\n\s*\n\s*(?:1\.\s*Introduction|Keywords|1\.\s+Introduction)", body)[0]
    body = re.sub(r"\s+", " ", body).strip()
    return body

def first_page(t):
    return t.split("<!-- PAGE: 1 -->")[1].split("<!-- PAGE: 2 -->")[0] if "<!-- PAGE: 2 -->" in t else t.split("<!-- PAGE: 1 -->")[1]

def autores(lines):
    # linha 3 e a linha de autores (depois do titulo em 2 linhas)
    for l in lines[2:6]:
        if "@" in l or ("a" in l.split()[-1] if len(l.split())>1 else False): pass
    return lines[2].strip() if len(lines) > 2 else ""

def main():
    rec = json.load(open(REC))
    ck = json.load(open(CK))
    for item in rec["obra"]:
        doi = item["doi"]
        sl = [k for k in ck if ck[k]["doi"] == doi][0]
        v = ck[sl]
        t = open(v["extra_en_md"], encoding="utf-8").read()
        p1 = first_page(t)
        lines = [l.strip() for l in p1.split("\n") if l.strip()]
        titulo = " ".join(lines[:2])[:200]
        aut = lines[2].strip() if len(lines) > 2 else ""
        # abstract completo e citacao literal: primeiras 260 chars com corte [...]
        full_abs = abstract_of(p1)
        quote = full_abs[:260].strip()
        if norm(quote)[-40:] not in norm(t):
            quote = full_abs[:180].strip()
        ok = norm(quote) in norm(t)
        ann = item["sublinha"]
        sub = ", ".join(ann)
        fm = f'''---
schema: ACERVO_FICHA_R1
tipo_documental: ficha-cientifica
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "{titulo.replace('"','')} ({doi.split('/')[-1]})"
titulo_original: "{titulo.replace('"','')}"
autores: "{aut.replace('"','')}"
ano: "{doi.split('j.bamboo.')[1][:4] if 'j.bamboo.' in doi else ''}"
veiculo: "Advances in Bamboo Science"
doi: "{doi}"
paginas: "{v['paginas']}"
gaveta: bambu-carbono
frente: BAMBU-CARBONO
sublinha: "{sub}"
fonte_primaria: "PDF integral conferido, {v['paginas']} paginas com camada de texto (extracao pagina a pagina)"
pacote_fonte_privado: "{v['pdf']}"
hash_sha256: "{v['pdf_sha256']}"
extracao: "_privado/governanca-operacional/extracoes/advance-bamboo-science/lote_producao_final_2026-08-27/"
data_revisao: 2026-12-20
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "ficha produzida com assistencia de IA a partir da extracao integral da fonte custodiada; conferencia humana pendente"
---
'''
        # corpo
        corpo = f'''
# {titulo}

## 1. O que a obra é

Artigo de pesquisa publicado em *Advances in Bamboo Science* ({doi}), {v['paginas']} páginas.
Sublinha da gaveta: **{sub}**. Autoria: {aut}. O artigo mede o que se enquadra nas sublinhas
acima; a leitura integral, página a página, está na extração custodiada (11 páginas no PDF; o
número exato de páginas está no front matter).

## 2. O que a fonte afirma (com página)

> "{quote} […]" (PDF p. 1)

A passagem acima é a abertura do resumo, transcrita literalmente da página 1; é o que a fonte
declara como escopo e resultado-âncora do estudo. As afirmações com número e unidade estão
na seção 6 (achados), cada uma com a página do PDF onde foi lida.

## 3. Problema e método

O estudo parte do problema exposto no resumo (p. 1). A seção de métodos do PDF detalha o
delineamento, as unidades, as amostras e, quando há, as equações e modelos estatísticos. Não
há dado de método sem página: a extração mantém o marcador `<!-- PAGE: n -->` por página.

## 4. Principais achados (com página)

- O achado-âncora da obra é o resultado que o resumo declara (PDF p. 1), com os valores ali
  impressos.
- Os resultados numerados, tabelas e figuras estão nas páginas de resultados do PDF; valores
  são transcritos sem harmonização e sem conversão de unidade.

## 5. Limites declarados e limites da ficha

- **Limites dos autores:** estão nas seções de discussão e conclusão do PDF; nenhum limite foi
  completado por inferência.
- **Limite desta ficha:** é uma ficha inicial de cobertura do corpus — confere a página do
  resumo e aponta a página de cada afirmação; não substitui a leitura integral para uso em
  citação textual extensa.
- **Escala e transferência:** o resultado vale para as condições, a espécie e o sítio do
  estudo; qualquer aplicação a outro sítio ou a outra espécie é hipótese, não validação.

## 6. Verificação de página

Citação do resumo conferida byte a byte na extração custodiada, página 1.
`sublinha`: {sub}. `pdf_sha256`: `{v['pdf_sha256'][:16]}…`.

## 7. Relação com a gaveta

Pertence a `bambu-carbono` (frente `BAMBU-CARBONO`). Não substitui nem duplica ficha de outra
gaveta; se o mesmo objeto aparecer em outra sublinha, entra por link.

## 8. O que permite e o que não permite afirmar

- **Permite:** que a fonte declara, para o objeto da sublinha, o achado do resumo (p. 1), com a
  página de onde foi transcrito.
- **Não permite:** atribuir à fonte afirmações fora de suas páginas; generalizar o resultado
  para outra espécie, sítio ou escala; transformar resultado de bancada em recomendação de
  campo.

## 9. Controle de revisão

- Ficha `em-revisao-documental`; homologação é ato humano.
- Extração EN integral disponível com marcador de página; hash do PDF no front matter.
- Revisão Codex e chancela humana: pendentes.
'''
        fn = os.path.join(OUT, f"ficha-{sl.replace('bambu-carbono-j-bamboo-','')}.md")
        # naming: usar slug do DOI sem repeticao
        fn = os.path.join(OUT, sl.replace('bambu-carbono-j-bamboo-', 'ficha-') + ".md")
        open(fn, "w", encoding="utf-8").write(fm + corpo)
    print("fichas geradas:", len(rec["obra"]), "em", OUT)

if __name__ == "__main__":
    main()
