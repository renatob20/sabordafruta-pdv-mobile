# Plano por etapas (v1)

Princípio: **o caixa no celular primeiro, o computador por último.** A v1 precisa funcionar sozinha no
aparelho; o envio ao computador é a última peça.

| Marco | O que fazer | Pronto quando |
|---|---|---|
| **M0. Decisões** | Responder as pendências de `03-decisoes-e-pendencias.md`. | Feito em 25/12 (restam poucas) |
| **M1. Protótipo da v1** | Atualizar o protótipo: self-service, desconto, desfazer, cancelar, turno, enviar vendas (prompt do Stitch). Cliente aprova. | Cliente aprova as telas |
| **M2. Base do app** | Projeto Kotlin/Compose, banco local (Room), **módulo de regras de dinheiro** portado de `backend/app/money.py` com os mesmos testes, catálogo, grade de fotos, **self-service**, carrinho. | Venda sem pagamento no carrinho |
| **M3. Pagamento** | Dinheiro com troco, Pix, crédito, débito, divisão (igual e por valor), "falta pagar", **desconto**. | Soma dos pagamentos = total final |
| **M4. Registro, desfazer e cancelar** | Gravar a venda, desfazer por 10 s, histórico do turno, cancelar venda. | Venda cancelada some dos totais e fica no histórico |
| **M5. Turno e caixa** | Abrir e fechar turno, fechamento do dia, resumo para WhatsApp, **backup no Google Drive**. | Caixa fecha e bate com o dinheiro da gaveta |
| **M6. Enviar ao computador** | Backend: envio em lote (vendas, cancelamentos, turnos), catálogo de preços, chave do aparelho; app: botão "Enviar vendas" e envio automático. | Vendas do celular aparecem no relatório do desktop |
| **M7. Piloto** | 1 operador por 1 semana, **digitando o valor da balança**; depois o segundo. | Tempo por venda dentro da meta |

## Depois da v1

- **Leitura do visor da balança por câmera.** Antes, o teste de risco: fotografar o visor em cerca de 30
  situações reais e medir os acertos do OCR. A forma final depende do **modelo da balança**: etiqueta com
  código de barras, cabo ou câmera. Se vier só o peso, o app teria que calcular peso × preço, o que
  contraria a regra de não recalcular; decidir quando o modelo for conhecido.
- Código de barras (bebidas) e, se ainda for lento, reconhecimento visual.
- Tablet e vários aparelhos.

## Já feito neste repositório

- Backend com `POST /vendas`: pagamento dividido, troco, envio idempotente (52 testes).
- Protótipo HTML do fluxo (demonstração).
- Documentação e regras de negócio da v1.

## Quantos toques

Meta de referência: venda simples de picolé em 3 toques. No self-service com valor digitado, cerca de 11
toques (digitar o valor, conferir, pagamento); é o custo de não ter leitura automática na v1.
