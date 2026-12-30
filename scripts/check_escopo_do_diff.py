#!/usr/bin/env python3
"""Gate A7 (AGENTS_LOCAL.md § Conferência de afirmação).

Mede o diff de uma branch de frente contra uma base e recusa quando há arquivo fora da gaveta
declarada — em especial DELECAO (branch atrasada apaga trabalho alheio) e MODIFICACAO fora da
gaveta (regressao de conteudo de outra frente).

Não abre PR, não decide conteudo: mede escopo.

Uso:
    python3 scripts/check_escopo_do_diff.py --base origin/main --permitir docs/analises/x --permitir scripts/
    python3 scripts/check_escopo_do_diff.py --base origin/main --permitir docs/analyses/cobre --json
    python3 scripts/check_escopo_do_diff.py --base origin/main --frente BAMBU-SCIENCE --registro ../r4-claims/frentes_abertas
"""
import argparse
import glob
import hashlib
import json
import os
import os
import subprocess
import sys


class MedicaoFalhou(RuntimeError):
    """O instrumento não conseguiu medir. É diferente de 'medido e reprovado'."""


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise MedicaoFalhou(f"git {' '.join(args)} -> exit {r.returncode}: {r.stderr.strip()[:200]}")
    return r.stdout


def diff_status(base, ref="HEAD"):
    saida = git("diff", "--name-status", f"{base}...{ref}", "--")
    itens = []
    for linha in saida.splitlines():
        if not linha.strip():
            continue
        partes = linha.split("\t")
        itens.append({"status": partes[0], "paths": [p for p in partes[1:] if p]})
    return itens


def _base_do_estagio():
    """Contra o que o índice é medido em --staged: MERGE_HEAD em merge, HEAD fora dele.

    `git diff --cached HEAD` compara o índice com o NOSSO pai. Num merge, esse pai é a ponta do
    nosso ramo: todo arquivo que a base trouxe aparece como alteração que o commit faz, e o
    merge é recusado por contaminação que não existe (medido em 2026-12-14: a frente
    REVISAO-CADERNOS levou 16 arquivos da main acusados FORA num merge commit e só passou com
    --no-verify — o oposto do que o hook existe para fazer).
    Em merge em curso (MERGE_HEAD existe), o que o commit acrescenta é o índice contra
    MERGE_HEAD: o trabalho do ramo, que é o que a régua mede.
    """
    try:
        git("rev-parse", "--verify", "-q", "MERGE_HEAD")
    except MedicaoFalhou:
        return "HEAD"
    return "MERGE_HEAD"


def diff_status_staged():
    """O que o PRÓXIMO commit MUDA: o índice contra HEAD (ou contra MERGE_HEAD, em merge).

    Não é a base, é o HEAD. Arquivo modificado no disco e não adicionado não entra (o commit não o
    leva). E medir contra `origin/main` em vez de HEAD repete o defeito de dois pontos dentro do
    hook: todo arquivo que a main ganhou depois do checkout aparece como alteração que o commit não
    faz — e o commit é recusado por contaminação que não existe.
    """
    saida = git("diff", "--name-status", "--cached", _base_do_estagio(), "--")
    itens = []
    for linha in saida.splitlines():
        if not linha.strip():
            continue
        partes = linha.split("\t")
        itens.append({"status": partes[0], "paths": [p for p in partes[1:] if p]})
    return itens


def dentro(caminho, prefixos):
    return any(caminho == p.rstrip("/") or caminho.startswith(p.rstrip("/") + "/") for p in prefixos)


def _prefixo(escopo):
    """`docs/analyses/bambu-estrutural/**` -> `docs/analyses/bambu-estrutural`."""
    return escopo.rstrip("/").removesuffix("/**").rstrip("/")


# A9.4 — os três campos do registro que decidem o que a frente pode escrever. Mudá-los no mesmo commit
# que usa o escopo é a autoalteração: a frente reescreve a própria cerca e passa do lado de dentro dela.
CAMPOS_QUE_DECIDEM_ESCOPO = ("write_scope", "front", "repo")


def _diferenca(antes, depois):
    """Descreve o que mudou — '+X' e '-Y' quando é lista, valor a valor quando é escalar."""
    if isinstance(antes, list) and isinstance(depois, list):
        ganhos = [e for e in depois if e not in antes]
        perdas = [e for e in antes if e not in depois]
        partes = [f" +{g}" for g in ganhos] + [f" -{l}" for l in perdas]
        return "".join(partes) if partes else " (ordem alterada)"
    return f" {str(antes)[:60]} -> {str(depois)[:60]}"


