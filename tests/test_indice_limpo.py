"""O índice do repositório não carrega artefato de execução.

`git add -Af .` entrou no fluxo para forçar `_privado/` (que é ignorado por política) e, com isso, passou
por cima do `.gitignore` inteiro: quatro `.pyc` foram versionados, removidos, e voltaram no commit
seguinte pelo mesmo comando. Este teste existe porque o `.gitignore` sozinho não impede `-f`, e porque o
erro foi cometido duas vezes no mesmo dia.

O teste lê o índice do git, não a árvore de trabalho: arquivo gerado em disco é normal; rastreado é defeito.
"""

import os
import subprocess
import unittest

RAIZ = os.path.join(os.path.dirname(__file__), "..")

PROIBIDOS = (".pyc", ".pyo")


def _rastreados():
    p = subprocess.run(["git", "-C", RAIZ, "ls-files"], capture_output=True, text=True)
    if p.returncode != 0:
        return None
    return [l for l in p.stdout.splitlines() if l.strip()]


class TestIndice(unittest.TestCase):
    def test_nenhum_bytecode_rastreado(self):
        arqs = _rastreados()
        if arqs is None:
            self.skipTest("não é um clone git")
        culpados = [a for a in arqs if a.endswith(PROIBIDOS)]
        self.assertEqual(culpados, [], f"bytecode rastreado no índice: {culpados}")

    def test_nenhum_pycache_rastreado(self):
        arqs = _rastreados()
        if arqs is None:
            self.skipTest("não é um clone git")
        culpados = [a for a in arqs if "__pycache__/" in a]
        self.assertEqual(culpados, [], f"__pycache__ rastreado: {culpados}")

    def test_gitignore_cobre_bytecode(self):
        with open(os.path.join(RAIZ, ".gitignore"), encoding="utf-8") as f:
            texto = f.read()
        self.assertIn("__pycache__", texto)


if __name__ == "__main__":
    unittest.main()
