package br.com.sabordafruta.pdv.domain

import org.junit.Assert.assertEquals
import org.junit.Test

class CarrinhoTest {
    private val catalogo = listOf(
        Produto("a", "Picolé A", Categoria.PICOLE, 950),
        Produto("b", "Bolo B", Categoria.BOLO, 1500),
    )

    @Test
    fun somaQuantidadeVezesPreco() {
        val carrinho = Carrinho().adicionar("a").adicionar("a").adicionar("b")
        assertEquals(3, carrinho.totalItens)
        assertEquals(3400L, carrinho.totalCentavos(catalogo))
    }

    @Test
    fun removerAteZeroTiraDoCarrinho() {
        val carrinho = Carrinho().adicionar("a").remover("a").remover("a")
        assertEquals(Carrinho(), carrinho)
    }
}
