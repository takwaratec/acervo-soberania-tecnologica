#!/usr/bin/env python3
"""Infraestrutura mínima de publicação científica — ORCID–Zenodo–DataCite (R4).

Frente: ORCID-ZENODO-R1
Somente biblioteca padrão do Python. Nenhuma dependência externa.
Credenciais: somente Keychain local (ou, em teste, token falso de ambiente com
servidor stub em loopback). Nenhum segredo é impresso, gravado ou argumentado.

Subcomandos:
  inventariar   leitura: ORCID público, Zenodo (próprio com token), DataCite
  preparar      monta payload canônico e payload_sha256 a partir do manifesto
  validar       valida manifesto/metadados/arquivos (regras duras)
  simular       dry-run: plano de chamadas, sem nenhuma escrita
  depositar     cria rascunho (novo ou nova versão) e envia arquivos; NUNCA publica
  publicar      gate separado: publica rascunho autorizado; credencial distinta
  reconciliar   verifica registro público, DataCite e ORCID após operação
  integracao    mede estado da integração DataCite–ORCID

Saídas de erro: 2 validação, 3 incerteza de rede, 4 autorização, 5 duplicidade,
6 credencial, 7 segurança de transporte/ambiente.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = "TAKWARATEC_PUBLICACAO_R1"
SCHEMA_MANIFESTO = "TAKWARATEC_PUBLICACAO_MANIFESTO_R1"
SCHEMA_AUTORIZACAO = "TAKWARATEC_AUTORIZACAO_PUBLICACAO_R1"
SCHEMA_PAYLOAD = "TAKWARATEC_PAYLOAD_PUBLICACAO_R1"

ORCID_CANONICO = "0000-0001-8815-3885"
ORCID_HISTORICO = "0009-0002-6044-2583"

ZENODO_PROD = "https://zenodo.org"
ZENODO_SANDBOX = "https://sandbox.zenodo.org"
DATACITE_PROD = "https://api.datacite.org"
ORCID_PROD = "https://pub.orcid.org/v3.0"

UPLOAD_TYPES = {"publication", "dataset", "software", "presentation", "image",
                "video", "audio", "poster", "lesson", "physicalobject", "other"}
ACCESS_RIGHTS = {"open", "embargoed", "restricted", "closed"}
LANGUAGES = {"por", "eng", "spa", "fra"}
LICENSES_OK = {"cc-by-4.0", "cc-by-sa-4.0", "cc0-1.0", "cc-by-nc-4.0",
               "cc-by-nc-sa-4.0", "cc-by-nd-4.0"}
LICENSE_ALIASES = {"cc-zero": "cc0-1.0"}

PLACEHOLDER_DOI = "10.5281/zenodo.0000000"
RE_BADGE = re.compile(r"(zenodo\.org/badge|shields\.io)", re.I)
RE_SECRETO = re.compile(r"(ghp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
RE_CAMINHO_PRIVADO = re.compile(r"(/Users/|C:\\Users\\|_privado/)")
RE_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


# ----------------------------------------------------------------- erros

class ErroPublicacao(Exception):
    codigo = 1


class ErroValidacao(ErroPublicacao):
    codigo = 2


class ErroConexao(ErroPublicacao):
    codigo = 3


class ErroAutorizacao(ErroPublicacao):
    codigo = 4


class ErroDuplicidade(ErroPublicacao):
    codigo = 5


class ErroCredencial(ErroPublicacao):
    codigo = 6


class ErroSeguranca(ErroPublicacao):
    codigo = 7


class ErroHTTP(Exception):
    def __init__(self, status: int, corpo: str):
        super().__init__(f"HTTP {status}: {corpo[:300]}")
        self.status = status
        self.corpo = corpo


# ----------------------------------------------------------------- utilidades

def agora_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def canonico(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def normalizar_licenca(valor) -> str:
    """Normaliza identificadores de licença do Zenodo (cc-zero → cc0-1.0)."""
    if isinstance(valor, dict):
        valor = valor.get("id")
    v = str(valor or "").strip().lower()
    return LICENSE_ALIASES.get(v, v)


def sha256_texto(txt: str) -> str:
    return hashlib.sha256(txt.encode("utf-8")).hexdigest()


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_arquivo(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def md5_arquivo(p: Path) -> str:
    h = hashlib.md5()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def extrair_md5(valor) -> str | None:
    """Aceita checksum 'md5:<hex>' (stub/Zenodo legado) ou '<hex>' (Sandbox/InvenioRDM)."""
    s = str(valor or "").strip()
    if s.startswith("md5:"):
        s = s.split(":", 1)[1]
    s = s.lower()
    return s if re.fullmatch(r"[0-9a-f]{32}", s) else None


def orcid_valido(orcid: str) -> bool:
    """ISO 7064 MOD 11-2, como o ORCID usa."""
    if not isinstance(orcid, str) or not re.fullmatch(r"\d{4}-\d{4}-\d{4}-\d{3}[\dX]", orcid):
        return False
    digitos = orcid.replace("-", "")
    total = 0
    for c in digitos[:-1]:
        total = (total + int(c)) * 2
    resto = total % 11
    resultado = (12 - resto) % 11
    esperado = "X" if resultado == 10 else str(resultado)
    return digitos[-1] == esperado


def _scrub(obj):
    """Remove chaves sensíveis de qualquer estrutura antes de gravar recibo."""
    if isinstance(obj, dict):
        saida = {}
        for k, v in obj.items():
            if re.search(r"(?i)(token|senha|password|secret|authorization|credential)", str(k)):
                continue
            saida[k] = _scrub(v)
        return saida
    if isinstance(obj, list):
        return [_scrub(x) for x in obj]
    return obj


class Contexto:
    def __init__(self, *, base_zenodo: str = ZENODO_PROD,
                 base_datacite: str = DATACITE_PROD, base_orcid: str = ORCID_PROD,
                 raiz: str | Path = ".", recibos_dir: str | Path | None = None,
                 estado_dir: str | Path | None = None):
        self.base_zenodo = base_zenodo.rstrip("/")
        self.base_datacite = base_datacite.rstrip("/")
        self.base_orcid = base_orcid.rstrip("/")
        self.raiz = Path(raiz).resolve()
        self.recibos_dir = Path(recibos_dir) if recibos_dir else self.raiz / "scripts/publicacao/recibos"
        self.estado_dir = Path(estado_dir) if estado_dir else self.raiz / "scripts/publicacao/estado"

    def url(self, base: str, caminho: str) -> str:
        return base.rstrip("/") + "/" + caminho.lstrip("/")


# ----------------------------------------------------------------- transporte

def _host_loopback(url: str) -> bool:
    p = urllib.parse.urlparse(url)
    return p.hostname in ("127.0.0.1", "localhost", "::1")


def validar_base_escrita(base_url: str, permitir_teste: bool = False) -> None:
    p = urllib.parse.urlparse(base_url)
    if p.scheme == "https":
        return
    if p.scheme == "http" and _host_loopback(base_url) and (permitir_teste or os.environ.get("PUBLICACAO_TEST_MODE") == "1"):
        return
    raise ErroSeguranca(
        "escrita exige https; http só é aceito em loopback com PUBLICACAO_TEST_MODE=1 "
        f"(base recebida: {p.scheme}://{p.hostname})")


def http_json(ctx: Contexto, metodo: str, url: str, *, token: str | None = None,
              payload=None, timeout: int = 40, aceitar_nao_json: bool = False):
    headers = {"Accept": "application/json", "User-Agent": "TakwaraTec-Publicacao/1.0"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    corpo = None
    if payload is not None:
        corpo = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=corpo, headers=headers, method=metodo)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            bruto = r.read()
            status = r.status
    except urllib.error.HTTPError as e:
        bruto = e.read()
        raise ErroHTTP(e.code, bruto.decode("utf-8", "replace"))
    except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
        raise ErroConexao(f"falha de conexão em {metodo} {urllib.parse.urlparse(url).path}: {type(e).__name__}")
    if not bruto:
        return status, {}
    try:
        return status, json.loads(bruto.decode("utf-8"))
    except ValueError:
        if aceitar_nao_json:
            return status, {"_texto": bruto.decode("utf-8", "replace")}
        raise ErroConexao(f"resposta não JSON em {metodo} {urllib.parse.urlparse(url).path}")


def http_multipart(ctx: Contexto, url: str, *, token: str, caminho: Path,
                   nome_campo: str = "file", timeout: int = 120):
    fronteira = "----takwara" + uuid.uuid4().hex
    nome_arquivo = caminho.name
    tipo = mimetypes.guess_type(nome_arquivo)[0] or "application/octet-stream"
    conteudo = caminho.read_bytes()
    partes = []
    partes.append(f"--{fronteira}\r\n".encode())
    partes.append(f'Content-Disposition: form-data; name="{nome_campo}"; filename="{nome_arquivo}"\r\n'.encode("utf-8"))
    partes.append(f"Content-Type: {tipo}\r\n\r\n".encode())
    partes.append(conteudo)
    partes.append(f"\r\n--{fronteira}--\r\n".encode())
    corpo = b"".join(partes)
    headers = {"Accept": "application/json", "Content-Type": f"multipart/form-data; boundary={fronteira}",
               "Authorization": f"Bearer {token}", "User-Agent": "TakwaraTec-Publicacao/1.0"}
    req = urllib.request.Request(url, data=corpo, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            bruto = r.read()
            return r.status, json.loads(bruto.decode("utf-8") or "{}")
    except urllib.error.HTTPError as e:
        raise ErroHTTP(e.code, e.read().decode("utf-8", "replace"))
    except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
        raise ErroConexao(f"falha de conexão no upload de {nome_arquivo}: {type(e).__name__}")


def http_get_com_retry(ctx: Contexto, url: str, *, tentativas: int = 3, espera: float = 1.0, timeout: int = 30):
    """GET com repetição em falhas transitórias (429/5xx/rede). Nunca repete escrita."""
    ultimo = None
    for i in range(tentativas):
        try:
            return http_json(ctx, "GET", url, timeout=timeout)
        except ErroHTTP as e:
            ultimo = e
            if e.status not in (429, 500, 502, 503, 504):
                raise
        except ErroConexao as e:
            ultimo = e
        if i + 1 < tentativas:
            time.sleep(espera * (i + 1))
    raise ultimo


# ----------------------------------------------------------------- credenciais

def token_keychain(servico: str, conta: str) -> str:
    try:
        p = subprocess.run(["security", "find-generic-password", "-s", servico, "-a", conta, "-w"],
                           capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.SubprocessError) as e:
        raise ErroCredencial(f"Keychain indisponível: {type(e).__name__}")
    if p.returncode != 0:
        raise ErroCredencial(f"item de Keychain ausente ou sem permissão (serviço={servico})")
    valor = p.stdout.rstrip("\n")
    if len(valor) < 20:
        raise ErroCredencial("valor de Keychain curto demais para ser token real")
    return valor


def resolver_token(papel: str, servico: str | None, conta: str | None, *,
                   base_url: str | None = None) -> str:
    if os.environ.get("PUBLICACAO_TEST_MODE") == "1" and base_url and _host_loopback(base_url):
        valor = os.environ.get(f"PUBLICACAO_TEST_TOKEN_{papel.upper()}")
        if valor:
            return valor
        raise ErroCredencial(f"token de teste ausente para papel {papel}")
    if not servico or not conta:
        raise ErroCredencial(f"credencial {papel}: informe serviço e conta do Keychain")
    return token_keychain(servico, conta)


# ----------------------------------------------------------------- manifesto / payload

def carregar_json(caminho: str | Path):
    try:
        return json.loads(Path(caminho).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ErroValidacao(f"JSON ilegível em {caminho}: {type(e).__name__}")


def carregar_manifesto(caminho: str | Path) -> dict:
    m = carregar_json(caminho)
    if not isinstance(m, dict) or m.get("schema") != SCHEMA_MANIFESTO:
        raise ErroValidacao(f"manifesto sem schema {SCHEMA_MANIFESTO}")
    return m


def montar_payload(manifesto: dict) -> dict:
    metadados = manifesto.get("metadados")
    if isinstance(metadados, dict):
        metadados = dict(metadados)
        lic = normalizar_licenca(metadados.get("license"))
        if lic:
            metadados["license"] = lic
    return {
        "schema": SCHEMA_PAYLOAD,
        "objeto": manifesto.get("objeto"),
        "versao": manifesto.get("versao"),
        "fonte": manifesto.get("fonte"),
        "proveniencia": manifesto.get("proveniencia") or {},
        "metadados": metadados,
        "arquivos": manifesto.get("arquivos"),
    }


def payload_sha256(payload: dict) -> str:
    return sha256_texto(canonico(payload))


def carregar_autorizacao(caminho: str | Path) -> dict:
    a = carregar_json(caminho)
    if not isinstance(a, dict) or a.get("schema") != SCHEMA_AUTORIZACAO:
        raise ErroAutorizacao(f"autorização sem schema {SCHEMA_AUTORIZACAO}")
    return a


def validar_autorizacao(auth: dict, *, acao: str, payload: dict, psha: str,
                        deposito_id: str | None = None) -> None:
    if auth.get("acao") != acao:
        raise ErroAutorizacao(f"autorização é para '{auth.get('acao')}', não para '{acao}'")
    if auth.get("autorizada_por") != "FABIO_SOBERANO":
        raise ErroAutorizacao("autorização precisa declarar autorizada_por=FABIO_SOBERANO")
    if not str(auth.get("ato") or "").strip():
        raise ErroAutorizacao("autorização sem ato literal do soberano")
    if auth.get("objeto") != payload.get("objeto"):
        raise ErroAutorizacao("autorização não cobre este objeto")
    if str(auth.get("versao")) != str(payload.get("versao")):
        raise ErroAutorizacao("autorização não cobre esta versão")
    if auth.get("payload_sha256") != psha:
        raise ErroAutorizacao("payload_sha256 da autorização não confere com o manifesto atual")
    if deposito_id is not None and str(auth.get("deposito_id") or "") != str(deposito_id):
        raise ErroAutorizacao("autorização de publicação não cobre este depósito")
    val = auth.get("validade_ate")
    if not val:
        raise ErroAutorizacao("autorização sem validade_ate (YYYY-MM-DD obrigatório)")
    try:
        limite = datetime.strptime(str(val), "%Y-%m-%d").date()
    except ValueError:
        raise ErroAutorizacao("validade_ate deve ser YYYY-MM-DD")
    if datetime.now(timezone.utc).date() > limite:
        raise ErroAutorizacao("autorização expirada")


def validar_conteudo(metadados: dict, arquivos: list, raiz: Path) -> list[str]:
    erros: list[str] = []
    if not isinstance(metadados, dict):
        return ["metadados ausentes"]
    for campo in ("title", "description", "upload_type", "access_right", "license", "publication_date"):
        if not str(metadados.get(campo) or "").strip():
            erros.append(f"metadado obrigatório ausente: {campo}")
    if metadados.get("upload_type") and metadados["upload_type"] not in UPLOAD_TYPES:
        erros.append(f"upload_type inválido: {metadados['upload_type']}")
    if metadados.get("access_right") and metadados["access_right"] not in ACCESS_RIGHTS:
        erros.append(f"access_right inválido: {metadados['access_right']}")
    if metadados.get("language") and metadados["language"] not in LANGUAGES:
        erros.append(f"language fora da lista permitida: {metadados['language']}")
    lic = normalizar_licenca(metadados.get("license"))
    if lic and lic not in LICENSES_OK:
        erros.append(f"licença fora da lista permitida: {lic}")
    data = str(metadados.get("publication_date") or "")
    if data and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", data):
        erros.append("publication_date deve ser YYYY-MM-DD")
    criadores = metadados.get("creators")
    if not isinstance(criadores, list) or not criadores:
        erros.append("creators ausente")
    else:
        tem_canonico = False
        for i, c in enumerate(criadores):
            if not isinstance(c, dict) or not str(c.get("name") or "").strip():
                erros.append(f"creator[{i}] sem name")
                continue
            o = c.get("orcid")
            if o:
                if not orcid_valido(o):
                    erros.append(f"creator[{i}] ORCID inválido: {o}")
                if o == ORCID_HISTORICO:
                    erros.append(f"creator[{i}] usa ORCID histórico {ORCID_HISTORICO}")
                if o == ORCID_CANONICO:
                    tem_canonico = True
        if not tem_canonico:
            erros.append("nenhum creator com ORCID canônico")
    if metadados.get("doi") or metadados.get("prereserve_doi"):
        erros.append("metadado não pode trazer doi/prereserve_doi no manifesto")
    texto_busca = json.dumps(metadados, ensure_ascii=False)
    if PLACEHOLDER_DOI in texto_busca:
        erros.append("placeholder de DOI presente nos metadados")
    if RE_SECRETO.search(texto_busca):
        erros.append("padrão de segredo nos metadados")
    if RE_CAMINHO_PRIVADO.search(texto_busca):
        erros.append("caminho local/privado nos metadados")
    if RE_EMAIL.search(texto_busca):
        erros.append("e-mail nos metadados")
    if RE_BADGE.search(texto_busca):
        erros.append("badge SVG nos metadados")
    for rel in (metadados.get("related_identifiers") or []):
        ident = str((rel or {}).get("identifier") or "")
        esq = (rel or {}).get("scheme")
        if esq == "doi" and not ident.startswith("10."):
            erros.append(f"related_identifier com DOI inválido: {ident}")
    if not isinstance(arquivos, list) or not arquivos:
        erros.append("arquivos ausente")
        return erros
    vistos = set()
    for i, a in enumerate(arquivos):
        if not isinstance(a, dict):
            erros.append(f"arquivos[{i}] inválido")
            continue
        cam = str(a.get("caminho") or "")
        sha = str(a.get("sha256") or "")
        if not cam or cam.startswith(("/", "~")) or ".." in cam.split("/"):
            erros.append(f"arquivos[{i}] caminho não relativo/portátil: {cam!r}")
            continue
        if cam in vistos:
            erros.append(f"arquivo repetido no manifesto: {cam}")
        vistos.add(cam)
        if not re.fullmatch(r"[0-9a-f]{64}", sha):
            erros.append(f"arquivos[{i}] sha256 inválido")
        p = raiz / cam
        if not p.exists():
            erros.append(f"arquivo ausente no repositório: {cam}")
            continue
        real = sha256_arquivo(p)
        if sha != real:
            erros.append(f"sha256 divergente para {cam}: manifesto={sha[:12]} real={real[:12]}")
        if p.suffix.lower() == ".md":
            txt = p.read_text(encoding="utf-8", errors="replace")
            if RE_BADGE.search(txt):
                erros.append(f"MD de depósito com badge SVG: {cam}")
            if PLACEHOLDER_DOI in txt:
                erros.append(f"MD de depósito com placeholder de DOI: {cam}")
    return erros


def validar_manifesto(manifesto: dict, raiz: Path) -> list[str]:
    erros = []
    if not str(manifesto.get("objeto") or "").strip():
        erros.append("objeto ausente")
    if not str(manifesto.get("versao") or "").strip():
        erros.append("versao ausente")
    fonte = manifesto.get("fonte") or {}
    if not str(fonte.get("repo") or "").strip():
        erros.append("fonte.repo ausente")
    if not re.fullmatch(r"[0-9a-f]{40}", str(fonte.get("commit") or "")):
        erros.append("fonte.commit deve ser sha1 de 40 hex")
    metadados = manifesto.get("metadados") or {}
    if str(metadados.get("version") or "") != str(manifesto.get("versao") or ""):
        erros.append("metadados.version deve ser igual a versao do manifesto")
    erros += validar_conteudo(metadados, manifesto.get("arquivos") or [], raiz)
    return erros


# ----------------------------------------------------------------- recibos / estado

def gravar_json_atomico(caminho: Path, dados) -> Path:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    tmp = caminho.with_suffix(caminho.suffix + f".tmp-{uuid.uuid4().hex[:8]}")
    tmp.write_text(json.dumps(_scrub(dados), ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, caminho)
    return caminho


def slug(txt: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", str(txt or "")).strip("-").lower()
    return (s[:60] or "objeto")


def gravar_recibo(ctx: Contexto, acao: str, objeto: str, dados: dict, *,
                  nome_fixo: str | None = None) -> Path:
    base = {"schema": SCHEMA, "acao": acao, "objeto": objeto, "gerado_utc": agora_iso(),
            "resultado": _scrub(dados)}
    if nome_fixo:
        caminho = ctx.recibos_dir / nome_fixo
    else:
        ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        caminho = ctx.recibos_dir / f"{ts}_{slug(acao)}_{slug(objeto)}.json"
    return gravar_json_atomico(caminho, base)


def chave_idempotencia(payload: dict, psha: str) -> str:
    return sha256_texto(canonico({
        "objeto": payload.get("objeto"),
        "versao": payload.get("versao"),
        "payload_sha256": psha,
        "fonte_commit": (payload.get("fonte") or {}).get("commit"),
        "acao": "depositar",
    }))


# ----------------------------------------------------------------- inventário

def _orcid_works_doi(base_orcid: str, orcid: str) -> list[str]:
    url = base_orcid.rstrip("/") + f"/{orcid}/works"
    _, d = http_get_com_retry(None, url, timeout=30)
    out = []
    for g in (d.get("group") or []):
        for ws in (g.get("work-summary") or [])[:1]:
            for e in ((ws.get("external-ids") or {}).get("external-id") or []):
                if (e.get("external-id-type") or "").lower() == "doi" and e.get("external-id-value"):
                    out.append(str(e["external-id-value"]).lower())
    return sorted(set(out))


def _orcid_resumo(base_orcid: str, orcid: str) -> dict:
    _, p = http_get_com_retry(None, f"{base_orcid.rstrip('/')}/{orcid}/person", timeout=30)
    _, w = http_get_com_retry(None, f"{base_orcid.rstrip('/')}/{orcid}/works", timeout=30)
    works = 0
    for g in (w.get("group") or []):
        works += len(g.get("work-summary") or [])
    bio = ((p.get("biography") or {}).get("content") or "")
    return {
        "orcid": orcid,
        "nome": ((p.get("name") or {}).get("given-names") or {}).get("value", "") + " " +
                (((p.get("name") or {}).get("family-name") or {}).get("value") or ""),
        "bio_presente": bool(bio.strip()),
        "keywords": [k.get("content") for k in ((p.get("keywords") or {}).get("keyword") or [])],
        "urls": len(((p.get("researcher-urls") or {}).get("researcher-url") or [])),
        "obras_publicas": works,
        "doi_obras": _orcid_works_doi(base_orcid, orcid),
    }


def _zenodo_listar_proprios(ctx: Contexto, token: str) -> list[dict]:
    _, d = http_json(ctx, "GET", ctx.url(ctx.base_zenodo, "/api/user/records?size=100"), token=token)
    return list((d.get("hits") or {}).get("hits") or [])


def _zenodo_buscar_publico(ctx: Contexto, q: str, paginas: int = 4) -> list[dict]:
    out = []
    for pag in range(1, paginas + 1):
        url = ctx.url(ctx.base_zenodo, "/api/records?" + urllib.parse.urlencode({"q": q, "size": 25, "page": pag}))
        try:
            _, d = http_json(ctx, "GET", url, timeout=30)
        except ErroHTTP:
            break
        hits = list((d.get("hits") or {}).get("hits") or [])
        out += hits
        total = int((d.get("hits") or {}).get("total") or 0)
        if len(out) >= total or not hits:
            break
    return out


def _orcid_do_registro(rec: dict) -> list[str]:
    out = []
    for c in ((rec.get("metadata") or {}).get("creators") or []):
        if isinstance(c, dict):
            if c.get("orcid"):
                out.append(c["orcid"])
            por = c.get("person_or_org") or {}
            for i in (por.get("identifiers") or []):
                if isinstance(i, dict) and i.get("identifier") and (i.get("scheme") or "").lower() == "orcid":
                    out.append(i["identifier"])
    return sorted(set(out))


def _datacite_creadores(ctx: Contexto, doi: str) -> dict:
    _, d = http_get_com_retry(ctx, ctx.url(ctx.base_datacite, f"/dois/{urllib.parse.quote(doi, safe='')}"), timeout=30)
    attrs = (d.get("data") or {}).get("attributes") or {}
    orcs = []
    for c in (attrs.get("creators") or []):
        for ni in (c.get("nameIdentifiers") or []):
            if (ni.get("nameIdentifierScheme") or "").upper() == "ORCID" and ni.get("nameIdentifier"):
                orcs.append(ni["nameIdentifier"])
    return {"doi": doi, "orcid": sorted(set(orcs)), "publisher": attrs.get("publisher"),
            "registered": attrs.get("registered"), "types": (attrs.get("types") or {}).get("resourceTypeGeneral"),
            "version": attrs.get("version"), "url": attrs.get("url")}


def inventariar(ctx: Contexto, *, token: str | None, orcids: list[str],
                consulta_publica: str = "Takwara") -> dict:
    orcid_info = {o: _orcid_resumo(ctx.base_orcid, o) for o in orcids}
    registros: dict[int, dict] = {}
    proprios_ids: set[int] = set()
    proprio = False
    if token:
        for h in _zenodo_listar_proprios(ctx, token):
            registros[int(h["id"])] = h
            proprios_ids.add(int(h["id"]))
        proprio = True
    for h in _zenodo_buscar_publico(ctx, consulta_publica):
        rid = int(h["id"])
        if rid not in registros:
            registros[rid] = h
    lista = []
    datacite_conferidos = 0
    divergencias = []
    for rid in sorted(registros):
        h = registros[rid]
        md = h.get("metadata") or {}
        owners = [str((o or {}).get("id")) for o in (h.get("owners") or [])] if isinstance(h.get("owners"), list) else []
        rt = md.get("resource_type")
        rt_id = rt.get("id") if isinstance(rt, dict) and "id" in rt else (
            rt.get("type") if isinstance(rt, dict) else rt)
        st = h.get("status")
        if st not in ("published", "draft"):
            st = "published" if (h.get("is_published") or (h.get("doi") and rid not in proprios_ids)) else "draft"
        linha = {
            "id": rid,
            "doi": h.get("doi") or md.get("doi"),
            "conceptdoi": h.get("conceptdoi"),
            "titulo": md.get("title"),
            "versao": md.get("version"),
            "data": md.get("publication_date"),
            "resource_type": rt_id,
            "status": st,
            "conta_propria": rid in proprios_ids,
            "owners": owners,
            "orcid_criadores": _orcid_do_registro(h),
            "license": ((md.get("license") or {}).get("id") if isinstance(md.get("license"), dict) else md.get("license")),
        }
        if linha["doi"]:
            try:
                dc = _datacite_creadores(ctx, linha["doi"])
                linha["datacite_orcid"] = dc["orcid"]
                linha["datacite_publisher"] = dc["publisher"]
                datacite_conferidos += 1
                if dc["orcid"] != linha["orcid_criadores"]:
                    divergencias.append({"id": rid, "doi": linha["doi"],
                                         "zenodo": linha["orcid_criadores"], "datacite": dc["orcid"]})
            except (ErroHTTP, ErroConexao) as e:
                linha["datacite_erro"] = str(e)[:120]
        lista.append(linha)

    def contar(cond) -> int:
        return sum(1 for x in lista if cond(x))

    canon = ORCID_CANONICO
    hist = ORCID_HISTORICO
    obras_canon = set(orcid_info.get(canon, {}).get("doi_obras") or [])
    publicados_canon_dc = [x for x in lista if canon in (x.get("datacite_orcid") or [])]
    publicados_hist = [x for x in lista if hist in (x.get("orcid_criadores") or [])]
    recebidos = [x["doi"] for x in publicados_canon_dc if str(x["doi"]).lower() in obras_canon]
    if publicados_canon_dc:
        if len(recebidos) == len(publicados_canon_dc):
            estado_integ = "RECEBIDA_POR_AUTO_UPDATE"
        elif recebidos:
            estado_integ = "PARCIAL"
        else:
            estado_integ = "AUTO_UPDATE_INATIVO_OU_PENDENTE"
    else:
        estado_integ = "SEM_DOIS_COM_ORCID_CANONICO"

    resumo = {
        "schema": SCHEMA,
        "gerado_utc": agora_iso(),
        "orcids": orcid_info,
        "zenodo": {
            "consulta_propria_com_token": proprio,
            "registros": len(lista),
            "publicados": contar(lambda x: x["status"] == "published"),
            "rascunhos": contar(lambda x: x["status"] != "published"),
            "publicados_orcid_canonico": contar(lambda x: canon in x["orcid_criadores"] and x["status"] == "published"),
            "publicados_orcid_historico": contar(lambda x: hist in x["orcid_criadores"] and x["status"] == "published"),
            "sem_orcid": contar(lambda x: not x["orcid_criadores"]),
            "conta_com_token": contar(lambda x: bool(x.get("conta_propria"))),
        },
        "datacite": {"conferidos": datacite_conferidos, "divergencias_orcid": divergencias},
        "integracao_datacite_orcid": {
            "estado": estado_integ,
            "dois_datacite_com_orcid_canonico": len(publicados_canon_dc),
            "obras_no_orcid_canonico": len(obras_canon),
            "dois_canonicos_presentes_no_orcid": len(recebidos),
            "registros_com_orcid_historico": len(publicados_hist),
        },
        "registros": lista,
    }
    return resumo


# ----------------------------------------------------------------- duplicidade remota

def _assinatura_titulo_versao(md: dict) -> tuple[str, str]:
    return (re.sub(r"\s+", " ", str(md.get("title") or "")).strip().casefold(),
            str(md.get("version") or "").strip())


def buscar_duplicado_remoto(ctx: Contexto, token: str, metadados: dict,
                            proveniencia: dict | None = None) -> dict | None:
    alvo = _assinatura_titulo_versao(metadados)
    url_prov = ((proveniencia or {}).get("url_commit") or "").strip()
    for h in _zenodo_listar_proprios(ctx, token):
        md = h.get("metadata") or {}
        if _assinatura_titulo_versao(md) == alvo:
            return h
        if url_prov:
            for rel in (md.get("related_identifiers") or []):
                if url_prov and str((rel or {}).get("identifier") or "").strip() == url_prov:
                    return h
    return None


# ----------------------------------------------------------------- operações

def planejar_chamadas(ctx: Contexto, payload: dict, *, nova_versao_de: str | None = None) -> dict:
    m = payload
    passos = []
    if nova_versao_de:
        passos.append({"passo": "nova_versao", "metodo": "POST",
                       "url": ctx.url(ctx.base_zenodo, f"/api/deposit/depositions/{nova_versao_de}/actions/newversion")})
        passos.append({"passo": "listar_draft_nova_versao", "metodo": "GET", "url": ctx.url(ctx.base_zenodo, "/api/deposit/depositions/<novo_id>")})
        passos.append({"passo": "remover_arquivos_herdados", "metodo": "DELETE",
                       "url": ctx.url(ctx.base_zenodo, "/api/deposit/depositions/<novo_id>/files/<file_id>")})
    else:
        passos.append({"passo": "criar_rascunho", "metodo": "POST",
                       "url": ctx.url(ctx.base_zenodo, "/api/deposit/depositions"),
                       "payload": {"metadata": m["metadados"]}})
    for a in (m.get("arquivos") or []):
        passos.append({"passo": "upload", "metodo": "POST",
                       "url": ctx.url(ctx.base_zenodo, "/api/deposit/depositions/<deposito_id>/files"),
                       "arquivo": a.get("caminho"), "sha256": a.get("sha256")})
    passos.append({"passo": "proibido_neste_comando", "metodo": "POST",
                   "url": ctx.url(ctx.base_zenodo, "/api/deposit/depositions/<deposito_id>/actions/publish"),
                   "nota": "publicação é comando separado (publicar) com autorização e credencial próprias"})
    return {"schema": "TAKWARATEC_PLANO_PUBLICACAO_R1", "payload_sha256": payload_sha256(m),
            "objeto": m.get("objeto"), "versao": m.get("versao"), "chamadas": passos}


def executar_deposito(ctx: Contexto, manifesto: dict, auth: dict, token: str, *,
                      psha: str, nova_versao_de: str | None = None,
                      retomar: bool = False, permitir_teste: bool = False) -> dict:
    payload = montar_payload(manifesto)
    validar_base_escrita(ctx.base_zenodo, permitir_teste=permitir_teste)
    erros = validar_manifesto(manifesto, ctx.raiz)
    if erros:
        raise ErroValidacao("; ".join(erros))
    validar_autorizacao(auth, acao="depositar", payload=payload, psha=psha)
    chave = chave_idempotencia(payload, psha)
    caminho_estado = ctx.estado_dir / f"deposito_{chave[:24]}.json"
    estado = None
    did = None
    if caminho_estado.exists():
        estado = carregar_json(caminho_estado)
        if not retomar:
            raise ErroDuplicidade(
                f"chave de idempotência já registrada em {caminho_estado.name} "
                f"(estado={estado.get('estado')}, deposito_id={estado.get('deposito_id')}); "
                "use --retomar para reconciliar sem duplicar")
        if estado.get("estado") == "DEPOSITADO_RASCUNHO" and estado.get("deposito_id"):
            return {"já_registrado": True, "deposito_id": estado["deposito_id"], "estado": estado}
        if estado.get("estado") == "INCERTO":
            remoto = buscar_duplicado_remoto(ctx, token, payload["metadados"], payload.get("proveniencia"))
            if remoto:
                did = int(remoto["id"])
                estado.update({"deposito_id": did, "estado": "RASCUNHO_CRIADO",
                               "doi": remoto.get("doi"), "origem_retomada": "REMOTO_ENCONTRADO",
                               "atualizado_utc": agora_iso()})
                gravar_json_atomico(caminho_estado, estado)
        if did is None and estado.get("estado") in ("RASCUNHO_CRIADO", "INCERTO_UPLOAD",
                                                     "ENVIANDO_ARQUIVOS", "ERRO_UPLOAD") and estado.get("deposito_id"):
            did = int(estado["deposito_id"])
            estado["origem_retomada"] = estado.get("origem_retomada") or "ESTADO_LOCAL"
            estado["estado"] = "RASCUNHO_CRIADO"
            gravar_json_atomico(caminho_estado, estado)

    if did is None:
        remoto = buscar_duplicado_remoto(ctx, token, payload["metadados"], payload.get("proveniencia"))
        if remoto:
            raise ErroDuplicidade(
                f"depósito remoto equivalente já existe: id={remoto.get('id')} doi={remoto.get('doi')} "
                f"titulo={str((remoto.get('metadata') or {}).get('title') or '')[:60]}")

        estado = {"schema": "TAKWARATEC_ESTADO_DEPOSITO_R1", "chave_idempotencia": chave,
                  "payload_sha256": psha, "objeto": payload["objeto"], "versao": payload["versao"],
                  "estado": "SUBMETENDO", "criado_utc": agora_iso(), "deposito_id": None, "doi": None}
        gravar_json_atomico(caminho_estado, estado)
        try:
            if nova_versao_de:
                status, criado = http_json(ctx, "POST",
                    ctx.url(ctx.base_zenodo, f"/api/deposit/depositions/{nova_versao_de}/actions/newversion"),
                    token=token, payload={})
                novo = (criado.get("links") or {}).get("newversion")
                if not novo:
                    raise ErroConexao("resposta de newversion sem links.newversion")
                did = int(novo.rstrip("/").split("/")[-1])
                _, draft = http_json(ctx, "GET", ctx.url(ctx.base_zenodo, f"/api/deposit/depositions/{did}"), token=token)
                for f in (draft.get("files") or []):
                    fid = f.get("id")
                    if fid:
                        http_json(ctx, "DELETE", ctx.url(ctx.base_zenodo, f"/api/deposit/depositions/{did}/files/{fid}"),
                                  token=token)
                estado.update({"deposito_id": did, "estado": "RASCUNHO_CRIADO", "nova_versao_de": nova_versao_de,
                               "atualizado_utc": agora_iso()})
                gravar_json_atomico(caminho_estado, estado)
            else:
                _, criado = http_json(ctx, "POST", ctx.url(ctx.base_zenodo, "/api/deposit/depositions"),
                                      token=token, payload={"metadata": payload["metadados"]})
                did = int(criado.get("id"))
                estado.update({"deposito_id": did, "estado": "RASCUNHO_CRIADO",
                               "doi_prereservado": ((criado.get("metadata") or {}).get("prereserve_doi") or {}).get("doi"),
                               "atualizado_utc": agora_iso()})
                gravar_json_atomico(caminho_estado, estado)
        except ErroHTTP as e:
            if e.status >= 500:
                estado.update({"estado": "INCERTO", "erro": f"HTTP {e.status}", "atualizado_utc": agora_iso()})
                gravar_json_atomico(caminho_estado, estado)
                raise ErroConexao(f"resposta {e.status} ao criar rascunho; estado INCERTO — use --retomar")
            estado.update({"estado": "ERRO", "erro": f"HTTP {e.status}", "atualizado_utc": agora_iso()})
            gravar_json_atomico(caminho_estado, estado)
            raise ErroValidacao(f"Zenodo recusou o rascunho: HTTP {e.status}")
        except ErroConexao:
            estado.update({"estado": "INCERTO", "erro": "falha de conexão", "atualizado_utc": agora_iso()})
            gravar_json_atomico(caminho_estado, estado)
            raise

    estado.update({"deposito_id": did})
    try:
        arquivos_enviados = _sincronizar_arquivos_rascunho(ctx, token, did, payload, estado, caminho_estado)
    except ErroConexao as e:
        estado.update({"estado": "INCERTO_UPLOAD", "erro": str(e)[:200], "atualizado_utc": agora_iso()})
        gravar_json_atomico(caminho_estado, estado)
        raise ErroConexao(f"{e}; estado INCERTO_UPLOAD — use --retomar")
    except ErroValidacao as e:
        estado.update({"estado": "ERRO_UPLOAD", "erro": str(e)[:200], "atualizado_utc": agora_iso()})
        gravar_json_atomico(caminho_estado, estado)
        raise
    saida = {"deposito_id": did, "payload_sha256": psha, "estado": estado,
             "arquivos_enviados": arquivos_enviados}
    if estado.get("origem_retomada"):
        saida["origem_retomada"] = estado["origem_retomada"]
    return saida


def _sincronizar_arquivos_rascunho(ctx: Contexto, token: str, did: int, payload: dict,
                                   estado: dict, caminho_estado: Path) -> list[dict]:
    """Garante o conjunto de arquivos do rascunho igual ao manifesto (idempotente).

    Relê o rascunho remoto ANTES de enviar: um upload cuja resposta se perdeu já pode estar
    lá; se o md5 e o tamanho remotos conferem, reutiliza em vez de reenviar. Arquivo remoto
    divergente é removido e reenviado; arquivo inesperado no rascunho é erro.
    """
    _, draft = http_json(ctx, "GET", ctx.url(ctx.base_zenodo, f"/api/deposit/depositions/{did}"), token=token)
    remotos = {(f.get("filename") or f.get("key") or f.get("name")): f for f in (draft.get("files") or [])}
    nomes_locais = {Path(a["caminho"]).name: a for a in payload["arquivos"]}
    for nome in remotos:
        if nome not in nomes_locais:
            raise ErroValidacao(f"arquivo inesperado no rascunho: {nome}")
    enviados = []
    for nome, a in nomes_locais.items():
        local = ctx.raiz / a["caminho"]
        md5_local = md5_arquivo(local)
        tam_local = local.stat().st_size
        remoto = remotos.get(nome)
        if remoto:
            md5_rem = extrair_md5(remoto.get("checksum"))
            if md5_rem == md5_local and int(remoto.get("filesize") or -1) == tam_local:
                enviados.append({"nome": nome, "sha256": a["sha256"], "md5": md5_rem,
                                 "reutilizado": True})
                continue
            fid = remoto.get("id")
            if fid:
                http_json(ctx, "DELETE", ctx.url(ctx.base_zenodo, f"/api/deposit/depositions/{did}/files/{fid}"),
                          token=token)
        try:
            _, resp = http_multipart(ctx, ctx.url(ctx.base_zenodo, f"/api/deposit/depositions/{did}/files"),
                                     token=token, caminho=local)
        except ErroHTTP as e:
            if e.status >= 500:
                raise ErroConexao(f"resposta {e.status} no upload de {nome}")
            raise ErroValidacao(f"upload recusado para {nome}: HTTP {e.status}")
        enviados.append({"nome": nome, "sha256": a["sha256"], "md5": (resp or {}).get("checksum"),
                         "reutilizado": False})
        estado.update({"estado": "ENVIANDO_ARQUIVOS", "arquivos": enviados, "atualizado_utc": agora_iso()})
        gravar_json_atomico(caminho_estado, estado)
    estado.update({"estado": "DEPOSITADO_RASCUNHO", "arquivos": enviados, "atualizado_utc": agora_iso()})
    gravar_json_atomico(caminho_estado, estado)
    return enviados


def comparar_metadados(remoto: dict, esperado: dict) -> list[str]:
    erros = []

    def norm(x):
        return re.sub(r"\s+", " ", str(x or "")).strip()

    for campo in ("title", "description", "publication_date", "upload_type", "access_right", "version"):
        if campo in esperado and norm(remoto.get(campo)) != norm(esperado.get(campo)):
            erros.append(f"metadado divergente: {campo}")
    lic_r = normalizar_licenca(remoto.get("license"))
    lic_e = normalizar_licenca(esperado.get("license"))
    if lic_r != lic_e:
        erros.append("metadado divergente: license")
    cr = [(c.get("name"), c.get("orcid")) for c in (remoto.get("creators") or []) if isinstance(c, dict)]
    ce = [(c.get("name"), c.get("orcid")) for c in (esperado.get("creators") or []) if isinstance(c, dict)]
    if cr != ce:
        erros.append("metadado divergente: creators")
    if list(remoto.get("keywords") or []) != list(esperado.get("keywords") or []):
        erros.append("metadado divergente: keywords")
    return erros


def executar_publicacao(ctx: Contexto, manifesto: dict, auth: dict, token: str, *,
                        psha: str, deposito_id: str, permitir_teste: bool = False,
                        reconciliar_apos: bool = True) -> dict:
    payload = montar_payload(manifesto)
    validar_base_escrita(ctx.base_zenodo, permitir_teste=permitir_teste)
    erros = validar_manifesto(manifesto, ctx.raiz)
    if erros:
        raise ErroValidacao("; ".join(erros))
    validar_autorizacao(auth, acao="publicar", payload=payload, psha=psha, deposito_id=deposito_id)

    try:
        _, dep = http_json(ctx, "GET", ctx.url(ctx.base_zenodo, f"/api/deposit/depositions/{deposito_id}"), token=token)
    except ErroHTTP as e:
        raise ErroValidacao(f"depósito {deposito_id} ilegível: HTTP {e.status}")
    if dep.get("state") == "done" or dep.get("submitted") is True:
        raise ErroDuplicidade(f"depósito {deposito_id} já está publicado")
    if dep.get("state") not in ("unsubmitted", None):
        raise ErroValidacao(f"depósito {deposito_id} em estado não publicável: {dep.get('state')}")
    div = comparar_metadados(dep.get("metadata") or {}, payload["metadados"])
    if div:
        raise ErroValidacao("rascunho não confere com o manifesto: " + "; ".join(div))
    arquivos_remotos = {(f.get("filename") or f.get("name") or f.get("key")): f for f in (dep.get("files") or [])}
    nomes_manifesto = {Path(a["caminho"]).name for a in payload["arquivos"]}
    for nome in arquivos_remotos:
        if nome not in nomes_manifesto:
            raise ErroValidacao(f"arquivo inesperado no rascunho: {nome}")
    for a in payload["arquivos"]:
        p = ctx.raiz / a["caminho"]
        tam = p.stat().st_size
        remoto = arquivos_remotos.get(p.name) or arquivos_remotos.get(a["caminho"])
        if not remoto:
            raise ErroValidacao(f"arquivo ausente no rascunho: {p.name}")
        if int(remoto.get("filesize") or -1) != tam:
            raise ErroValidacao(f"tamanho divergente no rascunho para {p.name}")
        md5_rem = extrair_md5(remoto.get("checksum"))
        if not md5_rem:
            raise ErroValidacao(f"rascunho sem checksum para {p.name}: conteúdo não verificável")
        if md5_rem != md5_arquivo(p):
            raise ErroValidacao(f"conteúdo divergente no rascunho para {p.name} (md5 não confere)")

    caminho_estado = ctx.estado_dir / f"publicacao_{int(deposito_id)}.json"
    gravar_json_atomico(caminho_estado, {"schema": "TAKWARATEC_ESTADO_PUBLICACAO_R1",
                                         "deposito_id": int(deposito_id), "payload_sha256": psha,
                                         "estado": "PUBLICANDO", "enviado_utc": agora_iso()})
    try:
        http_json(ctx, "POST", ctx.url(ctx.base_zenodo, f"/api/deposit/depositions/{deposito_id}/actions/publish"),
                  token=token, payload={}, timeout=90)
    except ErroHTTP as e:
        if e.status >= 500:
            gravar_json_atomico(caminho_estado, {"deposito_id": int(deposito_id), "estado": "INCERTO_PUBLICACAO",
                                                 "erro": f"HTTP {e.status}", "atualizado_utc": agora_iso()})
            raise ErroConexao(f"resposta {e.status} ao publicar; estado INCERTO — reconcilie antes de repetir")
        gravar_json_atomico(caminho_estado, {"deposito_id": int(deposito_id), "estado": "ERRO_PUBLICACAO",
                                             "erro": f"HTTP {e.status}", "atualizado_utc": agora_iso()})
        raise ErroValidacao(f"Zenodo recusou a publicação: HTTP {e.status}")
    except ErroConexao:
        gravar_json_atomico(caminho_estado, {"deposito_id": int(deposito_id), "estado": "INCERTO_PUBLICACAO",
                                             "erro": "conexão", "atualizado_utc": agora_iso()})
        raise

    rec = {"deposito_id": int(deposito_id), "publicado_utc": agora_iso(), "payload_sha256": psha}
    try:
        _, pub = http_json(ctx, "GET", ctx.url(ctx.base_zenodo, f"/api/records/{deposito_id}"), timeout=40)
        rec.update({"doi": pub.get("doi"), "conceptdoi": pub.get("conceptdoi"), "estado": "PUBLICADO"})
    except (ErroHTTP, ErroConexao):
        rec["estado"] = "PUBLICADO_SEM_LEITURA_PUBLICA"
    gravar_json_atomico(caminho_estado, dict(rec))
    if reconciliar_apos and rec.get("doi"):
        try:
            rec["reconciliacao"] = reconciliar(ctx, doi=rec["doi"], manifesto=manifesto)
        except (ErroHTTP, ErroConexao, ErroValidacao) as e:
            rec["reconciliacao"] = {"erro": str(e)[:150]}
    return rec


def reconciliar(ctx: Contexto, *, doi: str | None = None, deposito: str | None = None,
                manifesto: dict | None = None) -> dict:
    registro = {}
    rid = None
    if deposito:
        rid = int(deposito)
    elif doi:
        m = re.match(r"10\.5281/zenodo\.(\d+)$", doi, re.I)
        if m:
            rid = int(m.group(1))
    if rid is not None:
        try:
            _, registro = http_json(ctx, "GET", ctx.url(ctx.base_zenodo, f"/api/records/{rid}"), timeout=30)
            doi = doi or registro.get("doi")
        except ErroHTTP as e:
            if e.status != 404:
                raise
    if not doi:
        raise ErroValidacao("informe --doi ou --deposito com registro publicado")
    dc = None
    try:
        dc = _datacite_creadores(ctx, doi)
    except (ErroHTTP, ErroConexao) as e:
        dc = {"erro": str(e)[:120]}
    obras = {}
    for o in (ORCID_CANONICO, ORCID_HISTORICO):
        try:
            obras[o] = _orcid_works_doi(ctx.base_orcid, o)
        except (ErroHTTP, ErroConexao) as e:
            obras[o] = {"erro": str(e)[:120]}
    dc_orc = (dc or {}).get("orcid") or []
    canon_presente = doi.lower() in [x.lower() for x in (obras.get(ORCID_CANONICO) or []) if isinstance(x, str)]
    if ORCID_HISTORICO in dc_orc:
        estado = "ORCID_HISTORICO_NO_DATACITE"
    elif ORCID_CANONICO in dc_orc and canon_presente:
        estado = "ORCID_RECEBIDA"
    elif ORCID_CANONICO in dc_orc and not canon_presente:
        estado = "PENDENTE_AUTO_UPDATE"
    elif dc_orc:
        estado = "ORCID_INESPERADO_NO_DATACITE"
    else:
        estado = "SEM_ORCID_NO_CREATOR"

    verificacao_arquivos = None
    if manifesto and registro:
        esperados = {Path(a["caminho"]).name: a["sha256"] for a in (manifesto.get("arquivos") or [])}
        files_obj = registro.get("files")
        if isinstance(files_obj, dict):
            entradas = files_obj.get("entries") or {}
        elif isinstance(files_obj, list):
            entradas = {}
            for f in files_obj:
                if isinstance(f, dict):
                    nome = f.get("filename") or f.get("key") or f.get("name")
                    if nome:
                        entradas[nome] = {"checksum": f.get("checksum"),
                                          "size": f.get("size") or f.get("filesize")}
        else:
            entradas = {}
        encontrados = {}
        erros = []
        for nome, info in entradas.items():
            md5_remoto = extrair_md5((info or {}).get("checksum"))
            local = next((ctx.raiz / a["caminho"] for a in (manifesto.get("arquivos") or [])
                          if Path(a["caminho"]).name == nome), None)
            if nome not in esperados:
                erros.append(f"arquivo inesperado no registro: {nome}")
                continue
            if not local or not local.exists():
                erros.append(f"arquivo local ausente para conferência: {nome}")
                continue
            if not md5_remoto:
                erros.append(f"checksum inválido para {nome}")
                continue
            sha_local = sha256_arquivo(local)
            if sha_local != esperados.get(nome):
                erros.append(f"sha256 divergente para {nome}")
                continue
            if md5_arquivo(local) != md5_remoto:
                erros.append(f"md5 divergente para {nome}")
            else:
                encontrados[nome] = {"md5": md5_remoto, "sha256_local": sha_local}
        for nome in esperados:
            if nome not in entradas:
                erros.append(f"arquivo ausente no registro público: {nome}")
        verificacao_arquivos = {"ok": not erros, "erros": erros, "arquivos": encontrados}

    return {
        "doi": doi,
        "zenodo": {"id": registro.get("id"), "status": registro.get("status"),
                   "titulo": (registro.get("metadata") or {}).get("title"),
                   "versao": (registro.get("metadata") or {}).get("version"),
                   "conceptdoi": registro.get("conceptdoi"),
                   "data": (registro.get("metadata") or {}).get("publication_date")},
        "datacite": dc,
        "orcid": {o: {"obra_presente": (doi.lower() in [x.lower() for x in v] if isinstance(v, list) else None),
                      "n_obras": len(v) if isinstance(v, list) else None}
                  for o, v in obras.items()},
        "integracao_datacite_orcid": estado,
        "verificacao_arquivos": verificacao_arquivos,
        "gerado_utc": agora_iso(),
    }


# ----------------------------------------------------------------- CLI

def _comum() -> argparse.ArgumentParser:
    """Opções globais aceitas antes OU depois do subcomando (default suprimido no subparser)."""
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("--base-url", default=argparse.SUPPRESS, help="base do Zenodo (produção, sandbox ou stub)")
    p.add_argument("--datacite-url", default=argparse.SUPPRESS)
    p.add_argument("--orcid-url", default=argparse.SUPPRESS)
    p.add_argument("--raiz", default=argparse.SUPPRESS, help="raiz do repositório do acervo")
    p.add_argument("--recibos-dir", default=argparse.SUPPRESS)
    p.add_argument("--estado-dir", default=argparse.SUPPRESS)
    return p


def montar_parser() -> argparse.ArgumentParser:
    comum = _comum()
    ap = argparse.ArgumentParser(prog="publicacao.py", parents=[comum],
                                 description="Infraestrutura mínima de publicação científica (ORCID–Zenodo–DataCite)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("inventariar", parents=[comum], help="leitura: ORCID, Zenodo, DataCite")
    p.add_argument("--orcid", action="append", default=None)
    p.add_argument("--consulta-publica", default="Takwara")
    p.add_argument("--saida", default=None, help="nome fixo do recibo em recibos-dir")
    p.add_argument("--usar-token-leitura", action="store_true")
    p.add_argument("--servico-keychain-leitura", default=None)
    p.add_argument("--conta-keychain", default="fabiotakwara")

    p = sub.add_parser("preparar", parents=[comum], help="monta payload canônico a partir do manifesto")
    p.add_argument("--manifesto", required=True)
    p.add_argument("--saida", default=None)

    p = sub.add_parser("validar", parents=[comum], help="valida manifesto/metadados/arquivos")
    p.add_argument("--manifesto", required=True)
    p.add_argument("--verificar-remoto", action="store_true")
    p.add_argument("--servico-keychain-leitura", default=None)
    p.add_argument("--conta-keychain", default="fabiotakwara")

    p = sub.add_parser("simular", parents=[comum], help="dry-run do depósito, sem nenhuma escrita")
    p.add_argument("--manifesto", required=True)
    p.add_argument("--autorizacao", required=True)
    p.add_argument("--nova-versao-de", default=None)
    p.add_argument("--verificar-remoto", action="store_true")
    p.add_argument("--servico-keychain-leitura", default=None)
    p.add_argument("--conta-keychain", default="fabiotakwara")

    p = sub.add_parser("depositar", parents=[comum], help="cria rascunho e envia arquivos (nunca publica)")
    p.add_argument("--manifesto", required=True)
    p.add_argument("--autorizacao", required=True)
    p.add_argument("--nova-versao-de", default=None)
    p.add_argument("--retomar", action="store_true")
    p.add_argument("--servico-keychain-deposito", required=False, default=None)
    p.add_argument("--conta-keychain", default="fabiotakwara")

    p = sub.add_parser("publicar", parents=[comum], help="publica rascunho autorizado (credencial distinta)")
    p.add_argument("--manifesto", required=True)
    p.add_argument("--autorizacao", required=True)
    p.add_argument("--deposito", required=True)
    p.add_argument("--servico-keychain-publicacao", required=True)
    p.add_argument("--servico-keychain-deposito", default=None, help="se informado, precisa ser diferente do de publicação")
    p.add_argument("--conta-keychain", default="fabiotakwara")

    p = sub.add_parser("reconciliar", parents=[comum], help="verifica registro público, DataCite e ORCID")
    p.add_argument("--doi", default=None)
    p.add_argument("--deposito", default=None)
    p.add_argument("--manifesto", default=None)
    p.add_argument("--saida", default=None)

    p = sub.add_parser("integracao", parents=[comum], help="mede estado DataCite–ORCID (leitura)")
    p.add_argument("--orcid", default=ORCID_CANONICO)
    p.add_argument("--orcid-historico", default=ORCID_HISTORICO)
    p.add_argument("--saida", default=None)
    p.add_argument("--usar-token-leitura", action="store_true")
    p.add_argument("--servico-keychain-leitura", default=None)
    p.add_argument("--conta-keychain", default="fabiotakwara")
    return ap


def fazer_contexto(args) -> Contexto:
    return Contexto(base_zenodo=args.base_url, base_datacite=args.datacite_url,
                    base_orcid=args.orcid_url, raiz=args.raiz,
                    recibos_dir=args.recibos_dir, estado_dir=args.estado_dir)


def main(argv: list[str] | None = None) -> int:
    args = montar_parser().parse_args(argv)
    defaults = {"base_url": ZENODO_PROD, "datacite_url": DATACITE_PROD, "orcid_url": ORCID_PROD,
                "raiz": str(Path(__file__).resolve().parents[2]), "recibos_dir": None, "estado_dir": None}
    for k, v in defaults.items():
        if not hasattr(args, k):
            setattr(args, k, v)
    ctx = fazer_contexto(args)
    try:
        if args.cmd == "inventariar":
            orcids = args.orcid or [ORCID_CANONICO, ORCID_HISTORICO]
            token = None
            if args.usar_token_leitura or args.servico_keychain_leitura:
                token = resolver_token("leitura", args.servico_keychain_leitura, args.conta_keychain,
                                       base_url=ctx.base_zenodo)
            res = inventariar(ctx, token=token, orcids=orcids, consulta_publica=args.consulta_publica)
            caminho = gravar_recibo(ctx, "INVENTARIO_ORCID_ZENODO", "ORCID-ZENODO-R1", res,
                                    nome_fixo=args.saida)
            print(json.dumps({"ok": True, "recibo": str(caminho),
                              "resumo": {k: res[k] for k in ("zenodo", "datacite", "integracao_datacite_orcid")}},
                             ensure_ascii=False, indent=1))
            return 0
        if args.cmd == "preparar":
            m = carregar_manifesto(args.manifesto)
            payload = montar_payload(m)
            psha = payload_sha256(payload)
            saida = Path(args.saida) if args.saida else None
            if saida:
                gravar_json_atomico(saida, {"payload": payload, "payload_sha256": psha})
            print(json.dumps({"ok": True, "payload_sha256": psha, "saida": str(saida) if saida else None},
                             ensure_ascii=False, indent=1))
            return 0
        if args.cmd == "validar":
            m = carregar_manifesto(args.manifesto)
            erros = validar_manifesto(m, ctx.raiz)
            if args.verificar_remoto and not erros:
                token = resolver_token("leitura", args.servico_keychain_leitura, args.conta_keychain,
                                       base_url=ctx.base_zenodo)
                dup = buscar_duplicado_remoto(ctx, token, m.get("metadados") or {}, m.get("proveniencia"))
                if dup:
                    erros.append(f"depósito remoto equivalente já existe: id={dup.get('id')} doi={dup.get('doi')}")
            res = {"ok": not erros, "erros": erros, "payload_sha256": payload_sha256(montar_payload(m))}
            print(json.dumps(res, ensure_ascii=False, indent=1))
            return 0 if not erros else 2
        if args.cmd == "simular":
            m = carregar_manifesto(args.manifesto)
            erros = validar_manifesto(m, ctx.raiz)
            if erros:
                raise ErroValidacao("; ".join(erros))
            payload = montar_payload(m)
            psha = payload_sha256(payload)
            auth = carregar_autorizacao(args.autorizacao)
            validar_autorizacao(auth, acao="depositar", payload=payload, psha=psha)
            plano = planejar_chamadas(ctx, payload, nova_versao_de=args.nova_versao_de)
            if args.verificar_remoto:
                token = resolver_token("leitura", args.servico_keychain_leitura, args.conta_keychain,
                                       base_url=ctx.base_zenodo)
                dup = buscar_duplicado_remoto(ctx, token, m.get("metadados") or {}, m.get("proveniencia"))
                plano["duplicado_remoto"] = None if not dup else {"id": dup.get("id"), "doi": dup.get("doi")}
                if dup:
                    raise ErroDuplicidade(f"depósito remoto equivalente já existe: id={dup.get('id')}")
            plano["modo"] = "SIMULACAO_SEM_ESCRITA"
            plano["recibo"] = None
            print(json.dumps(plano, ensure_ascii=False, indent=1))
            return 0
        if args.cmd == "depositar":
            m = carregar_manifesto(args.manifesto)
            payload = montar_payload(m)
            psha = payload_sha256(payload)
            auth = carregar_autorizacao(args.autorizacao)
            validar_autorizacao(auth, acao="depositar", payload=payload, psha=psha)
            token = resolver_token("deposito", args.servico_keychain_deposito, args.conta_keychain,
                                   base_url=ctx.base_zenodo)
            res = executar_deposito(ctx, m, auth, token, psha=psha,
                                    nova_versao_de=args.nova_versao_de, retomar=args.retomar)
            caminho = gravar_recibo(ctx, "DEPOSITO_RASCUNHO", payload["objeto"], res)
            res["recibo"] = str(caminho)
            print(json.dumps(res, ensure_ascii=False, indent=1))
            return 0
        if args.cmd == "publicar":
            m = carregar_manifesto(args.manifesto)
            payload = montar_payload(m)
            psha = payload_sha256(payload)
            auth = carregar_autorizacao(args.autorizacao)
            validar_autorizacao(auth, acao="publicar", payload=payload, psha=psha, deposito_id=args.deposito)
            if args.servico_keychain_deposito and args.servico_keychain_deposito == args.servico_keychain_publicacao:
                raise ErroCredencial("separação de credenciais violada: serviço de publicação igual ao de depósito")
            if not args.servico_keychain_publicacao:
                raise ErroCredencial("publicar exige serviço próprio de Keychain (--servico-keychain-publicacao)")
            token = resolver_token("publicacao", args.servico_keychain_publicacao, args.conta_keychain,
                                   base_url=ctx.base_zenodo)
            res = executar_publicacao(ctx, m, auth, token, psha=psha, deposito_id=args.deposito)
            caminho = gravar_recibo(ctx, "PUBLICACAO", payload["objeto"], res)
            res["recibo"] = str(caminho)
            print(json.dumps(res, ensure_ascii=False, indent=1))
            return 0
        if args.cmd == "reconciliar":
            m = carregar_manifesto(args.manifesto) if args.manifesto else None
            res = reconciliar(ctx, doi=args.doi, deposito=args.deposito, manifesto=m)
            caminho = gravar_recibo(ctx, "RECONCILIACAO", res.get("doi") or args.deposito, res,
                                    nome_fixo=args.saida)
            res["recibo"] = str(caminho)
            print(json.dumps(res, ensure_ascii=False, indent=1))
            return 0
        if args.cmd == "integracao":
            orcids = [args.orcid, args.orcid_historico]
            token = None
            if args.usar_token_leitura or args.servico_keychain_leitura:
                token = resolver_token("leitura", args.servico_keychain_leitura, args.conta_keychain,
                                       base_url=ctx.base_zenodo)
            res = inventariar(ctx, token=token, orcids=orcids)
            res = {"gerado_utc": res["gerado_utc"], "orcids": res["orcids"],
                   "integracao_datacite_orcid": res["integracao_datacite_orcid"],
                   "zenodo": res["zenodo"], "datacite": res["datacite"]}
            caminho = gravar_recibo(ctx, "INTEGRACAO_DATACITE_ORCID", args.orcid, res,
                                    nome_fixo=args.saida)
            res["recibo"] = str(caminho)
            print(json.dumps(res, ensure_ascii=False, indent=1))
            return 0
        raise ErroValidacao(f"subcomando desconhecido: {args.cmd}")
    except ErroHTTP as e:
        print(json.dumps({"ok": False, "erro": "HTTP", "status": e.status,
                          "detalhe": e.corpo[:300]}, ensure_ascii=False))
        return 3
    except ErroPublicacao as e:
        print(json.dumps({"ok": False, "tipo": type(e).__name__, "codigo": e.codigo,
                          "erro": str(e)}, ensure_ascii=False))
        return e.codigo


if __name__ == "__main__":
    sys.exit(main())
