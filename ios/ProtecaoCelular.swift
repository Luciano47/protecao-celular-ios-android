// Proteção Celular — iOS (Swift, para abrir no Xcode)
// Mesma regra do núcleo testado: risco >= 5 bloqueia e alerta.
struct ProtecaoCelular {
    static let sensiveis: [String: Int] = [
        "sms": 3, "acessibilidade": 3, "instalar_apps": 3,
        "contatos": 2, "microfone": 2, "camera": 2,
        "localizacao": 2, "arquivos": 2,
        "notificacoes": 1, "bluetooth": 1
    ]

    struct Resultado { let risco: Int; let bloquear: Bool }

    static func verificar(_ permissoes: [String]) -> Resultado {
        let risco = Set(permissoes.map { $0.trimmingCharacters(in: .whitespaces).lowercased() })
            .reduce(0) { $0 + (sensiveis[$1] ?? 0) }
        return Resultado(risco: risco, bloquear: risco >= 5)
    }
}
