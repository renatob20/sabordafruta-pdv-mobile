# Visão geral

## Problema

A loja já tem um PDV desktop (Python/SQLite), mas os 2 operadores de caixa não o usam: acharam que dá muito
trabalho. Uma das queixas é **digitar o valor da balança**. O novo app precisa exigir bem menos toques do
que o desktop e não formar fila.

## Objetivo

Venda de **15 a 30 segundos** no máximo, feita no celular Android do operador.

## Como a loja trabalha (premissas da v1)

- O **computador fica desligado durante o expediente**. O celular vende, guarda tudo e fecha o caixa sozinho.
- As vendas vão para o computador **fora do horário**, pelo botão "Enviar vendas" (e sozinhas, quando o
  aparelho estiver carregando na mesma rede Wi-Fi do computador ligado). Os preços novos chegam nessa hora.
- O aparelho fica conectado à internet e faz **backup no Google Drive**.
- Há **um único perfil** no aparelho (administrador, sem senha).
- Os pagamentos são aprovados na maquininha Mercado Pago; o app apenas **registra**.
- O caixa fecha **todo dia** e começa em zero no dia seguinte (sem troco inicial).

## O que o app faz na v1

- **Self-service** em um botão (sorvete e açaí têm o mesmo preço por quilo, R$ 55,00/kg): o operador
  digita o valor da balança; o app avisa se o valor der um peso fora do normal.
- Catálogo com **fotos reais**: tocar no produto, informar a quantidade, enviar ao carrinho.
- Pagamento em **Pix, crédito, débito e dinheiro** (com troco), com mais de uma forma por venda e divisão
  entre pagantes.
- **Desconto** na hora de pagar, com motivo.
- **Desfazer** (10 segundos) e **cancelar** venda no aparelho.
- **Fechamento** por turno e por dia, com resumo para o WhatsApp.
- **Backup** no Google Drive e **envio** das vendas ao computador.

## O que fica para depois da v1

- Leitura do visor da balança por câmera (preencher valor e peso). A decisão depende do modelo da balança.
- Código de barras e reconhecimento visual de produtos.
- Tablet (grade e carrinho lado a lado) e vários aparelhos.
- Controle de estoque e nota fiscal (NFC-e): ainda não decididos.

## Como saber que deu certo (em 3 meses)

- Os 2 operadores usam o app todos os dias.
- Venda típica em até 30 segundos, sem fila.
- Acabou a conta de troco, de divisão e de desconto feita à mão, e o fechamento do caixa bate.