def registro_na_base(base_sha, caminho):
    """O registro como ele era no commit-base. None quando não existia (criação, não alteração).

    Criação é o bootstrap legítimo: a frente ainda sem arquivo precisa de um commit que o crie, e nesse
    commit não há campo anterior a preservar. Alteração é o que se mede.
    """
    # Ausência se pergunta ao git por CATÁLOGO, não por texto de erro. Antes eu casava três frases na
    # mensagem, e o `git show` inclui o caminho pedido no próprio erro: um arquivo chamado
    # "does not exist.md" faria uma base ilegível passar por criação (achado do parecer, 06/12).
    # `cat-file -e <base>:<caminho>` responde 0 quando o objeto existe e falha quando não existe —
    # e o commit-base, esse, já foi validado antes de chegar aqui.
    try:
        git("cat-file", "-e", f"{base_sha}:{caminho}")
    except MedicaoFalhou:
        return None
    try:
        return json.loads(git("show", f"{base_sha}:{caminho}"))
    except Exception as e:
        raise MedicaoFalhou(f"registro '{caminho}' na base não é JSON legível: {e}")


MANIFESTO = "MANIFESTO.json"


def _bytes_da_arvore(rel, staged):
    """Bytes de `rel` como o commit os levará: do ÍNDICE quando staged, do disco quando não.

    Mesma lição do A9.4: em --staged quem manda é o índice. Ler o disco aqui deixaria o manifesto
    ser verificado contra uma árvore que o commit não leva.
    """
    if staged:
        r = subprocess.run(["git", "show", f":{rel}"], capture_output=True)
        if r.returncode != 0:
            raise MedicaoFalhou(f"git show :{rel} -> exit {r.returncode}")
        return r.stdout
    with open(rel, "rb") as fh:
        return fh.read()


def conferir_manifesto(registro_dir, staged):
    """A9.5 — o manifesto acompanha a autocorreção do registro, mas só como DERIVAÇÃO EXATA.

    O espelho tem duas metades: os registros e a cópia que os resume. Sem esta porta, a frente que
    corrige o próprio registro fica presa: mexer em MANIFESTO.json é FORA do escopo (A9.2), não mexer
    faz o gate recusar a medição ("divergiu do manifesto") e o teste do espelho reprovar — as duas
    saídas são vermelho, e a única saída prática é --admin, que atropela a régua que existe para medir.

    A porta não é licença: o manifesto só é aceito no diff se for exatamente o que os registros
    daquele commit produzem — mesmo conjunto de nomes, mesmo sha256, mesmos bytes. Manifesto que
    mente sobre o conteúdo de um arquivo não é espelho, é boato, e não passa.

    Devolve (ok, motivo). Nunca levanta: ausência de manifesto é medição falhada, não aprovação.
    """
    base = registro_dir.replace(os.sep, "/")
    try:
        cru = _bytes_da_arvore(f"{base}/{MANIFESTO}", staged)
    except (MedicaoFalhou, OSError) as e:
        return False, f"manifesto ilegível ({e})"
    try:
        man = json.loads(cru.decode("utf-8"))
    except Exception as e:
        return False, f"manifesto não é JSON legível ({e})"
    if staged:
        nomes = [q.rsplit("/", 1)[-1] for q in git("ls-files", "--", registro_dir).splitlines()
                 if q.endswith(".json") and q.rsplit("/", 1)[-1] != MANIFESTO]
    else:
        nomes = [n for n in os.listdir(registro_dir) if n.endswith(".json") and n != MANIFESTO]
    declarados = list((man.get("arquivos") or {}).keys())
    if sorted(nomes) != sorted(declarados):
        falta = sorted(set(nomes) - set(declarados))
        sobra = sorted(set(declarados) - set(nomes))
        return False, f"não cobre o diretório: falta {falta}, sobra {sobra}"
    for n in sorted(nomes):
        try:
            b = _bytes_da_arvore(f"{base}/{n}", staged)
        except (MedicaoFalhou, OSError) as e:
            return False, f"registro '{n}' ilegível ({e})"
        meta = man["arquivos"][n] or {}
        h = hashlib.sha256(b).hexdigest()
        if h != meta.get("sha256") or len(b) != meta.get("bytes"):
            return False, (f"'{n}' não confere: {h[:12]}/{len(b)}B no arquivo, "
                           f"{str(meta.get('sha256'))[:12]}/{meta.get('bytes')}B no manifesto")
    return True, "derivação exata"


