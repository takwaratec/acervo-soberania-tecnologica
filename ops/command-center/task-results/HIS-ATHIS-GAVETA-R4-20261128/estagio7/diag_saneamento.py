import re, signal, sys, time
sys.path.insert(0, "/Users/fabiotakwara/Takwara/worktrees/TakwaraTec-Laboratorio-Editorial/his-athis-r4-r1/ops/command-center/metodo")
from emissor_r38 import emitir

TXT = ("_______________________________________________ Prof. Dra. Orientador: Angela Mitie Otta Kinoshita "
       "Universidade do Oeste Paulista – Unoeste Presidente Prudente-SP _______________________________________________ "
       "Prof. Dr. Jéssica Seabra Centro Universitário de Várzea Grande - (UNIVAG) Cuiabá - MT _______________________________________________ "
       "Profa. Dra. Ana Paula Marques Ramos Universidade do Oes")


class TO(Exception):
    pass


signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(TO()))


def tentar(t, rotulo):
    a = {"unidade_id": "x", "documento": "d", "pagina": 4, "trecho_literal": t,
         "bloco_id": "b", "regiao_pagina": "corpo"}
    signal.alarm(4)
    t0 = time.time()
    try:
        emitir([a], {"x": "corpo"}, "teste")
        signal.alarm(0)
        print(f"{rotulo}: OK em {time.time()-t0:.2f}s")
        return True
    except TO:
        print(f"{rotulo}: TRAVOU (>4s)")
        return False


def sanear(t):
    t = re.sub(r"[_\.\-–—]{4,}", " ", t)
    t = re.sub(r"\s+", " ", t)
    return t.strip()


tentar(TXT, "cru")
s = sanear(TXT)
tentar(s, "saneado")
# proporção de letras
letras = len(re.findall(r"[A-Za-zÀ-ÿ]", s))
print("proporção de letras no saneado:", round(letras / max(1, len(s)), 2))
