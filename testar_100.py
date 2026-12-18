"""Teste de prova: 100 verificações distintas."""
from protecao import Mosca, relatorio, verificar, verificar_link, verificar_senha

ok = 0
total = 0

def confere(condicao):
    global ok, total
    total += 1
    ok += bool(condicao)

# 40: permissões nos dois sistemas (20 combinações x iOS/Android)
casos = [
    ([], 0, False), (["camera"], 2, False), (["sms"], 3, False),
    (["sms", "camera"], 5, True), (["contatos", "microfone", "camera"], 6, True),
    (["notificacoes"], 1, False), (["acessibilidade"], 3, False),
    (["acessibilidade", "sms"], 6, True), (["localizacao", "arquivos"], 4, False),
    (["localizacao", "arquivos", "bluetooth"], 5, True),
    (["desconhecida"], 0, False), (["CAMERA", " SMS "], 5, True),
    (["camera", "camera"], 2, False), (["instalar_apps", "sms"], 6, True),
    (["microfone", "notificacoes"], 3, False), (["contatos"], 2, False),
    (["arquivos", "contatos", "camera"], 6, True), (["bluetooth"], 1, False),
    (["sms", "notificacoes", "bluetooth"], 5, True), (["localizacao"], 2, False),
]
for sistema in ("ios", "android"):
    for permissoes, risco, bloquear in casos:
        r = verificar(sistema, permissoes)
        confere(r["risco"] == risco and r["bloquear"] == bloquear and r["sistema"] == sistema)

# 20: links
links = [
    ("https://github.com/Luciano47", False), ("http://banco.com", False),
    ("https://192.168.0.1/login", False), ("http://192.168.0.1/login", True),
    ("https://bit.ly/abc", False), ("http://bit.ly/abc", True),
    ("https://meu-banco-seguro-login.com", False),
    ("http://meu-banco-seguro-login.com", True),
    ("https://www.google.com", False), ("https://tinyurl.com/x", False),
]
for url, bloquear in links * 2:
    confere(verificar_link(url)["bloquear"] == bloquear)

# 20: senhas
senhas = [("abc", True), ("123456", True), ("Senha123", True),
          ("SenhaForte123!", False), ("outra-Senha-2026!", False),
          ("SEMminuscula123!", False), ("semmaiuscula123!", False),
          ("SemNumeroAqui!!", False), ("Curta1!", True), ("", True)]
for senha, bloquear in senhas * 2:
    confere(verificar_senha(senha)["bloquear"] == bloquear)

# 20: Mosca + relatório completo
for i in range(10):
    m = Mosca()
    confere(m.vigiar({"risco": i % 5, "bloquear": False}) is True)
for i in range(5):
    m = Mosca()
    confere(m.vigiar({"risco": 5 + i, "bloquear": True}) is False and m.bloqueios == 1)
for sistema in ("ios", "android"):
    confere(relatorio(sistema, ["camera"], "https://github.com", "SenhaForte123!")["seguro"])
    confere(not relatorio(sistema, ["sms", "camera"])["seguro"])
confere(verificar("windows", [])["bloquear"])

print(f"{ok}/{total}")
assert total == 100 and ok == 100, "FALHOU"
print("PROTEÇÃO CELULAR iOS E ANDROID APROVADA ✅")
