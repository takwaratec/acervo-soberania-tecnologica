"""Invariantes do espelho de frentes (governanca/frentes).

O espelho é derivado do registro vivo que mora em repositório privado. Já foi commitado com marcador de
conflito dentro — JSON inválido que só apareceu quando alguém tentou ler. Estes testes medem o arquivo
como ele está no disco: parseável, com um hash por arquivo de frente, e sem marcador de merge.
"""

import hashlib
import json
import os
import unittest

RAIZ = os.path.join(os.path.dirname(__file__), "..", "governanca", "frentes")
MARCADORES = ("<<<<<<<", ">>>>>>>", "=======")


def _arquivos():
    return [n for n in sorted(os.listdir(RAIZ)) if n.endswith(".json") and n != "MANIFESTO.json"]


class TestEspelho(unittest.TestCase):
    def test_manifesto_e_json_valido(self):
        caminho = os.path.join(RAIZ, "MANIFESTO.json")
        with open(caminho, encoding="utf-8") as f:
            texto = f.read()
        json.loads(texto)  # levanta se inválido
        for m in MARCADORES:
            self.assertNotIn(m, texto, f"marcador de conflito {m!r} no manifesto")

    def test_todo_arquivo_de_frente_e_json_valido(self):
        for n in _arquivos():
            caminho = os.path.join(RAIZ, n)
            with open(caminho, encoding="utf-8") as f:
                texto = f.read()
            json.loads(texto)
            for m in MARCADORES:
                self.assertNotIn(m, texto, f"marcador de conflito em {n}")

    def test_manifesto_cobre_todas_as_frentes_com_hash(self):
        with open(os.path.join(RAIZ, "MANIFESTO.json"), encoding="utf-8") as f:
            m = json.load(f)
        arqs = m.get("arquivos") or {}
        self.assertEqual(sorted(arqs), _arquivos(), "manifesto e arquivos de frente divergem")
        for n in _arquivos():
            with open(os.path.join(RAIZ, n), "rb") as f:
                b = f.read()
            self.assertEqual(arqs[n]["sha256"], hashlib.sha256(b).hexdigest(), f"hash de {n} diverge")
            self.assertEqual(arqs[n]["bytes"], len(b), f"bytes de {n} diverge")

    def test_manifesto_declara_origem(self):
        with open(os.path.join(RAIZ, "MANIFESTO.json"), encoding="utf-8") as f:
            m = json.load(f)
        self.assertRegex(m.get("origem_commit", ""), r"^[0-9a-f]{40}$")
        self.assertIn("mantido_por", m)


if __name__ == "__main__":
    unittest.main()
