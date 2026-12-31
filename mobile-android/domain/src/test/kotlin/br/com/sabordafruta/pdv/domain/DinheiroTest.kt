package br.com.sabordafruta.pdv.domain

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/** Mesmos casos de backend/tests/test_money.py. */
class DinheiroTest {

    @Test
    fun divisaoDoExemploDoPrototipo() {
        assertEquals(listOf(1638L, 1637L), Dinheiro.dividirIgual(3275, 2))
    }

    @Test
    fun divisaoComDizima() {
        assertEquals(listOf(334L, 333L, 333L), Dinheiro.dividirIgual(1000, 3))
    }

    @Test
    fun somaDasPartesSempreFecha() {
        for (total in listOf(1L, 99L, 1000L, 3275L, 12345L, 99999L)) {
            for (pessoas in 1..6) {
                val partes = Dinheiro.dividirIgual(total, pessoas)
                assertEquals(pessoas, partes.size)
                assertEquals(total, partes.sum())
                assertTrue(partes.max() - partes.min() <= 1)
            }
        }
    }

    @Test
    fun trocoDoExemplo() {
        assertEquals(125L, Dinheiro.troco(2000, 1875))
    }

    @Test(expected = IllegalArgumentException::class)
    fun trocoRecebidoMenorQueDevido() {
        Dinheiro.troco(1000, 1875)
    }

    @Test
    fun formatar() {
        assertEquals("R$ 1,25", Dinheiro.formatar(125))
        assertEquals("R$ 12.345,67", Dinheiro.formatar(1234567))
        assertEquals("R$ 0,05", Dinheiro.formatar(5))
    }
}
