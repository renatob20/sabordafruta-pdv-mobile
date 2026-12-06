# App Android

Ainda sem código. Estrutura e escolhas sugeridas para o início; o desenvolvedor mobile pode ajustar.

## Stack sugerida

- Kotlin + Jetpack Compose
- CameraX + ML Kit (leitura de código de barras e OCR do visor)
- Room (banco local e fila de vendas pendentes)
- Retrofit/Ktor + WorkManager (envio ao servidor da loja, com nova tentativa)
- Android 8+ (confirmar com os celulares da loja)

## Módulos sugeridos

```
app/
├── core/{network,database,sync}
├── features/
│   ├── login/        # operador entra uma vez por turno
│   ├── products/     # grade de fotos e categorias
│   ├── scanner/      # código de barras
│   ├── scale_ocr/    # leitura do visor da balança
│   ├── cart/
│   ├── payments/     # dinheiro/troco, divisão, falta pagar
│   └── sales/        # comprovante e fechamento do dia
└── integration/camera
```

## Primeiras tarefas

1. **Teste de risco do OCR** (antes de tudo): fotos reais do visor da balança e leitura com ML Kit.
   Ver `docs/02-plano-por-etapas.md`.
2. Projeto base, tema e navegação.
3. Catálogo e carrinho manual, venda completa sem câmera.
4. Reaproveitar na camada de pagamento as mesmas regras de `backend/app/money.py` (centavos, divisão em
   partes iguais com os centavos nos primeiros pagantes, troco).
5. Fila local com `uuid` por venda e envio para `POST /vendas` (`docs/04-api.md`).

## Regras que o app precisa respeitar

- Dinheiro em centavos inteiros (`Long`), nunca `Double`.
- Valor da balança lido da câmera não é recalculado; o operador confere e confirma.
- O app registra Pix e cartão; não confirma pagamento.
- Gerar o `uuid` da venda no momento em que ela é aberta.
