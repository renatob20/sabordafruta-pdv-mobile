# App Android

Início do app: **tela de venda** (self-service, categorias, grade de produtos e barra do carrinho) e as
primeiras regras no módulo `domain`. Catálogo fictício, sem fotos e sem banco local; self-service,
"Ver itens" e "Fechar venda" ainda só avisam que são a próxima etapa.

Para rodar: abra a pasta `mobile-android/` no Android Studio, ou `./gradlew :domain:test :app:assembleDebug`
(JDK 17 e Android SDK 35). O GitHub Actions (`android.yml`) gera o APK de teste.

Escolhas sugeridas; o desenvolvedor mobile pode ajustar.
As regras estão em `docs/06-regras-de-negocio.md`.

## Stack sugerida

- Kotlin + Jetpack Compose (celular; tablet fica para depois)
- Room (banco local: vendas, turnos, catálogo e fila de envio)
- WorkManager (envio automático ao computador e backup, com nova tentativa)
- Retrofit ou Ktor (envio em lote ao servidor da loja)
- Google Sign-In + Drive API, escopo `drive.file` (backup no Google Drive)
- Android 8+ (confirmar com o celular da loja)
- Câmera (CameraX + ML Kit): **fora da v1**, mas deixar a tela de self-service pronta para receber o valor
  por câmera depois

## Módulos sugeridos

```
app/
├── domain/        # regras de dinheiro, desconto, peso estimado, turno (Kotlin puro, com testes)
├── data/          # Room, catálogo, fila de envio, backup no Drive
└── ui/
    ├── venda/       # grade de fotos, self-service, carrinho
    ├── pagamento/   # dinheiro/troco, divisão, falta pagar, desconto
    ├── historico/   # vendas do turno, desfazer, cancelar
    ├── turno/       # abrir, fechar, resumo para WhatsApp
    └── envio/       # "Enviar vendas", estado do backup
```

## Primeiras tarefas (nesta ordem)

1. Projeto base e módulo `domain` com as regras de `backend/app/money.py` portadas para Kotlin
   (`Long` em centavos) e os mesmos casos de teste: divisão (R$ 32,75 em 2 = 16,38 + 16,37), troco,
   desconto em % arredondado ao centavo.
2. Catálogo local, grade de fotos, **self-service** (teclado em centavos + aviso de peso estranho) e carrinho.
3. Pagamento: dividido, troco, desconto.
4. Gravar a venda, **desfazer** em 10 s, histórico e cancelamento.
5. Turno, fechamento do dia, resumo para WhatsApp e backup no Drive.
6. Botão **Enviar vendas** e envio automático, quando o backend (M6) estiver pronto
   (`docs/04-api.md`).

## Regras que o app precisa respeitar

- Dinheiro em centavos inteiros (`Long`), nunca `Double`.
- O valor da balança digitado é o valor cobrado; o app só avisa se o peso estimado for estranho.
- O app registra Pix e cartão; não confirma pagamento.
- Gerar o `uuid` da venda, do cancelamento e do turno na hora em que nascem.
- Nada que o operador fez durante o dia pode depender do computador estar ligado.
