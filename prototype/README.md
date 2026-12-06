# Protótipo (somente demonstração)

`index.html` é o protótipo do fluxo de venda gerado no Google AI Studio / Stitch. Abra o arquivo no
navegador (Tailwind e fontes vêm da internet).

**É uma demonstração.** Não grava nada, e:

- A câmera só mostra o vídeo; a leitura de código, do produto e da balança é **simulada** pelos botões
  "Simular leitura".
- "Comprovante enviado com sucesso" aparece sem enviar nada.
- Os preços, produtos e códigos de barras são fictícios.

## Lacunas conhecidas (a corrigir)

1. Dinheiro sem "valor recebido" e sem troco.
2. Divisão só em partes iguais, com erro de centavos (R$ 32,75 em 2 aparece como 16,38 + 16,38 = 32,76).
3. Leitura da balança em 3 passos e sem guardar o peso.
4. Textos que prometem o que o app não faz ("Aprovação na hora" no Pix).
5. Comprovante pede o contato do cliente em toda venda.
6. Botões de 36 a 40 px (o mínimo é 44 px).

A lógica correta de dinheiro (divisão, troco, soma dos pagamentos) já está no `backend/` com testes.
O protótipo é referência visual; o app Android será escrito em Kotlin.
