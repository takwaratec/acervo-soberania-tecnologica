"""Regressão adversarial do verificador da peça de homologação.

Cada caso reproduz uma falha apontada em parecer. O teste falha se o verificador
voltar a dar PASS onde não pode dar.

Importa o módulo **deste diretório** — o arquivo que vai ao repositório —, nunca uma
cópia de trabalho. A versão anterior importava /tmp/gerar_peca_v2.py e, por isso,
aprovava 10 de 10 sem nunca ter executado o instrumento publicado.
"""
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("gerar_peca_homologacao", AQUI / "gerar_peca_homologacao.py")
g = importlib.util.module_from_spec(_spec)
sys.modules["gerar_peca_homologacao"] = g
_spec.loader.exec_module(g)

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


def so(nome, fonte_linhas, ficha_txt, esperado, marcador="guillemet"):
    """Cenário de uma unidade: exige exatamente UM estado, não 'contém'."""
    d = Path(tempfile.mkdtemp())
    (d / "e.json").write_text(json.dumps({
        "ancoragem": "linha",
        "conteudo": [{"linha": n, "pagina": 1, "texto": t} for n, t in fonte_linhas.items()]
    }), encoding="utf-8")
    (d / "f.md").write_text(ficha_txt, encoding="utf-8")
    o = g.Obra(sigla="T", titulo="T", autor="A", ano="2000",
               ficha=d / "f.md", extrato=d / "e.json", natureza="x", estado_git="y",
               marcador=marcador)
    us, _inv = g.analisar_obra(o)
    estados = [u.decisao for u in us]
    (OK if estados == [esperado] else FALHA).append(
        f"{nome}: esperado [{esperado}], obtido {estados}")


# 1 — dígito trocado NÃO pode ser PASS
so("dígito trocado",
   {10: "A taxa observada foi de 15 por cento no período analisado."},
   "«A taxa observada foi de 25 por cento no período analisado» (l.10)", g.REV)

# 2 — borda divergente NÃO pode ser PASS
so("prefixo divergente",
   {10: "A medida foi aprovada após análise detalhada do processo."},
   "«A medida foi aprovada após análise minuciosa do processo» (l.10)", g.REV)

# 3 — elipse fora de ordem NÃO pode ser PASS
so("elipse fora de ordem",
   {10: "segundo fragmento aparece antes; primeiro fragmento aparece depois."},
   "«primeiro fragmento aparece depois … segundo fragmento aparece antes» (l.10)", g.REV)

# 4 — elipse na ordem certa é REVISAR, nunca PASS
so("elipse na ordem",
   {10: "primeiro fragmento aparece aqui e depois segundo fragmento aparece adiante."},
   "«primeiro fragmento aparece aqui … segundo fragmento aparece adiante» (l.10)", g.REV)

# 5 — elipse escondendo negação
so("elipse esconde negação",
   {10: "A medida não foi aprovada pelo conselho naquela sessão."},
   "«A medida … aprovada pelo conselho naquela sessão» (l.10)", g.REV)

# 6 — literal exato e contíguo é PASS (controle positivo)
so("literal exato",
   {10: "O conselho aprovou a medida após análise detalhada do processo."},
   "«O conselho aprovou a medida após análise detalhada do processo» (l.10)", g.PASS)

# 7 — citação inexistente é FAIL
so("citação inexistente",
   {10: "O conselho aprovou a medida após análise detalhada do processo."},
   "«frase que não existe em lugar nenhum deste documento» (l.10)", g.FAIL)

# 8 — âncora longe: pareamento fraco não vira unidade passível de PASS
cenario("sem âncora perto",
        {10: "O conselho aprovou a medida após análise detalhada do processo."},
        "«O conselho aprovou a medida após análise detalhada do processo»\n\n" + "x" * 400 + " (l.10)",
        g.SEM_PAR)

# 9 — PONTUAÇÃO: travessão trocado por espaço NÃO pode ser PASS
# o parecer do Teco: ambas as formas normalizavam para "nao aprovado"
so("travessão vira espaço",
   {10: "O parecer final foi não—aprovado pela comissão reunida."},
   "«O parecer final foi não aprovado pela comissão reunida» (l.10)", g.REV)

