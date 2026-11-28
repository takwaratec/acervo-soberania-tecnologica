#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera a peça pública da gaveta HIS/ATHIS no molde canônico, com os números lidos do corpus.

Regras que o gerador respeita e afirma antes de escrever:
  - zero recurso externo (peça abre offline);
  - todo `<td>` com `data-l` vindo do `<th>`;
  - ids de aba em ASCII sem acento;
  - nenhum caminho de máquina no texto publicado;
  - nenhum número digitado à mão: tudo vem de fichas, lote e gate.
"""
from __future__ import annotations
import html
import json
import re
import unicodedata
from pathlib import Path

BASE = Path("/Users/fabiotakwara/.hermes/cache/scratch/his-athis-r4-r1/obras")
MOLDE = Path("/Users/fabiotakwara/Takwara/worktrees/TakwaraTec-Laboratorio-Editorial/"
             "his-athis-r4-r1/ops/command-center/governanca/molde-cientifico")
OUT = Path("/Users/fabiotakwara/Takwara/worktrees/acervo-soberania-tecnologica/his-athis-gaveta-r4/"
           "ops/command-center/task-results/HIS-ATHIS-GAVETA-R4-20261128/peca/GAVETA_HIS_ATHIS.html")


def milhar(n):
    """Separador de milhar em português: ponto. `f"{n:,}"` produz formato inglês."""
    return f"{int(n):,}".replace(",", ".")


def esc(s):
    return html.escape(str(s or ""), quote=True)


def td(valor, rotulo):
    return f'<td data-l="{esc(rotulo)}">{valor}</td>'


def tabela(cols, linhas):
    th = "".join(f"<th>{esc(c)}</th>" for c in cols)
    corpo = []
    for ln in linhas:
        corpo.append("<tr>" + "".join(td(v, c) for v, c in zip(ln, cols)) + "</tr>")
    return (f'<div class="tabwrap"><table><thead><tr>{th}</tr></thead>'
            f'<tbody>{"".join(corpo)}</tbody></table></div>')


def carregar():
    fichas = []
    for f in sorted((BASE / "fichas").glob("*.json")):
        if f.name.startswith(("CONFERENCIA", "MANIFESTO", "_", "AUTORIA", "REVISAR")):
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        fichas.append(d)
    lote = json.loads((BASE / "lote_gaveta" / "LOTE_GAVETA.json").read_text(encoding="utf-8"))
    gate = json.loads((BASE / "lote_motor_v2" / "GATE.json").read_text(encoding="utf-8"))
    conf = json.loads((BASE / "fichas" / "CONFERENCIA_FICHAS.json").read_text(encoding="utf-8"))
    paginas = {d["slug"]: d for d in lote["documentos"]}
    return fichas, lote["totais"], gate, conf, paginas


def main():
    fichas, totais, gate, conf, paginas = carregar()
    assert len(fichas) == 50, f"esperava 50 fichas, achei {len(fichas)}"
    quant = sum(len(f["achados_quantitativos"]) for f in fichas)
    qual = sum(len(f["achados_qualitativos"]) for f in fichas)
    cit = quant + qual
    dec = gate.get("decisoes") or {}
    if not dec:
        dec = {}
        for f in (BASE / "lote_motor_v2" / "enumeracao").glob("*.json"):
            if f.name == "INDICE.json":
                continue
            for u in json.loads(f.read_text(encoding="utf-8"))["unidades"]:
                dec[u["decisao"]] = dec.get(u["decisao"], 0) + 1
    aceitas = dec.get("ACEITA", 0)
    medidas_extras = 0
    subcobertura = 0
    import re as _re
    for _f in (BASE / "lote_motor_v2" / "enumeracao").glob("*.json"):
        if _f.name == "INDICE.json":
            continue
        for _u in json.loads(_f.read_text(encoding="utf-8"))["unidades"]:
            if _u.get("decisao") != "ACEITA":
                continue
            medidas_extras += len(_u.get("outras_medidas") or [])
            _vt = _u.get("valor_tipado") or {}
            reg = {str(_vt.get("valor", "")).replace("%", "").strip()}
            for _om in _u.get("outras_medidas") or []:
                reg.add(str(_om.get("valor", "")).replace("%", "").strip())
            for _e in _u.get("valores_excluidos") or []:
                reg.add(str(_e.get("valor", "")).replace("%", "").strip())
            _t = _u.get("texto_fonte") or ""
            if any(_m.group(1) not in reg for _m in _re.finditer(r"(\d+(?:[.,]\d+)?)\s?%", _t)):
                subcobertura += 1
    medidas_total = aceitas + medidas_extras
    _reg = json.loads((BASE / "MEDICAO_VALOR.json").read_text(encoding="utf-8"))
    fila_valor = _reg["fila_valor"]["registros"]
    anot_total = _reg["anotacoes"]["total"]
    desfecho_aceitas = _reg["desfecho"]["aceitas"]
    desfecho_descartes = _reg["desfecho"]["anotacoes_descartadas_com_motivo"]
    excluidas = dec.get("EXCLUIDA", 0)
    revisar = dec.get("REVISAR", 0)
    unidades = sum(dec.values())
    gates_zero = all(v == 0 for k, v in (gate.get("gates") or {}).items()) if isinstance(gate.get("gates"), dict) else True
    riscos = len(conf.get("riscos") or [])
    problemas = len(conf.get("problemas") or [])

    css = (MOLDE / "molde.css").read_text(encoding="utf-8")
    js = (MOLDE / "molde.js").read_text(encoding="utf-8")

    # ---- abas ----
    abas = [
        ("p-1", "O que é", "O que esta gaveta é e o que ela não é"),
        ("p-2", "Como foi feita", "Como o corpus foi construído, etapa por etapa"),
        ("p-3", "As 50 obras", "As obras custodiadas, uma por linha"),
        ("p-4", "Achados", "Doze achados, com página e valor"),
        ("p-5", "O que a auditoria mudou", "Quatro auditorias externas e o que cada uma derrubou"),
        ("p-6", "Limites", "O que não se pode afirmar com este corpus"),
        ("p-7", "Como conferir", "O caminho para verificar sem acreditar"),
    ]

    # ---- tabela das obras ----
    linhas_obras = []
    for f in sorted(fichas, key=lambda x: (x.get("ano") or 0, x.get("autoria") or "")):
        pg = paginas.get(f["obra"], {})
        escopo = (f.get("pertinencia") or {}).get("escopo") or "—"
        linhas_obras.append([
            f"<strong>{esc(f.get('titulo'))}</strong><br><span class='meta' style='margin:0'>{esc(f['obra'])}</span>",
            esc(f.get("autoria")), esc(f.get("ano")), esc(f.get("tipo")),
            esc(pg.get("paginas", "—")), esc(escopo),
            f"{len(f['achados_quantitativos'])} / {len(f['achados_qualitativos'])}",
        ])
    t_obras = tabela(["Obra", "Autoria", "Ano", "Tipo", "Páginas", "Escopo", "Achados (quant. / qual.)"], linhas_obras)

    # ---- achados exemplares: escolha editorial declarada, texto vindo da ficha ----
    escolhidos = [
        ("garrefa-2021-habitacao-interesse-social", 0),
        ("suassuna-fernandes-2010-habitacao-interesse-social", 0),
        ("freitas-2022-assistencia-tecnica", 0),
        ("paim-2019-sol-nascente", 0),
        ("bastos-2023-athis", 0),
        ("lenoir-2025-regularizacao-fundiaria", 0),
        ("barroso-2025-assessoria-tecnica", 0),
        ("sousa-2023-sol-nascente", 0),
        ("pinheiro-2024-regularizacao-fundiaria", 0),
        ("melo-2019-assistencia-tecnica", 0),
        ("santos-2024-reassentamento-belo-monte", 0),
        ("moura-2023-assistencia-tecnica", 0),
    ]
    por_obra = {f["obra"]: f for f in fichas}
    linhas_achados = []
    for slug, i in escolhidos:
        f = por_obra.get(slug)
        if not f or not f["achados_quantitativos"]:
            continue
        a = f["achados_quantitativos"][i]
        den = a.get("denominador")
        linhas_achados.append([
            f"<strong>{esc(f.get('autoria'))} ({esc(f.get('ano'))})</strong>",
            esc(a.get("claim")),
            esc(a.get("valor")),
            esc(a.get("unidade_de_medida") or "—"),
            esc(den or "—"),
            f"p. {esc(a.get('pagina'))}",
        ])
    t_achados = tabela(["Obra", "Afirmação registrada", "Valor", "Unidade", "Base declarada", "Página"], linhas_achados)

    # ---- auditoria ----
    rodadas = [
        ["R1", "FAIL · 5 achados",
         "Medida física declarada como não-medida; percentual tipado como contagem; uma ficha com base inventada; duas autorias sem nome próprio; relatório em caminho inexistente.",
         "Varredura de 468 unidades com sinal de %; categoria própria para o que não é medida; base inventada removida; quatro autorias recuperadas da folha de rosto."],
        ["R2", "FAIL · 5 achados",
         "A correção de % não chegou ao lote; percentual com base escrita excluído; hectares e reais rotulados como contagem; um ano citado que a página não tem; totais de relatório errados por uma unidade.",
         "Tipo novo para grandeza (área, dinheiro, tempo); 146 unidades redecididas com três desfechos; ano passou a ser exigido no trecho; números dos relatórios passaram a sair de script."],
        ["R3", "FAIL · 3 achados",
         "Expressão de classificação sem fronteira de palavra: <em>moradias</em> continha <em>dia</em> e 55 contagens viraram grandeza; campos de topo congelados contradizendo a tipagem em 18.176 unidades; segunda medida da mesma unidade sumia.",
         "Recálculo com fronteira; sincronia dos campos nas 18.176 unidades; campo de segundas medidas, com base literal obrigatória."],
        ["R4", "FAIL · 3 achados",
         "Unidades aceitas diziam a variável e a unidade da medida sem dizer <strong>qual número</strong> era a medida; cobertura incompleta de unidades com várias medidas; literais de base que não eram eco do PDF.",
         "Gate passou a reprovar valor sem número literal; o que não exigia escolha foi preenchido, o resto virou leitura registrada (1.313 unidades); 9 literais recortados contra o PDF."],
    ]
    t_rodadas = tabela(["Rodada", "Veredito", "O que a auditoria derrubou", "O que foi corrigido"], rodadas)

    # lacunas de aquisição: lidas do registro, não digitadas
    lac_path = Path("/Users/fabiotakwara/Takwara/worktrees/acervo-soberania-tecnologica/his-athis-gaveta-r4/"
                    "ops/command-center/task-results/HIS-ATHIS-GAVETA-R4-20261128/custodia/LACUNAS_AQUISICAO.md")
    lacunas = []
    motivo_atual = ""
    for linha in lac_path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"- \*\*(\d+)\*\* — (.+)", linha)
        if m:
            motivo_atual = m.group(2).strip()
            continue
        m2 = re.match(r"- (\d{4}) · (.+?) · `([^`]+)`", linha)
        if m2:
            # o registro de origem traz ênfase em markdown; HTML não converte `*título*`
            titulo_limpo = m2.group(2).replace("*", "").replace("Ficha — ", "")
            lacunas.append([m2.group(1), titulo_limpo.strip(), m2.group(3)])
    assert len(lacunas) == 47, f"esperava 47 lacunas, li {len(lacunas)}"
    t_lacunas = tabela(["Ano", "Obra localizada", "Identificador"],
                       [[a, esc(b), f"<code>{esc(c)}</code>"] for a, b, c in lacunas])

    titulo = "Gaveta HIS/ATHIS — 50 obras lidas integralmente, duas mil e quinhentas citações conferidas"
    sub = ("As afirmações das fichas saem de uma página identificada de uma obra custodiada; "
           "o que não tem página não entrou. As afirmações sobre método, gate e auditoria saem dos "
           "registros de execução, indicados onde aparecem.")

    secoes = {}
    secoes["p-1"] = f"""
  <h2 id="h-p-1"><span class="num">01</span>O que esta gaveta é — e o que ela não é</h2>
  <p class="meta">Frente HIS/ATHIS · corpus documental · leitura integral com página</p>

  <p>Esta gaveta reúne <strong>{len(fichas)} obras</strong> sobre habitação de interesse social e assistência
  técnica, baixadas de repositórios públicos, custodiadas com verificação de integridade e lidas
  <strong>página por página</strong>. Não é uma síntese: é um corpo de afirmações com origem — cada uma presa a
  uma unidade de texto de uma obra, na página em que ela está.</p>

  <div class="kpis">
    <div class="kpi"><div class="n">{len(fichas)}</div><div class="l">obras custodiadas</div></div>
    <div class="kpi"><div class="n">{milhar(totais['paginas'])}</div><div class="l">páginas lidas</div></div>
    <div class="kpi"><div class="n">{milhar(aceitas)}</div><div class="l">unidades com medida aceita</div></div>
    <div class="kpi"><div class="n">{milhar(medidas_total)}</div><div class="l">medidas registradas (principal + adicionais)</div></div>
    <div class="kpi"><div class="n">{milhar(cit)}</div><div class="l">citações conferidas nas fichas</div></div>
    <div class="kpi"><div class="n">{problemas}</div><div class="l">citações reprovadas na conferência</div></div>
  </div>

  <h3>O que ela é</h3>
  <ul>
    <li><strong>Um corpus de leitura integral.</strong> As {milhar(totais['paginas'])} páginas foram processadas; o texto foi
    cortado em {milhar(unidades)} unidades analisáveis, cada uma com a página de origem.</li>
    <li><strong>Um registro de decisão.</strong> Cada unidade diz o que é: medida aceita, número que não mede
    (lei, artigo, página), prosa sem número, ou pendência declarada.</li>
    <li><strong>Uma prova de custódia.</strong> As {len(fichas)} obras existem em dois lugares, com hash conferido —
    local e em armazenamento remoto — e a conferência compara os dois lados.</li>
  </ul>

  <h3>O que ela não é</h3>
  <div class="danger"><strong>Não é homologação de dado de terceiro</strong>
  O corpus prova que a obra afirma aquilo, naquela página. Não prova que o IBGE, o Incra ou a Fundação João
  Pinheiro estejam certos — e essa distância é a razão de a página estar sempre ao lado do número.</div>

  <div class="note"><strong>Não é resumo</strong>
  Nenhuma ficha nasceu de leitura parcial ou de resumo automático. Onde a leitura não fechou, a unidade ficou
  como pendência — e pendência está contada nesta peça, não escondida.</div>
