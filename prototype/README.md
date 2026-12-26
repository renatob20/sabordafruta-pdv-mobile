# Protótipo (somente demonstração)

`index.html` é o protótipo do fluxo de venda gerado no Google AI Studio / Stitch. Abra o arquivo no
navegador (Tailwind e fontes vêm da internet).

**É uma demonstração.** Não grava nada, e:

- A câmera só mostra o vídeo; a leitura de código, do produto e da balança é **simulada** pelos botões
  "Simular leitura". Na v1 a câmera **não** faz parte do fluxo: o operador digita o valor da balança.
- "Comprovante enviado com sucesso" aparece sem enviar nada.
- Os preços, produtos e códigos de barras são fictícios.

## Lacunas conhecidas (a corrigir)

1. Dinheiro sem "valor recebido" e sem troco.
2. Divisão só em partes iguais, com erro de centavos (R$ 32,75 em 2 aparece como 16,38 + 16,38 = 32,76).
3. Textos que prometem o que o app não faz ("Aprovação na hora" no Pix).
4. Comprovante pede o contato do cliente em toda venda.
5. Botões de 36 a 40 px (o mínimo é 44 px).

## Telas que faltam para a v1

1. Self-service em um botão (R$ 55,00/kg), teclado do valor da balança e aviso de peso estranho.
2. Desconto na hora de pagar (R$, % ou novo total, com motivo).
3. "Venda registrada · Desfazer" por 10 segundos.
4. Histórico do turno com cancelamento de venda.
5. Fechamento do turno e do dia, com resumo para o WhatsApp.
6. "Enviar vendas" e estado do backup no Google Drive.

A lógica correta de dinheiro (divisão, troco, soma dos pagamentos) já está no `backend/` com testes.
O protótipo é referência visual; o app Android será escrito em Kotlin.
