package br.com.sabordafruta.pdv.domain

/**
 * Dinheiro sempre em CENTAVOS INTEIROS (Long). Porta de backend/app/money.py.
 */
object Dinheiro {

    /** Divide em partes iguais; os centavos que sobram vão um a um para os primeiros. */
    fun dividirIgual(totalCentavos: Long, pessoas: Int): List<Long> {
        require(pessoas >= 1) { "pessoas deve ser >= 1" }
        require(totalCentavos >= 0) { "total não pode ser negativo" }
        val base = totalCentavos / pessoas
        val sobra = totalCentavos % pessoas
        return List(pessoas) { base + if (it < sobra) 1 else 0 }
    }

    fun troco(recebidoCentavos: Long, devidoCentavos: Long): Long {
        require(recebidoCentavos >= devidoCentavos) { "valor recebido menor que o valor a pagar" }
        return recebidoCentavos - devidoCentavos
    }

    /** 12345 -> "R$ 123,45" */
    fun formatar(centavos: Long): String {
        val sinal = if (centavos < 0) "-" else ""
        val absoluto = kotlin.math.abs(centavos)
        val reais = (absoluto / 100).toString().reversed().chunked(3).joinToString(".").reversed()
        val cent = (absoluto % 100).toString().padStart(2, '0')
        return "${sinal}R$ $reais,$cent"
    }
}