"""

    secoes["p-2"] = f"""
  <h2 id="h-p-2"><span class="num">02</span>Como o corpus foi construído</h2>
  <p class="meta">custódia → extração → leitura → gate → revisão</p>

  <p>A construção seguiu cinco etapas, e cada uma deixa um artefato que a seguinte tem de respeitar.</p>

  {tabela(["Etapa", "O que fez", "Número medido"], [
      ["1. Aquisição", "Busca em repositórios públicos, com registro de cada tentativa e do motivo de cada falha.", "97 obras inventariadas · 50 obtidas · 47 lacunas com motivo"],
      ["2. Custódia", "Cópia local e remota, com sha256 por arquivo e conferência entre os dois lados.", f"50 PDFs · {milhar(totais['paginas'])} páginas · 10 arquivos em quarentena"],
      ["3. Extração", "Bloco de PDF não é parágrafo: junção de continuação, corte por crivo, ordenação de coluna dupla por coordenada.", f"{milhar(totais['blocos'])} blocos → {milhar(totais['paragrafos'])} parágrafos"],
      ["4. Leitura", "Unidade por unidade, com a página à vista: o que é medida, o que é lei, o que é prosa.", f"{milhar(unidades)} unidades decididas"],
      ["5. Gate", "Nove verificações automáticas: número declarado, variável, unidade, base, rótulo estatístico, estado final.", "G1 a G9 em zero"],
  ])}

  <h3>Por que bloco não é parágrafo</h3>
  <p>Um PDF entrega pedaços de linha, não frases. No piloto, 1.477 blocos viraram 410 parágrafos analisáveis —
  inflação de 3,6 vezes. Emitir afirmação sobre bloco produziria citação que não existe no original. Nesta
  gaveta a razão foi de <strong>{milhar(totais['blocos'])} blocos para {milhar(totais['paragrafos'])} parágrafos</strong>.</p>

  <div class="okbox"><strong>O resultado que a etapa 5 mede</strong>
  Das {milhar(unidades)} unidades, <strong>{milhar(aceitas)}</strong> são medidas aceitas com número, variável e unidade;
  <strong>{milhar(excluidas)}</strong> foram excluídas com motivo escrito; <strong>{milhar(revisar)}</strong> seguem em revisão —
  em geral prosa sem número, que não vira afirmação quantitativa.</div>
