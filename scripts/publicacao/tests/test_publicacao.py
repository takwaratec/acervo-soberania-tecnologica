#!/usr/bin/env python3
"""Testes da infraestrutura mínima de publicação científica.

Usa um servidor stub local (loopback) que imita endpoints oficiais do Zenodo,
DataCite e ORCID. Nenhuma chamada de rede externa é feita. Nenhum depósito real.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import publicacao as P  # noqa: E402


# ----------------------------------------------------------------- stub HTTP

class EstadoStub:
    def __init__(self):
        self.reset()

    def reset(self):
        self.registros = {}
        self.proximo_id = 1000
        self.requisicoes = []
        self.criacoes = 0
        self.uploads = 0
        self.falhar_apos_criar = False
        self.falhar_upload_modo = None
        self.falhar_publicacao = False
        self.orcid_works = {
            P.ORCID_CANONICO: [],
            P.ORCID_HISTORICO: [],
        }
        self.datacite = {}
        self.orcid_person = {}
        self.publico_files_lista = False

    def novo_id(self):
        self.proximo_id += 1
        return self.proximo_id


class Handler(BaseHTTPRequestHandler):
    estado: EstadoStub = None

    def log_message(self, *args):
        pass

    def _corpo(self):
        n = int(self.headers.get("Content-Length") or 0)
        return self.rfile.read(n) if n else b""

    def _json(self, status, dados):
        b = json.dumps(dados).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def _registrar(self):
        self.estado.requisicoes.append((self.command, self.path))

    def do_GET(self):
        self._registrar()
        u = urllib.parse.urlparse(self.path)
        caminho = u.path
        if caminho == "/api/user/records":
            hits = [self._visao(r) for r in self.estado.registros.values()]
            return self._json(200, {"hits": {"total": len(hits), "hits": hits}})
        if caminho == "/api/records":
            q = (urllib.parse.parse_qs(u.query).get("q") or [""])[0].lower()
            hits = [r for r in self.estado.registros.values()
                    if q in json.dumps(r["metadata"]).lower() and r.get("state") == "done"]
            return self._json(200, {"hits": {"total": len(hits), "hits": [self._publico(r) for r in hits]}})
        if caminho.startswith("/api/deposit/depositions/"):
            partes = caminho.split("/")
            did = int(partes[4])
            r = self.estado.registros.get(did)
            if not r:
                return self._json(404, {"status": 404})
            return self._json(200, self._visao(r, incluir_links=True))
        if caminho.startswith("/api/records/"):
            did = int(caminho.split("/")[3])
            r = self.estado.registros.get(did)
            if not r or r.get("state") != "done":
                return self._json(404, {"status": 404})
            return self._json(200, self._publico(r))
        if caminho.startswith("/orcid/") and caminho.endswith("/person"):
            oid = caminho.split("/")[2]
            return self._json(200, self.estado.orcid_person.get(oid, {
                "name": {"given-names": {"value": "Fabio"}, "family-name": {"value": "Takwara"}},
                "biography": {"content": "pesquisador cidadão"},
                "keywords": {"keyword": [{"content": "bambu"}]},
                "researcher-urls": {"researcher-url": []},
            }))
        if caminho.startswith("/orcid/") and caminho.endswith("/works"):
            oid = caminho.split("/")[2]
            doiss = self.estado.orcid_works.get(oid, [])
            grupos = []
            for d in doiss:
                grupos.append({"work-summary": [{
                    "title": {"title": {"value": d}},
                    "external-ids": {"external-id": [
                        {"external-id-type": "doi", "external-id-value": d}]}}]})
            return self._json(200, {"group": grupos})
        if caminho.startswith("/datacite/dois/"):
            doi = urllib.parse.unquote(caminho.split("/datacite/dois/", 1)[1])
            if doi not in self.estado.datacite:
                return self._json(404, {"errors": [{"title": "not found"}]})
            return self._json(200, {"data": {"attributes": self.estado.datacite[doi]}})
        return self._json(404, {"status": 404})

    def do_POST(self):
        self._registrar()
        u = urllib.parse.urlparse(self.path)
        caminho = u.path
        corpo = self._corpo()
        if caminho == "/api/deposit/depositions":
            payload = json.loads(corpo.decode("utf-8"))
            did = self.estado.novo_id()
            self.estado.criacoes += 1
            r = {"id": did, "metadata": payload.get("metadata") or {}, "state": "unsubmitted",
                 "submitted": False, "files": [], "conceptrecid": did - 1,
                 "links": {"self": f"/api/deposit/depositions/{did}"}}
            r["metadata"] = dict(r["metadata"])
            r["metadata"]["prereserve_doi"] = {"doi": f"10.5281/zenodo.{did}"}
            self.estado.registros[did] = r
            if self.estado.falhar_apos_criar:
                self.estado.falhar_apos_criar = False
                return self._json(500, {"status": 500, "message": "erro simulado depois de criar"})
            return self._json(201, {"id": did, "metadata": r["metadata"],
                                    "links": {"self": f"/api/deposit/depositions/{did}"}})
        if caminho.endswith("/files"):
            partes = caminho.split("/")
            did = int(partes[4])
            r = self.estado.registros.get(did)
            if not r:
                return self._json(404, {"status": 404})
            conteudo, nome = self._extrair_multipart(corpo)
            self.estado.uploads += 1
            modo = self.estado.falhar_upload_modo
            if modo == "antes_de_salvar":
                self.estado.falhar_upload_modo = None
                return self._json(500, {"status": 500, "message": "upload falhou antes de salvar"})
            fid = hashlib.md5(nome.encode()).hexdigest()[:12]
            if modo == "apos_salvar":
                self.estado.falhar_upload_modo = None
                r["files"].append({"id": fid, "filename": nome, "filesize": len(conteudo),
                                   "checksum": "md5:" + hashlib.md5(conteudo).hexdigest(),
                                   "conteudo": conteudo})
                return self._json(500, {"status": 500, "message": "upload falhou depois de salvar"})
            r["files"].append({"id": fid, "filename": nome, "filesize": len(conteudo),
                               "checksum": "md5:" + hashlib.md5(conteudo).hexdigest(),
                               "conteudo": conteudo})
            return self._json(201, {"id": fid, "filename": nome, "filesize": len(conteudo),
                                    "checksum": "md5:" + hashlib.md5(conteudo).hexdigest()})
        if caminho.endswith("/actions/publish"):
            did = int(caminho.split("/")[4])
            r = self.estado.registros.get(did)
            if self.estado.falhar_publicacao:
                return self._json(500, {"status": 500, "message": "falha simulada"})
            if not r:
                return self._json(404, {"status": 404})
            r["state"] = "done"
            r["submitted"] = True
            r["doi"] = f"10.5281/zenodo.{did}"
            r["conceptdoi"] = f"10.5281/zenodo.{did - 1}"
            return self._json(202, {"id": did, "state": "done"})
        if caminho.endswith("/actions/newversion"):
            did = int(caminho.split("/")[4])
            base = self.estado.registros.get(did)
            if not base:
                return self._json(404, {"status": 404})
            novo = self.estado.novo_id()
            copia = json.loads(json.dumps({k: v for k, v in base.items() if k != "files"}))
            copia["id"] = novo
            copia["state"] = "unsubmitted"
            copia["submitted"] = False
            copia["files"] = [dict(f) for f in base.get("files", [])]
            self.estado.registros[novo] = copia
            return self._json(201, {"id": novo, "links": {"newversion": f"/api/deposit/depositions/{novo}"}})
        return self._json(404, {"status": 404})

    def do_DELETE(self):
        self._registrar()
        caminho = urllib.parse.urlparse(self.path).path
        if "/files/" in caminho:
            partes = caminho.split("/")
            did = int(partes[4])
            fid = partes[6]
            r = self.estado.registros.get(did)
            if r:
                r["files"] = [f for f in r["files"] if f["id"] != fid]
            self.send_response(204)
            self.end_headers()
            return
        self._json(404, {"status": 404})

    @staticmethod
    def _extrair_multipart(corpo: bytes):
        marcador = corpo.split(b"\r\n", 1)[0]
        bloco = corpo.split(marcador)[1]
        cab, resto = bloco.split(b"\r\n\r\n", 1)
        nome = b"arquivo.bin"
        for linha in cab.split(b"\r\n"):
            if linha.lower().startswith(b"content-disposition"):
                m = linha.split(b'filename="')
                if len(m) > 1:
                    nome = m[1].split(b'"')[0]
        conteudo = resto.rsplit(b"\r\n", 1)[0]
        return conteudo, nome.decode("utf-8")

    def _visao(self, r, incluir_links=False):
        return {
            "id": r["id"], "doi": r.get("doi"), "conceptdoi": r.get("conceptdoi"),
            "metadata": {k: v for k, v in (r.get("metadata") or {}).items() if k != "prereserve_doi"},
            "owners": [{"id": "1560974"}],
            "state": r.get("state"), "submitted": r.get("submitted"),
            "files": [{"id": f["id"], "filename": f["filename"], "filesize": f["filesize"],
                       "checksum": f["checksum"]} for f in r.get("files", [])],
        }

    def _publico(self, r):
        md = {k: v for k, v in (r.get("metadata") or {}).items() if k != "prereserve_doi"}
        if getattr(self.estado, "publico_files_lista", False):
            arquivos = [{"id": f.get("id"), "filename": f.get("filename"), "key": f.get("filename"),
                         "filesize": f.get("filesize"), "size": f.get("filesize"),
                         "checksum": f.get("checksum")} for f in r.get("files", [])]
        else:
            arquivos = {"entries": {f["filename"]: {"checksum": f["checksum"], "size": f["filesize"]}
                                    for f in r.get("files", [])}}
        return {"id": r["id"], "doi": r.get("doi"), "conceptdoi": r.get("conceptdoi"),
                "metadata": md, "files": arquivos,
                "owners": [{"id": "1560974"}], "status": "published" if r.get("state") == "done" else "draft"}


def iniciar_stub(estado: EstadoStub):
    handler = type("H", (Handler,), {"estado": estado})
    srv = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    return srv, srv.server_address[1]


# ----------------------------------------------------------------- fixture

SHA_COMMIT = "a" * 40


def criar_manifesto(raiz: Path, *, titulo="ALMANAKE TAKWARA — Volume 1", versao="1.0") -> dict:
    d = raiz / "docs" / "volume1"
    d.mkdir(parents=True, exist_ok=True)
    md = d / "artigo.md"
    md.write_text("# Artigo\n\nTexto público de teste.\n", encoding="utf-8")
    sha = hashlib.sha256(md.read_bytes()).hexdigest()
    return {
        "schema": P.SCHEMA_MANIFESTO,
        "objeto": "ALMANAKE-TAKWARA-VOLUME-1",
        "versao": versao,
        "fonte": {"repo": "takwaratec/TakwaraTec-Acervo-Web", "commit": SHA_COMMIT},
        "proveniencia": {"url_commit": f"https://github.com/takwaratec/TakwaraTec-Acervo-Web/commit/{SHA_COMMIT}"},
        "arquivos": [{"caminho": "docs/volume1/artigo.md", "sha256": sha, "bytes": md.stat().st_size}],
        "metadados": {
            "title": titulo,
            "upload_type": "publication",
            "publication_type": "other",
            "description": "Coletânea de teste — candidata, sem homologação.",
            "creators": [{"name": "Takwara, Fabio", "affiliation": "Acervo Soberania Tecnológica",
                          "orcid": P.ORCID_CANONICO}],
            "keywords": ["bambu", "soberania tecnológica"],
            "license": "cc-by-4.0",
            "language": "por",
            "version": versao,
            "publication_date": "2026-12-31",
            "access_right": "open",
            "related_identifiers": [
                {"identifier": f"https://github.com/takwaratec/TakwaraTec-Acervo-Web/commit/{SHA_COMMIT}",
                 "relation": "isDerivedFrom", "scheme": "url", "resource_type": "other"}],
        },
    }


def auth_deposito(manifesto: dict, *, acao="depositar", **over):
    payload = P.montar_payload(manifesto)
    a = {
        "schema": P.SCHEMA_AUTORIZACAO,
        "acao": acao,
        "objeto": manifesto["objeto"],
        "versao": manifesto["versao"],
        "payload_sha256": P.payload_sha256(payload),
        "autorizada_por": "FABIO_SOBERANO",
        "ato": "Autorizo teste com autorização literal do soberano.",
        "em": "2026-12-29",
        "validade_ate": "2027-12-31",
    }
    a.update(over)
    return a


class BaseTest(unittest.TestCase):
    def setUp(self):
        self.estado = EstadoStub()
        self.srv, self.porta = iniciar_stub(self.estado)
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name) / "repo"
        self.raiz.mkdir()
        self.base = f"http://127.0.0.1:{self.porta}"
        self.ctx = P.Contexto(base_zenodo=self.base, base_datacite=self.base + "/datacite",
                              base_orcid=self.base + "/orcid", raiz=self.raiz,
                              recibos_dir=self.raiz / "recibos", estado_dir=self.raiz / "estado")
        self.manifesto = criar_manifesto(self.raiz)
        os.environ["PUBLICACAO_TEST_MODE"] = "1"

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        self.tmp.cleanup()

    def _depositar(self, token="TOKEN_DEPOSITO_SENTINELA_123456", **kw):
        psha = P.payload_sha256(P.montar_payload(self.manifesto))
        auth = auth_deposito(self.manifesto)
        return P.executar_deposito(self.ctx, self.manifesto, auth, token, psha=psha, **kw)


class TestRegras(BaseTest):
    def test_orcid_checksum(self):
        self.assertTrue(P.orcid_valido(P.ORCID_CANONICO))
        self.assertTrue(P.orcid_valido(P.ORCID_HISTORICO))
        self.assertFalse(P.orcid_valido("0000-0001-8815-3886"))
        self.assertFalse(P.orcid_valido("0000-0001-8815"))
        self.assertFalse(P.orcid_valido("0000-0000-0000-0000"))

    def test_license_cc0_aliases_equivalentes(self):
        self.assertEqual(P.normalizar_licenca("cc-zero"), "cc0-1.0")
        self.assertEqual(P.normalizar_licenca({"id": "cc-zero"}), "cc0-1.0")
        self.assertEqual(P.comparar_metadados({"license": "cc-zero"}, {"license": "cc0-1.0"}), [])
        self.assertEqual(P.comparar_metadados({"license": "cc-by-4.0"}, {"license": "cc0-1.0"}),
                         ["metadado divergente: license"])

    def test_validar_aceita_cc_zero_e_normaliza_payload(self):
        m = json.loads(json.dumps(self.manifesto))
        m["metadados"]["license"] = "cc-zero"
        self.assertEqual(P.validar_manifesto(m, self.raiz), [])
        self.assertEqual(P.montar_payload(m)["metadados"]["license"], "cc0-1.0")

    def test_extrair_md5_aceita_prefixo_e_hex_puro(self):
        self.assertEqual(P.extrair_md5("md5:" + "a" * 32), "a" * 32)
        self.assertEqual(P.extrair_md5("B" * 32), "b" * 32)
        self.assertIsNone(P.extrair_md5("nao-e-md5"))

    def test_autorizacao_vinculada_ao_hash(self):
        payload = P.montar_payload(self.manifesto)
        psha = P.payload_sha256(payload)
        auth = auth_deposito(self.manifesto)
        P.validar_autorizacao(auth, acao="depositar", payload=payload, psha=psha)
        errado = dict(auth, payload_sha256="0" * 64)
        with self.assertRaises(P.ErroAutorizacao):
            P.validar_autorizacao(errado, acao="depositar", payload=payload, psha=psha)
        errado2 = dict(auth, objeto="OUTRO-OBJETO")
        with self.assertRaises(P.ErroAutorizacao):
            P.validar_autorizacao(errado2, acao="depositar", payload=payload, psha=psha)
        errado3 = dict(auth, acao="publicar")
        with self.assertRaises(P.ErroAutorizacao):
            P.validar_autorizacao(errado3, acao="depositar", payload=payload, psha=psha)

    def test_validar_rejeita_badge_placeholder_e_orcid_historico(self):
        m = json.loads(json.dumps(self.manifesto))
        md = self.raiz / m["arquivos"][0]["caminho"]
        md.write_text("[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.0000000.svg)]\n", encoding="utf-8")
        m["arquivos"][0]["sha256"] = hashlib.sha256(md.read_bytes()).hexdigest()
        m["metadados"]["creators"][0]["orcid"] = P.ORCID_HISTORICO
        erros = P.validar_manifesto(m, self.raiz)
        txt = " | ".join(erros)
        self.assertIn("badge SVG", txt)
        self.assertIn("placeholder de DOI", txt)
        self.assertIn("ORCID histórico", txt)
        self.assertIn("ORCID canônico", txt)

    def test_validar_rejeita_sha_divergente(self):
        self.manifesto["arquivos"][0]["sha256"] = "b" * 64
        erros = P.validar_manifesto(self.manifesto, self.raiz)
        self.assertTrue(any("sha256 divergente" in e for e in erros))

    def test_validar_rejeita_metadado_com_segredo_e_email(self):
        self.manifesto["metadados"]["description"] = "contato fabio@example.com ghp_abcdefghijklmnopqrstuvwxyz012345"
        erros = P.validar_manifesto(self.manifesto, self.raiz)
        self.assertTrue(any("segredo" in e for e in erros))
        self.assertTrue(any("e-mail" in e for e in erros))

    def test_autorizacao_exige_validade_e_respeita_expiracao(self):
        payload = P.montar_payload(self.manifesto)
        psha = P.payload_sha256(payload)
        auth = auth_deposito(self.manifesto)
        sem_val = dict(auth)
        sem_val.pop("validade_ate")
        with self.assertRaises(P.ErroAutorizacao):
            P.validar_autorizacao(sem_val, acao="depositar", payload=payload, psha=psha)
        expirada = dict(auth, validade_ate="2020-01-01")
        with self.assertRaises(P.ErroAutorizacao):
            P.validar_autorizacao(expirada, acao="depositar", payload=payload, psha=psha)

    def test_escrita_recusa_http_fora_de_loopback(self):
        with self.assertRaises(P.ErroSeguranca):
            P.validar_base_escrita("http://example.invalid", permitir_teste=False)
        P.validar_base_escrita("https://zenodo.org")
        P.validar_base_escrita(self.base, permitir_teste=True)


class TestSimulacao(BaseTest):
    def test_simular_cli_nao_faz_escrita(self):
        import contextlib
        import io
        self.estado.reset()
        auth = auth_deposito(self.manifesto)
        man = self.raiz / "manifesto.json"
        aut = self.raiz / "auth.json"
        man.write_text(json.dumps(self.manifesto), encoding="utf-8")
        aut.write_text(json.dumps(auth), encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = P.main(["simular", "--base-url", self.base, "--raiz", str(self.raiz),
                         "--recibos-dir", str(self.raiz / "recibos"), "--estado-dir", str(self.raiz / "estado"),
                         "--manifesto", str(man), "--autorizacao", str(aut)])
        self.assertEqual(rc, 0)
        # simulação não toca o servidor: zero requisições
        self.assertEqual(self.estado.requisicoes, [])
        # e não grava arquivo algum em recibos/estado
        self.assertFalse((self.raiz / "recibos").exists() and any((self.raiz / "recibos").iterdir()))
        self.assertFalse((self.raiz / "estado").exists() and any((self.raiz / "estado").iterdir()))
        texto = buf.getvalue()
        self.assertIn("SIMULACAO_SEM_ESCRITA", texto)
        self.assertIn("proibido_neste_comando", texto)


class TestDeposito(BaseTest):
    def test_depositar_cria_rascunho_e_nao_publica(self):
        res = self._depositar()
        self.assertIn("deposito_id", res)
        self.assertEqual(res["estado"]["estado"], "DEPOSITADO_RASCUNHO")
        self.assertEqual(self.estado.criacoes, 1)
        did = res["deposito_id"]
        self.assertEqual(self.estado.registros[did]["state"], "unsubmitted")
        self.assertFalse(any("/actions/publish" in p for _, p in self.estado.requisicoes))
        self.assertEqual(len(self.estado.registros[did]["files"]), 1)
        # recibo não contém o token
        recibos = list((self.raiz / "recibos").glob("*.json")) if (self.raiz / "recibos").exists() else []
        # executar_deposito não grava recibo; gravar_recibo é do CLI; testado em TestRecibo

    def test_bloqueia_duplicidade_local(self):
        self._depositar()
        with self.assertRaises(P.ErroDuplicidade):
            self._depositar()
        self.assertEqual(self.estado.criacoes, 1)

    def test_bloqueia_duplicidade_remota_sem_estado_local(self):
        self._depositar()
        for f in (self.raiz / "estado").glob("*.json"):
            f.unlink()
        with self.assertRaises(P.ErroDuplicidade):
            self._depositar()
        self.assertEqual(self.estado.criacoes, 1)

    def test_falha_de_conexao_apos_criacao_nao_duplica_na_retomada(self):
        self.estado.falhar_apos_criar = True
        with self.assertRaises(P.ErroConexao):
            self._depositar()
        self.assertEqual(self.estado.criacoes, 1)
        estados = list((self.raiz / "estado").glob("deposito_*.json"))
        self.assertEqual(len(estados), 1)
        st = json.loads(estados[0].read_text())
        self.assertEqual(st["estado"], "INCERTO")
        res = self._depositar(retomar=True)
        self.assertEqual(res["estado"]["estado"], "DEPOSITADO_RASCUNHO")
        self.assertEqual(res.get("origem_retomada"), "REMOTO_ENCONTRADO")
        self.assertEqual(self.estado.criacoes, 1)  # não duplicou

    def test_depositar_cli_cria_rascunho(self):
        auth = auth_deposito(self.manifesto)
        man = self.raiz / "manifesto.json"
        aut = self.raiz / "auth.json"
        man.write_text(json.dumps(self.manifesto), encoding="utf-8")
        aut.write_text(json.dumps(auth), encoding="utf-8")
        os.environ["PUBLICACAO_TEST_TOKEN_DEPOSITO"] = "TOKEN_DEPOSITO_CLI_123456"
        rc = P.main(["depositar", "--base-url", self.base, "--raiz", str(self.raiz),
                     "--recibos-dir", str(self.raiz / "recibos"), "--estado-dir", str(self.raiz / "estado"),
                     "--manifesto", str(man), "--autorizacao", str(aut)])
        self.assertEqual(rc, 0)
        self.assertEqual(self.estado.criacoes, 1)
        self.assertTrue(any("/api/deposit/depositions" == p for _, p in self.estado.requisicoes))
        self.assertFalse(any("/actions/publish" in p for _, p in self.estado.requisicoes))

    def test_falha_no_upload_apos_salvar_retoma_sem_duplicar(self):
        self.estado.falhar_upload_modo = "apos_salvar"
        with self.assertRaises(P.ErroConexao):
            self._depositar()
        self.assertEqual(self.estado.uploads, 1)
        estados = list((self.raiz / "estado").glob("deposito_*.json"))
        st = json.loads(estados[0].read_text())
        self.assertEqual(st["estado"], "INCERTO_UPLOAD")
        did = st["deposito_id"]
        self.assertEqual(len(self.estado.registros[did]["files"]), 1)
        res = self._depositar(retomar=True)
        self.assertEqual(res["estado"]["estado"], "DEPOSITADO_RASCUNHO")
        self.assertEqual(self.estado.uploads, 1)  # reutilizou o arquivo remoto, não reenviou
        self.assertEqual(len(self.estado.registros[did]["files"]), 1)
        self.assertTrue(res["arquivos_enviados"][0]["reutilizado"])

    def test_falha_no_upload_antes_de_salvar_retoma_uma_vez(self):
        self.estado.falhar_upload_modo = "antes_de_salvar"
        with self.assertRaises(P.ErroConexao):
            self._depositar()
        self.assertEqual(self.estado.uploads, 1)
        estados = list((self.raiz / "estado").glob("deposito_*.json"))
        st = json.loads(estados[0].read_text())
        did = st["deposito_id"]
        self.assertEqual(st["estado"], "INCERTO_UPLOAD")
        self.assertEqual(len(self.estado.registros[did]["files"]), 0)
        res = self._depositar(retomar=True)
        self.assertEqual(res["estado"]["estado"], "DEPOSITADO_RASCUNHO")
        self.assertEqual(self.estado.uploads, 2)  # tentou de novo uma vez
        self.assertEqual(len(self.estado.registros[did]["files"]), 1)
        self.assertFalse(res["arquivos_enviados"][0]["reutilizado"])

    def test_retomar_apos_estado_depositado_e_idempotente(self):
        r1 = self._depositar()
        r2 = self._depositar(retomar=True)
        self.assertTrue(r2.get("já_registrado"))
        self.assertEqual(r1["deposito_id"], r2["deposito_id"])
        self.assertEqual(self.estado.criacoes, 1)


class TestPublicacao(BaseTest):
    def _preparar_deposito(self):
        res = self._depositar()
        did = res["deposito_id"]
        auth = auth_deposito(self.manifesto, acao="publicar", deposito_id=str(did))
        psha = P.payload_sha256(P.montar_payload(self.manifesto))
        return did, auth, psha

    def test_publicar_exige_credencial_distinta_na_cli(self):
        did, auth, psha = self._preparar_deposito()
        man = self.raiz / "manifesto.json"
        aut = self.raiz / "auth.json"
        man.write_text(json.dumps(self.manifesto), encoding="utf-8")
        aut.write_text(json.dumps(auth), encoding="utf-8")
        rc = P.main(["publicar", "--base-url", self.base, "--raiz", str(self.raiz),
                     "--recibos-dir", str(self.raiz / "recibos"), "--estado-dir", str(self.raiz / "estado"),
                     "--manifesto", str(man), "--autorizacao", str(aut), "--deposito", str(did),
                     "--servico-keychain-publicacao", "mesmo-item",
                     "--servico-keychain-deposito", "mesmo-item"])
        self.assertEqual(rc, 6)
        self.assertEqual(self.estado.registros[did]["state"], "unsubmitted")

    def test_publicar_com_autorizacao_e_token_proprios(self):
        did, auth, psha = self._preparar_deposito()
        res = P.executar_publicacao(self.ctx, self.manifesto, auth,
                                    "TOKEN_PUBLICACAO_SENTINELA_987654321", psha=psha,
                                    deposito_id=str(did))
        self.assertEqual(res["estado"], "PUBLICADO")
        self.assertEqual(self.estado.registros[did]["state"], "done")
        self.assertTrue(any("/actions/publish" in p for _, p in self.estado.requisicoes))
        self.assertIn("reconciliacao", res)

    def test_publicar_recusa_autorizacao_para_outro_deposito(self):
        did, auth, psha = self._preparar_deposito()
        auth2 = dict(auth, deposito_id="9999")
        with self.assertRaises(P.ErroAutorizacao):
            P.executar_publicacao(self.ctx, self.manifesto, auth2, "tok", psha=psha, deposito_id=str(did))
        self.assertEqual(self.estado.registros[did]["state"], "unsubmitted")

    def test_publicar_recusa_conteudo_adulterado_mesmo_tamanho(self):
        did, auth, psha = self._preparar_deposito()
        f = self.estado.registros[did]["files"][0]
        adulterado = b"X" + f["conteudo"][1:]
        self.assertEqual(len(adulterado), len(f["conteudo"]))
        f["conteudo"] = adulterado
        f["checksum"] = "md5:" + hashlib.md5(adulterado).hexdigest()
        with self.assertRaises(P.ErroValidacao):
            P.executar_publicacao(self.ctx, self.manifesto, auth, "tok", psha=psha, deposito_id=str(did))
        self.assertEqual(self.estado.registros[did]["state"], "unsubmitted")

    def test_publicar_recusa_se_metadado_do_rascunho_divergir(self):
        did, auth, psha = self._preparar_deposito()
        self.estado.registros[did]["metadata"]["title"] = "Outro título"
        with self.assertRaises(P.ErroValidacao):
            P.executar_publicacao(self.ctx, self.manifesto, auth, "tok", psha=psha, deposito_id=str(did))
        self.assertEqual(self.estado.registros[did]["state"], "unsubmitted")

    def test_publicar_aceita_cc_zero_retornado_pelo_zenodo(self):
        self.manifesto["metadados"]["license"] = "cc0-1.0"
        did, auth, psha = self._preparar_deposito()
        self.estado.registros[did]["metadata"]["license"] = "cc-zero"
        res = P.executar_publicacao(self.ctx, self.manifesto, auth, "tok", psha=psha, deposito_id=str(did))
        self.assertEqual(res["estado"], "PUBLICADO")
        self.assertEqual(self.estado.registros[did]["state"], "done")

    def test_publicar_aceita_checksum_sem_prefixo_md5_do_sandbox(self):
        did, auth, psha = self._preparar_deposito()
        f = self.estado.registros[did]["files"][0]
        f["checksum"] = f["checksum"].split(":", 1)[1] if f["checksum"].startswith("md5:") else f["checksum"]
        res = P.executar_publicacao(self.ctx, self.manifesto, auth, "tok", psha=psha, deposito_id=str(did))
        self.assertEqual(res["estado"], "PUBLICADO")
        self.assertTrue(res["reconciliacao"]["verificacao_arquivos"]["ok"])
        self.assertEqual(self.estado.registros[did]["state"], "done")


class TestReconciliacao(BaseTest):
    def _semear(self, doi, datacite_orcids, orcid_works):
        self.estado.registros[2000] = {
            "id": 2000, "state": "done", "submitted": True, "doi": doi,
            "conceptdoi": "10.5281/zenodo.1999",
            "metadata": {"title": "Obj", "version": "1.0", "publication_date": "2026-12-31",
                         "creators": [{"name": "Takwara, Fabio", "orcid": P.ORCID_CANONICO}]},
            "files": [],
        }
        self.estado.datacite[doi] = {
            "publisher": "Zenodo", "registered": "2026-12-31T00:00:00.000Z",
            "types": {"resourceTypeGeneral": "Preprint"}, "version": "1.0",
            "url": f"https://zenodo.org/doi/{doi}",
            "creators": [{"name": "Takwara, Fabio",
                          "nameIdentifiers": [{"nameIdentifier": x, "nameIdentifierScheme": "ORCID"}
                                              for x in datacite_orcids]}],
        }
        self.estado.orcid_works[P.ORCID_CANONICO] = orcid_works
        self.estado.orcid_works[P.ORCID_HISTORICO] = []

    def test_reconciliar_pendente_auto_update(self):
        doi = "10.5281/zenodo.2000"
        self._semear(doi, [P.ORCID_CANONICO], [])
        res = P.reconciliar(self.ctx, doi=doi)
        self.assertEqual(res["integracao_datacite_orcid"], "PENDENTE_AUTO_UPDATE")
        self.assertFalse(res["orcid"][P.ORCID_CANONICO]["obra_presente"])

    def test_reconciliar_recebida(self):
        doi = "10.5281/zenodo.2000"
        self._semear(doi, [P.ORCID_CANONICO], [doi])
        res = P.reconciliar(self.ctx, doi=doi)
        self.assertEqual(res["integracao_datacite_orcid"], "ORCID_RECEBIDA")
        self.assertTrue(res["orcid"][P.ORCID_CANONICO]["obra_presente"])

    def test_reconciliar_orcid_historico(self):
        doi = "10.5281/zenodo.2000"
        self._semear(doi, [P.ORCID_HISTORICO], [])
        res = P.reconciliar(self.ctx, doi=doi)
        self.assertEqual(res["integracao_datacite_orcid"], "ORCID_HISTORICO_NO_DATACITE")

    def test_reconciliar_aceita_files_lista_com_checksum_sandbox(self):
        doi = "10.5281/zenodo.2000"
        self._semear(doi, [P.ORCID_CANONICO], [doi])
        md = self.raiz / self.manifesto["arquivos"][0]["caminho"]
        conteudo = md.read_bytes()
        self.estado.registros[2000]["files"] = [{
            "id": "f1", "filename": md.name, "filesize": len(conteudo),
            "checksum": hashlib.md5(conteudo).hexdigest(),
        }]
        self.estado.publico_files_lista = True
        res = P.reconciliar(self.ctx, doi=doi, manifesto=self.manifesto)
        self.assertTrue(res["verificacao_arquivos"]["ok"], res["verificacao_arquivos"])
        self.assertIn(md.name, res["verificacao_arquivos"]["arquivos"])

    def test_reconciliar_rejeita_checksum_invalido(self):
        doi = "10.5281/zenodo.2000"
        self._semear(doi, [P.ORCID_CANONICO], [doi])
        md = self.raiz / self.manifesto["arquivos"][0]["caminho"]
        self.estado.registros[2000]["files"] = [{
            "id": "f1", "filename": md.name, "filesize": md.stat().st_size,
            "checksum": "nao-e-md5",
        }]
        self.estado.publico_files_lista = True
        res = P.reconciliar(self.ctx, doi=doi, manifesto=self.manifesto)
        self.assertFalse(res["verificacao_arquivos"]["ok"])
        self.assertTrue(any("checksum inválido" in e for e in res["verificacao_arquivos"]["erros"]))

    def test_reconciliar_rejeita_sha256_local_divergente_do_manifesto(self):
        doi = "10.5281/zenodo.2000"
        self._semear(doi, [P.ORCID_CANONICO], [doi])
        md = self.raiz / self.manifesto["arquivos"][0]["caminho"]
        md.write_text("# Artigo\n\nConteúdo local alterado após o manifesto.\n", encoding="utf-8")
        conteudo = md.read_bytes()
        self.estado.registros[2000]["files"] = [{
            "id": "f1", "filename": md.name, "filesize": len(conteudo),
            "checksum": hashlib.md5(conteudo).hexdigest(),
        }]
        self.estado.publico_files_lista = True
        res = P.reconciliar(self.ctx, doi=doi, manifesto=self.manifesto)
        self.assertFalse(res["verificacao_arquivos"]["ok"])
        self.assertTrue(any("sha256 divergente" in e for e in res["verificacao_arquivos"]["erros"]))


class TestReciboEInventario(BaseTest):
    def test_recibo_nao_contem_segredo(self):
        self._depositar()
        token = "TOKEN_DEPOSITO_SENTINELA_123456"
        res = {"deposito_id": 1, "nota": "ok"}
        caminho = P.gravar_recibo(self.ctx, "DEPOSITO_RASCUNHO", "OBJ", res,
                                  nome_fixo="recibo_teste.json")
        txt = caminho.read_text(encoding="utf-8")
        self.assertNotIn(token, txt)
        self.assertNotIn("Authorization", txt)

    def test_inventariar_le_publico_e_conta_divergencia(self):
        doi = "10.5281/zenodo.2000"
        self._semear_publico(doi)
        res = P.inventariar(self.ctx, token=None, orcids=[P.ORCID_CANONICO, P.ORCID_HISTORICO],
                            consulta_publica="Takwara")
        self.assertGreaterEqual(res["zenodo"]["registros"], 1)
        self.assertEqual(res["integracao_datacite_orcid"]["estado"],
                         "AUTO_UPDATE_INATIVO_OU_PENDENTE")

    def _semear_publico(self, doi):
        self.estado.registros[2000] = {
            "id": 2000, "state": "done", "submitted": True, "doi": doi,
            "conceptdoi": "10.5281/zenodo.1999",
            "metadata": {"title": "Takwara objeto", "version": "1.0", "publication_date": "2026-12-31",
                         "creators": [{"name": "Takwara, Fabio", "orcid": P.ORCID_CANONICO}]},
            "files": [],
        }
        self.estado.datacite[doi] = {
            "publisher": "Zenodo", "registered": "2026-12-31T00:00:00.000Z",
            "types": {"resourceTypeGeneral": "Preprint"}, "version": "1.0",
            "url": f"https://zenodo.org/doi/{doi}",
            "creators": [{"name": "Takwara, Fabio",
                          "nameIdentifiers": [{"nameIdentifier": P.ORCID_CANONICO,
                                               "nameIdentifierScheme": "ORCID"}]}],
        }


if __name__ == "__main__":
    unittest.main(verbosity=2)
