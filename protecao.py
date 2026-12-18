"""Proteção Celular iOS e Android — núcleo testável.

Avalia permissões sensíveis, links suspeitos e senhas fracas.
Não é antivírus: iOS e Android isolam os apps, então nenhum app comum
varre ou bloqueia outro app por dentro. Ele orienta e alerta o dono.
"""
import hashlib
import re
from urllib.parse import urlparse

SENSIVEIS = {
    "sms": 3, "acessibilidade": 3, "instalar_apps": 3,
    "contatos": 2, "microfone": 2, "camera": 2, "localizacao": 2,
    "arquivos": 2, "notificacoes": 1, "bluetooth": 1,
}
SISTEMAS = {"ios", "android"}


class Mosca:
    """Mosca de Segurança: vigia em silêncio e bloqueia anomalia."""

    def __init__(self):
        self._assinatura = hashlib.sha256(b"mosca-protecao-celular").hexdigest()
        self.bloqueios = 0

    def vigiar(self, evento):
        if hashlib.sha256(b"mosca-protecao-celular").hexdigest() != self._assinatura:
            self.bloqueios += 1
            return False
        if evento.get("risco", 0) >= 5 or evento.get("bloquear"):
            self.bloqueios += 1
            return False
        return True


def verificar(sistema, permissoes):
    sistema = str(sistema).strip().lower()
    if sistema not in SISTEMAS:
        return {"sistema": sistema, "risco": 0, "bloquear": True,
                "motivo": "sistema desconhecido", "sensíveis": []}
    achadas = sorted(set(p.strip().lower() for p in permissoes) & set(SENSIVEIS))
    risco = sum(SENSIVEIS[p] for p in achadas)
    bloquear = risco >= 5
    return {"sistema": sistema, "risco": risco, "bloquear": bloquear,
            "motivo": "permissões sensíveis demais" if bloquear else "risco aceitável",
            "sensíveis": achadas}


def verificar_link(url):
    """Alerta para link de phishing: IP puro, @ escondido, http, encurtador."""
    u = urlparse(url if "://" in url else "https://" + url)
    host = (u.hostname or "").lower()
    alertas = []
    if u.scheme != "https":
        alertas.append("sem https")
    if re.fullmatch(r"\d+\.\d+\.\d+\.\d+", host):
        alertas.append("endereço IP puro")
    if "@" in url.split("/")[2] if len(url.split("/")) > 2 else False:
        alertas.append("@ escondendo o destino")
    if host in {"bit.ly", "tinyurl.com", "t.co", "goo.gl"}:
        alertas.append("link encurtado")
    if host.count("-") >= 3:
        alertas.append("domínio com hífens demais")
    return {"url": url, "alertas": alertas, "bloquear": len(alertas) >= 2}


def verificar_senha(senha):
    pontos = sum([
        len(senha) >= 12,
        any(c.isupper() for c in senha),
        any(c.islower() for c in senha),
        any(c.isdigit() for c in senha),
        any(not c.isalnum() for c in senha),
    ])
    return {"forca": pontos, "bloquear": pontos < 4 or len(senha) < 8}


def relatorio(sistema, permissoes, url="", senha=""):
    mosca = Mosca()
    app = verificar(sistema, permissoes)
    link = verificar_link(url) if url else {"alertas": [], "bloquear": False}
    sen = verificar_senha(senha) if senha else {"forca": 5, "bloquear": False}
    seguro = mosca.vigiar(app) and not link["bloquear"] and not sen["bloquear"]
    return {"app": app, "link": link, "senha": sen, "seguro": seguro,
            "mosca_bloqueios": mosca.bloqueios}
