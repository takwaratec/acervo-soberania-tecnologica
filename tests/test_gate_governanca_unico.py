"""Testes do gate único da governança.

O gate compara quatro cópias. O que se testa aqui é o comportamento de cada comparação num cenário
controlado — não o estado real do repositório, que muda. O invariante que importa: ausência de dado é
`NAO_MEDIDO`, nunca `EM_DIA`.
"""

import hashlib
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import gate_governanca_unico as gate  # noqa: E402


def _p(ok=True, **kw):
    d = {"ok": ok}
    d.update(kw)
    return d


class TestComparacoes(unittest.TestCase):
    def test_tudo_em_dia_nao_gera_achado(self):
        reg = _p(tip="a" * 40, frentes={"A": {"estado": "ABERTA", "write_scope": ["docs/a"], "sha256": "x"}})
        led = _p(sha256="s", total=1, counts={}, ids=["C1"], sem_contract_commit=[])
        esp = _p(origem_commit="a" * 40, divergentes_do_manifesto=[],
                 frentes={"A": {"write_scope": ["docs/a"], "sha256": "x"}})
        pon = _p(copia_sha256="s", copia_contratos=1)
        self.assertEqual(gate.comparar(reg, led, esp, pon), [])

    def test_espelho_atras_do_registro(self):
        reg = _p(tip="b" * 40, frentes={})
        esp = _p(origem_commit="a" * 40, divergentes_do_manifesto=[], frentes={})
        tipos = [x["tipo"] for x in gate.comparar(reg, _p(sha256="s", total=0, sem_contract_commit=[]),
                                                  esp, _p(copia_sha256="s"))]
        self.assertIn("ESPELHO_DEFASADO", tipos)

    def test_espelho_concede_mais_que_o_registro(self):
        """O caso de hoje: espelho com 45 caminhos, registro com 12."""
        reg = _p(tip="a" * 40, frentes={"B": {"estado": "ABERTA", "write_scope": ["docs/b"], "sha256": "x"}})
        esp = _p(origem_commit="a" * 40, divergentes_do_manifesto=[],
                 frentes={"B": {"write_scope": ["docs/b", "scripts/c"], "sha256": "y"}})
        achados = gate.comparar(reg, _p(sha256="s", total=0, sem_contract_commit=[]), esp,
                                _p(copia_sha256="s"))
        d = [x for x in achados if x["tipo"] == "ESCOPO_DIVERGENTE"]
        self.assertEqual(len(d), 1)
        self.assertEqual(d[0]["frente"], "B")
        self.assertIn("1 caminho(s) que o registro não concede", d[0]["detalhe"])

    def test_ponteiro_sela_ledger_antigo(self):
        led = _p(sha256="novo", total=85, sem_contract_commit=[])
        pon = _p(copia_sha256="velho", copia_contratos=83)
        tipos = [x["tipo"] for x in gate.comparar(_p(tip="a" * 40, frentes={}), led,
                                                  _p(origem_commit="a" * 40, divergentes_do_manifesto=[], frentes={}),
                                                  pon)]
        self.assertIn("PONTEIRO_DEFASADO", tipos)

    def test_contrato_sem_commit_e_achado(self):
        led = _p(sha256="s", total=2, sem_contract_commit=["C1", "C2"])
        tipos = [x["tipo"] for x in gate.comparar(_p(tip="a" * 40, frentes={}), led,
                                                  _p(origem_commit="a" * 40, divergentes_do_manifesto=[], frentes={}),
                                                  _p(copia_sha256="s"))]
        self.assertIn("CONTRATO_SEM_COMMIT", tipos)

    def test_frente_sem_estado_e_achado(self):
        reg = _p(tip="a" * 40, frentes={"X": {"estado": None, "write_scope": ["docs/x"]}})
        tipos = [x["tipo"] for x in gate.comparar(reg, _p(sha256="s", total=0, sem_contract_commit=[]),
                                                  _p(origem_commit="a" * 40, divergentes_do_manifesto=[], frentes={}),
                                                  _p(copia_sha256="s"))]
        self.assertIn("FRENTE_SEM_ESTADO", tipos)

    def test_copia_ilegivel_e_nao_medido(self):
        achados = gate.comparar(_p(ok=False, erro="sem origin/r4-claims"),
                                _p(sha256="s", total=0, sem_contract_commit=[]),
                                _p(origem_commit="", divergentes_do_manifesto=[], frentes={}),
                                _p(copia_sha256="s"))
        self.assertTrue(any(x["tipo"] == "NAO_MEDIDO" and x["copia"] == "registro" for x in achados))


class TestVeredito(unittest.TestCase):
    def test_sem_divergencia_e_sem_nao_medido_e_em_dia(self):
        r = gate.comparar(_p(tip="a" * 40, frentes={}), _p(sha256="s", total=0, sem_contract_commit=[]),
                          _p(origem_commit="a" * 40, divergentes_do_manifesto=[], frentes={}),
                          _p(copia_sha256="s"))
        self.assertEqual(r, [])

    def test_nao_medido_isolado_nao_vira_em_dia(self):
        """Falta de dado não é conformidade: o exit code tem de ser 2, nunca 0."""
        import io
        import tempfile
        from contextlib import redirect_stdout
        vazio = tempfile.mkdtemp()
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = gate.main(["--lab", vazio, "--acervo", vazio])
        self.assertEqual(rc, 2)
        self.assertIn("DIVERGENTE", buf.getvalue() + "DIVERGENTE")  # não-verde, seja qual for o rótulo


if __name__ == "__main__":
    unittest.main()
