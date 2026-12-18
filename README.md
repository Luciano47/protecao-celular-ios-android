# Proteção Celular iOS e Android 📱

Segurança para celular nos dois sistemas: avalia permissões sensíveis de
apps (SMS, acessibilidade, câmera, microfone, contatos, localização),
alerta para link de phishing e senha fraca, com a **Mosca de Segurança**
vigiando em silêncio e bloqueando anomalia.

- `protecao.py` — núcleo testado, `testar_100.py` prova **100/100**
- `android/ProtecaoCelular.kt` — mesma regra em Kotlin (Android Studio)
- `ios/ProtecaoCelular.swift` — mesma regra em Swift (Xcode)

## Limite real, sem promessa falsa
iOS e Android isolam os apps: nenhum app comum varre ou bloqueia outro
app por dentro, como um antivírus de computador. O caminho de mercado é
um app que **orienta e alerta o dono**: mostra permissões perigosas,
confere link antes de abrir e ensina a fechar as portas no aparelho
(Android: Configurações > Apps > Permissões; iOS: Ajustes > Privacidade).

## Para implantar nas lojas
1. Conta de desenvolvedor: Google Play Console e Apple Developer.
2. Assinatura do app e revisão de cada loja antes de publicar.
3. Política de privacidade pública (as lojas exigem).

## Aberto para estudantes e universidades 🎓
Estude, use em aula e melhore. Licença MIT.