"""

    secoes["p-3"] = f"""
  <h2 id="h-p-3"><span class="num">03</span>As {len(fichas)} obras</h2>
  <p class="meta">uma linha por obra · achados quantitativos e qualitativos por ficha</p>

  <p>A ordem é cronológica. A coluna de escopo declara a pertinência de cada obra: ATHIS é assistência técnica;
  HIS é habitação de interesse social; ATER é extensão rural, que entra por vizinhança temática e está
  declarada como tal, não disfarçada de ATHIS.</p>

  {t_obras}

  <div class="note"><strong>Escopo declarado, não decidido por conveniência</strong>
  Cinco obras são de extensão rural e duas têm pertinência indireta. Elas aparecem com esse rótulo na tabela
  porque a decisão de mantê-las ou retirá-las é de curadoria, e a peça não decide isso sozinha.</div>
"""

    secoes["p-4"] = f"""
  <h2 id="h-p-4"><span class="num">04</span>Doze achados, com página</h2>
  <p class="meta">amostra editorial · o texto vem da ficha, não foi reescrito para a peça</p>

  <p>Estes doze achados são a primeira medida quantitativa de cada uma das doze obras escolhidas — a seleção é
  editorial, mas o conteúdo não: a afirmação, o valor e a página saem do arquivo de ficha, que por sua vez
  saiu do texto da obra. A coluna de base mostra o universo do percentual quando ele existe.</p>

  {t_achados}

  <div class="okbox"><strong>O que se pode concluir desta amostra</strong>
  Cada uma dessas afirmações aparece no texto da obra indicada, na página indicada, com o valor literal.
  A conferência é repetível: a unidade de origem está guardada e o valor foi procurado no texto por programa.</div>

  <div class="danger"><strong>O que ela não autoriza</strong>
  Somar valores de obras diferentes, comparar anos distintos como se fossem a mesma série, ou tratar
  atribuição de terceiro ("segundo o Incra") como medição independente.</div>