# 10 — PONTUAÇÃO: ponto final engolido não pode passar por espaço
so("ponto vira espaço",
   {10: "O relatório foi rejeitado. A comissão seguiu adiante sem ele."},
   "«O relatório foi rejeitado a comissão seguiu adiante sem ele» (l.10)", g.REV)

# 11 — pontuação tipograficamente equivalente continua PASS (não punir o inofensivo)
so("aspas tipográficas equivalentes",
   {10: 'O texto diz "medida provisória" no corpo do parecer.'},
   '«O texto diz "medida provisória" no corpo do parecer» (l.10)', g.PASS)

# 12 — faixa de páginas resolve as páginas do meio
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

# 13 — lista de âncoras é contada como não interpretada, não descartada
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

# 14 — uma âncora não pode sustentar duas citações (o 'continue' antes da marcação
# fazia a regra 3 reutilizar o par já usado)
d = Path(tempfile.mkdtemp())
(d / "e.json").write_text(json.dumps({"ancoragem": "linha", "conteudo": [
    {"linha": 10, "pagina": 1, "texto": "primeira afirmação qualquer do texto."},
    {"linha": 11, "pagina": 1, "texto": "segunda afirmação qualquer do texto."},
]}), encoding="utf-8")
(d / "f.md").write_text(
    "«primeira afirmação qualquer do texto» (l.10)\n\n"
    "«segunda afirmação qualquer do texto» (l.11)", encoding="utf-8")
o = g.Obra(sigla="T", titulo="T", autor="A", ano="2000", ficha=d / "f.md",
           extrato=d / "e.json", natureza="x", estado_git="y")
us, inv = g.analisar_obra(o)
a10 = [u for u in us if u.ancora in ("l.10", "l.11")]
(OK if len({u.ancora for u in a10}) == len(a10) else FALHA).append(
    f"âncora não reutilizada: {[(u.ancora, u.decisao) for u in us]}")

# 15 — HÍFEN SUAVE na fonte: a citação sem hífen não pode ser PASS
# o parecer v3 do Teco: norm apagava U+00AD e duas strings diferentes ficavam iguais
so("hífen suave na fonte",
   {10: "O relatório trata da co\u00adoper ação entre os órgãos do sistema."},
   "«O relatório trata da cooperação entre os órgãos do sistema» (l.10)", g.REV)

# 16 — toda unidade pareada tem de carregar o trecho da FONTE usado na comparação,
# senão a peça promete mostrar o original e mostra a citação da ficha
d = Path(tempfile.mkdtemp())
(d / "e.json").write_text(json.dumps({
    "ancoragem": "linha",
    "conteudo": [{"linha": 10, "pagina": 1,
                  "texto": "Antes disso, o conselho aprovou a medida após análise detalhada. Depois, encerrou."}]
}), encoding="utf-8")
(d / "f.md").write_text("«o conselho aprovou a medida após análise detalhada» (l.10)", encoding="utf-8")
o = g.Obra(sigla="T", titulo="T", autor="A", ano="2000", ficha=d / "f.md",
           extrato=d / "e.json", natureza="x", estado_git="y")
us, _inv = g.analisar_obra(o)
(OK if us and us[0].decisao == g.PASS and len(us[0].fonte_trecho) > len(us[0].literal)
 else FALHA).append(f"trecho da fonte vem junto: {[(u.decisao, len(u.fonte_trecho)) for u in us]}")

# 17 — a janela de 3 linhas não pode dar PASS fora da linha declarada
# achado v4 do Teco: indexar guarda linhas 10–12 sob a chave 10, e a busca na janela
# aceitava como correspondência o que só existe em l.11
d = Path(tempfile.mkdtemp())
(d / "e.json").write_text(json.dumps({"ancoragem": "linha", "conteudo": [
    {"linha": 10, "pagina": 1, "texto": "linha dez sem a frase procurada aqui."},
    {"linha": 11, "pagina": 1, "texto": "frase totalmente diferente sem correspondencia nenhuma."},
]}), encoding="utf-8")
(d / "f.md").write_text("«frase totalmente diferente sem correspondencia» (l.10)", encoding="utf-8")
o = g.Obra(sigla="T", titulo="T", autor="A", ano="2000", ficha=d / "f.md",
           extrato=d / "e.json", natureza="x", estado_git="y")
