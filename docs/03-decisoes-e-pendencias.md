# Decisões e pendências

## Decididas (25/12/2026)

| # | Decisão |
|---|---|
| 1 | O primeiro aparelho é **celular Android** (um só). Tablet fica para depois. |
| 2 | O aparelho fica conectado à internet; **sem integração com a maquininha**. |
| 3 | **Self-service a R$ 55,00 por quilo**, em um botão só. |
| 4 | **Desconto** na hora de pagar, com motivo (**Promoção**). O valor final tem sempre centavos exatos (2 casas), por exemplo R$ 1,59; % arredondado ao centavo mais próximo. |
| 5 | **Sem PIN** por enquanto: um único perfil (administrador, sem senha) usa o aparelho. |
| 6 | Cancelar depois do fechamento: o **turno reabre** e, ao concluir o cancelamento, **fecha de novo com a data do ajuste**. |
| 7 | **Sem troco inicial.** O caixa fecha todo dia e começa em zero no dia seguinte. |
| 8 | **Backup no Google Drive**, com o aparelho conectado. |
| 9 | O app encontra o computador pela **mesma rede Wi-Fi**. |
| 10 | Na v1 o operador **digita o valor da balança**. Depois, a câmera preenche valor e peso. |
| 11 | Pagamentos aprovados na maquininha; o app só registra. Dividir entre pagantes e usar mais de uma forma. |
| 12 | O app vende e fecha o caixa **sem o computador**; envia as vendas fora do horário. |

## Pendências

| Pendência | Proposta |
|---|---|
| **Faixa normal de peso** do self-service | Avisar abaixo de **30 g** e acima de **1.500 g** (configurável). Confirmar com a loja. |
| **Limite de desconto** | Sem limite, mas nunca zerar nem passar do total. Confirmar. |
| **Quem vendeu?** Com perfil único não há login por operador. | Escolher o nome do operador ao abrir o turno, sem senha. |
| **Troca de operador no meio do dia:** o caixa começa em zero por dia, mas a gaveta continua com o dinheiro do turno anterior. | Quem sai entrega o dinheiro (ou o "esperado" do 2º turno soma o do 1º). Definir com a loja. |
| **Cancelamento depois do fechamento:** no relatório do computador, abate o dia da venda ou o dia do ajuste? | Manter a data da venda original e guardar a data do ajuste. Confirmar. |
| **Código de barras** das bebidas: v1 ou depois? | Depois, para a v1 ficar pronta mais cedo. |
| **Modelo da balança** | Decide a leitura automática (etiqueta, cabo ou câmera). |
| **Modelo do celular e versão do Android** | Define a versão mínima do app. |
| **Conta do Google Drive** (da loja) | Definir qual conta recebe o backup. |
| **Prazo** | — |
| **Catálogo real**: produtos, preços e fotos | O do protótipo é fictício. |
| **Estoque e nota fiscal (NFC-e)** | Fora da v1, a decidir. |

## Divisão de trabalho sugerida (a confirmar)

O desenvolvedor mobile faz o app Android; a API Python, o envio em lote e os testes ficam com o dono do
projeto.

## Correções do protótipo atual

1. Dinheiro: "valor recebido" e troco.
2. Divisão por valor, com centavos corretos e mais de uma forma por pagante.
3. Textos honestos: o app registra Pix e cartão, não confirma; não dizer "enviado" quando nada foi enviado.
4. Menos toques: comprovante opcional, "Nova venda" em destaque, botão +1 no cartão do produto.
5. Áreas de toque de no mínimo 44 px.
6. Telas novas da v1: self-service, desconto, desfazer, histórico e cancelamento, turno, enviar vendas.