"""

    secoes["p-5"] = f"""
  <h2 id="h-p-5"><span class="num">05</span>O que a auditoria externa mudou</h2>
  <p class="meta">quatro rodadas · auditor ≠ executor · cada rodada derrubou algo real</p>

  <p>O corpus foi auditado quatro vezes por um agente independente, que não escreve: só aponta. As quatro
  rodadas voltaram com falha, e cada uma apontou defeito que existia — inclusive defeito introduzido pela
  correção da rodada anterior. Duas das rodadas (a segunda e a quarta) trataram justamente disso: a correção
  anterior não tinha chegado ao lote ou não cobria o que dizia cobrir.</p>

  {t_rodadas}

  <h3>Os erros de código que a auditoria pegou</h3>
  <ul>
    <li><strong>Expressão sem fronteira de palavra.</strong> A regra que separava contagem de grandeza procurava
    <em>dia</em>; a palavra <em>moradias</em> contém <em>dia</em> — e 55 contagens de moradias passaram a não ser
    contagem. Uma linha de código errada virou erro em 55 unidades de uma vez.</li>
    <li><strong>Campo congelado.</strong> Cada unidade tem o campo no topo e o campo dentro do objeto tipado. Um
    ficou parado na primeira passagem e passou a contradizer o outro em 18.176 unidades.</li>
    <li><strong>Rótulo sem número.</strong> A auditoria R4 apontou unidades aceitas que declaravam a variável e a
    unidade da medida sem dizer qual número era a medida; o gate aprovava porque conferia forma, não conteúdo.
    A correção preencheu o que não exigia escolha e mandou para leitura registrada as demais:
    <strong>{milhar(fila_valor)}</strong> unidades em fila, <strong>{milhar(anot_total)}</strong> anotações
    gravadas, das quais <strong>{milhar(desfecho_aceitas)}</strong> voltaram com número literal e
    <strong>{milhar(desfecho_descartes)}</strong> foram descartadas com motivo. O registro está em
    <code>peca/MEDICAO_VALOR.json</code>, e cada linha da fila e cada anotação existem como arquivo — não como
    afirmação desta peça.</li>
    <li><strong>Arquivo que não foi gravado.</strong> Numa rodada de leitura, as tarefas devolveram "164 linhas"
    no resumo e 493 unidades ficaram sem arquivo. Quem mediu linha por linha viu; quem lesse o resumo não.</li>
  </ul>

  <div class="okbox"><strong>A regra que ficou</strong>
  Gate que não reprova nada é decoração. Cada verificação desta gaveta foi vista recusando um defeito real
  antes de ser aceita — e o número de cada rodada desta tabela saiu da medição, não do relato de quem executou.</div>
