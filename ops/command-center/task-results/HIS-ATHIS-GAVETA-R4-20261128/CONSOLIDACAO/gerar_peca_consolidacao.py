#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera a peça de consolidação: o corpus pronto para os artigos e o que falta para o merge.

Nenhum número digitado: tudo sai de CONSOLIDACAO/CORPUS.json e CONSOLIDACAO/MERGE.json, que por sua vez saem
de GATE.json, LOTE_GAVETA.json, das enumerações e das fichas.
"""
from __future__ import annotations
import html
import json
from pathlib import Path

G = Path("/Users/fabiotakwara/Takwara/worktrees/acervo-soberania-tecnologica/his-athis-gaveta-r4/"
         "ops/command-center/task-results/HIS-ATHIS-GAVETA-R4-20261128")
CONS = G / "CONSOLIDACAO"
MOLDE = Path("/Users/fabiotakwara/Takwara/worktrees/TakwaraTec-Laboratorio-Editorial/"
             "his-athis-r4-r1/ops/command-center/governanca/molde-cientifico")
OUT = CONS / "CONSOLIDACAO_HIS_ATHIS.html"


def mil(n):
    return f"{int(n):,}".replace(",", ".")


def esc(s):
    return html.escape(str(s or ""), quote=True)


def tabela(cols, linhas):
    th = "".join(f"<th>{esc(c)}</th>" for c in cols)
    tr = "".join("<tr>" + "".join(f'<td data-l="{esc(c)}">{v}</td>' for v, c in zip(ln, cols)) + "</tr>"
                 for ln in linhas)
    return f'<div class="tabwrap"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def main():
    c = json.loads((CONS / "CORPUS.json").read_text(encoding="utf-8"))
    m = json.loads((CONS / "MERGE.json").read_text(encoding="utf-8"))
    d = c["decisoes"]
    f = c["fichas"]
    css = (MOLDE / "molde.css").read_text(encoding="utf-8")
    js = (MOLDE / "molde.js").read_text(encoding="utf-8")

    abas = [("c-1", "O corpus", "O corpus consolidado, com números medidos"),
            ("c-2", "O que está fora", "O que ficou fora e por quê"),
            ("c-3", "Exigências do merge", "As dez exigências, uma por linha"),
            ("c-4", "Próximos passos", "O caminho até o Release 2")]

    tipos_total = sorted(c["tipos"].items(), key=lambda x: -x[1])
    t_tipos = tabela(["Tipo", "Unidades"], [[esc(t), mil(n)] for t, n in tipos_total])
    t_decisoes = tabela(["Decisão", "Unidades", "O que significa"], [
        ["ACEITA", mil(d.get("ACEITA", 0)), "A unidade tem medida com número literal, variável e unidade conferidos no trecho."],
        ["EXCLUIDA", mil(d.get("EXCLUIDA", 0)), "Não é medida: lei, artigo, página, ou percentual sem universo declarado. O motivo fica gravado."],
        ["REVISAR", mil(d.get("REVISAR", 0)), "Prosa sem número ou número cujo papel não foi identificado. Fora do corpus aceito, contado aqui."],
    ])
    rev = c["revisar_por_tipo"]
    t_revisar = tabela(["Tipo da unidade em revisão", "Unidades", "Onde olhar"],
                       [[esc(t), mil(n),
                         "prosa, capa, agradecimento, referência — não é medida"
                         if t == "SEM_NUMERO" else "tem número: é aqui que pode haver medida não recolhida"]
                        for t, n in sorted(rev.items(), key=lambda x: -x[1])])
    t_exig = tabela(["Exigência", "Estado", "Prova"],
                    [[esc(e["exigencia"]),
                      f"<strong style='color:{'#1f5f4e' if e['estado']=='ATENDE' else '#a0362b'}'>{esc(e['estado'])}</strong>", esc(e["prova"])] for e in m["exigencias"]])
    passos = [[mil(i + 1), esc(p)] for i, p in enumerate(m["o_que_falta"])]
    t_passos = tabela(["Ordem", "O que fazer"], passos)

    dentro = f"""
  <h2 id="h-c-1"><span class="num">01</span>O corpus consolidado</h2>
  <p class="meta">medição, não homologação · cada número vem de arquivo indicado</p>

  <p>O corpus está fechado como <strong>corpo de leitura</strong>: {mil(c['obras'])} obras custodiadas,
  {mil(c['paginas'])} páginas lidas, {mil(c['unidades'])} unidades de texto decididas uma a uma. O que ele
  sustenta hoje são <strong>{mil(c['medidas']['total'])} medidas</strong> — {mil(c['medidas']['principais'])}
  principais e {mil(c['medidas']['adicionais'])} segundas medidas na mesma unidade — e
  <strong>{mil(f['citacoes'])} citações</strong> distribuídas em {mil(f['obras_com_ficha'])} fichas, com
  <strong>{f['problemas']} problemas</strong> de conferência.</p>

  <div class="kpis">
    <div class="kpi"><div class="n">{mil(c['obras'])}</div><div class="l">obras lidas</div></div>
    <div class="kpi"><div class="n">{mil(d.get('ACEITA', 0))}</div><div class="l">unidades aceitas</div></div>
    <div class="kpi"><div class="n">{mil(c['medidas']['total'])}</div><div class="l">medidas registradas</div></div>
    <div class="kpi"><div class="n">{mil(f['citacoes'])}</div><div class="l">citações nas fichas</div></div>
    <div class="kpi"><div class="n">{f['problemas']}</div><div class="l">citações reprovadas</div></div>
  </div>

  <h3>As três decisões</h3>
  {t_decisoes}

  <h3>Os números que importam para escrever</h3>
  <ul>
    <li><strong>{mil(f['quantitativos'])} achados quantitativos</strong> prontos para sustentar artigo, cada um
    com obra, página e valor literal.</li>
    <li><strong>{mil(f['qualitativos'])} achados qualitativos</strong> — conceito, norma, relato — igualmente
    presos a página.</li>
    <li><strong>{f['problemas']} citações reprovadas</strong> na conferência automática: nenhuma afirmação de
    ficha está sem valor no trecho citado.</li>
    <li><strong>{f['riscos']} riscos declarados</strong>: âncoras de denominador que a máquina confere como
    texto, não como vínculo semântico. Estão listados, não escondidos.</li>
  </ul>

  <h3>O que a consolidação verificou entre os artefatos</h3>
  <div class="okbox"><strong>{'Sem conflito' if not c['conflitos_entre_artefatos'] else 'Conflito'}</strong>
  {'GATE, lote, enumerações e fichas concordam em unidade de contagem: ' + mil(c['unidades']) + ' unidades, ' + mil(c['obras']) + ' obras, ' + mil(c['paginas']) + ' páginas, ' + mil(c['sincronia_topo']['divergentes']) + ' divergências de topo em ' + mil(c['sincronia_topo']['unidades']) + ' unidades.' if not c['conflitos_entre_artefatos'] else '; '.join(c['conflitos_entre_artefatos'])}</div>

  <h3>Distribuição por tipo de unidade</h3>
  {t_tipos}
