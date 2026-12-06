# Plano por etapas

Princípio: **caixa primeiro, servidor depois.** Com 2 operadores, o app precisa ser usado cedo; a parte
cara e frágil (rede, sincronização) vem depois de o caixa funcionar.

| Etapa | O que fazer | Pronto quando |
|---|---|---|
| **0. Entender o caixa** | Acompanhar uma venda de cada tipo (sorvete, picolé, bebida, dividida) e cronometrar. Perguntar aos 2 operadores o que "dá trabalho" no desktop. | Meta de tempo medida (15 a 30 s) |
| **1. Telas** | 3 modelos de tela, protótipo, validação com o cliente. | Cliente escolhe um modelo (`prototype/`) |
| **Teste de risco (OCR)** | Fotografar o visor da balança em ~30 situações reais (reflexo, ângulo, luz) e ler ~10 códigos de barras de bebidas. | Taxa de acerto conhecida |
| **2. App e carrinho manual** | Projeto Android (Kotlin/Compose), banco local, importar produtos, grade de fotos, carrinho. | Venda completa sem câmera |
| **3. Código de barras** | CameraX + ML Kit; ler de novo soma a quantidade; código novo abre cadastro rápido. | Refrigerante e água em 1 toque |
| **4. Produtos sem código** | Grade de fotos (já na etapa 2). Reconhecimento visual só se ainda estiver lento. | — |
| **5. Leitura da balança** | Moldura guia sobre o visor, validar formato, mostrar peso e valor, confirmar com 1 toque, digitação manual como saída. | Taxa de acerto aceita pela loja |
| **6. Pagamento** | Lista de pagamentos, "falta pagar", troco só sobre o dinheiro, divisão igual ou por valor. | Soma dos pagamentos = total |
| **7. Comprovante e fechamento** | Comprovante digital, resumo do dia por operador e forma de pagamento. | Caixa confere |
| **8. Computador central** | API sobre o banco atual, fila offline, `uuid` por venda, login, backup. | Vendas do celular no relatório do desktop |
| **9. Piloto** | 1 operador por uma semana, método antigo em paralelo; depois o segundo. | Tempo por venda dentro da meta |

## Já feito neste repositório

- Backend com `POST /vendas`: pagamento dividido, troco, valor da balança preservado, envio idempotente.
- Testes automáticos de dinheiro e de venda (52 testes).
- Protótipo HTML do fluxo (demonstração).

## Teste de risco: como fazer

1. Fotografar o visor da balança com o celular que será usado, 30 vezes, variando luz, ângulo, distância
   e reflexo, com valores diferentes.
2. Rodar o OCR do ML Kit nessas fotos e contar quantas leituras saem exatas.
3. Se o acerto for baixo, avaliar: suporte fixo para o celular, modelo próprio para dígitos de 7 segmentos
   ou etiqueta da balança com código de barras de preço (precisa do **modelo da balança**).