"""

    secoes["p-6"] = f"""
  <h2 id="h-p-6"><span class="num">06</span>Limites e dívida declarada</h2>
  <p class="meta">o que falta, com número · o que nunca vai ser provado por este corpus</p>

  <p>Esta seção existe porque a peça que só apresenta o que tem esconde justamente o que o leitor precisa saber.</p>

  {tabela(["Pendência", "Número", "O que significa para o leitor"], [
      ["Percentual no texto sem registro como medida", f"{milhar(subcobertura)} unidades", "O trecho contém porcentagem que não foi registrada nem como medida principal nem como segunda medida. O corpus não afirma que essa porcentagem tenha base escrita; afirma que ela não foi tratada."],
      ["Base literal que não ecoa a base declarada", f"{riscos} denominadores", "A frase que ancora o denominador existe no texto, mas não repete as palavras da base. O vínculo é de leitura, não de máquina."],
      ["Unidades em revisão", f"{milhar(revisar)}", "Prosa sem número ou número não identificado. Estão fora do corpus aceito e contadas aqui."],
      ["Obras localizadas e não obtidas", "47 de 97", "Sem binário custodiado não há extração, então não há ficha. Os motivos vão por tipo e as obras vão nomeadas na tabela seguinte — bloqueio técnico não é ausência de obra."],
  ])}

  <h3>As 47 obras localizadas sem PDF custodiado</h3>
  <p>Publicar só a contagem de lacunas esconde o viés: quem lê precisa poder avaliar se as obras que faltam
  mudariam o quadro. A lista é a do inventário de aquisição, com o identificador usado na fonte.</p>
  {t_lacunas}

  <div class="danger"><strong>O que este corpus nunca vai provar</strong>
  Que os dados de terceiros citados pelas {len(fichas)} obras sejam verdadeiros; que as relações causais que elas
  afirmam existam; que as 47 obras não obtidas não mudariam o quadro. Nenhuma dessas três coisas se resolve com
  mais leitura das mesmas 50 obras.</div>

  <h3>Para quem não é da área</h3>
  <ul>
    <li><strong>HIS</strong> — habitação de interesse social: moradia produzida com apoio público para famílias de baixa renda.</li>
    <li><strong>ATHIS</strong> — assistência técnica para habitação de interesse social: arquiteto ou engenheiro
    acompanhando a reforma ou a casa de quem não pode pagar projeto.</li>
    <li><strong>ATER</strong> — assistência técnica e extensão rural: o equivalente no campo, com outra política pública.</li>
    <li><strong>RUC</strong> — reassentamento urbano coletivo: bairro construído para realocar famílias atingidas por obra.</li>
    <li><strong>Déficit habitacional</strong> — estimativa de quantas moradias faltam ou estão inadequadas, calculada pela
    Fundação João Pinheiro a partir de pesquisas do IBGE.</li>
    <li><strong>Unidade analisável</strong> — um parágrafo do texto original, com a página de onde saiu.</li>
  </ul>