us, _inv = g.analisar_obra(o)
(OK if us and us[0].decisao == g.REV else FALHA).append(
    f"janela não dá PASS fora da linha declarada: {[(u.decisao, u.motivo[:40]) for u in us]}")

# 18 — LIGADURA Unicode não pode virar PASS por expansão de compatibilidade
# achado v5 do Teco: NFKD expandia ﬁ (U+FB01) para "fi" e duas grafias diferentes casavam
so("ligadura não casa",
   {10: "A ﬁdelidade do relatório foi verificada pelo conselho competente."},
   "«A fidelidade do relatório foi verificada pelo conselho competente» (l.10)", g.REV)

# 19 — texto residual entre citação e âncora não pode virar vínculo estrutural
# achado v7 do Teco: _so_sinal tolerava até 2 caracteres arbitrários e 'xy' passava
(OK if not g._so_sinal("xy") and g._so_sinal("».") and g._so_sinal("\n\n") else FALHA).append(
    f"_so_sinal rejeita texto residual: {g._so_sinal('xy')}, {g._so_sinal('».')}")

# 20 — obra sem extrato: as citações existem e não podem sumir da conta
# achado v7: analisar_obra devolvia inventário vazio e as 597 citações do Furtado
# desapareciam do total, como se a ficha não tivesse citação nenhuma
d2 = Path(tempfile.mkdtemp())
(d2 / "f2.md").write_text("«uma citação longa o suficiente para passar no filtro mínimo» (p.10)\n\n"
                          "«outra citação longa o bastante para também passar no filtro» (p.11)\n",
                          encoding="utf-8")
o2 = g.Obra(sigla="S", titulo="S", autor="A", ano="2000", ficha=d2 / "f2.md",
            extrato=None, natureza="x", estado_git="y")
_us2, inv2 = g.analisar_obra(o2)
(OK if inv2.citacoes == 2 else FALHA).append(f"obra sem extrato conta citações: {inv2.citacoes}")

# 21 — elipse no INÍCIO não pode dar PASS
# achado v8 do Teco: '…O conselho aprovou a medida' contra a fonte sem elipse retornava PASS,
# porque _fragmentos apagava a elipse e parcial só olhava contagem de fragmentos
so("elipse no início não passa",
   {10: "Antes disso, o conselho aprovou a medida após análise detalhada. Depois, encerrou."},
   "«…O conselho aprovou a medida após análise detalhada» (l.10)", g.REV)

# 22 — elipse no FIM também não
so("elipse no fim não passa",
   {10: "Antes disso, o conselho aprovou a medida após análise detalhada. Depois, encerrou."},
   "«o conselho aprovou a medida após análise detalhada…» (l.10)", g.REV)

# 23 — faixa com página faltando não é 'conferida inteira'
# achado v8: p.32–34 com 32 e 34 presentes e 33 ausente retornava PASS
d3 = Path(tempfile.mkdtemp())
(d3 / "e3.json").write_text(json.dumps({"ancoragem": "pagina", "conteudo": [
    {"pagina": 32, "texto": "texto da trinta e dois com a frase que a ficha cita aqui dentro."},
    {"pagina": 34, "texto": "texto da trinta e quatro, sem relacao com a citacao anterior."},
]}), encoding="utf-8")
(d3 / "f3.md").write_text("«texto da trinta e dois com a frase que a ficha cita» (p.32–34)",
                          encoding="utf-8")
o3 = g.Obra(sigla="F3", titulo="F3", autor="A", ano="2000", ficha=d3 / "f3.md",
            extrato=d3 / "e3.json", natureza="x", estado_git="y")
