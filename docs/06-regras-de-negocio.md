# Regras de negócio da v1

Valores em **centavos inteiros** em todo o sistema (`Long` no app, `int` no backend).

## 1. Self-service

- Produto único "Self-service (sorvete / açaí)", **R$ 55,00 por quilo** (`5500` centavos/kg), configurável.
- O operador digita o valor mostrado na balança. O teclado preenche da direita para a esquerda:
  digitar `2475` mostra R$ 24,75.
- **O valor da balança é o valor cobrado.** O app não o recalcula.
- **Conferência do peso (só um aviso):**
  `peso_estimado_g = round(valor_centavos × 1000 / 5500)`.
  Exemplo: R$ 24,75 → 450 g.
  Se o peso estimado ficar **abaixo de 30 g ou acima de 1.500 g** (valores a confirmar, configuráveis), o
  app mostra "Peso estimado: X g. Confere o valor?" com **Corrigir** e **Está certo, adicionar**. Serve para
  pegar um zero a mais ou a menos.
- Item gravado com `origem = balanca_digitada` (v1). Quando houver câmera: `balanca_ocr`, também com peso.

## 2. Desconto

- Aplicado **na tela de pagamento**, sobre o total da venda.
- Três formas: **em R$**, **em %** ou **digitando o novo total**.
- **Motivo obrigatório**; na v1 a lista tem "Promoção".
- O resultado é sempre inteiro em centavos. Para %, arredonda ao centavo mais próximo (metade para cima):
  `desconto = (total × pontos_base + 5000) // 10000`, com `pontos_base` = % × 100.
  Exemplo: 10% de R$ 32,75 = 327,5 centavos → **R$ 3,28** → total final **R$ 29,47**.
- Não pode zerar nem passar do total (a confirmar o limite máximo).
- Registro da venda: `total_bruto_centavos`, `desconto_centavos`, `desconto_motivo`, `total_centavos`
  (final). Os **pagamentos fecham com o total final**.
- O fechamento mostra o total saído em desconto.

## 3. Pagamento

- Formas: dinheiro, Pix, crédito, débito. Mais de uma forma por venda e mais de um pagante.
- A soma dos pagamentos é **exatamente** o total final. O app mostra "Falta pagar".
- Divisão em partes iguais: os centavos que sobram vão um a um para os primeiros pagantes
  (R$ 32,75 em 2 = R$ 16,38 + R$ 16,37).
- Dinheiro: o operador informa o valor recebido; o troco é calculado **só sobre a parte em dinheiro**.
- Pix e cartão: o app só registra ("Marcar como pago"); a confirmação é na maquininha ou no app do banco.

## 4. Desfazer e cancelar

- **Desfazer:** por **10 segundos** depois de registrar, aparece "Desfazer". A venda volta para o carrinho,
  sem registro. O dev decide como garantir isso se o app for fechado nesses 10 segundos.
- **Cancelar:** pelo histórico do turno, no próprio aparelho, **sem senha na v1**, com confirmação. A venda
  fica com status `cancelada` (não é apagada), com data e hora do cancelamento. O cancelamento vai ao
  computador no envio.
- **Cancelar depois do fechamento do turno:** o turno **reabre**; ao concluir o cancelamento ele **fecha de
  novo, com a data do ajuste**. O fechamento anterior fica guardado.

## 5. Turno e caixa

- O caixa fecha **todo dia** e começa em **zero** no dia seguinte (sem troco inicial).
- O **turno** fecha na troca de operador. O fechamento mostra:
  - quantidade de vendas e total por forma de pagamento;
  - descontos (quantidade e valor);
  - cancelamentos (quantidade e valor);
  - **dinheiro esperado na gaveta** = dinheiro recebido − troco devolvido − cancelamentos pagos em dinheiro;
  - opcional: valor contado na gaveta e a diferença.
- **Resumo compartilhável** por WhatsApp (texto ou imagem): guarda pelo menos os totais se o aparelho quebrar.
- Operador identificado pelo nome escolhido ao abrir o turno (proposta; ver pendências).

## 6. Envio e backup

- **Enviar vendas** (botão) e envio automático quando o aparelho estiver **carregando na mesma rede Wi-Fi do
  computador ligado**. Vai em lote: vendas, cancelamentos e turnos, cada um com `uuid`.
- O computador responde com o resultado de cada item (aceito, duplicado ou com erro) e entrega o catálogo
  de preços atualizado.
- **Backup no Google Drive** ao fechar o turno e ao fim do dia, com o aparelho conectado à internet. Se
  estiver sem internet, fica na fila.
- Uma venda enviada duas vezes nunca é gravada duas vezes.
