package br.com.sabordafruta.pdv.domain

enum class Categoria(val rotulo: String) {
    PICOLE("Picolés"),
    BOLO("Bolos e doces"),
    BEBIDA("Bebidas"),
}

data class Produto(
    val id: String,
    val nome: String,
    val categoria: Categoria,
    val precoCentavos: Long,
)

/** Produtos por unidade no carrinho: id do produto -> quantidade. Imutável. */
data class Carrinho(val quantidades: Map<String, Int> = emptyMap()) {

    val totalItens: Int get() = quantidades.values.sum()

    fun quantidade(produtoId: String): Int = quantidades[produtoId] ?: 0

    fun adicionar(produtoId: String): Carrinho =
        Carrinho(quantidades + (produtoId to quantidade(produtoId) + 1))

    fun remover(produtoId: String): Carrinho {
        val nova = quantidade(produtoId) - 1
        return Carrinho(
            if (nova <= 0) quantidades - produtoId else quantidades + (produtoId to nova),
        )
    }

    fun totalCentavos(catalogo: List<Produto>): Long {
        val precos = catalogo.associate { it.id to it.precoCentavos }
        return quantidades.entries.sumOf { (id, qtd) -> precos.getValue(id) * qtd }
    }
}
