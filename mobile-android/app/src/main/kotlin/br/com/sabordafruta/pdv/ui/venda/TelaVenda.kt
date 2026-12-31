package br.com.sabordafruta.pdv.ui.venda

import androidx.compose.foundation.background
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ShoppingCart
import androidx.compose.material3.Badge
import androidx.compose.material3.BadgedBox
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.FilterChip
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import br.com.sabordafruta.pdv.domain.Carrinho
import br.com.sabordafruta.pdv.domain.Categoria
import br.com.sabordafruta.pdv.domain.Dinheiro
import br.com.sabordafruta.pdv.domain.Produto
import br.com.sabordafruta.pdv.ui.theme.TemaSaborDaFruta
import kotlinx.coroutines.launch

@Composable
fun TelaVenda(catalogo: List<Produto> = catalogoDemonstracao) {
    // HashMap é Serializable: o carrinho sobrevive a rotação e à recriação da tela.
    var quantidades by rememberSaveable { mutableStateOf(HashMap<String, Int>()) }
    var categoria by rememberSaveable { mutableStateOf<Categoria?>(null) }
    val carrinho = Carrinho(quantidades)
    fun atualizar(novo: Carrinho) {
        quantidades = HashMap(novo.quantidades)
    }

    val avisos = remember { SnackbarHostState() }
    val escopo = rememberCoroutineScope()
    fun emBreve(oQue: String) {
        escopo.launch {
            avisos.currentSnackbarData?.dismiss()
            avisos.showSnackbar("$oQue: próxima etapa")
        }
    }

    Scaffold(
        topBar = { Cabecalho() },
        bottomBar = {
            BarraCarrinho(
                itens = carrinho.totalItens,
                totalCentavos = carrinho.totalCentavos(catalogo),
                aoVerItens = { emBreve("Itens do carrinho") },
                aoFechar = { emBreve("Pagamento") },
            )
        },
        snackbarHost = { SnackbarHost(avisos) },
    ) { margens ->
        Column(Modifier.padding(margens).fillMaxSize()) {
            Button(
                onClick = { emBreve("Valor da balança") },
                shape = MaterialTheme.shapes.medium,
                colors = ButtonDefaults.buttonColors(
                    containerColor = MaterialTheme.colorScheme.tertiary,
                ),
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 16.dp, vertical = 8.dp)
                    .heightIn(min = 72.dp),
            ) {
                Column(horizontalAlignment = Alignment.CenterHorizontally) {
                    Text("Self-service", style = MaterialTheme.typography.titleLarge)
                    Text("Sorvete / Açaí · por peso", style = MaterialTheme.typography.bodyMedium)
                }
            }
            FiltroCategorias(selecionada = categoria, aoSelecionar = { categoria = it })
            LazyVerticalGrid(
                columns = GridCells.Adaptive(minSize = 150.dp),
                contentPadding = PaddingValues(16.dp),
                horizontalArrangement = Arrangement.spacedBy(12.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp),
                modifier = Modifier.weight(1f),
            ) {
                val visiveis = catalogo.filter { categoria == null || it.categoria == categoria }
                items(visiveis, key = { it.id }) { produto ->
                    CartaoProduto(
                        produto = produto,
                        quantidade = carrinho.quantidade(produto.id),
                        aoAdicionar = { atualizar(carrinho.adicionar(produto.id)) },
                        aoRemover = { atualizar(carrinho.remover(produto.id)) },
                    )
                }
            }
        }
    }
}

@Composable
private fun Cabecalho() {
    Column(
        Modifier
            .fillMaxWidth()
            .background(MaterialTheme.colorScheme.surface)
            .statusBarsPadding()
            .padding(horizontal = 16.dp, vertical = 8.dp),
    ) {
        Text(
            "Sabor da Fruta",
            style = MaterialTheme.typography.headlineSmall,
            fontWeight = FontWeight.Bold,
            color = MaterialTheme.colorScheme.primary,
        )
        Text("PDV Balcão • Açaiteria", style = MaterialTheme.typography.labelMedium)
    }
}