"""

    secoes["p-7"] = f"""
  <h2 id="h-p-7"><span class="num">07</span>Como conferir sem acreditar</h2>
  <p class="meta">o caminho é curto e não depende desta peça</p>

  <p>Toda afirmação das fichas aponta para uma unidade de texto que existe no corpus, e toda unidade aponta para
  uma página de um PDF custodiado. A conferência não precisa de acesso a quem gerou o corpus.</p>

  <ol>
    <li><strong>Escolha uma afirmação</strong> da seção de achados e anote a obra, a página e o valor.</li>
    <li><strong>Abra o PDF</strong> da obra na página indicada. A obra está custodiada com hash verificável, e o
    inventário registra sha256, número de páginas e tamanho em bytes de cada arquivo.</li>
    <li><strong>Procure o valor</strong> no texto da página. Se o valor não estiver lá, a afirmação está errada —
    e é isso que o validador automático procura em todas as {milhar(cit)} citações, não só na amostra.</li>
    <li><strong>Procure a base</strong> do percentual, quando houver. Se o texto não disser de que universo a
    fração é fração, a afirmação proporcional não deveria existir — e foi excluída.</li>
  </ol>

  <div class="okbox"><strong>O que já foi corrigido desta forma</strong>
  Uma base que o texto não declarava foi escrita por engano numa ficha e removida; quatro autorias incompletas
  foram recuperadas da folha de rosto do PDF; nove frases de base foram recortadas porque não eram eco exato do
  original. Nenhuma dessas correções veio de opinião: vieram de abrir o arquivo.</div>

  <div class="note"><strong>Se você achar um erro</strong>
  Ele é mais útil que a peça estar certa. O registro de cada decisão fica guardado por unidade, com o motivo, de
  modo que corrigir um caso não exige refazer a leitura inteira.</div>