def escopo_do_registro(registro_dir, frente):
    """Lê `write_scope` da frente no registro vivo (A9.1/A9.2).

    Devolve (escopos, aberta_das_outras). Levanta MedicaoFalhou quando não consegue ler — registro que
    não abre é NÃO MEDIDO, nunca PASS.

    Se o diretório traz `MANIFESTO.json` (cópia derivada do ref `r4-claims`, usada quando o repositório de
    governança é privado e o CI não o alcança), o manifesto é conferido ANTES de usar: hash por arquivo e
    o `origem_commit` declarado. Divergência é NÃO MEDIDO — cópia que não confere com o manifesto não é
    registro, é boato.
    """
    man_path = os.path.join(registro_dir, "MANIFESTO.json")
    if os.path.isfile(man_path):
        try:
            with open(man_path, encoding="utf-8") as fh:
                man = json.load(fh)
        except Exception as e:
            raise MedicaoFalhou(f"MANIFESTO.json do registro ilegível: {e}")
        for nome, meta in (man.get("arquivos") or {}).items():
            p = os.path.join(registro_dir, nome)
            if not os.path.isfile(p):
                raise MedicaoFalhou(f"registro derivado não tem '{nome}', que o manifesto declara")
            h = hashlib.sha256(open(p, "rb").read()).hexdigest()
            if h != meta.get("sha256"):
                raise MedicaoFalhou(
                    f"'{nome}' divergiu do manifesto ({h[:12]} != {str(meta.get('sha256'))[:12]}) — "
                    f"cópia derivada de r4-claims@{str(man.get('origem_commit'))[:8]} está suja; "
                    f"resincronize antes de medir")
    alvo = os.path.join(registro_dir, f"{frente}.json")
    if not os.path.isfile(alvo):
        raise MedicaoFalhou(f"registro da frente '{frente}' não encontrado em {alvo}")
    try:
        with open(alvo, encoding="utf-8") as fh:
            reg = json.load(fh)
    except Exception as e:
        raise MedicaoFalhou(f"registro de '{frente}' ilegível: {e}")
    repo_proprio = str(reg.get("repo") or "").strip().casefold()
    escopos = [_prefixo(e) for e in (reg.get("write_scope") or []) if isinstance(e, str) and e.strip()]
    if not escopos:
        raise MedicaoFalhou(f"frente '{frente}' não declara write_scope: sem gaveta não há escopo")
    # O REGISTRO NÃO É TERRITÓRIO DE FRENTE (2026-12-06). `governanca/frentes/<FRENTE>.json` é concedido pelo
    # gate, nunca pedido pelo write_scope. Antes, a frente ainda sem arquivo de registro só tinha uma saída:
    # declará-lo no próprio write_scope — e isso criava autoalteração, porque o arquivo passava a estar dentro
    # do escopo que ele mesmo mede (achado P5). A concessão resolve o bootstrap; a igualdade de campos, o resto.
    registro_proprio = os.path.join(registro_dir, os.path.basename(alvo))
    escopo_declarado = list(escopos)
    outros = {}
    for p in glob.glob(os.path.join(registro_dir, "*.json")):
        nome = os.path.splitext(os.path.basename(p))[0]
        if nome == frente:
            continue
        try:
            with open(p, encoding="utf-8") as fh:
                r = json.load(fh)
        except Exception:
            continue
        repo_outro = str(r.get("repo") or "").strip().casefold()
        if repo_proprio and repo_outro and repo_proprio != repo_outro:
            continue
        # A13.3: frente que não disputa escopo não colide. `ABSORVIDA` tem write_scope vazio — e escopo
        # vazio "contém" tudo pela regra de prefixo, o que transformava toda absorvida num falso positivo
        # contra o mundo inteiro.
        if str(r.get("estado", "")).upper() in NAO_DISPUTAM_ESCOPO:
            continue
        outros[nome] = [_prefixo(e) for e in (r.get("write_scope") or []) if isinstance(e, str) and e.strip()]
    return escopos + [registro_proprio], outros, escopo_declarado, registro_proprio


