"""Regressão adversarial do verificador da peça de homologação.

Cada caso reproduz uma falha apontada no parecer. O teste falha se o verificador
voltar a dar PASS onde não pode dar.
"""
import json, sys, tempfile
from pathlib import Path

sys.path.insert(0, "/tmp")
import gerar_peca_v2 as g

OK, FALHA = [], []


def cenario(nome, fonte_linhas, ficha_txt, esperado, marcador="guillemet"):
    d = Path(tempfile.mkdtemp())
    (d / "e.json").write_text(json.dumps({
        "ancoragem": "linha",
        "conteudo": [{"linha": n, "pagina": 1, "texto": t} for n, t in fonte_linhas.items()]
    }), encoding="utf-8")
    (d / "f.md").write_text(ficha_txt, encoding="utf-8")
    o = g.Obra(sigla="T", titulo="T", autor="A", ano="2000",
               ficha=d / "f.md", extrato=d / "e.json", natureza="x", estado_git="y",
               marcador=marcador)
    us, inv = g.analisar_obra(o)
    estados = [u.decisao for u in us]
    if esperado in estados:
        OK.append(f"{nome}: {estados}")
    else:
        FALHA.append(f"{nome}: esperado {esperado}, obtido {estados} / inv={inv}")


# 1 — dígito trocado NÃO pode ser PASS
cenario("dígito trocado",
        {10: "A taxa observada foi de 15 por cento no período analisado."},
        "«A taxa observada foi de 25 por cento no período analisado» (l.10)",
        g.REV)

# 2 — prefixo igual e resto diferente NÃO pode ser PASS (a borda diverge)
# o caso do parecer: a citação casa só no começo e diverge no resto — truncamento
# sem elipse, que apresenta como íntegro um excerto cortado
cenario("prefixo divergente",
        {10: "A medida foi aprovada após análise detalhada do processo."},
        "«A medida foi aprovada após análise minuciosa do processo» (l.10)",
        g.REV)

# 3 — fragmentos fora de ordem NÃO pode ser PASS
cenario("elipse fora de ordem",
        {10: "segundo fragmento aparece antes; primeiro fragmento aparece depois."},
        "«primeiro fragmento aparece depois … segundo fragmento aparece antes» (l.10)",
        g.REV)

# 4 — elipse na ordem certa é REVISAR, nunca PASS
cenario("elipse na ordem",
        {10: "primeiro fragmento aparece aqui e depois segundo fragmento aparece adiante."},
        "«primeiro fragmento aparece aqui … segundo fragmento aparece adiante» (l.10)",
        g.REV)

# 5 — elipse escondendo negação: fragmentos presentes, sentido invertido
cenario("elipse esconde negação",
        {10: "A medida não foi aprovada pelo conselho naquela sessão."},
        "«A medida … aprovada pelo conselho naquela sessão» (l.10)",
        g.REV)

# 6 — literal exato e contíguo é PASS (controle positivo)
cenario("literal exato",
        {10: "O conselho aprovou a medida após análise detalhada do processo."},
        "«O conselho aprovou a medida após análise detalhada do processo» (l.10)",
        g.PASS)

# 7 — citação inexistente é FAIL
cenario("citação inexistente",
        {10: "O conselho aprovou a medida após análise detalhada do processo."},
        "«frase que não existe em lugar nenhum deste documento» (l.10)",
        g.FAIL)

# 8 — âncora longe: pareamento fraco não vira unidade
cenario("sem âncora perto",
        {10: "O conselho aprovou a medida após análise detalhada do processo."},
        "«O conselho aprovou a medida após análise detalhada do processo»\n\n" + "x" * 400 + " (l.10)",
        g.SEM_PAR)

# 9 — faixa de páginas resolve as páginas do meio
d = Path(tempfile.mkdtemp())
(d / "e.json").write_text(json.dumps({"ancoragem": "pdf_bloco", "conteudo": [
    {"pagina": 32, "blocos": [{"texto": "início da faixa"}]},
    {"pagina": 33, "blocos": [{"texto": "o meio está aqui e importa muito"}]},
    {"pagina": 34, "blocos": [{"texto": "fim da faixa"}]},
]}), encoding="utf-8")
(d / "f.md").write_text("«o meio está aqui e importa muito» (p.32–34)", encoding="utf-8")
o = g.Obra(sigla="T", titulo="T", autor="A", ano="2000", ficha=d / "f.md",
           extrato=d / "e.json", natureza="x", estado_git="y")
us, inv = g.analisar_obra(o)
(OK if us and us[0].decisao == g.PASS else FALHA).append(f"faixa 32–34 inclui p.33: {[u.decisao for u in us]}")

# 10 — lista de âncoras é contada como não interpretada, não descartada
d = Path(tempfile.mkdtemp())
(d / "e.json").write_text(json.dumps({"ancoragem": "pdf_bloco", "conteudo": [
    {"pagina": 33, "blocos": [{"texto": "texto qualquer"}]}]}), encoding="utf-8")
(d / "f.md").write_text('«uma citação longa o suficiente para contar» (p.33, p.35)\n'
                        '«outra citação longa o suficiente aqui» (p.33)', encoding="utf-8")
o = g.Obra(sigla="T", titulo="T", autor="A", ano="2000", ficha=d / "f.md",
           extrato=d / "e.json", natureza="x", estado_git="y")
us, inv = g.analisar_obra(o)
(OK if inv.listas_nao_interpretadas == 1 else FALHA).append(
    f"lista (p.33, p.35) contada: listas={inv.listas_nao_interpretadas}")

print("PASSARAM:", len(OK))
for x in OK:
    print("  ok", x)
print("\nFALHARAM:", len(FALHA))
for x in FALHA:
    print("  XX", x)
sys.exit(1 if FALHA else 0)
