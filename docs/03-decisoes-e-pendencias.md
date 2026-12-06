# Decisões e pendências

## Decididas

- Reaproveitar o sistema desktop atual em vez de recomeçar; o computador vira servidor central.
- App **Android nativo**, câmera para código de barras e para o visor da balança.
- Pagamentos aprovados na maquininha Mercado Pago; o app só registra. Precisa de pagamento dividido.
- Leitura serial da balança fora do escopo; a leitura é por câmera, com confirmação do operador.
- Funcionar sem internet, com envio posterior sem duplicar.

## Em aberto (preciso da loja)

| Pendência | Por que importa |
|---|---|
| **Modelo da balança** | Se ela imprime etiqueta com código de barras de preço, isso substitui o OCR do visor. |
| **Quantos celulares, quais modelos, da loja ou pessoais** | Define a qualidade da câmera e os aparelhos de teste. |
| **Celular ou tablet?** O protótipo foi gerado como "PDV para tablet"; tudo o que definimos até aqui é celular. | Muda o layout e onde a câmera fica apontada. |
| **Prazo** | O que entra na primeira versão. |
| **Lista real de produtos, preços e fotos** | O catálogo do protótipo é fictício. |
| **Controle de estoque?** O desktop atual não parece baixar estoque nas vendas. | Escopo. |
| **Nota fiscal (NFC-e)?** | Se sim, afeta o registro da venda desde já. |
| **Wi-Fi no caixa** (sinal, rede separada) | Define se o envio em tempo real é viável. |
| **Cancelar venda finalizada: quem pode?** | Regra de permissão. |
| **O que exatamente "dá trabalho" no desktop** (palavras dos operadores) | Orienta a simplificação (Etapa 0). |

## Para o desenvolvedor mobile

O questionário de descoberta recebido fala em **contagem de estoque** (freezer, caixas, fornecedor). Este
projeto é um **PDV de caixa**. Confirmar o escopo antes de seguir. Se existir um segundo produto de
contagem, ele é tratado em um repositório e questionário separados.

Divisão de trabalho **sugerida** (a confirmar): o desenvolvedor mobile faz o app Android; a API Python e os
testes ficam com o dono do projeto.

## Correções do protótipo (a aplicar no Stitch)

1. Dinheiro: "valor recebido" e troco.
2. Divisão por valor, com centavos corretos e mais de uma forma por pagante.
3. Leitura da balança confirmada na própria tela da câmera, guardando peso e valor.
4. Textos honestos: o app registra Pix e cartão, não confirma; não dizer "enviado" quando nada foi enviado.
5. Menos toques: comprovante opcional, "Nova venda" em destaque, botão +1 no cartão do produto.
6. Áreas de toque de no mínimo 44 px.