NAO_DISPUTAM_ESCOPO = {"CANCELADA", "ABSORVIDA", "ENCERRADA", "ABSORVIDA_INSTRUMENTO"}


def ato_de_eliminacao(caminho_json, path):
    """Devolve o ato registrado para `path`, ou None.

    Ato = o caminho aparece num arquivo de eliminações com sha256 do conteúdo eliminado e commit de
    autorização. Arquivo de ato declarado mas ausente NÃO é ato — é ausência de recibo, e não medir
    não é aprovar.
    """
    if not caminho_json:
        return None
    try:
        with open(caminho_json, encoding="utf-8") as fh:
            reg = json.load(fh)
    except FileNotFoundError:
        raise MedicaoFalhou(
            f"arquivo de eliminações '{caminho_json}' não existe: sem registro de ato, toda deleção "
            f"é recusada (A9.3).")
    except Exception as e:
        raise MedicaoFalhou(f"arquivo de eliminações ilegível: {e}")
    itens = reg.get("eliminacoes") if isinstance(reg, dict) else reg
    for it in itens or []:
        if not isinstance(it, dict):
            continue
        alvos = it.get("caminho") or it.get("path") or it.get("arquivo") or ""
        alvos = [alvos] if isinstance(alvos, str) else list(alvos)
        alvos = [x.strip() for x in alvos if isinstance(x, str) and x.strip()]
        # `slug` (nome do arquivo sem diretório) também vale: o ato da BAMBU-SCIENCE registra o slug,
        # e exigir o caminho completo obrigaria a reescrever um ato já autorizado pelo soberano.
        slug = it.get("slug")
        if path in alvos or (slug and (os.path.basename(path) == slug or
                                       os.path.basename(path).startswith(slug + ".md"))):
            return {"commit": it.get("commit") or it.get("autorizacao_commit") or it.get("autorizacao"),
                    "sha256": it.get("sha256"), "motivo": it.get("motivo")}
    return None


def contem(outro, proprio):
    """`proprio` contém `outro`? (A9.2 — escopo de uma frente não pode englobar o de outra.)"""
    return outro == proprio or outro.startswith(proprio + "/")


ADMISSAO_PENDENTE = "ADMISSAO_PENDENTE.json"


