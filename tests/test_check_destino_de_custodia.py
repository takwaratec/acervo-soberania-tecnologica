"""Testes do gate de destino de custódia (A11)."""

import io
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import check_destino_de_custodia as gate  # noqa: E402


def git(cwd, *a):
    return subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True, check=True).stdout


def repo_com(conteudo_inicial, conteudo_novo):
    d = tempfile.mkdtemp()
    git(d, "init", "-q")
    git(d, "config", "user.email", "t@t")
    git(d, "config", "user.name", "t")
    with open(os.path.join(d, "a.md"), "w", encoding="utf-8") as f:
        f.write(conteudo_inicial)
    git(d, "add", ".")
    git(d, "commit", "-qm", "base")
    base = git(d, "rev-parse", "HEAD").strip()
    with open(os.path.join(d, "a.md"), "w", encoding="utf-8") as f:
        f.write(conteudo_inicial + conteudo_novo)
    return d, base


class TestClassificacao(unittest.TestCase):
    def test_canonico_passa(self):
        self.assertEqual(
            gate.classificar("pacote.md", "Pasta: `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/x/`"), "OK"
        )

    def test_remoto_aposentado_reprova(self):
        self.assertEqual(gate.classificar("PACKAGE.md", "Publicado em `gdrive-custodia:CustodiaAcervo/bambu/`"),
                         "FAIL")

    def test_remoto_aposentado_em_script_reprova(self):
        self.assertEqual(gate.classificar("gerar.py", "<code>gdrive-custodia:CustodiaAcervo/x/</code>"), "FAIL")

    def test_conta_da_pj_reprova(self):
        self.assertEqual(gate.classificar("brief.md", "conta takwaratec@gmail.com para ponteiros"), "FAIL")

    def test_historico_nao_reprova(self):
        linha = "gdrive-custodia:CustodiaAcervo/ é origem histórica dos lotes migrados"
        self.assertEqual(gate.classificar("recibo.md", linha), "HISTORICO")

    def test_marcador_de_migracao_nao_reprova(self):
        self.assertEqual(gate.classificar("ADR.md", "migrado de gdrive-custodia: para o destino novo"), "HISTORICO")


class TestDiff(unittest.TestCase):
    def test_adicao_fora_do_canonico_reprova_e_imprime_o_canonico(self):
        d, base = repo_com("base\n", "Pasta: `gdrive-custodia:CustodiaAcervo/x/`\n")
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = gate.main(["--base", base, "--repo", d])
        saida = buf.getvalue()
        self.assertEqual(rc, 1)
        self.assertIn("VEREDITO=FAIL", saida)
        self.assertIn(gate.CANONICO, saida)

    def test_adicao_canonica_passa(self):
        d, base = repo_com("base\n", "`gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/lote.age`\n")
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = gate.main(["--base", base, "--repo", d])
        self.assertEqual(rc, 0)
        self.assertIn("VEREDITO=PASS", buf.getvalue())

    def test_linha_antiga_nao_conta(self):
        """O que o diff não adiciona não é medido: histórico não se reescreve (A11.6)."""
        d, base = repo_com("`gdrive-custodia:CustodiaAcervo/lote.age`\n", "nada de custodia aqui\n")
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = gate.main(["--base", base, "--repo", d])
        self.assertEqual(rc, 0)
        self.assertIn("VEREDITO=PASS", buf.getvalue())

    def test_base_inexistente_e_nao_medido(self):
        d, _ = repo_com("a\n", "b\n")
        rc = gate.main(["--base", "nao-existe-essa-ref", "--repo", d])
        self.assertEqual(rc, 2)


class TestIsencao(unittest.TestCase):
    def test_fixture_do_proprio_gate_nao_reprova(self):
        self.assertIn("tests/test_check_destino_de_custodia.py", gate.ARQUIVOS_ISENTOS)

    def test_gate_nao_isenta_documento_operacional(self):
        self.assertNotIn("PACKAGE_AUDITORIA_SOL.md", gate.ARQUIVOS_ISENTOS)


if __name__ == "__main__":
    unittest.main()