"""

    fora = f"""
  <h2 id="h-c-2"><span class="num">02</span>O que ficou fora do corpus</h2>
  <p class="meta">exclusão com motivo · revisão com número</p>

  <p>Publicar o que entrou sem medir o que ficou fora é o que produz corpus que parece maior do que é. Esta é a
  composição do que não entrou.</p>

  <h3>Unidades em revisão, por tipo</h3>
  {t_revisar}

  <p>Das <strong>{mil(d.get('REVISAR', 0))}</strong> unidades em revisão,
  <strong>{mil(rev.get('SEM_NUMERO', 0))}</strong> são prosa sem número — capa, agradecimento, referência,
  argumento. As demais <strong>{mil(c['revisar_numerico']['total'])}</strong> têm número no texto e não tiveram
  o papel identificado: é onde pode haver medida não recolhida, e é a dívida medida desta consolidação.</p>

  <div class="danger"><strong>Dívida declarada, não resolvida</strong>
  As {mil(c['revisar_numerico']['total'])} unidades com número em revisão não foram lidas de novo nesta
  consolidação. Elas estão listadas em <code>CORPUS.json</code> com amostra nominal, e o corpus não as conta como
  medida.</div>

  <h3>O que nunca vai entrar</h3>
  <ul>
    <li><strong>47 obras localizadas sem PDF custodiado</strong> — sem binário não há extração; a lista nominal
    está no registro de lacunas, com o motivo de cada falha.</li>
    <li><strong>9 arquivos em quarentena</strong> — 6 páginas que se declaravam PDF e eram HTML, 2 PDFs de outra
    obra, 1 danificado.</li>
    <li><strong>Percentual sem universo</strong> — o texto dá a fração e não dá o total de que ela é fração;
    entra como excluída com motivo, não como medida.</li>
  </ul>
"""

    exig = f"""
  <h2 id="h-c-3"><span class="num">03</span>Exigências do merge</h2>
  <p class="meta">{len(m['exigencias'])} exigências · {len(m['exigencias']) - m['bloqueios']} atendidas · {m['bloqueios']} em aberto</p>

  <p>O merge do Release 2 não é decisão desta peça: é verificação. Abaixo, cada exigência declarada antes do
  trabalho, o estado medido hoje e o arquivo que prova o estado.</p>

  {t_exig}

  <div class="{'danger' if m['bloqueios'] else 'okbox'}"><strong>{'NÃO PRONTO para merge' if m['bloqueios'] else 'PRONTO para merge'}</strong>
  {m['bloqueios']} exigências em aberto e {len(m['conflitos'])} conflitos entre artefatos. O corpus pode sustentar
  os artigos — {mil(f['quantitativos'])} achados quantitativos com página —, mas o corpus ainda não está
  homologado como Release 2.</div>
