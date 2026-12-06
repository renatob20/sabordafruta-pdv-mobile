# Visão geral

## Problema

A loja já tem um PDV desktop (Python/SQLite), mas os 2 operadores de caixa não o usam: acharam que dá muito
trabalho. O novo app precisa exigir **bem menos toques** do que o desktop e não formar fila.

## Objetivo

Venda de **15 a 30 segundos** no máximo, feita no celular Android do operador.

## O que o app faz

- Catálogo com **fotos reais** (picolé, bolo, brigadeiro): tocar, digitar a quantidade, enviar ao carrinho.
- Leitura de **código de barras** (refrigerantes e águas) pela câmera.
- **Sorvete por peso:** a câmera lê o valor mostrado no visor da balança; o operador confere e confirma.
- Pagamento em **Pix, crédito, débito e dinheiro**, com troco, com mais de uma forma por venda e divisão
  entre pagantes.
- **Comprovante digital** e fechamento do dia por operador.
- Funciona **sem internet**: a venda fica no celular e é enviada depois, sem duplicar.

## O que o app NÃO faz (por enquanto)

- Não se integra à maquininha Mercado Pago: o operador só registra o que foi aprovado.
- Não liga a balança por cabo serial; a leitura é só por câmera.
- Controle de estoque e nota fiscal (NFC-e): **não decidido** (ver `03-decisoes-e-pendencias.md`).

## Como saber que deu certo (em 3 meses)

- Os 2 operadores usam o app todos os dias.
- Venda típica em até 30 segundos, sem fila.
- Acabou a digitação de preços e a conta de troco e de divisão feita à mão.
