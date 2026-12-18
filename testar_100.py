from protecao import verificar
ok=sum(verificar(s,["sms","camera"])["bloquear"] for s in ["ios","android"]*50)
print(f"{ok}/100")
