def verificar(sistema,permissoes):
 mau={"sms","contatos","microfone","camera","localizacao"}&set(permissoes)
 return {"sistema":sistema,"risco":len(mau),"bloquear":len(mau)>=2}
