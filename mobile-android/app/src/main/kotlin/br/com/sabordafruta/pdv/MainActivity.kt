package br.com.sabordafruta.pdv

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import br.com.sabordafruta.pdv.ui.theme.TemaSaborDaFruta
import br.com.sabordafruta.pdv.ui.venda.TelaVenda

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            TemaSaborDaFruta {
                TelaVenda()
            }
        }
    }
}
