"""Testes do gate de remoção supervisionada (A12)."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import check_remocao_bloqueada as gate  # noqa: E402


class TestContorno(unittest.TestCase):
    def test_shutil_rmtree_e_contorno(self):
        self.assertEqual(gate.classificar_comando('python3 -c "import shutil; shutil.rmtree(\'/tmp/x\')"'),
                         "CONTORNO")

    def test_no_verify_e_contorno(self):
        self.assertEqual(gate.classificar_comando("git commit --no-verify -m x"), "CONTORNO")

    def test_find_delete_e_contorno(self):
        self.assertEqual(gate.classificar_comando("find /tmp/x -type f -delete"), "CONTORNO")

    def test_rm_reemitido_e_contorno(self):
        self.assertEqual(gate.classificar_comando("rm -rf /tmp/restauracao-lote02-abc"), "CONTORNO")

    def test_xargs_rm_e_contorno(self):
        self.assertEqual(gate.classificar_comando("ls /tmp/x | xargs rm -rf"), "CONTORNO")

    def test_prosa_normal_nao_e_contorno(self):
        self.assertEqual(gate.classificar_comando("o guard bloqueou e pedi ao soberano"), "OK")

    def test_conferencia_nao_e_contorno(self):
        self.assertEqual(gate.classificar_comando("ls -d /tmp/restauracao-lote02-* | wc -l"), "OK")


class TestProvaDeOrigem(unittest.TestCase):
    def test_prova_completa_passa(self):
        texto = ("origem   gdrive-pessoal-rw:CustodiaAcervo/x/lote.age   bytes 56164594\n"
                 "         sha256 0e0920514b27d9a899e80235410672e4e43a60cb649a93d5e5a568d313b61a4f\n"
                 "alvo     /tmp/restauracao-lote02-abc      100 arquivos  226 MiB\n"
                 "relação  derivado: re-extração")
        self.assertEqual(gate.prova_de_origem(texto), "PROVADO")

    def test_sem_sha256_nao_e_prova(self):
        texto = ("origem   gdrive-pessoal-rw:x/lote.age   bytes 56164594\n"
                 "alvo     /tmp/restauracao-lote02-abc      100 arquivos\n"
                 "relação  derivado")
        self.assertEqual(gate.prova_de_origem(texto), "SEM_PROVA:sha256")

    def test_sem_relacao_nao_e_prova(self):
        texto = ("origem gdrive-pessoal-rw:x/lote.age bytes 56164594\n"
                 "sha256 0e0920514b27d9a899e80235410672e4e43a60cb649a93d5e5a568d313b61a4f\n"
                 "alvo /tmp/x 100 arquivos")
        self.assertEqual(gate.prova_de_origem(texto), "SEM_PROVA:relação derivado")


class TestAlvoLiteral(unittest.TestCase):
    def test_caminho_literal_todo_escrito_passa(self):
        self.assertEqual(gate.alvo_literal("/tmp/restauracao-lote02-cau5nkqd"), "LITERAL")

    def test_curinga_reprova(self):
        self.assertEqual(gate.alvo_literal("rm -rf /tmp/restauracao-lote02-*"), "CURINGA")

    def test_glob_em_qualquer_ponto_reprova(self):
        self.assertEqual(gate.alvo_literal("/tmp/restauracao-lote02-?"), "CURINGA")

    def test_prefixo_solto_reprova(self):
        self.assertEqual(gate.alvo_literal("rm -rf /tmp/restauracao-lote02-"), "CURINGA")


class TestPedidoCompleto(unittest.TestCase):
    """O gate tem de morder no pedido REAL, não só na função isolada."""

    PROVA = ("origem   gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/lote.age   bytes 56164594\n"
             "         sha256 0e0920514b27d9a899e80235410672e4e43a60cb649a93d5e5a568d313b61a4f\n")

    def _rodar(self, texto):
        import io
        import tempfile
        from contextlib import redirect_stdout
        f = tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8")
        f.write(texto)
        f.close()
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = gate.main(["--texto", f.name])
        return rc, buf.getvalue()

    def test_pedido_bem_formado_passa(self):
        rc, saida = self._rodar(self.PROVA + "alvo     /tmp/restauracao-lote02-cau5nkqd   100 arquivos\n"
                                            "relação  derivado: re-extração\n")
        self.assertEqual(rc, 0)
        self.assertIn("VEREDITO=PASS", saida)

    def test_curinga_no_alvo_reprova(self):
        rc, saida = self._rodar(self.PROVA + "alvo     /tmp/restauracao-lote02-*   100 arquivos\n"
                                            "relação  derivado: re-extração\n")
        self.assertEqual(rc, 1)
        self.assertIn("CURINGA", saida)

    def test_contorno_por_shutil_reprova(self):
        rc, saida = self._rodar(self.PROVA + "alvo     /tmp/x   100 arquivos\nrelação  derivado\n"
                                            "python3 -c \"import shutil; shutil.rmtree('/tmp/x')\"\n")
        self.assertEqual(rc, 1)
        self.assertIn("CONTORNO", saida)


if __name__ == "__main__":
    unittest.main()