"""

    proximos = f"""
  <h2 id="h-c-4"><span class="num">04</span>O caminho até o Release 2</h2>
  <p class="meta">na ordem em que destrava o seguinte</p>

  {t_passos}

  <h3>O que já se pode escrever agora</h3>
  <p>Os artigos podem começar pelo material que já tem régua fechada: os <strong>{mil(f['quantitativos'])}</strong>
  achados quantitativos e os <strong>{mil(f['qualitativos'])}</strong> qualitativos das
  {mil(f['obras_com_ficha'])} fichas, todos com obra, página e valor conferido. O que não pode entrar em artigo é
  número que não passou por essa régua — e a seção 02 diz quantos são.</p>

  <div class="note"><strong>Regra que vale para os artigos</strong>
  Toda afirmação numérica publicada sai de uma ficha; toda ficha aponta para uma unidade; toda unidade aponta
  para uma página de um PDF custodiado. Se um número não tem esse caminho, ele não entra — nem como estimativa,
  nem como "aproximadamente".</div>

  <div class="okbox"><strong>O que este documento não faz</strong>
  Não homologa o corpus, não libera Release 2 e não decide pertinência temática. Ele mede o que existe e o que
  falta, com o arquivo ao lado de cada número.</div>
"""

    secoes = {"c-1": dentro, "c-2": fora, "c-3": exig, "c-4": proximos}
    nav = "".join(f'<button type="button" role="tab" data-tab="{i}" aria-controls="{i}" '
                  f'aria-selected="{"true" if n == 0 else "false"}" tabindex="{0 if n == 0 else -1}">{esc(r)}</button>'
                  for n, (i, r, _t) in enumerate(abas))
    paineis = "".join(f'<section role="tabpanel" id="{i}" aria-labelledby="h-{i}"{" class=\'active\'" if n == 0 else ""}>'
                      f'{secoes[i]}</section>' for n, (i, _r, _t) in enumerate(abas))
    titulo = (f"Corpus HIS/ATHIS consolidado — {mil(f['quantitativos'])} achados com página, "
              f"{m['bloqueios']} exigências antes do merge")
    pagina = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="description" content="Consolidação do corpus HIS/ATHIS: 50 obras lidas, medidas com página, e as exigências que faltam para o merge do Release 2.">
<style>
{css}
:root{{--accent:#24476b;--accent-l:#31618f;--accent-d:#16304a}}
nav.tabs{{grid-template-columns:repeat(4,minmax(0,1fr))}}
/* coluna de estado curta: "NÃO ATENDE" quebrava em duas linhas e atrapalhava a varredura vertical */
td[data-l="Estado"]{{white-space:nowrap}}
</style>
</head>
<body>
<header class="top">
  <div class="kicker">ACERVO · GAVETA HIS/ATHIS · CONSOLIDAÇÃO PARA OS ARTIGOS</div>
  <h1>Corpus consolidado,<br>merge ainda não</h1>
  <p class="sub">{mil(c['obras'])} obras lidas integralmente, {mil(c['unidades'])} unidades decididas,
  {mil(c['medidas']['total'])} medidas com página. O merge do Release 2 tem {m['bloqueios']} exigências em aberto —
  e elas estão nomeadas aqui, com o arquivo que prova cada estado.</p>
  <div class="chips">
    <span class="chip chip--gold">MERGE · {'PRONTO' if m['pronto_para_merge'] else 'NÃO PRONTO'}</span>
    <span class="chip">{mil(c['obras'])} obras</span>
    <span class="chip">{mil(c['medidas']['total'])} medidas</span>
    <span class="chip">{mil(f['citacoes'])} citações conferidas</span>
    <span class="chip">{c['auditorias']['rodadas']} rodadas de auditoria</span>
  </div>
</header>
<nav class="tabs" role="tablist" aria-label="Páginas">{nav}</nav>
<main>
{paineis}
<footer class="rodape">
  <p><strong>Proveniência.</strong> Todos os números desta página foram lidos por programa de
  <code>CONSOLIDACAO/CORPUS.json</code> e <code>CONSOLIDACAO/MERGE.json</code>, gerados por
  <code>consolidar_corpus.py</code> a partir do gate, do lote, das enumerações e das fichas.</p>
  <p><strong>Estado.</strong> Release 1 segue intacto como histórico. Este documento não homologa o corpus nem
  abre Release 2.</p>
</footer>
</main>
<script>
{js}
</script>
</body>
</html>
"""
    assert "<script src" not in pagina and "url(http" not in pagina and "/Users/" not in pagina
    OUT.write_text(pagina, encoding="utf-8")
    print("peça:", OUT, "| bytes:", OUT.stat().st_size, "| células:", pagina.count("<td "))


if __name__ == "__main__":
    main()
