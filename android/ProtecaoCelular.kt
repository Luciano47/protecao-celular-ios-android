// Proteção Celular — Android (Kotlin, para abrir no Android Studio)
// Mesma regra do núcleo testado: risco >= 5 bloqueia e alerta.
object ProtecaoCelular {
    private val sensiveis = mapOf(
        "sms" to 3, "acessibilidade" to 3, "instalar_apps" to 3,
        "contatos" to 2, "microfone" to 2, "camera" to 2,
        "localizacao" to 2, "arquivos" to 2,
        "notificacoes" to 1, "bluetooth" to 1
    )

    data class Resultado(val risco: Int, val bloquear: Boolean)

    fun verificar(permissoes: List<String>): Resultado {
        val risco = permissoes.map { it.trim().lowercase() }
            .distinct().sumOf { sensiveis[it] ?: 0 }
        return Resultado(risco, risco >= 5)
    }
}