@Composable
private fun FiltroCategorias(selecionada: Categoria?, aoSelecionar: (Categoria?) -> Unit) {
    Row(
        horizontalArrangement = Arrangement.spacedBy(8.dp),
        modifier = Modifier.horizontalScroll(rememberScrollState()).padding(horizontal = 16.dp),
    ) {
        (listOf<Categoria?>(null) + Categoria.entries).forEach { opcao ->
            FilterChip(
                selected = opcao == selecionada,
                onClick = { aoSelecionar(opcao) },
                label = { Text(opcao?.rotulo ?: "Todos") },
                modifier = Modifier.heightIn(min = 44.dp),
            )
        }
    }
}

@Composable
private fun CartaoProduto(
    produto: Produto,
    quantidade: Int,
    aoAdicionar: () -> Unit,
    aoRemover: () -> Unit,
) {
    Card(
        onClick = aoAdicionar,
        colors = CardDefaults.cardColors(
            containerColor = MaterialTheme.colorScheme.surfaceContainerLowest,
        ),
        elevation = CardDefaults.cardElevation(defaultElevation = 1.dp),
    ) {
        // Espaço da foto real do produto (ainda não temos as fotos).
        Box(
            contentAlignment = Alignment.Center,
            modifier = Modifier
                .fillMaxWidth()
                .height(112.dp)
                .background(MaterialTheme.colorScheme.secondaryContainer),
        ) {
            Text(
                produto.nome.take(1),
                style = MaterialTheme.typography.displayMedium,
                color = MaterialTheme.colorScheme.onSecondaryContainer,
            )
            if (quantidade > 0) {
                Badge(
                    containerColor = MaterialTheme.colorScheme.primary,
                    modifier = Modifier.align(Alignment.TopEnd).padding(8.dp),
                ) {
                    Text("${quantidade}x", style = MaterialTheme.typography.labelLarge)
                }
            }
        }
        Column(Modifier.padding(12.dp)) {
            Text(
                produto.nome,
                style = MaterialTheme.typography.titleSmall,
                minLines = 2,
                maxLines = 2,
                overflow = TextOverflow.Ellipsis,
            )
            Row(
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier.fillMaxWidth().heightIn(min = 48.dp),
            ) {
                Text(
                    Dinheiro.formatar(produto.precoCentavos),
                    style = MaterialTheme.typography.titleMedium,
                    fontFamily = FontFamily.Monospace,
                    color = MaterialTheme.colorScheme.primary,
                    modifier = Modifier.weight(1f),
                )
                if (quantidade > 0) {
                    FilledTonalButton(
                        onClick = aoRemover,
                        contentPadding = PaddingValues(0.dp),
                        modifier = Modifier
                            .size(48.dp)
                            .semantics { contentDescription = "Tirar um ${produto.nome}" },
                    ) {
                        Text("−", style = MaterialTheme.typography.titleLarge)
                    }
                }
            }
        }
    }
}

@Composable
private fun BarraCarrinho(
    itens: Int,
    totalCentavos: Long,
    aoVerItens: () -> Unit,
    aoFechar: () -> Unit,
) {
    Surface(color = MaterialTheme.colorScheme.surfaceContainerLowest, shadowElevation = 8.dp) {
        Column(Modifier.fillMaxWidth().navigationBarsPadding().padding(16.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                BadgedBox(badge = { if (itens > 0) Badge { Text("$itens") } }) {
                    Icon(Icons.Filled.ShoppingCart, contentDescription = null)
                }
                Spacer(Modifier.size(16.dp))
                Text(
                    when (itens) {
                        0 -> "Carrinho vazio"
                        1 -> "1 item"
                        else -> "$itens itens"
                    },
                    modifier = Modifier.weight(1f),
                )
                Text(
                    Dinheiro.formatar(totalCentavos),
                    style = MaterialTheme.typography.headlineSmall,
                    fontFamily = FontFamily.Monospace,
                    fontWeight = FontWeight.Bold,
                    color = MaterialTheme.colorScheme.primary,
                )
            }
            Spacer(Modifier.height(12.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                FilledTonalButton(
                    onClick = aoVerItens,
                    enabled = itens > 0,
                    modifier = Modifier.heightIn(min = 52.dp),
                ) { Text("Ver itens") }
                Button(
                    onClick = aoFechar,
                    enabled = itens > 0,
                    modifier = Modifier.weight(1f).heightIn(min = 52.dp),
                ) { Text("Fechar venda") }
            }
        }
    }
}

@Preview(widthDp = 360, heightDp = 740)
@Composable
private fun PreviaTelaVenda() {
    TemaSaborDaFruta { TelaVenda() }
}