us3, _i3 = g.analisar_obra(o3)
(OK if us3 and us3[0].decisao == g.REV and "não foi" in us3[0].motivo else FALHA).append(
    f"faixa sem página intermediária: {[(u.decisao, u.motivo[:50]) for u in us3]}")

# 24 — marca combinante que NÃO é acento não pode ser apagada
# achado v9 do Teco: U+0338 (barra sobreposta) era removida por unicodedata.combining,
# e "e̸xato" casava com "exato" -> PASS
so("barra sobreposta não é acento",
   {10: "O valor e\u0338xato demonstra o resultado de forma consistente."},
   "«O valor exato demonstra o resultado de forma consistente» (l.10)", g.REV)

# 25 — ponto seguido de minúscula separa frase: a âncora não é da citação
# achado v9: FIM_FRASE exigia maiúscula depois do sinal, então «citação». a afirmação
# seguinte (p.10) não criava limite e a âncora era lida como 'mesma frase'
so("ponto + minúscula separa frase",
   {10: "Antes, o conselho aprovou a medida após análise detalhada. Depois encerrou o expediente "
        "sem qualquer outra deliberação registrada em ata."},
   "«O conselho aprovou a medida após análise detalhada». a afirmação seguinte é outra coisa (p.10)",
   g.SEM_PAR)

# 26 — lacuna de linha não pode fabricar contiguidade
# achado v10: a janela colava l.10 em l.12 quando l.11 faltava, e a citação atravessava o vazio
d4 = Path(tempfile.mkdtemp())
(d4 / "e4.json").write_text(json.dumps({"ancoragem": "linha", "conteudo": [
    {"linha": 10, "pagina": 1, "texto": "A comissão aprovou"},
    {"linha": 12, "pagina": 1, "texto": "a medida após análise detalhada e publicou o ato."},
]}), encoding="utf-8")
(d4 / "f4.md").write_text("«A comissão aprovou a medida após análise detalhada» (l.10)", encoding="utf-8")
o4 = g.Obra(sigla="F4", titulo="F4", autor="A", ano="2000", ficha=d4 / "f4.md",
            extrato=d4 / "e4.json", natureza="x", estado_git="y")
us4, _i4 = g.analisar_obra(o4)
(OK if us4 and us4[0].decisao != g.PASS else FALHA).append(
    f"lacuna de linha não dá PASS: {[(u.decisao, u.motivo[:40]) for u in us4]}")

# 27 — a âncora da segunda citação não pode ser atribuída à primeira
# achado v10: regra 1 aceitava qualquer âncora da mesma frase, inclusive a da citação vizinha
d5 = Path(tempfile.mkdtemp())
(d5 / "e5.json").write_text(json.dumps({"ancoragem": "linha", "conteudo": [
    {"linha": 10, "pagina": 1,
     "texto": "Primeiro fato registrado no documento. Segundo fato distinto no mesmo paragrafo."}
]}), encoding="utf-8")
(d5 / "f5.md").write_text("«Primeiro fato registrado no documento». "
                          "«Segundo fato distinto no mesmo paragrafo» (l.10)", encoding="utf-8")
o5 = g.Obra(sigla="F5", titulo="F5", autor="A", ano="2000", ficha=d5 / "f5.md",
            extrato=d5 / "e5.json", natureza="x", estado_git="y")
us5, _i5 = g.analisar_obra(o5)
_por_lit = {u.literal.strip().split()[0]: u.decisao for u in us5}
(OK if _por_lit.get("Segundo") == g.PASS and _por_lit.get("Primeiro") != g.PASS else FALHA).append(
    f"âncora da segunda citação não serve à primeira: {_por_lit}")

# 28 — regra 3 não existe mais: citação + texto + [p.N] não vira par fantasma
# achado v11: a regra 3 exigia exatamente uma marca [p.N] num intervalo que por construção
# não contém marca nenhuma. Era código morto anunciado como caminho ativo.
so("[p.N] depois de outra frase não pareia",
   {10: "O conselho aprovou a medida após análise detalhada e publicou o ato no diário."},
   "«O conselho aprovou a medida após análise detalhada». Outra frase qualquer aqui [p.10]\n",
   g.SEM_PAR)