def admissao_pendente(registro_dir):
    """A admissão que NÃO veio do ledger: sem isso a frente nunca chega a medir escopo.

    O registro vivo é do MTCC. Quando a frente é aberta sem passar por ele — caso real: o autor escreve
    `governanca/frentes/<FRENTE>.json` à mão no primeiro commit — a governança ainda pode admitir, mas por
    um ato datado, com quem pediu, quem autorizou e qual limite foi concedido. Esse ato vira a lista de
    caminhos que a frente pode tocar até o ledger alcançá-la.

    Sem o arquivo, devolve None e a medição segue a regra normal (o write_scope do registro). A
    admissão não relaxa o A9.4: uma frente que já declara `write_scope` não pode ganhar escopo por A9.6.
    """
    caminho = os.path.join(registro_dir, ADMISSAO_PENDENTE)
    if not os.path.isfile(caminho):
        return None
    try:
        with open(caminho, encoding="utf-8") as fh:
            ato = json.load(fh)
    except Exception as e:
        raise MedicaoFalhou(f"{ADMISSAO_PENDENTE} ilegível: {e}")
    for campo in ("autorizado_por", "autorizado_em", "concede_escopo"):
        if campo not in ato:
            raise MedicaoFalhou(f"{ADMISSAO_PENDENTE} sem '{campo}': admissão sem recibo não é admissão")
    escopo = [_prefixo(e) for e in (ato.get("concede_escopo") or []) if isinstance(e, str) and e.strip()]
    if not escopo:
        raise MedicaoFalhou(f"{ADMISSAO_PENDENTE} com 'concede_escopo' vazio")
    return ato, escopo


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="origin/main")
    ap.add_argument("--ref", default="HEAD")
    ap.add_argument("--permitir", action="append", default=[],
                    help="caminho ou prefixo permitido (repetível)")
    ap.add_argument("--frente", help="nome da frente no registro vivo; a gaveta vem do write_scope dela")
    ap.add_argument("--registro", help="diretório com frentes_abertas/<FRENTE>.json (ref r4-claims)")
    ap.add_argument("--frentes-abertas",
                    help="catálogo VIVO das frentes (ref r4-claims): sem a frente ali e sem ato de "
                         "admissão, a medição recusa (A9.6)")
    ap.add_argument("--eliminacoes",
                    help="JSON com os atos de eliminação autorizados (A9.3): deleção sem ato é FAIL")
    ap.add_argument("--staged", action="store_true",
                    help="mede o ÍNDICE (o que o próximo commit leva) contra --base, em vez de --ref. "
                         "É o modo do hook de pré-commit: pega a contaminação antes de o commit existir.")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    outros = {}
    colisoes = []
    escopo_declarado: list[str] = []
    registro_proprio = ""
    alteracao_do_registro: list[dict] = []
    if a.frente:
        if not a.registro:
            print(f"NAO_MEDIDO frente '{a.frente}' declarada sem --registro: a gaveta tem de vir do "
                  f"registro vivo, não de lista digitada (A9).")
            return 2
        try:
            # O catálogo que decide se a frente EXISTE é o ledger (r4-claims), não a pasta do repo.
            if a.frentes_abertas:
                existe = os.path.isfile(os.path.join(a.frentes_abertas, f"{a.frente}.json"))
                admissao = admissao_pendente(a.frentes_abertas) if not existe else None
                if not existe and not admissao:
                    print(f"FAIL A9.6 — a frente '{a.frente}' não consta do registro vivo "
                          f"({a.frentes_abertas}) e não há ato de admissão "
                          f"({ADMISSAO_PENDENTE}). Frente não se abre sozinha: o soberano abre no ledger, "
                          f"ou a governança admite por ato datado. Criar o JSON no primeiro commit é "
                          f"autodeclaração — e autodeclaração não é registro.")
                    return 1
                if admissao:
                    _ato, permitido_pela_admissao = admissao
                    a.permitir = permitido_pela_admissao
                    escopo_declarado = permitido_pela_admissao
                    # O próprio registro novo também é ato declarado, não pedido: se a admissão não o
                    # concede, ele não entra (sem isso a frente escreve o JSON num commit e o usa no
                    # seguinte — a autodeclaração que o A9.6 existe para impedir).
                    registro_proprio = os.path.join(
                        a.registro, os.path.basename(f"{a.frente}.json"))
                    rel_proprio = registro_proprio.replace(os.sep, "/")
                    if not any(dentro(rel_proprio, e) for e in a.permitir):
                        a.permitir = list(a.permitir) + [rel_proprio]
                    print(f"ADMISSAO_PENDENTE '{a.frente}' — autorizada por "
                          f"{(admissao[0].get('autorizado_por') or '?')} em "
                          f"{(admissao[0].get('autorizado_em') or '?')}; escopo concedido "
                          f"({len(a.permitir)} caminho(s)). O ledger ainda não tem a frente.")
                else:
                    a.permitir, outros, escopo_declarado, registro_proprio = escopo_do_registro(
                        a.registro, a.frente)
            else:
                a.permitir, outros, escopo_declarado, registro_proprio = escopo_do_registro(
                    a.registro, a.frente)
        except MedicaoFalhou as e:
            print(f"NAO_MEDIDO {e}")
            return 2
        # A9.2: escopo que contém — ou repete — o de outra frente aberta é recusa, não alerta.
        for nome, escopos in sorted(outros.items()):
            for proprio in a.permitir:
                # A9.2 não se aplica ao arquivo de registro de uma frente: a frente autoral declara o
                # próprio arquivo no write_scope (autorreferência), e sob governanca/** da REGENCIA essa
                # declaração seria lida como "colisão" — recusa de todo commit no espelho (medido em 06/12).
                if proprio.rstrip("/") == registro_proprio.rstrip("/"):
                    continue
                for escopo in escopos:
                    # Registro de frente que OUTRA frente declarou no próprio write_scope (autorreferência do
                    # bootstrap) não é colisão com o diretório que o abriga: é um arquivo dentro de uma pasta.
                    # Sem esta exceção, governanca/** da REGENCIA "contém" o registro de toda frente que se
                    # declarou — e nenhum commit no espelho passa (medido em 06/12).
                    if escopo.rstrip("/").endswith(".json") and not proprio.rstrip("/").endswith(".json"):
                        continue   # arquivo de frente não é gaveta: não contém nem é contido por diretório
                    # Aqui NÃO se pula igualdade. `escopo == proprio` é justamente o caso mais grave do
                    # A9.2 — duas frentes com o mesmo dono — e o `continue` que existia nesta linha
                    # deixava passar exatamente ele, enquanto o teste `test_a9_2_escopo_identico...`
                    # seguia vermelho desde antes. Medido em 2026-12-12: X e Y ambos com
                    # docs/analyses/x/** davam VEREDITO=PASS.
                    if contem(escopo, proprio):
                        tipo = "idêntico a" if escopo == proprio else "contém"
                        colisoes.append({"frente": nome, "tipo": tipo, "escopo": escopo})
        if colisoes:
            for c in colisoes:
                verbo = "é idêntico ao" if c["tipo"] == "idêntico a" else "contém o"
                print(f"FAIL A9.2 — o escopo '{c['escopo']}' de '{c['frente']}' {verbo} declarado por "
                      f"'{a.frente}'. Sobreposição é recusa: o caminho pertence a quem o abriu, e a "
                      f"outra frente pede emenda — não herda.")
            print("     a medição segue abaixo: o número existe junto do motivo, não no lugar dele.")
            print("     escopo declarado: " + str(a.permitir))

    if not a.permitir:
        print("FAIL sem --permitir: sem gaveta declarada não há escopo, e sem escopo não há medição")
        return 2
    if not a.base or a.base.rstrip("/") in ("origin", "origin/"):
        print(f"NAO_MEDIDO base declarada e vazia ('{a.base}'): sem base não há diff, e sem diff não há "
              f"escopo medido. Em push, passe --base <sha> ou --base origin/main.")
        return 2

    # Base não resolvível (shallow clone, ref não buscada) é o erro mais comum no CI: diga o que fazer.
    try:
        base_sha = git("rev-parse", "--verify", f"{a.base}^{{commit}}").strip()
    except MedicaoFalhou:
        print(f"NAO_MEDIDO base '{a.base}' não existe neste clone. No CI, o checkout precisa de "
              f"fetch-depth: 0 e da ref da base buscada (git fetch origin {a.base}).")
        return 2

    try:
        itens = diff_status_staged() if a.staged else diff_status(base_sha, a.ref)
    except MedicaoFalhou as e:
        print(f"NAO_MEDIDO o instrumento não conseguiu ler o diff: {e}")
        return 2
    # A9.4 — o commit pode tocar o próprio registro; não pode reescrever os campos que decidem o
    # que ele mesmo pode escrever. Mede o registro da frente DECLARADA, que é o ataque real (P5):
    # a frente ampliando o próprio write_scope e levando outro caminho no mesmo diff.
    escopo_antes = []
    if a.frente and registro_proprio:
        rel = registro_proprio.replace(os.sep, "/")
        if any(rel in it["paths"] for it in itens):
            try:
                na_base = registro_na_base(base_sha, rel)
                if na_base is not None:
                    escopo_antes = [_prefixo(e) for e in (na_base.get("write_scope") or [])
                                    if isinstance(e, str) and e.strip()]
                    # O QUE SERÁ COMMITADO, não o que está no disco. Em --staged o índice e a árvore de
                    # trabalho podem divergir, e ler o disco deixa passar exatamente a fuga: `git add` do
                    # registro ampliado, disco revertido ao original, commit leva a ampliação e o gate
                    # não vê (medido em 06/12 — o parecer do Teco achou, o teste confirmou).
                    origem = f":{rel}" if a.staged else f"{a.ref}:{rel}"
                    atual = json.loads(git("show", origem))
                    for campo in CAMPOS_QUE_DECIDEM_ESCOPO:
                        if na_base.get(campo) != atual.get(campo):
                            alteracao_do_registro.append(
                                {"campo": campo, "na_base": na_base.get(campo),
                                 "no_commit": atual.get(campo)})
            except (MedicaoFalhou, OSError, ValueError) as e:
                print(f"NAO_MEDIDO não foi possível comparar o registro com a base: {e}")
                return 2

    fora, deles, total, apagados = [], [], 0, []
    manifesto_rel = f"{a.registro.replace(os.sep, '/')}/{MANIFESTO}" if (a.frente and a.registro) else ""
    # A9.5 só abre para quem está corrigindo o PRÓPRIO registro neste mesmo diff. Manifesto que
    # aparece sozinho é resincronização global — trabalho da REGENCIA, não da frente.
    toca_proprio = bool(registro_proprio) and any(
        registro_proprio.replace(os.sep, "/") in it["paths"] for it in itens)
    # A9.7 — quem MANTÉM o espelho resincroniza o espelho, e só ele.
    # O A9.5 exige, para abrir o manifesto, que a frente altere o próprio registro naquele diff. Isso
    # serve à frente que se corrige; não serve a quem deriva o espelho inteiro de um commit novo do
    # registro vivo — ali o próprio JSON do mantenedor pode não mudar, e o ato ficaria sem porta.
    # A porta é a declaração que já existe no arquivo: `mantido_por`. Derivar o espelho é do mantenedor
    # e de mais ninguém, e a conferência continua sendo a mesma — derivação exata ou nada.
    mantenedor = ""
    if a.registro:
        try:
            mantenedor = str(json.loads(_bytes_da_arvore(
                f"{a.registro.replace(os.sep, '/')}/{MANIFESTO}", a.staged).decode("utf-8")
            ).get("mantido_por") or "").strip().upper()
        except (MedicaoFalhou, OSError, ValueError, AttributeError):
            mantenedor = ""
    if mantenedor and a.frente and mantenedor == a.frente.upper():
        toca_proprio = True
    manifesto_ilegal, manifesto_concedido = [], []
    _conferencia = None
    for it in itens:
        # RENOMEAR NÃO É UM STATUS: SÃO DOIS. `git diff --name-status` emite `R097\t<antigo>\t<novo>`
        # numa linha só, com status "R097" — que não começa com "D". Sem separar, o caminho ANTIGO
        # nunca entra em `deles` (logo, nenhum ato de eliminação o alcança) e cai direto em `fora`.
        # Consequência medida em 2026-12-12, PR 264: mover um arquivo de um diretório que saiu do
        # escopo produzia `FORA R097 <caminho antigo>` impossível de autorizar — nem com ato, nem sem
        # ato. O rename era recusado por construção, e a única saída era copiar em vez de mover,
        # deixando duas cópias (uma delas fora do escopo de quem copiou).
        # Regra: mover DENTRO do escopo continua livre; mover PARA FORA dele é deleção do caminho
        # antigo e exige ato (A9.3), mais a inclusão do caminho novo.
        if it["status"].startswith("R") and len(it["paths"]) >= 2:
            antigo, novo = it["paths"][0], it["paths"][1]
            if not dentro(antigo, a.permitir):
                deles.append({"status": "D", "path": antigo, "origem": f"rename->{novo}"})
            it = {"status": "A", "paths": [novo]}
        for p in it["paths"]:
            total += 1
            if it["status"].startswith("D"):
                deles.append({"status": it["status"], "path": p, "origem": p})
            item = {"status": it["status"], "path": p}
            if manifesto_rel and p.replace(os.sep, "/") == manifesto_rel:
                if not toca_proprio:
                    fora.append(item)
                    manifesto_ilegal.append({**item, "motivo":
                        "a frente não altera o próprio registro neste diff — resincronizar o espelho "
                        "inteiro é ato da REGENCIA"})
                    continue
                if _conferencia is None:
                    _conferencia = conferir_manifesto(a.registro, a.staged)
                ok, motivo = _conferencia
                if ok:
                    manifesto_concedido.append(p)
                else:
                    fora.append(item)
                    manifesto_ilegal.append({**item, "motivo": motivo})
                continue
            if not dentro(p, a.permitir):
                fora.append(item)

    # A9.3 — deleção não é aviso. Arquivo apagado só passa com ATO REGISTRADO: o caminho precisa
    # constar de um arquivo de eliminações, com sha256 e commit de autorização. Sem ato, FAIL.
    # A distinção importa: a casa exige recibo para remover, e recusar TODA remoção paralisaria a
    # limpeza legítima (23 índices de hash trocados por SELOS, ficha eliminada por não tratar do tema).
    try:
        for d in deles:
            d["ato"] = ato_de_eliminacao(a.eliminacoes, d["path"])
            if not d["ato"]:
                apagados.append(d)
    except MedicaoFalhou as e:
        print(f"NAO_MEDIDO {e}")
        return 2

    # A9.5 — o mantenedor pode publicar a cópia exata do registro canônico, inclusive uma emenda
    # de write_scope. A9.4 continua recusando autorrevisão: a exceção só vale quando o diff contém
    # exatamente o JSON da frente declarada e o MANIFESTO, e a prova de bytes acima passou.
    paths_diff = {p.replace(os.sep, "/") for it in itens for p in it["paths"]}
    mirror_paths = set()
    if manifesto_rel in manifesto_concedido:
        try:
            mirror = json.loads(_bytes_da_arvore(manifesto_rel, a.staged).decode("utf-8"))
            mirror_dir = os.path.dirname(manifesto_rel).replace(os.sep, "/")
            mirror_paths = {f"{mirror_dir}/{nome}" for nome in (mirror.get("arquivos") or {})}
        except (MedicaoFalhou, OSError, ValueError, AttributeError):
            mirror_paths = set()
    paths_fora_do_mirror_e_do_escopo_anterior = {
        p for p in paths_diff
        if p != manifesto_rel and p not in mirror_paths
        and not any(dentro(p, [escopo]) for escopo in escopo_antes)
    }
    sync_registro_exato = (
        bool(alteracao_do_registro)
        and mantenedor == str(a.frente or "").strip().upper()
        and toca_proprio
        and manifesto_rel in manifesto_concedido
        and not manifesto_ilegal
        and registro_proprio.replace(os.sep, "/") in paths_diff
        and not paths_fora_do_mirror_e_do_escopo_anterior
    )
    if sync_registro_exato:
        alteracao_do_registro.clear()

    resultado = {
        "base": a.base, "base_sha": base_sha[:12], "ref": a.ref, "permitido": a.permitir,
        "frente": a.frente, "colisoes_de_escopo": colisoes,
        "alteracao_do_registro": alteracao_do_registro,
        "total_no_diff": total, "fora_do_escopo": len(fora),
        "dentro_do_escopo": total - len(fora),
        "delecoes": deles,
        "delecoes_sem_ato": apagados,
        "fora": fora,
        "manifesto_concedido": manifesto_concedido,
        "manifesto_ilegal": manifesto_ilegal,
        "veredito": ("PASS" if not fora and not colisoes and not apagados
                     and not alteracao_do_registro and not manifesto_ilegal else "FAIL"),
    }
    if a.json:
        print(json.dumps(resultado, ensure_ascii=False, indent=2))
    else:
        if a.staged:
            _ref = "INDICE em merge (base=MERGE_HEAD)" if _base_do_estagio() == "MERGE_HEAD" else "INDICE"
        else:
            _ref = a.ref
        print(f"BASE={a.base} BASE_SHA={base_sha[:12]} REF={_ref}")
        print("Nota: o escopo medido vale para esta base. Se a base andar, remeça antes de mergear — "
              "PR medida contra uma main antiga acusa deleção de trabalho que já entrou.")
        print(f"TOTAL_NO_DIFF={total} DENTRO={resultado['dentro_do_escopo']} FORA={len(fora)}")
        for d in deles:
            if d.get("ato"):
                print(f"  DELECAO {d['path']} — COM ATO registrado "
                      f"({str(d['ato'].get('commit') or d['ato'].get('motivo') or 'ato')[:40]})")
            else:
                print(f"  DELECAO {d['path']} — SEM ATO: recusa (A9.3)")
        for f in fora:
            print(f"  FORA {f['status']} {f['path']}")
        for m in manifesto_concedido:
            print(f"  CONCEDIDO {m} — derivação exata do espelho (A9.5)")
        for m in manifesto_ilegal:
            print(f"FAIL A9.5 — '{m['path']}' no diff de '{a.frente}' não é espelho fiel: {m['motivo']}.")
        for alt in alteracao_do_registro:
            print(f"  A9.4 '{alt['campo']}' mudou no mesmo commit que usa o escopo:"
                  f"{_diferenca(alt['na_base'], alt['no_commit'])}")
        if alteracao_do_registro:
            print("FAIL A9.4 — campo que decide escopo não muda no commit que usa o escopo. A frente "
                  "pede emenda à REGENCIA; não reescreve a própria cerca.")
        if manifesto_ilegal:
            print("FAIL A9.5 — o manifesto do espelho segue a autocorreção do próprio registro, e só "
                  "como derivação exata do diretório. Sem isso não é espelho, é boato.")
        print(f"VEREDITO={resultado['veredito']}")
    return 0 if resultado["veredito"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
