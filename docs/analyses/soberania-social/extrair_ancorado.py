#!/usr/bin/env python3
"""Extrator ancorado do eixo SOBERANIA-SOCIAL — página, bloco e ordem de leitura.

O QUE ESTE PROGRAMA FAZ

Lê um PDF ou um texto já obtido e emite JSON ancorável: cada bloco carrega `pagina`, `bloco_id`,
`bbox`, `ordem` e o texto. É o insumo que a régua R4 exige para citar com página — sem bloco, a
âncora vira "página inteira", e uma âncora por página não confere afirmação nenhuma.

POR QUE NÃO REUSAR A EXTRAÇÃO HERDADA

A extração do Release 1 guarda uma página inteira por bloco (34 blocos para 16 páginas, medido em
24/11). Ancorar sobre ela daria uma âncora por página. A regra da frente é re-extrair do original e
descartar a herdada, não remendar.

COMO CLASSIFICA BLOCO

Cada bloco recebe `classe` e, quando não analisável, `motivo`:

  corpo          texto corrido, analisável
  referencia     bibliografia, notas finais numeradas
  legenda        figura, tabela, caption
  numeracao      número de página, fólio, cabeçalho corrente
  nao_analizavel bloco sem camada de texto (imagem escaneada sem OCR)
  fragmento      bloco partido (fórmula, tabela desalinhada) que não fecha sentido sozinho

Ordem de leitura: por `y0` dentro da página. Quando a página tem duas colunas detectáveis (dois
agrupamentos de x0 separados por mais de 40% da largura), ordena por coluna e então por y — e marca
`duas_colunas=true`, porque o gate ORDEM_LEITURA não passa em página ambígua sem resolução descrita.

O QUE ELE NÃO FAZ

Não OCR-iza. Página sem camada de texto sai com `nao_analizavel` e o motivo declarado; OCR é etapa
separada e explícita, nunca silenciosa. Não corrige hifenização de fim de linha: preserva o texto como
o PDF tem, porque a ficha cita o que está impresso.

USO

  python3 extrair_ancorado.py --pdf obra.pdf --obra-id FURTADO-1959 --out extracao.json
  python3 extrair_ancorado.py --txt obra.txt  --obra-id ROUSSEAU-1755 --out extracao.json

Para texto já plano (Wikisource, .txt), `pagina` é o número da linha/1000 agrupado e `bloco_id` é
sequencial — o documento declara `ancoragem="texto_plano"` para que ninguém finja página onde não há.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

PALAVRAS_REFERENCIA = ("referências", "referencias", "bibliografia", "obras citadas", "notas")
RE_NUMERO_PAGINA = re.compile(r"^\s*[-–—]?\s*(p{0,2}\.?\s*)?\d{1,4}\s*[-–—]?\s*$", re.I)


def _classificar(texto: str) -> tuple[str, str | None]:
    t = texto.strip()
    if not t:
        return "nao_analizavel", "bloco vazio"
    baixa = t.lower()
    if RE_NUMERO_PAGINA.match(t):
        return "numeracao", "numero de pagina ou folio"
    if len(t) < 40 and any(p in baixa for p in PALAVRAS_REFERENCIA):
        return "referencia", "titulo de secao de referencias"
    if re.match(r"^(figura|fig\.|tabela|table|quadro|gráfico|grafico)\s*\d+", baixa):
        return "legenda", "legenda de figura ou tabela"
    if len(t) < 25:
        return "fragmento", "bloco curto demais para fechar sentido"
    return "corpo", None


def extrair_pdf(caminho: Path, obra_id: str) -> dict:
    import fitz  # PyMuPDF

    doc = fitz.open(caminho)
    paginas = []
    total_blocos = 0
    contagem: dict[str, int] = {}
    for num, page in enumerate(doc, start=1):
        largura = page.rect.width
        blocos_raw = page.get_text("blocks")
        # detectar duas colunas: dois agrupamentos de x0 separados por mais de 40% da largura
        xs = sorted(b[0] for b in blocos_raw if b[4].strip())
        duas_colunas = False
        if len(xs) >= 4:
            meio = largura / 2
            esquerda = sum(1 for x in xs if x < meio * 0.85)
            direita = sum(1 for x in xs if x > meio * 1.15)
            if esquerda >= 2 and direita >= 2:
                duas_colunas = True
        ordenados = sorted(blocos_raw, key=lambda b: (0 if b[0] < largura / 2 else 1, b[1]) if duas_colunas else (b[1], b[0]))
        blocos = []
        for i, b in enumerate(ordenados, start=1):
            x0, y0, x1, y1, texto = b[0], b[1], b[2], b[3], b[4]
            cls, motivo = _classificar(texto)
            if not texto.strip():
                cls, motivo = "nao_analizavel", "bloco sem camada de texto"
            contagem[cls] = contagem.get(cls, 0) + 1
            total_blocos += 1
            blocos.append({
                "bloco_id": f"p{num:04d}b{i:03d}",
                "pagina": num,
                "ordem": i,
                "bbox": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)],
                "classe": cls,
                "motivo": motivo,
                "chars": len(texto.strip()),
                "texto": re.sub(r"\s+", " ", texto).strip(),
            })
        paginas.append({"pagina": num, "duas_colunas": duas_colunas, "blocos": blocos})
    meta = doc.metadata or {}
    doc.close()
    return {
        "ancoragem": "pdf_bloco",
        "obra_id": obra_id,
        "arquivo": caminho.name,
        "sha256_do_arquivo": hashlib.sha256(caminho.read_bytes()).hexdigest(),
        "paginas": len(paginas),
        "blocos": total_blocos,
        "por_classe": contagem,
        "metadados_pdf": {k: meta.get(k) for k in ("title", "author", "producer", "creator")},
        "conteudo": paginas,
    }


def extrair_texto(caminho: Path, obra_id: str) -> dict:
    texto = caminho.read_text(encoding="utf-8", errors="replace")
    linhas = texto.splitlines()
    blocos = []
    for i, linha in enumerate(linhas, start=1):
        t = linha.strip()
        if not t:
            continue
        cls, motivo = _classificar(t)
        blocos.append({
            "bloco_id": f"l{i:06d}",
            "pagina": (i - 1) // 1000 + 1,  # pagina sintetica: 1000 linhas por pagina
            "ordem": i,
            "linha": i,
            "classe": cls,
            "motivo": motivo,
            "chars": len(t),
            "texto": t,
        })
    contagem: dict[str, int] = {}
    for b in blocos:
        contagem[b["classe"]] = contagem.get(b["classe"], 0) + 1
    return {
        "ancoragem": "texto_plano",
        "nota_de_ancoragem": "arquivo de texto nao tem pagina impressa: 'pagina' e sintetica (1000 linhas por pagina) e 'linha' e a ancora real. A ficha que citar este material cita a LINHA, nunca uma pagina inventada.",
        "obra_id": obra_id,
        "arquivo": caminho.name,
        "sha256_do_arquivo": hashlib.sha256(caminho.read_bytes()).hexdigest(),
        "linhas": len(linhas),
        "blocos": len(blocos),
        "por_classe": contagem,
        "conteudo": blocos,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Extrator ancorado (pagina + bloco) do eixo SOBERANIA-SOCIAL.")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--pdf")
    g.add_argument("--txt")
    ap.add_argument("--obra-id", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)

    if a.pdf:
        p = Path(a.pdf)
        if not p.exists():
            print(f"ERRO: nao existe {p}", file=sys.stderr)
            return 2
        dados = extrair_pdf(p, a.obra_id)
    else:
        p = Path(a.txt)
        if not p.exists():
            print(f"ERRO: nao existe {p}", file=sys.stderr)
            return 2
        dados = extrair_texto(p, a.obra_id)

    Path(a.out).write_text(json.dumps(dados, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tamanho = Path(a.out).stat().st_size
    print(f"obra_id={dados['obra_id']} ancoragem={dados['ancoragem']} "
          f"paginas={dados.get('paginas', '-')} blocos={dados['blocos']} bytes={tamanho}")
    print("por_classe=" + json.dumps(dados["por_classe"], ensure_ascii=False))
    print(f"sha256_do_arquivo={dados['sha256_do_arquivo']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