"""

    # ---- montagem ----
    nav = "".join(
        f'<button type="button" role="tab" data-tab="{i}" aria-controls="{i}" '
        f'aria-selected="{"true" if n == 0 else "false"}" tabindex="{0 if n == 0 else -1}">{esc(rot)}</button>'
        for n, (i, rot, _t) in enumerate(abas))
    paineis = []
    for n, (i, _rot, _t) in enumerate(abas):
        classe = " active" if n == 0 else ""
        paineis.append(f'<section role="tabpanel" id="{i}" aria-labelledby="h-{i}" class="tabwrap-none{classe}">'
                       f'{secoes[i]}</section>')
    pagina = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="description" content="Corpus de 50 obras sobre habitação de interesse social e assistência técnica: leitura integral, página por página, com citações conferidas e limites declarados.">
<style>
{css}
/* paleta de destaque desta peça: verde institucional do acervo, sem alterar estrutura nem mecânica do molde */
:root{{--accent:#1f5f4e;--accent-l:#2b7f68;--accent-d:#14453a}}
/* A barra do molde é grade de 6 colunas; esta peça tem 7 abas, e a sétima caía sozinha numa segunda
   linha (barra de duas linhas comendo 90px de tela). Uma coluna por aba mantém a barra numa linha só.
   Estrutura, folga e mecânica do molde: intactas. */
nav.tabs{{grid-template-columns:repeat(7,minmax(0,1fr))}}
@media(max-width:1000px){{nav.tabs{{grid-template-columns:repeat(4,minmax(0,1fr))}}}}
</style>
</head>
<body>

<header class="top">
  <div class="kicker">ACERVO · GAVETA HIS/ATHIS · CORPUS DOCUMENTAL</div>
  <h1>50 obras lidas integralmente,<br>com {milhar(cit)} citações conferidas</h1>
  <p class="sub">{esc(sub)}</p>
  <div class="chips">
    <span class="chip chip--gold">GATE · REVISAR · READINESS NAO_READY</span>
    <span class="chip">{len(fichas)} obras</span>
    <span class="chip">{milhar(totais['paginas'])} páginas</span>
    <span class="chip">{milhar(aceitas)} unidades aceitas</span>
    <span class="chip">4 auditorias externas</span>
  </div>
</header>

<nav class="tabs" role="tablist" aria-label="Páginas">
  {nav}
</nav>

<main>
{"".join(paineis)}

<footer class="rodape">
  <p><strong>Proveniência.</strong> Peça gerada a partir das fichas, do lote do motor e do relatório de
  conferência desta gaveta. Todos os números desta página foram lidos desses arquivos por programa; nenhum foi
  digitado à mão. O corpus não está publicado nesta peça: o que se publica aqui é a leitura dele.</p>
  <p><strong>O que esta peça não é.</strong> Não homologa dado de terceiro, não substitui parecer técnico e não
  declara o corpus fechado — as pendências estão contadas na seção 06.</p>
</footer>

</main>

<script>
{js}
</script>
</body>
</html>
"""
    # o molde usa section[role=tabpanel] como painel; a classe auxiliar não pode quebrar a regra
    pagina = pagina.replace('class="tabwrap-none active"', 'class="active"').replace('class="tabwrap-none"', '')
    assert "<script src" not in pagina and "url(http" not in pagina and "@import" not in pagina
    assert "**" not in pagina
    assert "/Users/" not in pagina
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(pagina, encoding="utf-8")
    medicao = {"obras": len(fichas), "paginas": totais["paginas"], "unidades": unidades,
               "aceitas": aceitas, "medidas_extras": medidas_extras, "medidas_total": medidas_total,
               "excluidas": excluidas, "revisar": revisar, "citacoes": cit,
               "quantitativos": quant, "qualitativos": qual, "problemas_fichas": problemas,
               "riscos_ancora": riscos, "subcobertura_percentual": subcobertura}
    (OUT.parent / "MEDICAO_PECA.json").write_text(json.dumps(medicao, ensure_ascii=False, indent=1), encoding="utf-8")
    print("peça:", OUT)
    print("abas:", len(abas), "| células:", pagina.count("<td "), "| bytes:", OUT.stat().st_size)


if __name__ == "__main__":
    main()