# 29 — citação que só casa atravessando a quebra de página não é literal da faixa
# achado v12: a junção das páginas com espaço permitia "atravessar" a quebra e receber PASS
d6 = Path(tempfile.mkdtemp())
(d6 / "e6.json").write_text(json.dumps({"ancoragem": "pagina", "conteudo": [
    {"pagina": 20, "texto": "Fim da vigésima: o conselho aprovou"},
    {"pagina": 21, "texto": "a medida após análise detalhada e publicou o ato."},
]}), encoding="utf-8")
(d6 / "f6.md").write_text("«o conselho aprovou a medida após análise detalhada» (p.20–21)",
                          encoding="utf-8")
o6 = g.Obra(sigla="F6", titulo="F6", autor="A", ano="2000", ficha=d6 / "f6.md",
            extrato=d6 / "e6.json", natureza="x", estado_git="y")
us6, _i6 = g.analisar_obra(o6)
(OK if us6 and us6[0].decisao == g.REV and "quebra de página" in us6[0].motivo else FALHA).append(
    f"faixa não casa através da quebra: {[(u.decisao, u.motivo[:55]) for u in us6]}")

# 30 — citação repetida: a descartada não pode sumir por ter o mesmo texto da útil
# achado v13: listar_descartadas comparava CONTEÚDO, e a ocorrência curta idêntica à útil
# desaparecia da lista, embora a peça prometa listar cada descartada
_txt = "«frase curta» e «uma citação longa o suficiente para passar no filtro de utilidade»"
_desc = g.listar_descartadas(_txt, "guillemet")
(OK if len(_desc) == 1 and _desc[0] == "frase curta" else FALHA).append(
    f"descartada por posição, não por conteúdo: {_desc}")

# 31 — diferença só de espaçamento não pode ser PASS
# achado v14 do Teco: norm colapsa espaços, então "O  conselho" casava com "O conselho"
# e recebia PASS, contra a regra documentada de que isso é REVISAR
so("espaço duplo na fonte não é literal",
   {10: "O  conselho aprovou a medida após análise detalhada do processo inteiro."},
   "«O conselho aprovou a medida após análise detalhada do processo inteiro» (l.10)", g.REV)

# 32 — faixa de linha não pode colar a frase nela mesma
# achado desta rodada: o índice guarda a janela de 3 linhas por âncora, então somar todas
# as âncoras da faixa repetia o texto ("teve portugal naquele responsabilidade pelo grande
# atraso") e a citação literal de l.3156–3159 era reprovada. A faixa de LINHA se resolve
# pela janela da primeira âncora; em pdf_bloco, que não tem janela, a soma continua certa.
d7 = Path(tempfile.mkdtemp())
(d7 / "e7.json").write_text(json.dumps({"ancoragem": "linha", "conteudo": [
    {"linha": 10, "texto": "O conselho aprovou"},
    {"linha": 11, "texto": "a medida após análise"},
    {"linha": 12, "texto": "detalhada do processo."},
    {"linha": 13, "texto": "Outra frase qualquer aqui."},
]}), encoding="utf-8")
(d7 / "f7.md").write_text("«O conselho aprovou a medida após análise detalhada do processo» (l.10–12)",
                          encoding="utf-8")
o7 = g.Obra(sigla="F7", titulo="F7", autor="A", ano="2000", ficha=d7 / "f7.md",
            extrato=d7 / "e7.json", natureza="x", estado_git="y")
us7, _i7 = g.analisar_obra(o7)
(OK if us7 and us7[0].decisao == g.PASS else FALHA).append(
    f"faixa de linha não cola a frase nela mesma: {[(u.decisao, u.motivo[:60]) for u in us7]}")

print("PASSARAM:", len(OK))
for x in OK:
    print("  ok", x)
print("\nFALHARAM:", len(FALHA))
for x in FALHA:
    print("  XX", x)
sys.exit(1 if FALHA else 0)
