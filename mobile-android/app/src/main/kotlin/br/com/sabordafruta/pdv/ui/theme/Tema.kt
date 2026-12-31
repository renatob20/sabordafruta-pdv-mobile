package br.com.sabordafruta.pdv.ui.theme

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color

/** Cores do protótipo (prototype/index.html). */
private val Cores = lightColorScheme(
    primary = Color(0xFF4A1D54),
    onPrimary = Color.White,
    primaryContainer = Color(0xFFFDD6FF),
    onPrimaryContainer = Color(0xFF32043E),
    secondary = Color(0xFFA4355E),
    onSecondary = Color.White,
    secondaryContainer = Color(0xFFFFD9E1),
    onSecondaryContainer = Color(0xFF3F001B),
    tertiary = Color(0xFF3C6A00),
    onTertiary = Color.White,
    tertiaryContainer = Color(0xFFD1FFA0),
    onTertiaryContainer = Color(0xFF0E2000),
    background = Color(0xFFFFF7FA),
    onBackground = Color(0xFF1E1A1E),
    surface = Color(0xFFFFF7FA),
    onSurface = Color(0xFF1E1A1E),
    surfaceContainerLowest = Color.White,
    surfaceContainerLow = Color(0xFFFBF1F7),
    surfaceContainer = Color(0xFFF5EBF1),
    surfaceContainerHigh = Color(0xFFEFE6EB),
    surfaceContainerHighest = Color(0xFFE9E0E6),
)

@Composable
fun TemaSaborDaFruta(conteudo: @Composable () -> Unit) {
    MaterialTheme(colorScheme = Cores, content = conteudo)
}
